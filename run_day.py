"""
Runs a trading session in one process, so the bot does not depend on GitHub firing a cron job
every 30 minutes (it often skips or delays them).

  python run_day.py --part morning     # decisions 10:00 ... 12:30 ET
  python run_day.py --part afternoon   # decisions 13:00 ... 15:30 ET, close everything 15:55, report
  python run_day.py --part safety      # separate machine: at 15:57 close anything that is still open
  python run_day.py --part all         # whole day in one process (local tests)

GitHub jobs max out at 6 hours, so the day is split into two jobs. Each decision is handed to
bot.main() (which dedupes, so a repeated run never trades twice). Logs are pushed to the repo
after every decision so progress is visible during the day.

Safety nets:
  1. After the 15:55 close the account is checked; anything still open is closed again until it is flat.
  2. The "safety" job runs on its own machine and repeats that check at 15:57, in case the main job died.
  3. A job that started too early to reach the close (the morning job failed, so the afternoon job began
     hours early) covers the morning's decisions, then hands the afternoon to a fresh run. If no fresh run
     can be started, it closes everything before its own time limit instead of leaving positions open.
"""
from __future__ import annotations

import argparse
import json
import signal
import subprocess
import time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import broker as B
import strategy as S

ET = ZoneInfo("America/New_York")
SPLIT = 180                              # 12:30 ET: morning job takes decisions up to here
JOB_BUDGET = timedelta(minutes=325)      # GitHub kills a job at timeout-minutes: 340; stop before that
SAFETY_BEFORE_CLOSE = 3                  # the safety job acts this many minutes before the bell
WATCH_LIMIT = 45                         # real seconds one watcher pass may take (it runs every 60)


def push_logs(label: str):
    cmds = [
        "git add logs",
        "git diff --cached --quiet || git commit -q -m \"logs " + label + "\"",
        "for i in 1 2 3; do git pull -q --rebase origin main && git push -q origin HEAD:main && break; sleep 5; done",
    ]
    for c in cmds:
        subprocess.run(c, shell=True)


def relay(reason: str) -> bool:
    """Start a fresh workflow run. It waits in line until this run ends, then takes over the day."""
    r = subprocess.run("gh workflow run paper-trade.yml --ref main", shell=True, capture_output=True, text=True)
    ok = r.returncode == 0
    print(f"hand-off ({reason}): " + ("fresh run requested" if ok else "FAILED: " + (r.stderr or r.stdout)[:200]), flush=True)
    return ok


def ensure_flat(tc, until: datetime, log, where: str) -> bool:
    """Close whatever is still open, again and again, until the account is flat or `until` passes.
    Uses the broker's close-position call, which can only reduce a position, never flip it."""
    first = True
    while True:
        try:
            left = B.positions(tc)
            if not left:
                if not first:
                    print(f"{where}: account is flat now", flush=True)
                return True
            if first:
                log({"time": datetime.now(ET).strftime("%Y-%m-%d %H:%M:%S"), "where": where,
                     "detail": "still open, closing again: " + json.dumps(left)})
                first = False
            try:
                tc.cancel_orders()
            except Exception as e:
                print(f"{where}: cancel orders failed: {e}", flush=True)
            time.sleep(1)
            for sym in left:
                try:
                    tc.close_position(sym)
                except Exception as e:
                    print(f"{where}: close {sym} failed: {e}", flush=True)
        except Exception as e:
            print(f"{where}: {type(e).__name__}: {e}", flush=True)
        if datetime.now(ET) >= until:
            return False
        time.sleep(8)


def safety(tc, open_time: datetime, session_end: int, deadline: datetime, log):
    """Last line of defense, on a separate machine from the trading job."""
    act = open_time + timedelta(minutes=session_end - SAFETY_BEFORE_CLOSE)
    now = datetime.now(ET)
    if act > deadline:
        print("safety: this job started too early to reach the close; the fresh run's safety job covers the day")
        return
    if now > act + timedelta(minutes=2, seconds=30):
        print("safety: the session is over")
        return
    if act > now:
        print(f"safety: sleeping until {act:%H:%M:%S}", flush=True)
        time.sleep((act - now).total_seconds())
    if not B.positions(tc):
        print("safety: account is flat, nothing to do")
        return
    flat = ensure_flat(tc, open_time + timedelta(minutes=session_end, seconds=-15), log, "safety job")
    if not flat:
        log({"time": datetime.now(ET).strftime("%Y-%m-%d %H:%M:%S"), "where": "safety job",
             "detail": "COULD NOT FLATTEN before the close: positions are open overnight"})
    push_logs(f"safety {datetime.now(ET):%Y-%m-%d %H:%M}")


def watch_once(bot, limit: int = WATCH_LIMIT):
    """One watcher pass, cut off after `limit` real seconds: the watcher makes thousands of data requests a
    day, and a slow or stalled one must never make the next decision late."""
    if not hasattr(signal, "SIGALRM"):
        return bot.watch()

    def late(signum, frame):
        raise TimeoutError(f"watch pass took longer than {limit}s; cut off")

    old = signal.signal(signal.SIGALRM, late)
    signal.alarm(limit)
    try:
        bot.watch()
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old)


def watch_until(wake: datetime, bot):
    """Kyle's standing rule: between decisions, every seat is watched every minute (bot.watch). Runs each
    minute 15 seconds after the bar closes, so the data feed has published it, and stops before `wake`."""
    while True:
        now = datetime.now(ET)
        nxt = (now + timedelta(minutes=1)).replace(second=15, microsecond=0)
        if nxt >= wake:
            if wake > now:
                time.sleep((wake - now).total_seconds())
            return
        time.sleep((nxt - now).total_seconds())
        try:
            watch_once(bot)
        except Exception as e:  # the watcher must never stop the day
            print(f"watch ERROR {type(e).__name__}: {e}", flush=True)
            try:
                bot.log("errors.csv", {"time": datetime.now(ET).strftime("%Y-%m-%d %H:%M:%S"), "minute": "watch",
                                       "error": f"{type(e).__name__}: {str(e)[:300]}"})
            except Exception:
                pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", choices=["morning", "afternoon", "all", "safety"], default="all")
    args = ap.parse_args()

    started = datetime.now(ET)
    tc = B.trading()
    clock = tc.get_clock()
    now = started
    if not clock.is_open and clock.next_open.astimezone(ET).date() != now.date():
        print("not a trading day (or already closed)")
        return
    if now.hour * 60 + now.minute < 8 * 60 + 30:
        # GitHub sometimes delivers scheduled starts hours early (Dec 4: 3:16 AM). A run that early hits
        # the 6-hour job limit before the close, so exit and leave the day to a start at 8:30 or later
        # (a morning job started at 8:30 ends at 12:30, inside its time limit).
        print("too early: a run started now would time out before the close; exiting")
        return
    session_end = S.minute_index(clock.next_close.astimezone(ET))   # 390, or 210 on half days
    open_time = now.replace(hour=9, minute=30, second=0, microsecond=0)
    deadline = started + JOB_BUDGET if args.part != "all" else started + timedelta(days=1)

    import bot

    def safety_log(row: dict):
        bot.log("safety.csv", row)          # its own file: the trading job never writes it, so pushes can't collide

    if args.part == "safety":
        safety(tc, open_time, session_end, deadline, safety_log)
        return

    flatten_m = session_end - 5
    flatten_time = open_time + timedelta(minutes=flatten_m)
    all_minutes = [m for m in range(30, 361, 30) if m < flatten_m - 16] + [flatten_m]
    # An afternoon job that cannot reach the close started hours early: the morning job must have failed.
    standin = args.part == "afternoon" and flatten_time + timedelta(minutes=4) > deadline
    if args.part == "morning":
        minutes = [m for m in all_minutes if m <= SPLIT]
    elif args.part == "afternoon" and not standin:
        minutes = [m for m in all_minutes if m > SPLIT]
    else:
        minutes = all_minutes
    if standin:
        print("the morning job ended early: covering its decisions, then handing the afternoon to a fresh run", flush=True)
    print(f"session ends at minute {session_end}; this part handles {minutes}", flush=True)

    for m in minutes:
        target = open_time + timedelta(minutes=m)
        now = datetime.now(ET)
        if now > target + timedelta(minutes=20):
            print(f"{m}: missed (now {now:%H:%M})", flush=True)
            continue
        if standin and m > SPLIT:
            if relay("this job started too early to reach the close"):
                return
            standin = False                 # no fresh run: carry on here as far as the time limit allows
        if target + timedelta(minutes=4) > deadline:
            safety_log({"time": now.strftime("%Y-%m-%d %H:%M:%S"), "where": "trading job",
                        "detail": f"out of job time before decision {m} and no fresh run could be started: closing everything"})
            try:
                bot.close_everything("job time limit")
            except Exception as e:
                print(f"close_everything failed: {type(e).__name__}: {e}", flush=True)
            ensure_flat(tc, datetime.now(ET) + timedelta(minutes=2), safety_log, "trading job, time limit")
            push_logs(f"{datetime.now(ET):%Y-%m-%d %H:%M} time limit")
            return
        wake = target - timedelta(seconds=20)
        if wake > now:
            watch_until(wake, bot)
        try:
            bot.main()
        except Exception as e:  # one bad decision must not end the day
            print(f"{m}: ERROR {type(e).__name__}: {e}", flush=True)
            bot.log("errors.csv", {"time": datetime.now(ET).strftime("%Y-%m-%d %H:%M:%S"), "minute": m,
                                   "error": f"{type(e).__name__}: {str(e)[:300]}"})
        if m == flatten_m:
            # Verify the close. The safety job takes over at 15:57, so stop retrying 20 seconds before it.
            stop = open_time + timedelta(minutes=session_end - SAFETY_BEFORE_CLOSE, seconds=-20)
            ensure_flat(tc, stop, safety_log, "after the end-of-day close")
            if not bot.read_json(bot.STATE, {}).get("eod_done"):
                try:
                    bot.main()              # the first attempt failed before the bookkeeping: do it now
                except Exception as e:
                    print(f"{m}: bookkeeping ERROR {type(e).__name__}: {e}", flush=True)
        push_logs(f"{datetime.now(ET):%Y-%m-%d %H:%M}")


if __name__ == "__main__":
    main()
