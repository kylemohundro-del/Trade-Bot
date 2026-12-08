"""
Offline tests for the paper bot. No keys, no network:

  python tests/test_bot.py

A fake clock and a fake broker replay one synthetic trading day through the real run_day.py and bot.py.
Run this before pushing any change to bot.py, run_day.py, broker.py, strategy.py, signals.py or data.py.

Scenarios
  1  normal day: trades open at 10:00, options close at 15:30, everything is flat at 15:55
  2  broker outage at the 15:55 close: the retry loop still gets the account flat and does the bookkeeping
  3  morning job dies early: the afternoon job covers the morning, hands off, a fresh run finishes the day
  4  same, but no fresh run can start: everything is closed before the job's time limit
  5  safety job: closes leftovers at 15:57; does nothing when flat; exits when started too early
  6  half day (13:00 close): options flat at 12:30, everything flat at 12:55
  7  a 2-for-1 split: unadjusted data shrinks position size for 14 days; the fix restores it
  8  backtests exit at 15:55, the minute the bot closes
  9  a run started before 8:30 exits; a run started at 8:35 trades the morning
  10 seat sizes: shares seats fit the buying power; a re-sized seat keeps its books straight
  11 minute watcher: logs every seat every minute; sells the minute price crosses VWAP against a position
  12 minute watcher: a data outage is logged and changes nothing else
  13 pressure filter: weak bar closes block new entries; strong ones let them through
  14 logs: adding a column to an existing log file keeps old rows aligned
  15 logs: a failed log write is reported and never stops a decision; state files are written whole
  16 a stalled watcher pass is cut off after its time limit; broker and data requests have timeouts
  17 scoreboard: counts the paper test from its start day; warm-up days and switched-off seats are listed apart
  18 fill costs: every paper order beside the price that triggered it, and when Alpaca says it was sent
"""
from __future__ import annotations

import datetime as dt
import json
import math
import os
import pathlib
import sys
import tempfile
import time as _time
import types

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("ALPACA_KEY", "test")
os.environ.setdefault("ALPACA_SECRET", "test")

import numpy as np
import pandas as pd
from zoneinfo import ZoneInfo

import bot
import broker as B
import config as C
import data
import options_util as U
import run_day
import signals
import strategy as S

ET = ZoneInfo("America/New_York")
TEST_DAY = dt.date(2025, 6, 30)


def make_bars(days: int = 45, seed: int = 3) -> pd.DataFrame:
    """Random-walk minute bars; the last day trends up hard so every seat gets a long signal at 10:00."""
    rng = np.random.default_rng(seed)
    out, px = [], 400.0
    dates = pd.bdate_range(end=TEST_DAY, periods=days)
    for i, d in enumerate(dates):
        drift = 0.0002 if i == len(dates) - 1 else 0.0
        o = px * (1 + rng.normal(0, 0.003))
        c = o * np.cumprod(1 + drift + rng.normal(0, 0.0005, 390))
        op = np.r_[o, c[:-1]]
        idx = pd.date_range(pd.Timestamp(d.date()).tz_localize(ET) + pd.Timedelta(hours=9, minutes=30), periods=390, freq="min")
        out.append(pd.DataFrame({"open": op, "high": np.maximum(op, c) * 1.0001, "low": np.minimum(op, c) * 0.9999,
                                 "close": c, "volume": rng.integers(50_000, 200_000, 390).astype(float)}, index=idx))
        px = c[-1]
    return pd.concat(out)


BARS = make_bars()


class World:
    """Fake clock and fake Alpaca."""

    def __init__(self):
        self.logs = None
        self.reset()

    def reset(self, start="09:25", close="16:00", positions=None, outage_from=None, close_fails=0, relay_ok=True, keep=False):
        bot._HIST.clear()          # a new test day: the watcher's per-job cache starts empty
        self.now = dt.datetime.combine(TEST_DAY, dt.time.fromisoformat(start), ET)
        self.close = dt.time.fromisoformat(close)
        self.outage_from = dt.time.fromisoformat(outage_from) if outage_from else None
        self.close_fails, self.relay_ok = close_fails, relay_ok
        self.orders, self.relays = [], []
        if not keep:
            self.pos = dict(positions or {})
            self.logs = pathlib.Path(tempfile.mkdtemp(prefix="bot_test_"))
        bot.LOGS, bot.STATE, bot.SEATS_FILE = self.logs, self.logs / "state.json", self.logs / "seats.json"

    def spot(self) -> float:
        return float(BARS[BARS.index < pd.Timestamp(self.now) - pd.Timedelta(minutes=1)]["close"].iloc[-1])

    def option_price(self, sym: str) -> float:
        cp, k = U.parse(sym)
        s, v = self.spot(), 0.15
        t = max(390 - S.minute_index(self.now), 0) / (390 * 252)
        if t <= 0:
            return max(0.0, s - k) if cp == "C" else max(0.0, k - s)
        n = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
        d1 = (math.log(s / k) + 0.5 * v * v * t) / (v * math.sqrt(t))
        d2 = d1 - v * math.sqrt(t)
        return max(s * n(d1) - k * n(d2) if cp == "C" else k * n(-d2) - s * n(-d1), 0.01)

    def fill(self, sym, q):
        self.pos[sym] = self.pos.get(sym, 0) + q
        if self.pos[sym] == 0:
            del self.pos[sym]

    def read(self, name):
        p = self.logs / name
        return pd.read_csv(p) if p.exists() else pd.DataFrame()

    def state(self):
        return json.loads((self.logs / "state.json").read_text())


W = World()


class FakeDatetime(dt.datetime):
    @classmethod
    def now(cls, tz=None):
        return W.now


def fake_sleep(seconds):
    W.now += dt.timedelta(seconds=max(seconds, 0))


def fake_fetch(sym, start, end, feed="sip", adjustment="raw"):
    b = BARS[(BARS.index >= pd.Timestamp(start)) & (BARS.index < pd.Timestamp(end) - pd.Timedelta(minutes=1))].copy()
    if feed == "iex":
        b["volume"] *= 0.03
    return b


def fake_market(tc, symbol, qty, side, tag, intent=None):
    if W.outage_from and W.now.time() >= W.outage_from:
        raise RuntimeError("simulated broker outage")
    px = W.spot() if len(symbol) <= 5 else round(W.option_price(symbol) + (0.02 if side == "buy" else -0.02), 2)
    W.fill(symbol, qty if side == "buy" else -qty)
    W.orders.append((W.now.strftime("%H:%M"), side, qty, symbol))
    return px, qty


def fake_spread(tc, s, l, qty, tag, opening):
    net = round(W.option_price(s) - W.option_price(l) + (-0.04 if opening else 0.04), 2)
    W.fill(s, -qty if opening else qty)
    W.fill(l, qty if opening else -qty)
    return net, qty


class FakeClient:
    def get_clock(self):
        o = dt.datetime.combine(TEST_DAY, dt.time(9, 30), ET)
        c = dt.datetime.combine(TEST_DAY, W.close, ET)
        return types.SimpleNamespace(is_open=o <= W.now < c, next_open=o if W.now < o else o + dt.timedelta(days=1), next_close=c)

    def get_account(self):
        return types.SimpleNamespace(equity="100000", last_equity="100000")

    def close_position(self, sym):
        if W.close_fails > 0:
            W.close_fails -= 1
            raise RuntimeError("simulated broker error")
        W.orders.append((W.now.strftime("%H:%M"), "close", abs(W.pos.get(sym, 0)), sym))
        W.pos.pop(sym, None)

    def cancel_orders(self):
        pass


def fake_relay(reason):
    W.relays.append((W.now.strftime("%H:%M"), reason))
    return W.relay_ok


def install():
    for mod in (bot, run_day):
        mod.datetime = FakeDatetime
    _time.sleep = fake_sleep
    bot.fetch_minutes = fake_fetch
    B.market, B.spread = fake_market, fake_spread
    B.quotes = lambda syms: {s: (round(W.option_price(s) - 0.01, 2), round(W.option_price(s) + 0.01, 2)) for s in syms}
    B.positions = lambda tc: dict(W.pos)
    B.position_details = lambda tc: {s: (q, 400.0) for s, q in W.pos.items()}
    B.trading = lambda: FakeClient()
    run_day.push_logs = lambda label: None
    run_day.relay = fake_relay


def run(part):
    sys.argv = ["run_day", "--part", part]
    run_day.main()


SHARES = [c["symbol"] for c in C.SEATS.values() if c.get("enabled") and c.get("kind", "shares") == "shares"]
OPTION_SEATS = [s for s, c in C.SEATS.items() if c.get("enabled") and c.get("kind") in ("long_0dte", "credit_0dte")]
RESULTS = []


def check(name, cond, detail=""):
    RESULTS.append((name, bool(cond)))
    print(("PASS  " if cond else "FAIL  ") + name + (f"   [{detail}]" if detail and not cond else ""), flush=True)


def quiet(fn, *a):
    """Run with the bot's own prints hidden."""
    import contextlib
    import io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        fn(*a)
    return buf.getvalue()


def scenario_normal_day():
    W.reset()
    quiet(run, "all")
    tr = W.read("trades.csv")
    opened = [o for o in W.orders if o[0] == "10:00" and o[1] == "buy"]
    check("1 normal day: every seat opens at 10:00", len(opened) == len(SHARES) + len(OPTION_SEATS), str(opened))
    opt_exit = [o for o in W.orders if len(o[3]) > 6 and o[1] == "sell"]
    check("1 normal day: options are sold at 15:30", bool(OPTION_SEATS) and all(o[0] == "15:30" for o in opt_exit), str(opt_exit))
    hourly = {f"{10 + k}:00" for k in range(6)} | {"15:30"}
    opt_orders = [o for o in W.orders if len(o[3]) > 6]
    check("1 normal day: hourly options seat trades only on the hour (and the 15:30 close)",
          all(o[0] in hourly for o in opt_orders) or not any(c.get("step") == 60 for c in C.SEATS.values() if c.get("enabled")), str(opt_orders))
    check("1 normal day: flat at the end, bookkeeping done", W.pos == {} and W.state().get("eod_done") is True, str(W.pos))
    check("1 normal day: one trade logged per seat", len(tr) == len(SHARES) + len(OPTION_SEATS) and set(tr["reason"]) <= {"eod", "flat"})
    check("1 normal day: 12 decisions per symbol", len(W.read("decisions.csv")) == 12 * len(set(SHARES)))
    check("1 normal day: no errors, no safety events", W.read("errors.csv").empty and W.read("safety.csv").empty)
    board = (W.logs / "report.md").read_text() if (W.logs / "report.md").exists() else ""
    check("1 normal day: the close-out writes the scoreboard", "# Paper scoreboard" in board and "could not be built" not in board
          and "## Last 15 trades" in board, board[:200])


def scenario_outage_at_close():
    W.reset(outage_from="15:55", close_fails=2)
    quiet(run, "all")
    check("2 outage at the close: account still ends flat", W.pos == {}, str(W.pos))
    check("2 outage at the close: logged as a safety event", len(W.read("safety.csv")) == 1)
    check("2 outage at the close: bookkeeping done on the retry", W.state().get("eod_done") is True and not W.read("equity.csv").empty)


def scenario_failed_morning_job():
    W.reset(start="09:22")
    quiet(run, "afternoon")
    check("3 failed morning job: afternoon job trades the morning", any(o[0] == "10:00" for o in W.orders))
    check("3 failed morning job: hands off at 12:30 with positions kept", len(W.relays) == 1 and W.relays[0][0] == "12:30" and len(W.pos) > 0, str(W.relays))
    W.reset(start="12:32", keep=True)
    quiet(run, "morning")
    check("3 failed morning job: fresh run's morning job trades nothing", W.orders == [], str(W.orders))
    W.reset(start="12:34", keep=True)
    quiet(run, "afternoon")
    check("3 failed morning job: fresh run finishes the day flat", W.pos == {} and W.state().get("eod_done") is True and W.relays == [])


def scenario_handoff_fails():
    W.reset(start="09:22", relay_ok=False)
    quiet(run, "afternoon")
    last = max(o[0] for o in W.orders)
    check("4 hand-off fails: everything closed before the time limit", W.pos == {} and last <= "14:47", f"{W.pos} last order {last}")
    check("4 hand-off fails: trading halted and the event logged", W.state().get("halted") is True and len(W.read("safety.csv")) >= 1)
    check("4 hand-off fails: closing trades are in the ledger", len(W.read("trades.csv")) == len(SHARES) + len(OPTION_SEATS))


def scenario_safety_job():
    W.reset(start="12:31", positions={"SPY": 19, "QQQ": -7})
    quiet(run, "safety")
    check("5 safety job: closes leftovers at 15:57", W.pos == {} and all(o[0] == "15:57" for o in W.orders) and len(W.orders) == 2, str(W.orders))
    check("5 safety job: logs the event", len(W.read("safety.csv")) == 1)
    W.reset(start="12:31")
    quiet(run, "safety")
    check("5 safety job: does nothing when flat", W.orders == [] and W.read("safety.csv").empty)
    W.reset(start="09:22", positions={"SPY": 19})
    quiet(run, "safety")
    check("5 safety job: exits when started too early", W.orders == [] and W.now.strftime("%H:%M") == "09:22")


def scenario_half_day():
    W.reset(close="13:00")
    quiet(run, "all")
    opt_exit = [o for o in W.orders if len(o[3]) > 6 and o[1] == "sell"]
    share_exit = [o for o in W.orders if len(o[3]) <= 5 and o[1] == "sell"]
    check("6 half day: options are sold at 12:30", bool(opt_exit) and all(o[0] == "12:30" for o in opt_exit), str(opt_exit))
    check("6 half day: shares are sold at 12:55 and the day ends flat", bool(share_exit) and all(o[0] == "12:55" for o in share_exit) and W.pos == {}, str(share_exit))


def scenario_split():
    split_day = dt.date(2025, 6, 2)
    raw = BARS.copy()
    pre = pd.Index(raw.index.date) < split_day
    for c in ("open", "high", "low", "close"):
        raw.loc[pre, c] = raw.loc[pre, c] * 2
    raw.loc[pre, "volume"] = raw.loc[pre, "volume"] / 2
    factors = pd.Series({d: (0.5 if d < split_day else 1.0) for d in sorted(set(raw.index.date))})
    fixed = data.apply_split_factors(raw, factors)
    check("7 split: adjustment recovers the true prices", np.allclose(fixed[["open", "high", "low", "close", "volume"]].values,
                                                                      BARS[["open", "high", "low", "close", "volume"]].values))
    true_mult = signals.simulate(BARS, 1.0)[0].groupby("date")["mult"].first()
    raw_mult = signals.simulate(raw, 1.0)[0].groupby("date")["mult"].first()
    fix_mult = signals.simulate(fixed, 1.0)[0].groupby("date")["mult"].first()
    after = [d for d in true_mult.index if d > split_day][:10]
    check("7 split: unadjusted data shrinks position size after a split", (raw_mult[after] < 0.5 * true_mult[after]).all())
    check("7 split: adjusted data sizes positions correctly", np.allclose(fix_mult[after], true_mult[after]))
    noisy = pd.Series([0.50002, 0.49998, 1.00004, 7.9996, 8.0005, 1 / 15 + 1e-5, 0.3333, 0.1, 0.025, 1.0])
    check("7 split: rounding noise in factors snaps to exact ratios",
          np.allclose(data.snap_factors(noisy).values, [0.5, 0.5, 1.0, 8.0, 8.0, 1 / 15, 1 / 3, 0.1, 0.025, 1.0], rtol=1e-12))


def scenario_backtest_exit():
    sig = signals.simulate(BARS, 1.0)[0]
    last = sig[sig["date"] == TEST_DAY]
    check("8 backtest: decisions every 30 minutes, exit at 15:55", list(last["m"]) == list(range(30, 361, 30)) + [S.FLAT_MINUTE] and S.FLAT_MINUTE == 385)
    check("8 backtest: the exit row is flat", int(last["target"].iloc[-1]) == 0)
    close = signals.simulate(BARS, 1.0, S.SESSION_MINUTES)[0]
    check("8 backtest: flat_m=390 exits at the close", int(close[close["date"] == TEST_DAY]["m"].iloc[-1]) == 390)


def reversal_bars(turn: int = 45) -> pd.DataFrame:
    """Same history, but the test day rises hard until minute `turn` (45 = 10:15) and then falls, crossing VWAP."""
    b = BARS.copy()
    day = b.index.date == TEST_DAY
    idx = b.index[day]
    o = float(b.loc[day, "open"].iloc[0])
    mins = np.arange(1, len(idx) + 1)
    up, down = (0.0009, 0.0009) if turn <= 60 else (0.00006, 0.004)
    path = np.where(mins <= turn, 1 + up * mins, 1 + up * turn - down * (mins - turn))
    c = o * path
    op = np.r_[o, c[:-1]]
    b.loc[day, "close"], b.loc[day, "open"] = c, op
    b.loc[day, "high"], b.loc[day, "low"] = np.maximum(op, c) * 1.0001, np.minimum(op, c) * 0.9999
    return b


def scenario_watch():
    global BARS
    W.reset()
    quiet(run, "all")
    w = W.read("watch.csv")
    seats = [s for s, c in C.SEATS.items() if c.get("enabled")]
    check("11 watcher: every seat logged every minute between decisions",
          not w.empty and set(w["seat"]) == set(seats) and w.groupby("seat").size().min() > 250, str(w.groupby("seat").size().to_dict() if not w.empty else {}))
    check("11 watcher: no exits when price stays on the right side of VWAP",
          (w["action"].fillna("") == "").all() and "vwap_exit" not in set(W.read("trades.csv")["reason"]))
    saved = BARS
    BARS = reversal_bars()
    try:
        W.reset()
        quiet(run, "all")
    finally:
        BARS = saved
    tr = W.read("trades.csv")
    ex = tr[tr["reason"] == "vwap_exit"]
    watched = [s for s, c in C.SEATS.items() if c.get("enabled") and c.get("exit_watch") == "vwap"]
    check("11 watcher: every watched seat sells when price falls back through VWAP", set(ex["seat"]) == set(watched), str(sorted(ex["seat"])))
    times = {pd.Timestamp(t).minute for t in ex["exit_time"]}
    check("11 watcher: those sells happen between decisions, not at them", bool(times) and all(m not in (0, 30) for m in times), str(times))
    w = W.read("watch.csv")
    first_cross = w[(w["position"] > 0) & (w["price"] < w["vwap"])]["time"].min()
    check("11 watcher: the sell comes the same minute the cross is seen",
          isinstance(first_cross, str) and ex["exit_time"].min() == first_cross, f"{first_cross} vs {ex['exit_time'].min()}")
    check("11 watcher: still flat at the end, no errors", W.pos == {} and W.read("errors.csv").empty, str(W.pos))
    BARS = reversal_bars(turn=370)          # rises all day, falls hard from 15:40: past the tested window
    try:
        W.reset()
        quiet(run, "all")
    finally:
        BARS = saved
    tr = W.read("trades.csv")
    w = W.read("watch.csv")
    late = w[(w["position"] > 0) & (w["price"] < w["vwap"]) & (w["time"].str[11:16] > "15:30")]
    check("11 watcher: a cross after 15:30 is logged but not acted on (the 15:55 close-out handles it)",
          not late.empty and "vwap_exit" not in set(tr["reason"]) and W.pos == {}, f"late rows {len(late)}, reasons {sorted(set(tr['reason']))}")


def scenario_watch_data_error():
    W.reset()
    real = bot.fetch_minutes

    def flaky(sym, start, end, feed="sip", adjustment="raw"):
        if feed == "iex" and dt.time(11, 2) <= W.now.time() < dt.time(11, 20) and W.now.second > 0:
            raise RuntimeError("simulated data outage")
        return real(sym, start, end, feed, adjustment)

    bot.fetch_minutes = flaky
    try:
        quiet(run, "all")
    finally:
        bot.fetch_minutes = real
    err = W.read("errors.csv")
    check("12 watcher data error: logged, day carries on, decisions unaffected",
          not err.empty and err["error"].str.contains("watch").all() and len(W.read("decisions.csv")) == 12 * len(set(SHARES)), str(err.head(2).to_dict() if not err.empty else {}))
    check("12 watcher data error: flat at the end", W.pos == {} and W.state().get("eod_done") is True, str(W.pos))


def scenario_pressure():
    """Studies 71/83: a breakout whose minute bars keep closing near their LOWS gets no new long."""
    global BARS
    shares = [s for s, c in C.SEATS.items() if c.get("enabled") and c.get("kind", "shares") == "shares"]
    saved_cfg = {s: C.SEATS[s].get("entry_filter") for s in shares}
    saved = BARS
    weak = reversal_bars(turn=400)                     # rises all day: every seat would go long at 10:00
    day = weak.index.date == TEST_DAY
    op, c = weak.loc[day, "open"].values, weak.loc[day, "close"].values
    weak.loc[day, "high"] = np.maximum(op, c) * 1.002  # each bar spikes up and closes near its low
    weak.loc[day, "low"] = np.minimum(op, c) * 0.99999
    try:
        for s_ in shares:
            C.SEATS[s_]["entry_filter"] = "pressure"
        BARS = weak
        W.reset()
        quiet(run, "all")
        tr, sk, dec = W.read("trades.csv"), W.read("skips.csv"), W.read("decisions.csv")
        share_tr = tr[tr["seat"].isin(shares)] if len(tr) else tr
        check("13 pressure filter: weak closes block every new shares entry",
              share_tr.empty and sk["detail"].astype(str).str.contains("pressure filter").sum() >= len(shares), f"{len(share_tr)} trades")
        check("13 pressure filter: decisions log the close location", "press" in dec.columns and (dec["press"].astype(float) < 0.5).all(),
              str(dec.get("press", pd.Series(dtype=float)).head(3).tolist()))
        BARS = reversal_bars(turn=400)                 # same day with normal bars: entries go through
        W.reset()
        quiet(run, "all")
        tr = W.read("trades.csv")
        check("13 pressure filter: strong closes let the entries through", len(tr) and set(shares) <= set(tr["seat"]), str(sorted(set(tr["seat"])) if len(tr) else []))
    finally:
        BARS = saved
        for s_, v in saved_cfg.items():
            if v is None:
                C.SEATS[s_].pop("entry_filter", None)
            else:
                C.SEATS[s_]["entry_filter"] = v


def scenario_log_columns():
    """A log file written before a new column existed is widened once, not misaligned."""
    W.reset()
    p = bot.LOGS / "decisions.csv"
    p.write_text("time,minute,symbol\n2026-12-04 10:00:15,30,QQQ\n")
    bot.log("decisions.csv", {"time": "t", "minute": 60, "symbol": "SPY", "press": 0.61})
    d = W.read("decisions.csv")
    check("14 logs: a new column widens the old file", list(d.columns) == ["time", "minute", "symbol", "press"] and len(d) == 2
          and pd.isna(d["press"].iloc[0]) and float(d["press"].iloc[1]) == 0.61, str(d.to_dict()))


def scenario_log_never_raises():
    """A logging problem must never stop a decision; state files are swapped in whole."""
    W.reset()
    blocker = W.logs / "errors.csv"
    blocker.mkdir()                                   # a directory where the log file should be: opening it fails
    try:
        out = quiet(bot.log, "errors.csv", {"time": "t", "error": "x"})
        ok = "log ERROR" in out
    except Exception:
        ok = False
    check("15 logs: a failed write is reported, never raised", ok)
    (W.logs / "skips.csv").write_text("")              # an empty file (e.g. a crash right after creating it)
    bot.log("skips.csv", {"time": "t", "seat": "s", "detail": "d"})
    d = W.read("skips.csv")
    check("15 logs: an empty log file gets its header", list(d.columns) == ["time", "seat", "detail"] and len(d) == 1, str(d.to_dict()))
    bot.write_json(bot.STATE, {"date": "x", "open": {}})
    check("15 logs: state is written whole, no temporary file left", bot.read_json(bot.STATE, {}).get("date") == "x"
          and not list(W.logs.glob("*.tmp")))


def scenario_stalled_watch():
    """A watcher pass that stalls is cut off, so the next decision is never late. Uses one real second."""
    import threading

    class Stalled:
        calls = 0

        def watch(self):
            Stalled.calls += 1
            threading.Event().wait(5)                 # a real 5-second stall (e.g. a dead connection)

    t0 = _time.monotonic()
    try:
        run_day.watch_once(Stalled(), limit=1)
        cut = False
    except TimeoutError:
        cut = True
    took = _time.monotonic() - t0
    check("16 stalled watcher: the pass is cut off at its time limit", cut and took < 3, f"cut={cut} took={took:.1f}s")
    W.reset()
    quiet(run, "all")
    check("16 stalled watcher: normal days are unaffected", W.pos == {} and W.read("errors.csv").empty and len(W.read("watch.csv")) > 1000)

    class Client:
        def __init__(self):
            import requests
            self._session = requests.Session()

    c, seen = data.with_timeout(Client(), 7), {}
    inner = c._session.request.__closure__[0].cell_contents if c._session.request.__closure__ else None
    check("16 timeouts: every broker and data request gets a timeout", getattr(c._session, "_has_timeout", False) and inner is not None
          and data.with_timeout(c, 7) is c, str(seen))


def scenario_early_start():
    W.reset(start="08:20")
    quiet(run, "morning")
    check("9 early start: a run before 8:30 exits without trading", W.orders == [] and W.now.strftime("%H:%M") == "08:20")
    W.reset(start="08:35")
    quiet(run, "morning")
    first = min((o[0] for o in W.orders), default="none")
    check("9 early start: a run from 8:35 trades the morning and stops at 12:30",
          first == "10:00" and max(o[0] for o in W.orders) <= "12:30" and W.read("errors.csv").empty, f"first order {first}")


def scenario_seat_sizes():
    import report
    shares = {s: c for s, c in C.SEATS.items() if c.get("enabled") and c.get("kind", "shares") == "shares"}
    total = sum(c["capital"] for c in shares.values())
    check("10 seat sizes: shares seats fit the buying power", total <= C.SHARES_CAPITAL_LIMIT, f"${total:,}")
    logged = {s: sorted(c["capital_log"]) for s, c in shares.items() if c.get("capital_log")}
    check("10 seat sizes: each size history ends at today's size",
          all(log[-1][1] == shares[s]["capital"] and C.seat_capital(s, "2999-01-01") == shares[s]["capital"]
              and C.seat_capital(s, log[0][0]) == log[0][1] and C.seat_capital(s, "2000-01-01") == log[0][1]
              for s, log in logged.items()), str(logged))
    seat = next(iter(shares))
    cap = float(shares[seat]["capital"])
    W.reset()
    (W.logs / "seats.json").write_text(json.dumps({seat: {"bankroll": cap / 2 + 234.5, "start": cap / 2, "peak": cap / 2 + 300, "busts": 0}}))
    got = bot.load_seats()[seat]
    check("10 seat sizes: a re-sized seat keeps its profit so far",
          got["start"] == cap and abs(got["bankroll"] - (cap + 234.5)) < 1e-6 and abs(got["peak"] - (cap + 300)) < 1e-6, str(got))
    t = pd.DataFrame({"date": ["2026-01-02", "2026-01-05"], "pnl": [100.0, -50.0], "r": [0.0, 0.0],
                      "bankroll_after": [20_100.0, 5_050.0]})   # the seat was cut from $20k to $5k between the trades
    check("10 seat sizes: shrinking a seat is not counted as a loss", -0.02 < report.seat_block(t, {})["mdd"] < 0)


def scenario_scoreboard():
    import report
    logs = pathlib.Path(tempfile.mkdtemp(prefix="bot_test_"))
    on = [s for s, c in C.SEATS.items() if c.get("enabled") and c.get("kind", "shares") == "shares" and not c.get("since")]
    off = [s for s, c in C.SEATS.items() if not c.get("enabled")]
    a, b = on[0], on[1]
    sym, cap = C.SEATS[a]["symbol"], float(C.SEATS[a]["capital"])
    bd = pd.bdate_range(end=C.TEST_START, periods=3)
    day0, day1 = bd[0].date().isoformat(), C.TEST_START                # day0: a warm-up day before the test
    day2 = pd.bdate_range(start=C.TEST_START, periods=2)[1].date().isoformat()
    cols = "date,seat,side,symbols,qty,entry_time,entry,exit_time,exit,pnl,risked,r,bankroll_after,reason"
    rows = [f"{day0},{a},1,{sym},10,{day0} 10:00:15,100.0,{day0} 10:30:15,90.0,-100.0,1000.0,-0.1,{cap - 100},signal",
            f"{day0},{off[0]},1,XYZ,1,{day0} 10:00:15,2.0,{day0} 10:30:15,1.5,-50.0,200.0,-0.25,950.0,signal",
            f"{day1},{a},1,{sym},10,{day1} 10:00:15,100.0,{day1} 10:30:15,103.0,30.0,1000.0,0.03,{cap - 70},signal",
            f"{day2},{a},-1,{sym},10,{day2} 11:00:15,100.0,{day2} 11:30:15,101.0,-10.0,1000.0,-0.01,{cap - 80},signal"]
    (logs / "trades.csv").write_text("\n".join([cols] + rows) + "\n")
    (logs / "decisions.csv").write_text("time,minute,symbol\n" + "".join(f"{d} 10:00:15,30,{sym}\n" for d in (day0, day1, day2)))
    (logs / "data_audit.csv").write_text(f"time,symbol,different\n{day0} 10:00:15,{sym},1\n{day1} 10:00:15,{sym},0\n")
    (logs / "seats.json").write_text(json.dumps({a: {"bankroll": cap - 80, "start": cap, "peak": cap, "busts": 0}}))
    report.write(logs)
    text = (logs / "report.md").read_text()
    line = lambda seat: next((ln for ln in text.splitlines() if ln.startswith(f"| {seat} |")), "")
    check("17 scoreboard: the test counts from its start day", "day 2 of 40" in text and "+$20.00 on 2 trades" in text, text[:300])
    check("17 scoreboard: a seat's line has only its test trades and profit",
          f"| {a} | ${cap + 20:,.0f} (${cap:,.0f}) | 0 | 2 | 50% |" in text, line(a))
    check("17 scoreboard: a seat with no trades yet still has its line", "| 0 | n/a |" in line(b) and "40 more trades" in line(b), line(b))
    apart = text.split("## Not counted in the test")[-1].split("## Last 15 trades")[0] if "## Not counted in the test" in text else ""
    check("17 scoreboard: warm-up days and switched-off seats are listed apart",
          f"| {a} | 1 | 1 | -$100.00 | before {C.TEST_START} |" in apart and f"| {off[0]} | 1 | 1 | -$50.00 | seat switched off |" in apart
          and line(off[0]) in ("", next((ln for ln in apart.splitlines() if ln.startswith(f"| {off[0]} |")), "")), apart)
    check("17 scoreboard: the data check counts the test's decisions only", "0 of 1 decisions since the test started" in text)
    check("17 scoreboard: the pace to a gate shows only after ten days",
          report.gate({"trades": 10, "pf": 2.0, "busts": 0}, 20) == "not yet: 30 more trades (about 60 trading days at this pace)"
          and report.gate({"trades": 10, "pf": 2.0, "busts": 0}, 5) == "not yet: 30 more trades"
          and report.gate({"trades": 40, "pf": 1.3, "busts": 0}, 30) == "PASS" and "PF 1.00" in report.gate({"trades": 50, "pf": 1.0, "busts": 0}, 30))
    since = [s for s, c in C.SEATS.items() if c.get("since")]
    check("17 scoreboard: a seat that started later counts from its own first day",
          all(report.first_day(s_) == max(C.TEST_START, C.SEATS[s_]["since"]) for s_ in since) and report.first_day(a) == C.TEST_START)
    (logs / "trades.csv").write_text("date,seat\n2026-01-02,x\n")          # a broken trade log
    try:
        quiet(report.write, logs)
        ok = "could not be built" in (logs / "report.md").read_text()
    except Exception:
        ok = False
    check("17 scoreboard: a broken trade log is reported, never raised (the close-out goes on)", ok)


def scenario_fill_costs():
    global BARS
    import tracking
    # the synthetic day: the fake broker fills at the bar the bot had just seen, so every fill should cost nothing
    saved = BARS
    BARS = reversal_bars()
    try:
        W.reset()
        quiet(run, "all")
        full = {sym: S.day_matrix(BARS) for sym in set(SHARES)}
    finally:
        BARS = saved
    tr, dec, watch = W.read("trades.csv"), W.read("decisions.csv"), W.read("watch.csv")
    F = tracking.paper_fills(tr, dec, watch, full)
    shares_trades = tr[tr["symbols"].isin(SHARES)]
    check("18 fill costs: two orders per shares trade, options left out", len(F) == 2 * len(shares_trades) and len(F) > 0, f"{len(F)} vs {len(shares_trades)}")
    n = lambda reason: int((shares_trades["reason"] == reason).sum())
    kinds = F["kind"].value_counts().to_dict()
    check("18 fill costs: every order is an entry at a decision, a minute exit, a decision exit or the close-out",
          kinds.get("decision entry", 0) == len(shares_trades) and kinds.get("minute exit", 0) == n("vwap_exit") > 0
          and kinds.get("close-out", 0) == n("eod") and kinds.get("decision exit", 0) == n("signal"), str(kinds))
    sides = dict(zip(zip(shares_trades["seat"], shares_trades["entry_time"].str[11:19]), shares_trades["side"]))
    ent = F[F["kind"] == "decision entry"]
    check("18 fill costs: a long entry is a buy, a short entry a sell, and each exit is the other way",
          all(sides[(r.seat, r.time)] == r.dir for r in ent.itertuples()) and int(F["dir"].sum()) == 0, str(sides))
    live = F[F["kind"] != "close-out"]       # the fake clock fills the 15:55 close-out one bar early; known answers below
    check("18 fill costs: a fill at the bar the bot saw costs nothing (to the cent the logs keep)",
          live["cost_bot_bp"].notna().all() and live["cost_bot_bp"].abs().max() < 0.2 and F[F["kind"] == "close-out"]["bot_px"].isna().all(),
          str(live["cost_bot_bp"].abs().max()))
    check("18 fill costs: and nothing against the full-market close of that minute",
          F["cost_full_bp"].notna().all() and live["cost_full_bp"].abs().max() < 0.005, str(live["cost_full_bp"].abs().max()))   # trades.csv keeps 4 decimals
    # known answers
    seat = next(s for s, c in C.SEATS.items() if c.get("enabled") and c.get("kind", "shares") == "shares")
    sym, d = C.SEATS[seat]["symbol"], "2026-12-08"
    cols = ["date", "seat", "side", "symbols", "qty", "entry_time", "entry", "exit_time", "exit", "pnl", "risked", "r", "bankroll_after", "reason"]
    tr = pd.DataFrame([[d, seat, 1, sym, 10, f"{d} 10:00:15", 100.10, f"{d} 10:07:15", 99.90, -2.0, 1000.0, 0.0, 5000.0, "vwap_exit"],
                       [d, seat, -1, sym, 10, f"{d} 15:30:15", 100.00, f"{d} 15:55:00", 101.00, -10.0, 1000.0, 0.0, 4990.0, "eod"],
                       [d, "mom_qqq_long_0dte", 1, "QQQ261208C00650000", 1, f"{d} 11:00:15", 2.0, f"{d} 12:00:15", 2.5, 50.0, 200.0, 0.25, 10050.0, "signal"]],
                      columns=cols)
    dec = pd.DataFrame({"time": [f"{d} 10:00:15", f"{d} 15:30:15"], "minute": [30, 360], "symbol": [sym, sym], "price": [100.00, 100.00]})
    watch = pd.DataFrame({"time": [f"{d} 10:07:15"], "seat": [seat], "price": [100.00]})
    full = {sym: pd.DataFrame({30: [100.05], 37: [100.02], 360: [100.00], 385: [100.90]}, index=[dt.date(2026, 12, 8)])}
    F = tracking.paper_fills(tr, dec, watch, full)
    g = {(r.time, r.kind): r for r in F.itertuples()}
    e, x, s2, c = g[("10:00:15", "decision entry")], g[("10:07:15", "minute exit")], g[("15:30:15", "decision entry")], g[("15:55:00", "close-out")]
    near = lambda v, want: abs(v - want) < 1e-6
    check("18 fill costs: buying above the trigger price is a cost",
          len(F) == 4 and near(e.cost_bot_bp, 10.0) and near(e.cost_full_bp, (100.10 / 100.05 - 1) * 1e4) and near(e.cost_full_usd, 0.50), str(e))
    check("18 fill costs: selling below it is a cost too",
          near(x.cost_bot_bp, 10.0) and near(x.cost_full_bp, -(99.90 / 100.02 - 1) * 1e4) and near(x.cost_full_usd, 1.20), str(x))
    check("18 fill costs: a fill at the trigger price costs nothing; the close-out is set beside the full-market close",
          near(s2.cost_bot_bp, 0.0) and near(s2.cost_full_bp, 0.0) and c.bot_px != c.bot_px and near(c.cost_full_bp, (101.00 / 100.90 - 1) * 1e4)
          and c.dir == 1 and s2.dir == -1, str(c))
    t = lambda hms: pd.Timestamp(f"{d} {hms}").tz_localize("America/New_York")
    orders = pd.DataFrame({"date": [d] * 4, "symbol": [sym] * 4, "dir": [1, -1, -1, 1], "price": [100.10, 99.90, 100.00, 101.00], "qty": [10.0] * 4,
                           "sent": [t("10:00:21.5"), t("10:07:17"), t("15:30:20"), t("15:55:02")],
                           "filled": [t("10:00:22"), t("10:07:17.4"), t("15:30:20.2"), t("15:55:02.5")]})
    T = tracking.add_order_times(F, orders)
    sent = {r.time: r.sent_s for r in T.itertuples()}
    check("18 fill costs: seconds from the bar's close to the order, from the broker's records",
          near(sent["10:00:15"], 21.5) and near(sent["10:07:15"], 17.0) and near(sent["15:30:15"], 20.0) and near(sent["15:55:00"], 2.0)
          and near(T.loc[T["time"] == "10:00:15", "filled_s"].iloc[0], 22.0), str(sent))
    none = tracking.add_order_times(F, None)
    L = tracking.fill_cost_section(T, d) + tracking.fill_cost_section(none, d)
    text = "\n".join(L)
    check("18 fill costs: the tables are written with and without order records",
          "## What the fills cost" in text and "| **All seats** | 4 |" in text and "nan" not in text.lower() and chr(8212) not in text
          and "Sent after\" is the time" in text and tracking.fill_cost_section(F.iloc[0:0].assign(sent_s=[], filled_s=[]), d) == [], text[-600:])
    check("18 fill costs: a mean gets its ± only from three trading days on",
          tracking.mean_pm(pd.Series([1.0, 3.0]), ["a", "b"]) == "+2.0"
          and tracking.mean_pm(pd.Series([1.0, 1.0, 3.0, 3.0, 2.0, 2.0]), list("aabbcc")) == f"+2.0 ± {2 * math.sqrt(12) / 6:.1f}"
          and tracking.mean_pm(pd.Series([float("nan")]), ["a"]) == "n/a")


def main():
    real_sleep = _time.sleep
    install()
    try:
        for fn in (scenario_normal_day, scenario_outage_at_close, scenario_failed_morning_job, scenario_handoff_fails,
                   scenario_safety_job, scenario_half_day, scenario_split, scenario_backtest_exit,
                   scenario_early_start, scenario_seat_sizes, scenario_watch, scenario_watch_data_error,
                   scenario_pressure, scenario_log_columns, scenario_log_never_raises, scenario_stalled_watch,
                   scenario_scoreboard, scenario_fill_costs):
            try:
                fn()
            except Exception as e:
                check(f"{fn.__name__} crashed: {type(e).__name__}: {e}", False)
    finally:
        _time.sleep = real_sleep
    failed = [n for n, ok in RESULTS if not ok]
    print(f"\n{len(RESULTS) - len(failed)} of {len(RESULTS)} checks passed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
