"""
Order-delay check on trade-by-trade prices. Written 2026-12-07, before its first run.
A realism check of the live rules: it adds NO trials and changes nothing the bot does.

Why. The backtest fills every order at the close of the minute bar that triggered it. The bot cannot: it waits
a fixed 15 seconds for that bar to be published, then spends about 5 more downloading prices, so the order of a
half-hour decision goes out about 20 seconds after the bar closed, and a minute exit's about 17. Studies 45 and
99 measured a full minute of delay on minute bars (QQQ Sharpe 1.46 to 1.21). Minute bars cannot say what the
first 20 seconds cost, or what sending at 5 seconds would save. Trade-by-trade prices can.

What it measures. Every fill the live rules made on the last N trading days: the rule each seat went live with
on Dec 7 (shadow.CONTROLS, the signals tracking.py replays), at the bot's own size. For each fill it downloads
the trades from 20 seconds before the bar's close to 62 seconds after, and reads the last regular on-exchange
trade at the close and 1, 2, 3, 5, 7, 10, 15, 20, 25, 30, 45 and 60 seconds later.

  cost of waiting s seconds = direction x (price s seconds later / price at the bar's close - 1)

direction is +1 for a buy and -1 for a sell, so a cost above zero means waiting made the fill worse. The half
spread a market order pays is not in these numbers (it is the same at any delay).

Reading rule, fixed before the run. "Today" is 20 seconds for orders at half-hour decisions, 17 for minute
exits and 3 for the 15:55 close-out. "Faster" is 5 seconds for decisions and minute exits (the close-out is
already fast). Sending orders sooner is worth building only if the saving across all seats (cost today minus
cost at 5 seconds, in dollars at the bot's size) is more than two standard errors above zero. Inside two
standard errors the delay stays as it is. Standard errors treat each trading day as one observation, because
fills on the same day move together.

Added after the first run (2026-12-07, results in hand): a table of the 15:55 close-out on its own. The first run
showed prices jumping in the first second after 15:55:00, the moment Nasdaq stops taking market-on-close orders
and starts publishing its closing-auction imbalance every second, so the price a close-out gets a few seconds
later is not the backtest's. The close-out counts the same "today" and "faster", so the reading rule and its
answer are unchanged; the main table now shows only the orders a faster bot would send sooner. The close-out
table is an observation from one year, outside the rule above. Also added then: one line that reads the saving
at the delays Alpaca's order records showed on the first test day (SECONDS_SEEN), beside the rule's own seconds.

  python research_tickdelay.py --days 250   # on GitHub after 4:16 PM: results/tick_delay.md, tick_delay_fills.csv
  python research_tickdelay.py --offline    # self-test, then made-up prices and trades; writes to /tmp only
  python research_tickdelay.py --rerender --decision 22 --exit 18   # the report again from the saved fills
"""
from __future__ import annotations

import argparse
import math
import os
import random
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from pathlib import Path

import numpy as np
import pandas as pd

import shadow as SH
import strategy as S

ROOT = Path(__file__).parent
ET = "America/New_York"
OFFSETS = (1, 2, 3, 5, 7, 10, 15, 20, 25, 30, 45, 60)
KINDS = ("decision entry", "decision exit", "minute exit", "close-out")
SECONDS_NOW = {"decision entry": 20.0, "decision exit": 20.0, "minute exit": 17.0, "close-out": 3.0}
SECONDS_FAST = {"decision entry": 5.0, "decision exit": 5.0, "minute exit": 5.0, "close-out": 3.0}
# What Alpaca's own order records showed on the first test day (Dec 7, 8 orders; results/tracking.md, "What the fills
# cost"): orders at decisions were sent 20 to 34 seconds after the bar and filled a middle 24 (exits) to 29 (entries)
# seconds after it; minute exits were sent at 17 and filled at 20. Used for one extra line in the report, added
# after the first run. The reading rule keeps the seconds written before the run.
SECONDS_SEEN = {"decision entry": 27.0, "decision exit": 27.0, "minute exit": 20.0, "close-out": 3.0}
BEFORE = 20                                   # seconds of trades before the bar's close, to find the closing price
# Prints that do not show the market price at their own moment (SIP sale conditions): cash and next-day
# settlement, late and out-of-sequence reports, official open and close marks, prior-reference, contingent,
# average-price and derivatively priced trades, extended hours. Odd lots and sweeps are real prices: kept.
IRREGULAR = set("CGHLMNPQRTUVWZ479")
OFF_EXCHANGE = "D"                            # FINRA: dark pools and wholesalers, reported up to 10 seconds late
FILL_COLS = ["date", "symbol", "m", "time", "dir", "kind", "shares", "bar_close"]
TICK_COLS = ["timestamp", "price", "exchange", "conditions", "tape"]


# ---------------------------------------------------------------- the fills the live rules made

def fills_of(sig: pd.DataFrame, sym: str, money: float) -> pd.DataFrame:
    """Every buy and sell in a seat's signal rows (shadow.seat_trades' arithmetic, one row per order): the
    minute of the bar that triggered it, direction (+1 buy, -1 sell), the kind of order, the shares at the
    bot's size and the bar's closing price, which is where the backtest fills it."""
    out = []
    for date, day in sig.groupby("date", sort=True):
        shares = int(money * min(S.MAX_LEV, day["mult"].iloc[0] * SH.SIZE_MULT) / day["open"].iloc[0])
        pos = 0
        for m, t, px in zip(day["m"].values, day["target"].values, day["price"].values):
            m, t = int(m), int(t)
            if t == pos:
                continue
            if pos:
                kind = "close-out" if m >= S.FLAT_MINUTE else "decision exit" if m % 30 == 0 else "minute exit"
                out.append((date, sym, m, SH.clock(m), -pos, kind, shares, float(px)))
            if t:
                out.append((date, sym, m, SH.clock(m), t, "decision entry", shares, float(px)))
            pos = t
    return pd.DataFrame(out, columns=FILL_COLS)


def bar_close_time(date, m: int) -> pd.Timestamp:
    """The moment the bar of minute m ends (m counts bar END times: 10:00 is 30)."""
    return pd.Timestamp(date).tz_localize(ET) + pd.Timedelta(hours=9, minutes=30 + int(m))


# ---------------------------------------------------------------- prices second by second

def regular(tr: pd.DataFrame) -> pd.DataFrame:
    """The prints that show the market price at their own moment."""
    bad = []
    for c, z in zip(tr["conditions"], tr["tape"]):
        cs = set(c) if isinstance(c, (list, tuple, set, np.ndarray)) else set(str(c or ""))
        bad.append(bool(cs & IRREGULAR) or ("B" in cs and z in ("A", "B")))    # B: average price on NYSE-listed tapes
    return tr[~np.array(bad, dtype=bool) & (tr["price"] > 0)]


def path_from_trades(tr: pd.DataFrame | None, t0: pd.Timestamp) -> dict | None:
    """tr: one symbol's trades around t0 (TICK_COLS, timestamps in UTC). Returns {0: the last regular
    on-exchange trade at or before t0, s: the same s seconds later, "n": trades used}. A moment with no new
    trade keeps the last price. None when no usable trade came before t0 in the window."""
    if tr is None or tr.empty:
        return None
    tr = regular(tr)
    lit = tr[tr["exchange"].astype(str) != OFF_EXCHANGE]
    if (lit["timestamp"] <= t0).any():
        tr = lit                                   # the normal case; a thin moment falls back to every regular print
    tr = tr.sort_values("timestamp", kind="stable")
    ts, px = tr["timestamp"].values.astype("datetime64[ns]"), tr["price"].values.astype(float)
    t0n = np.datetime64(t0.tz_convert("UTC").tz_localize(None), "ns")
    i0 = int(np.searchsorted(ts, t0n, side="right")) - 1
    if i0 < 0:
        return None
    out = {0: float(px[i0]), "n": int(len(px))}
    for s in OFFSETS:
        i = int(np.searchsorted(ts, t0n + np.timedelta64(s, "s"), side="right")) - 1
        out[s] = float(px[max(i, i0)])
    return out


def trades_frame(rows: list) -> pd.DataFrame:
    """Alpaca's raw trade rows (t, p, x, c, z) as a frame."""
    if not rows:
        return pd.DataFrame(columns=TICK_COLS)
    return pd.DataFrame({"timestamp": pd.to_datetime([r["t"] for r in rows], utc=True, format="ISO8601"),
                         "price": [float(r["p"]) for r in rows],
                         "exchange": [r.get("x") or "" for r in rows],
                         "conditions": [r.get("c") or [] for r in rows],
                         "tape": [r.get("z") or "" for r in rows]})


class Throttle:
    """At most `per_minute` requests a minute across all threads (Alpaca allows 200; the bot is not running)."""

    def __init__(self, per_minute: float):
        self.gap, self.next, self.lock = 60.0 / per_minute, 0.0, threading.Lock()

    def wait(self, n: int = 1):
        with self.lock:
            now = time.monotonic()
            at = max(now, self.next)
            self.next = at + self.gap * n
        if at > now:
            time.sleep(at - now)


def alpaca_ticks(feed: str = "sip", per_minute: float = 140, before: int = BEFORE, after: int = 62):
    """A function (symbol, t0) -> the trades from `before` seconds before t0 to `after` seconds after it."""
    from alpaca.data.enums import DataFeed
    from alpaca.data.historical import StockHistoricalDataClient
    from alpaca.data.requests import StockTradesRequest
    from data import with_timeout

    local, throttle = threading.local(), Throttle(per_minute)

    def get(sym: str, t0: pd.Timestamp) -> pd.DataFrame:
        if not hasattr(local, "c"):
            local.c = with_timeout(StockHistoricalDataClient(os.environ["ALPACA_KEY"], os.environ["ALPACA_SECRET"],
                                                             raw_data=True), 30)
        req = StockTradesRequest(symbol_or_symbols=sym, start=(t0 - pd.Timedelta(seconds=before)).to_pydatetime(),
                                 end=(t0 + pd.Timedelta(seconds=after)).to_pydatetime(), feed=DataFeed(feed))
        for k in range(7):
            throttle.wait()
            try:
                raw = local.c.get_stock_trades(req)
                break
            except Exception as e:
                msg = str(e).lower()
                again = any(x in msg for x in ("too many requests", "timed out", "timeout", "connection", "502", "503", "504"))
                if k == 6 or not again:
                    raise
                time.sleep(random.uniform(4, 12) * (k + 1))
        rows = (raw or {}).get(sym) or []
        if len(rows) > 10_000:
            throttle.wait(len(rows) // 10_000)        # a long answer came in several pages: pay for them
        return trades_frame(rows)

    return get


def made_up_ticks(B: dict, drift_bp: float = 0.0):
    """Offline: one trade a second walking in a straight line from each bar's close to the next bar's close,
    plus prints that must be ignored: an off-exchange print 1% too high and an out-of-sequence print 2% too
    low every 7 seconds, and an average-price print on the NYSE tapes. drift_bp adds a move over the first 10
    seconds after every bar's close (to test the sign of a cost)."""
    wide = {s: S.day_matrix(b) for s, b in B.items()}

    def get(sym: str, t0: pd.Timestamp) -> pd.DataFrame:
        d, m = t0.date(), int((t0.hour * 60 + t0.minute) - (9 * 60 + 30))
        w = wide[sym]
        if d not in w.index or m not in w.columns or not np.isfinite(w.at[d, m]):
            return pd.DataFrame(columns=TICK_COLS)
        p0 = float(w.at[d, m])
        p1 = float(w.at[d, m + 1]) if (m + 1) in w.columns and np.isfinite(w.at[d, m + 1]) else p0
        tape = "B" if sym in ("SPY", "XLK") else "C"
        rows = [(t0 - pd.Timedelta(seconds=3), p0 * 0.999, "Q", ["@"], tape), (t0, p0, "Q", ["@"], tape)]
        for s in range(1, 63):
            p = p0 + (p1 - p0) * min(s, 60) / 60 + p0 * drift_bp / 1e4 * min(s, 10) / 10
            rows.append((t0 + pd.Timedelta(seconds=s), p, "P" if s % 2 else "Q", ["@", "F"] if s % 5 == 0 else ["@", "I"], tape))
            if s % 7 == 0:
                rows.append((t0 + pd.Timedelta(seconds=s, milliseconds=300), p * 1.01, OFF_EXCHANGE, ["@"], tape))
                rows.append((t0 + pd.Timedelta(seconds=s, milliseconds=600), p * 0.98, "Q", ["@", "Z"], tape))
                if tape == "B":
                    rows.append((t0 + pd.Timedelta(seconds=s, milliseconds=800), p * 1.03, "N", ["B"], tape))
        df = pd.DataFrame(rows, columns=TICK_COLS)
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        return df

    return get


def measure(F: pd.DataFrame, ticks, workers: int = 4, log=print) -> pd.DataFrame:
    """Adds to every fill: p0 (the last trade at the bar's close), n_trades, and move1..move60 (the price move
    in bp from the bar's close to s seconds later; not yet signed by the order's direction)."""
    keys = sorted({(r.symbol, r.date, int(r.m)) for r in F.itertuples()}, key=lambda k: (str(k[1]), k[0], k[2]))
    paths, done, t_start = {}, [0], time.time()

    def one(key):
        sym, date, m = key
        t0 = bar_close_time(date, m)
        try:
            p = path_from_trades(ticks(sym, t0), t0)
        except Exception as e:
            p = {"error": f"{sym} {date} {SH.clock(m)}: {type(e).__name__}: {str(e)[:120]}"}
        done[0] += 1
        if done[0] % 250 == 0:
            log(f"{done[0]:,} of {len(keys):,} moments priced ({time.time() - t_start:.0f}s)")
        return key, p

    with ThreadPoolExecutor(max_workers=workers) as ex:
        for key, p in ex.map(one, keys):
            paths[key] = p
    rows = []
    for r in F.itertuples():
        p = paths.get((r.symbol, r.date, int(r.m)))
        if not p or "error" in p:
            rows.append([np.nan] * (len(OFFSETS) + 2))
        else:
            rows.append([p[0], p["n"]] + [(p[s] / p[0] - 1) * 1e4 for s in OFFSETS])
    extra = pd.DataFrame(rows, columns=["p0", "n_trades"] + [f"move{s}" for s in OFFSETS], index=F.index)
    out = pd.concat([F, extra], axis=1)
    out.attrs["errors"] = sorted({p["error"] for p in paths.values() if p and "error" in p})
    return out


# ---------------------------------------------------------------- costs

def move_at(M: pd.DataFrame, s: float) -> pd.Series:
    """The price move in bp s seconds after the bar's close, read off the measured seconds (straight line between)."""
    grid = (0,) + OFFSETS
    s = min(max(float(s), 0.0), float(OFFSETS[-1]))
    lo = max(k for k in grid if k <= s)
    hi = min(k for k in grid if k >= s)
    a = M[f"move{lo}"] if lo else M["move1"] * 0.0
    if hi == lo:
        return a
    return a + (M[f"move{hi}"] - a) * (s - lo) / (hi - lo)


def cost_bp(M: pd.DataFrame, s: float) -> pd.Series:
    return M["dir"] * move_at(M, s)


def cost_usd(M: pd.DataFrame, s: float) -> pd.Series:
    return M["dir"] * M["shares"] * M["bar_close"] * move_at(M, s) / 1e4


def by_kind(M: pd.DataFrame, seconds: dict, fn) -> pd.Series:
    """fn (cost_bp or cost_usd) with each fill read at the seconds of its own kind of order."""
    out = pd.Series(np.nan, index=M.index)
    for kind, s in seconds.items():
        k = M["kind"] == kind
        if k.any():
            out[k] = fn(M[k], s)
    return out


def mean_se(x: pd.Series, dates) -> tuple:
    """Mean and its standard error with each trading day as one observation."""
    dates = pd.Series(np.asarray(dates), index=x.index)
    ok = x.notna()
    x, dates = x[ok], dates[ok]
    n, g = len(x), dates.nunique()
    if n < 3 or g < 3:
        return float("nan"), float("nan")
    mu = float(x.mean())
    day = (x - mu).groupby(dates.values).sum()
    return mu, math.sqrt(float((day ** 2).sum()) * g / (g - 1)) / n


def bp(x: pd.Series, dates) -> str:
    mu, se = mean_se(x, dates)
    return "n/a" if mu != mu else f"{mu:+.2f} ± {2 * se:.2f}"


def per40(x: pd.Series, dates, days: list) -> tuple:
    """Dollars per 40 trading days and two standard errors of that figure (days without a fill count as zero)."""
    daily = x.groupby(np.asarray(dates)).sum().reindex(days, fill_value=0.0)
    n = len(days)
    return float(daily.sum()) * 40 / n, 2 * float(daily.std(ddof=1)) * math.sqrt(n) * 40 / n


def usd(v: float, sign: bool = True) -> str:
    if v != v:
        return "n/a"
    return f"{'-' if v < 0 else '+' if sign else ''}${abs(v):,.0f}"


def verdict(save: float, two_se: float, target: float = SECONDS_FAST["decision entry"]) -> str:
    if save > two_se:
        return (f"Sending orders at {target:.0f} seconds would have saved {usd(save, False)} per 40 trading days, "
                f"more than luck explains (±{usd(two_se, False)}). By the rule written before the run, faster orders are worth building.")
    if save < -two_se:
        return (f"Waiting helped: sending at {target:.0f} seconds would have cost {usd(-save, False)} more per 40 "
                f"trading days (±{usd(two_se, False)}). The delay stays as it is.")
    return (f"The saving from sending at {target:.0f} seconds is {usd(save)} per 40 trading days, inside what luck "
            f"explains (±{usd(two_se, False)}). By the rule written before the run, the delay stays as it is.")


# ---------------------------------------------------------------- the report

def render(M: pd.DataFrame, days: list, feed: str, problems: list, dropped: int = 0, now: dict | None = None,
           fast: dict | None = None, span: tuple | None = None) -> list:
    """days: every trading day of the window, with or without a fill (a day without one counts as zero dollars).
    span: (first day, last day) for the heading when `days` holds stand-ins for the days without a fill."""
    now, fast = now or SECONDS_NOW, fast or SECONDS_FAST
    days = list(days)
    first_day, last_day = span or (days[0], days[-1])
    have = M[M["p0"].notna()].copy()
    have["bp_now"], have["bp_fast"] = by_kind(have, now, cost_bp), by_kind(have, fast, cost_bp)
    have["usd_now"], have["usd_fast"] = by_kind(have, now, cost_usd), by_kind(have, fast, cost_usd)
    have["usd_save"] = have["usd_now"] - have["usd_fast"]
    save40, save_se = per40(have["usd_save"], have["date"], days)        # close-outs add nothing to it: same seconds in both
    nd, ne, nc, tf = now["decision entry"], now["minute exit"], now["close-out"], fast["decision entry"]
    body = have[have["kind"] != "close-out"]                              # the orders a faster bot would send sooner
    L = ["# What the order delay costs: a check on trade-by-trade prices", "",
         f"{first_day} to {last_day} ({len(days)} trading days). Every fill of the rule each seat went live with on Dec 7, at the "
         "bot's size. A realism check: no new trials, nothing in the bot changed.", "",
         "## The answer", "", verdict(save40, save_se, tf), "",
         f"The backtest fills at the close of the bar that triggered the order. The bot's order goes out about {nd:.0f} seconds later "
         f"at a half-hour decision and about {ne:.0f} for a minute exit. **Cost** is counted against us: above zero means waiting "
         "made the fill worse, below zero means waiting helped. 1 bp is 0.01% of the money traded. Every ± is two standard "
         "errors with each trading day as one observation: a number smaller than its ± could be luck. The half spread a "
         "market order pays is not included; it is the same at any delay.", "",
         f"| Seat | Fills | Cost today, bp a fill | Cost at {tf:.0f} seconds, bp a fill | Cost today, $ per 40 days | "
         f"Cost at {tf:.0f} seconds, $ per 40 days | Faster orders save, $ per 40 days | ± |", "|---|---|---|---|---|---|---|---|"]
    for sym in SH.SEAT_SYMBOLS + ["**All seats**"]:
        g = body if sym.startswith("**") else body[body["symbol"] == sym]
        if len(g) < 3:
            L.append(f"| {sym} | {len(g)} | n/a | n/a | n/a | n/a | n/a | n/a |")
            continue
        s40, sse = per40(g["usd_save"], g["date"], days)
        name = sym if sym.startswith("**") else f"{sym} (${SH.SEAT_MONEY[sym]:,})"
        L.append(f"| {name} | {len(g):,} | {bp(g['bp_now'], g['date'])} | {bp(g['bp_fast'], g['date'])} | "
                 f"{usd(per40(g['usd_now'], g['date'], days)[0])} | {usd(per40(g['usd_fast'], g['date'], days)[0])} | {usd(s40)} | {usd(sse, False)} |")
    if now == SECONDS_NOW:
        seen40, seen_se = per40(by_kind(have, SECONDS_SEEN, cost_usd) - have["usd_fast"], have["date"], days)
        same = (seen40 > seen_se) == (save40 > save_se) and (seen40 < -seen_se) == (save40 < -save_se)
        L += ["", f"The same reading at the delays Alpaca's order records showed on the first test day (Dec 7, 8 orders: fills about "
              f"{SECONDS_SEEN['decision entry']:.0f} seconds after the bar at decisions and {SECONDS_SEEN['minute exit']:.0f} for minute "
              f"exits): faster orders would save {usd(seen40)} per 40 days (±{usd(seen_se, False)}). "
              + ("The answer does not change." if same else "**The answer changes: read both.**")]
    traded = float((body["shares"] * body["bar_close"]).sum()) * 40 / len(days)
    L += ["", "These are the orders at half-hour decisions and the minute exits: the ones a faster bot would send sooner. The 15:55 "
          f"close-out already goes out within seconds and has its own table below. Money in these orders per 40 days at the bot's size: "
          f"{usd(traded, False)} (buys plus sells), so 1 bp on every fill is {usd(traded / 1e4, False)} per 40 days.", "",
          "## Second by second", "", "Cost in bp a fill at each delay, same orders.", "",
          "| Seat | Fills | " + " | ".join(f"{s}s" for s in OFFSETS) + " |", "|---|---|" + "---|" * len(OFFSETS)]
    for sym in SH.SEAT_SYMBOLS + ["All seats"]:
        g = body if sym == "All seats" else body[body["symbol"] == sym]
        L.append(f"| {sym} | {len(g):,} | " + " | ".join(bp(cost_bp(g, s), g["date"]) for s in OFFSETS) + " |")
    pick = (2, 5, 10, 15, 20, 30, 60)
    for title, g0 in (("QQQ", have[have["symbol"] == "QQQ"]), ("All seats", have)):
        L += ["", f"## {title} by kind of order", "", "| Order | Fills | " + " | ".join(f"{s}s" for s in pick) + " |", "|---|---|" + "---|" * len(pick)]
        for kind in KINDS:
            g = g0[g0["kind"] == kind]
            L.append(f"| {kind} | {len(g):,} | " + " | ".join(bp(cost_bp(g, s), g["date"]) for s in pick) + " |")
    L += ["", "\"decision entry\" and \"decision exit\": orders at a half-hour decision. \"minute exit\": the watcher closing a position "
          "the minute price crosses VWAP. \"close-out\": the 15:55 exit."]
    co = have[have["kind"] == "close-out"]
    if len(co) >= 3:
        dec = have[have["kind"].isin(["decision entry", "decision exit"])]
        L += ["", "## The 15:55 close-out", "",
              "Added after the first run, when it showed up in the numbers: an observation from one year, outside the rule written "
              "before the run. The backtest fills the close-out at the last trade before 15:55:00. The bot's order goes out a few "
              "seconds later. 15:55:00 is the moment Nasdaq stops taking market-on-close orders and starts publishing its "
              "closing-auction order imbalance every second, and prices jump then: the middle one-second move is "
              f"{co['move1'].abs().median():.1f} bp right after 15:55:00 against {dec['move1'].abs().median():.1f} bp right after a "
              f"half-hour bar. Cost is the close-out {nc:.0f} seconds after 15:55:00 against the backtest's price: above zero means the "
              "bot's close-out is worse than the backtest assumes, below zero better. It is the same whether orders are sent faster or not.", "",
              f"| Seat | Close-outs | Middle 1-second move at 15:55:00, bp | Same after a half-hour bar, bp | Cost at {nc:.0f} seconds, bp a close-out | "
              "Close-outs that cost money | $ a close-out | $ per 40 days |", "|---|---|---|---|---|---|---|---|"]
        for sym in SH.SEAT_SYMBOLS + ["**All seats**"]:
            g = co if sym.startswith("**") else co[co["symbol"] == sym]
            d = dec if sym.startswith("**") else dec[dec["symbol"] == sym]
            if len(g) < 3:
                continue
            c, u = cost_bp(g, nc), cost_usd(g, nc)
            name = sym if sym.startswith("**") else f"{sym} (${SH.SEAT_MONEY[sym]:,})"
            L.append(f"| {name} | {len(g):,} | {g['move1'].abs().median():.1f} | {d['move1'].abs().median():.1f} | {bp(c, g['date'])} | "
                     f"{(c > 0).mean():.0%} | {usd(float(u.mean()))} | {usd(per40(u, g['date'], days)[0])} |")
    L += ["", "## Checks", ""]
    ratio = (have["p0"] / have["bar_close"]).replace([np.inf, -np.inf], np.nan).dropna()
    base = ratio.round(1).where(ratio.round(1) > 0, 1.0)          # a later split shows as a ratio of 2, 0.5 and so on
    off = (ratio / base - 1).abs() * 1e4
    if len(off):
        L.append(f"- The closing price read from trades against the minute bar's close: median gap {off.median():.2f} bp, "
                 f"{(off > 5).mean():.1%} of fills more than 5 bp apart.")
    both = have[["next_bar_move", "move60"]].dropna() if "next_bar_move" in have else pd.DataFrame()
    if len(both) > 10:
        L.append(f"- The 60-second move read from trades against the move to the next minute bar's close: correlation "
                 f"{both.corr().iloc[0, 1]:.3f} over {len(both):,} fills, median gap {(both['next_bar_move'] - both['move60']).abs().median():.2f} bp.")
    L.append(f"- Fills priced: {len(have):,} of {len(M):,} ({len(body):,} at decisions and minute exits, {len(co):,} close-outs). "
             f"Median trades in a fill's window: {int(have['n_trades'].median()) if len(have) else 0:,}. Price feed: {feed}."
             + (f" Left out: {dropped} backtest fills timed after an early close." if dropped else ""))
    L.append(f"- Problems: {len(problems)}" + ("" if not problems else " (" + "; ".join(problems[:4]) + ")"))
    return L


# ---------------------------------------------------------------- running it

def trading_days(bars: pd.DataFrame, n: int, last) -> list:
    return [d for d in sorted(set(SH.session(bars)["date"])) if d <= last][-n:]


def all_fills(B: dict, IEX: dict, days: list, log=print, keep: dict | None = None) -> tuple:
    """The live rules' fills on `days`, with the move to the next minute bar's close (a cross-check of the
    trade prices). Backtest fills timed after an early close (the bars stop at 13:00) are left out.
    keep: a dict that receives each seat's signal rows (for a caller that also wants the backtest's dollars)."""
    parts, dropped = [], 0
    for sym, p in SH.CONTROLS.items():
        if sym not in B:
            continue
        sig = SH.seat_sig(SH.frame(B[sym], IEX.get(sym)), p)
        sig = sig[(sig["date"] >= days[0]) & (sig["date"] <= days[-1])]
        if keep is not None:
            keep[sym] = sig
        f = fills_of(sig, sym, SH.SEAT_MONEY[sym])
        last_bar = SH.session(B[sym]).groupby("date")["m"].max()
        late = f["m"].values > f["date"].map(last_bar).values
        dropped += int(late.sum())
        f = f[~late].copy()
        wide = S.day_matrix(B[sym])
        nxt = []
        for d, m in zip(f["date"], f["m"]):
            a = wide.at[d, m] if d in wide.index else np.nan
            b = wide.at[d, m + 1] if d in wide.index and (m + 1) in wide.columns else np.nan
            nxt.append((b / a - 1) * 1e4 if np.isfinite(a) and np.isfinite(b) and a > 0 else np.nan)
        f["next_bar_move"] = nxt
        log(f"{sym}: {len(f):,} fills on {f['date'].nunique()} days")
        parts.append(f)
    return pd.concat(parts, ignore_index=True), dropped


def save(M: pd.DataFrame, L: list, out: Path):
    out.mkdir(parents=True, exist_ok=True)
    (out / "tick_delay.md").write_text("\n".join(L) + "\n")
    M.round(6).to_csv(out / "tick_delay_fills.csv", index=False)


def run(B: dict, IEX: dict, days: list, ticks, feed: str, out: Path, log=print, workers: int = 4) -> pd.DataFrame:
    F, dropped = all_fills(B, IEX, days, log)
    M = measure(F, ticks, workers=workers, log=log)
    L = render(M, days, feed, list(M.attrs.get("errors", [])), dropped)
    M["feed"], M["dropped"] = feed, dropped
    M["first_day"], M["last_day"], M["n_days"] = str(days[0]), str(days[-1]), len(days)
    save(M, L, out)
    log("\n".join(L))
    return M


def rerender(out: Path, decision: float | None, exit_s: float | None, target: float | None) -> int:
    """The report again from the saved fills, with other seconds for "today" or for "faster". No downloads."""
    M = pd.read_csv(out / "tick_delay_fills.csv")
    M["date"] = pd.to_datetime(M["date"]).dt.date
    now, fast = dict(SECONDS_NOW), dict(SECONDS_FAST)
    if decision is not None:
        now["decision entry"] = now["decision exit"] = float(decision)
    if exit_s is not None:
        now["minute exit"] = float(exit_s)
    if target is not None:
        fast["decision entry"] = fast["decision exit"] = fast["minute exit"] = float(target)
    fill_days = sorted(set(M["date"]))
    n = int(M["n_days"].iloc[0])
    days = fill_days + [f"no fill {k}" for k in range(n - len(fill_days))]      # stand-ins: zero dollars on those days
    L = render(M, days, str(M["feed"].iloc[0]), [], int(M["dropped"].iloc[0]), now, fast,
               span=(str(M["first_day"].iloc[0]), str(M["last_day"].iloc[0])))
    (out / "tick_delay.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


def selftest() -> int:
    """Made-up prices and trades with known answers."""
    fails = []

    def check(name, ok, detail=""):
        print(f"{'ok  ' if ok else 'FAIL'} {name}" + (f"  ({detail})" if detail and not ok else ""))
        if not ok:
            fails.append(name)

    B, IEX, _ = SH.load_offline()
    B = {s: B[s] for s in SH.SEAT_SYMBOLS}
    days = trading_days(B["QQQ"], 40, pd.Timestamp("2026-12-18").date())
    F, dropped = all_fills(B, IEX, days, log=lambda *a: None)

    # 1. the fills are the registered backtest's trades, one row per order
    for sym, p in SH.CONTROLS.items():
        sig = SH.seat_sig(SH.frame(B[sym], IEX.get(sym)), p)
        sig = sig[(sig["date"] >= days[0]) & (sig["date"] <= days[-1])]
        trades = SH.seat_trades(sig, "x", sym, SH.SEAT_MONEY[sym])
        f = F[F["symbol"] == sym]
        gross = sum(t[10] + 2 * t[9] * SH.PER_SHARE for t in trades)
        cash = float(-(f["dir"] * f["shares"] * f["bar_close"]).sum())
        check(f"{sym}: two fills per backtest trade", len(f) == 2 * len(trades), f"{len(f)} vs {2 * len(trades)}")
        check(f"{sym}: the fills' cash flow is the backtest's profit before costs", abs(cash - gross) < 0.02 * max(1, len(trades)),
              f"{cash:.2f} vs {gross:.2f}")
    k = F["kind"]
    check("close-outs are at 15:55 and nothing else is", ((k == "close-out") == (F["m"] == S.FLAT_MINUTE)).all())
    check("decision orders are on the half hour", (F.loc[k.isin(["decision entry", "decision exit"]), "m"] % 30 == 0).all())
    check("minute exits are between decisions", (F.loc[k == "minute exit", "m"] % 30 != 0).all() and (k == "minute exit").any())
    check("exits and entries pair up", int((k == "decision entry").sum()) == int((k != "decision entry").sum()))

    # 2. prices second by second: irregular and off-exchange prints ignored, the path is the straight line
    flat = measure(F, made_up_ticks(B), log=lambda *a: None)
    gap60 = (flat["move60"] - flat["next_bar_move"]).abs().max()
    check("the 60-second price is the next bar's close (bad prints ignored)", gap60 < 0.02, f"max gap {gap60:.4f} bp")
    check("30 seconds is half way", ((flat["move30"] - flat["move60"] / 2).abs() < 0.02).all())
    check("the price at the close is the bar's close", ((flat["p0"] / flat["bar_close"] - 1).abs() < 1e-9).all())
    check("17 seconds is read between 15 and 20", ((move_at(flat, 17) - (flat["move15"] + 0.4 * (flat["move20"] - flat["move15"]))).abs() < 1e-9).all())
    check("0 seconds costs nothing", (cost_bp(flat, 0) == 0).all())

    # 3. the sign of a cost: prices that rise 2 bp in the 10 seconds after every bar hurt buys and help sells
    up = measure(F, made_up_ticks(B, drift_bp=2.0), log=lambda *a: None)
    d20 = cost_bp(up, 20) - cost_bp(flat, 20)
    check("a rise after the bar costs every buy 2 bp", ((d20[F["dir"] > 0] - 2.0).abs() < 0.02).all())
    check("and helps every sell by 2 bp", ((d20[F["dir"] < 0] + 2.0).abs() < 0.02).all())
    d5 = cost_bp(up, 5) - cost_bp(flat, 5)
    check("half of it has happened by 5 seconds", ((d5.abs() - 1.0).abs() < 0.02).all())
    usd20 = (cost_usd(up, 20) - cost_usd(flat, 20))
    want = F["dir"] * F["shares"] * F["bar_close"] * 2.0 / 1e4
    check("dollars are bp times the money in the order", ((usd20 - want).abs() < 0.01).all())

    # 4. a window with no trade before the close is not priced; one with no trade after keeps the last price
    t0 = bar_close_time(days[-1], 30)
    one = pd.DataFrame([(t0 - pd.Timedelta(seconds=2), 100.0, "Q", ["@"], "C")], columns=TICK_COLS)
    one["timestamp"] = pd.to_datetime(one["timestamp"], utc=True)
    p = path_from_trades(one, t0)
    check("no later trade: the price stays", p is not None and p[60] == 100.0 and p[0] == 100.0)
    late = one.assign(timestamp=one["timestamp"] + pd.Timedelta(seconds=10))
    check("no trade before the close: not priced", path_from_trades(late, t0) is None)
    check("no trades at all: not priced", path_from_trades(pd.DataFrame(columns=TICK_COLS), t0) is None)
    dark = pd.concat([one.assign(exchange=OFF_EXCHANGE), late.assign(price=101.0)], ignore_index=True)
    p = path_from_trades(dark, t0)
    check("only off-exchange prints before the close: they are used", p is not None and p[0] == 100.0 and p[60] == 101.0)
    raw = [{"t": "2026-12-04T15:00:00.123456789Z", "p": 500.25, "x": "Q", "c": ["@", "I"], "z": "C", "s": 5, "i": 1},
           {"t": "2026-12-04T15:00:01Z", "p": 500.5, "x": "D", "c": None, "z": "C", "s": 100, "i": 2}]
    tf = trades_frame(raw)
    check("Alpaca's raw rows are read", list(tf["price"]) == [500.25, 500.5] and str(tf["timestamp"].iloc[0].tz) == "UTC"
          and len(regular(tf)) == 2 and len(trades_frame([])) == 0)

    # 5. the report and its arithmetic
    days_l = list(days)
    L = render(up, days_l, "made up", [], dropped)
    text = "\n".join(L)
    check("the report has no long dash and no missing number", chr(8212) not in text and "nan" not in text.lower())
    mu, se = mean_se(pd.Series([1.0, 1.0, 3.0, 3.0, 2.0, 2.0]), ["a", "a", "b", "b", "c", "c"])
    check("standard errors count a day once", abs(mu - 2.0) < 1e-12 and abs(se - math.sqrt(12) / 6) < 1e-12, f"{mu} {se}")
    tot, _ = per40(pd.Series([10.0, 30.0]), [days_l[0], days_l[1]], days_l)
    check("dollars per 40 days", abs(tot - 40.0 * 40 / len(days_l)) < 1e-9)
    check("the verdict follows the rule", "worth building" in verdict(300, 100) and "stays as it is" in verdict(50, 100)
          and "Waiting helped" in verdict(-300, 100))
    tmp = Path("/tmp/tickdelay_selftest")
    keep = up.copy()
    keep["feed"], keep["dropped"] = "made up", dropped
    keep["first_day"], keep["last_day"], keep["n_days"] = str(days_l[0]), str(days_l[-1]), len(days_l)
    save(keep, L, tmp)
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        rerender(tmp, None, None, None)
    again = (tmp / "tick_delay.md").read_text().splitlines()
    number = r"-?\d[\d,]*\.?\d*"
    words = lambda line: re.sub(number, "#", line)
    values = lambda line: [float(x.replace(",", "")) for x in re.findall(number, line) if x.strip(",.-")]
    close = lambda a, b: len(a) == len(b) and all(abs(x - y) <= (1.01 if abs(x) >= 100 else 0.011) for x, y in zip(a, b))   # the file keeps 6 decimals
    same = len(again) == len(L) and all(words(a) == words(b) and close(values(a), values(b)) for a, b in zip(again, L))
    check("the report rebuilt from the saved fills is the same report (days without a fill still count)", same,
          next((f"{a} | {b}" for a, b in zip(again, L) if a != b), "length"))
    th = Throttle(600)
    t1 = time.monotonic()
    for _ in range(4):
        th.wait()
    check("the throttle spaces requests", 0.25 < time.monotonic() - t1 < 1.0)
    print(f"\n{'ALL CHECKS PASS' if not fails else str(len(fails)) + ' FAILED: ' + '; '.join(fails)}")
    return 1 if fails else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=250)
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--rerender", action="store_true")
    ap.add_argument("--decision", type=float)
    ap.add_argument("--exit", type=float, dest="exit_s")
    ap.add_argument("--target", type=float)
    ap.add_argument("--feed", default="sip")
    args = ap.parse_args(argv)
    if args.rerender:
        return rerender(Path("/tmp/tickdelay_offline") if args.offline else ROOT / "results", args.decision, args.exit_s, args.target)
    if args.offline:
        bad = selftest()
        B, IEX, _ = SH.load_offline()
        B = {s: B[s] for s in SH.SEAT_SYMBOLS}
        days = trading_days(B["QQQ"], 40, pd.Timestamp("2026-12-18").date())
        run(B, IEX, days, made_up_ticks(B), "made up", Path("/tmp/tickdelay_offline"))
        return bad
    if SH.market_hours():
        print("Held: research does not run Monday to Friday 7:55-16:10 New York time.")
        return 0
    import tracking
    now = pd.Timestamp.now(tz=ET)
    last = now.date() if (now.hour, now.minute) >= (16, 16) else (now - pd.Timedelta(days=1)).date()
    first = pd.Timestamp(last) - timedelta(days=int(args.days * 1.5) + 110)
    end = pd.Timestamp(last) + timedelta(days=1)
    B, IEX = {}, {}
    for sym in SH.SEAT_SYMBOLS:
        B[sym] = SH.retry(lambda: tracking.load_bars(sym, first.to_pydatetime(), end.to_pydatetime(), None), sym)
        print(f"{sym}: {len(B[sym]):,} full-market minute bars", flush=True)
    days = trading_days(B["QQQ"], args.days, last)
    for sym, p in SH.CONTROLS.items():
        if p["pressure"]:                        # the QQQ filter is read the way the bot reads it
            try:
                IEX[sym] = SH.retry(lambda: tracking.load_iex(sym, pd.Timestamp(days[0]), end), f"{sym} IEX")
                print(f"{sym}: {len(IEX[sym]):,} IEX minute bars", flush=True)
            except Exception as e:
                print(f"{sym}: IEX bars unavailable, pressure read from the whole market ({type(e).__name__})", flush=True)
    feed = args.feed
    ticks = alpaca_ticks(feed)
    try:                                          # one probe: is the full-market trade feed open to this plan?
        t0 = bar_close_time(days[-2], 30)
        probe = path_from_trades(ticks("QQQ", t0), t0)
        print(f"probe: QQQ at 10:00 on {days[-2]}: {probe['n'] if probe else 0:,} regular {feed} trades in the window", flush=True)
        if not probe:
            raise RuntimeError("no trades in the probe window")
    except Exception as e:
        print(f"full-market trades not usable ({type(e).__name__}: {str(e)[:160]}); using IEX trades", flush=True)
        feed = "iex"
        ticks = alpaca_ticks(feed)
    M = run(B, IEX, days, ticks, feed, ROOT / "results", log=lambda *a: print(*a, flush=True))
    return 0 if M["p0"].notna().mean() > 0.9 else 1


if __name__ == "__main__":
    sys.exit(main())
