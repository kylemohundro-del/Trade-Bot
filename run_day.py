"""
Runs a whole trading session in one process, so the bot no longer depends on GitHub firing
a cron job every 30 minutes (it often skips or delays them).

  python run_day.py --part morning     # decisions 10:00 ... 12:30 ET
  python run_day.py --part afternoon   # decisions 13:00 ... 15:30 ET, flatten 15:55, report

GitHub jobs max out at 6 hours, so the day is split into two jobs. Each decision is handed to
bot.main() (which dedupes, so a repeated run never trades twice). Logs are pushed to the repo
after every decision so progress is visible during the day.
"""
from __future__ import annotations

import argparse
import subprocess
import time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import broker as B
import strategy as S

ET = ZoneInfo("America/New_York")
SPLIT = 180  # 12:30 ET: morning job takes decisions up to here


def push_logs(label: str):
    cmds = [
        "git add logs",
        "git diff --cached --quiet || git commit -q -m \"logs " + label + "\"",
        "for i in 1 2 3; do git pull -q --rebase origin main && git push -q origin HEAD:main && break; sleep 5; done",
    ]
    for c in cmds:
        subprocess.run(c, shell=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", choices=["morning", "afternoon", "all"], default="all")
    args = ap.parse_args()

    tc = B.trading()
    clock = tc.get_clock()
    now = datetime.now(ET)
    if not clock.is_open and clock.next_open.astimezone(ET).date() != now.date():
        print("not a trading day (or already closed)")
        return
    if now.hour < 9:
        # GitHub sometimes delivers scheduled starts hours early (Dec 4: 3:16 AM). A run that early hits
        # the 6-hour job limit before the close, so exit and leave the day to a start at 9:00 or later.
        print("too early: a run started now would time out before the close; exiting")
        return
    session_end = S.minute_index(clock.next_close.astimezone(ET))   # 390, or 210 on half days
    flatten_m = session_end - 5
    minutes = [m for m in range(30, 361, 30) if m < flatten_m - 16] + [flatten_m]
    if args.part == "morning":
        minutes = [m for m in minutes if m <= SPLIT]
    elif args.part == "afternoon":
        minutes = [m for m in minutes if m > SPLIT]
    print(f"session ends at minute {session_end}; this part handles {minutes}", flush=True)

    import bot
    open_time = now.replace(hour=9, minute=30, second=0, microsecond=0)
    for m in minutes:
        target = open_time + timedelta(minutes=m)
        now = datetime.now(ET)
        if now > target + timedelta(minutes=20):
            print(f"{m}: missed (now {now:%H:%M})", flush=True)
            continue
        wake = target - timedelta(seconds=20)
        if wake > now:
            time.sleep((wake - now).total_seconds())
        try:
            bot.main()
        except Exception as e:  # one bad decision must not end the day
            print(f"{m}: ERROR {type(e).__name__}: {e}", flush=True)
            bot.log("errors.csv", {"time": datetime.now(ET).strftime("%Y-%m-%d %H:%M:%S"), "minute": m,
                                   "error": f"{type(e).__name__}: {str(e)[:300]}"})
        push_logs(f"{datetime.now(ET):%Y-%m-%d %H:%M}")


if __name__ == "__main__":
    main()
