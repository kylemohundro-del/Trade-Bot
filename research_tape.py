"""
The trade-by-trade tape in 5-second buckets, for Studies 319 to 348 (the last 30 of the 100 studies on catching
small moves that Kyle asked for on Dec 8, 2026). This file only reads and stores the tape. It tests nothing and
adds no trials. The studies and their rules are in research_flow.py, written before any of them runs.

WHAT IT STORES. One file a trading day in data_tape/QQQ/ (a GitHub cache, not the repo): 4,680 rows, one per
5 seconds from 9:30:00 to 16:00:00 New York time, built from every trade Alpaca's full-market feed has for the
day (free once 15 minutes old). Columns:

  first, high, low, last   prices of the regular on-exchange prints in the bucket
  vol, n                   their shares and their count
  buy, sell                their shares signed by the tick rule: a print above the last different price is a buy,
                           below it a sell, at the same price it keeps the sign of the print before
  bigbuy, bigsell          the same for prints of 1,000 shares and more
  oddbuy, oddsell          the same for prints under 100 shares
  swpbuy, swpsell          the same for intermarket sweeps (sale condition F: an order that takes every exchange at once)
  trfvol                   shares printed off exchange (FINRA, exchange code D: wholesalers and dark pools)
  rbuy, rsell              off-exchange shares priced a fraction of a cent better than a whole cent, the mark of a
                           retail order filled by a wholesaler: the cents' fraction above 0.6 is a buy, under 0.4 a sell
  iexbuy, iexsell, iexlast the tick-rule shares and the last price of prints on IEX alone (exchange code V): the
                           one exchange the bot sees in real time on the free plan

Left out everywhere: prints that do not show the price at their own moment (research_tickdelay.IRREGULAR: late,
out of sequence, average-price, extended-hours and the like).

  python research_tape.py --pull [--first 2020-07-01] [--rate 170] [--hours 5.4] [--stop-clock 07:05]
  python research_tape.py --selftest
"""
from __future__ import annotations

import argparse
import os
import random
import sys
import threading
import time
from pathlib import Path

import numpy as np
import pandas as pd

import research_tickdelay as TD
import research_ticks as TK

ROOT = Path(__file__).parent
STORE = ROOT / "data_tape"
ET = "America/New_York"
NBUCK, SEC = 4680, 5
COLS = ["first", "high", "low", "last", "vol", "n", "buy", "sell", "bigbuy", "bigsell", "oddbuy", "oddsell",
        "swpbuy", "swpsell", "trfvol", "rbuy", "rsell", "iexbuy", "iexsell", "iexlast"]
K = {c: i for i, c in enumerate(COLS)}
BIG, ODD = 1000, 100
HOURS = ["09:30:00", "10:30:00", "11:30:00", "12:30:00", "13:30:00", "14:30:00", "15:30:00", "16:00:00"]


# ---------------------------------------------------------------- raw trades into buckets

def tick_signs(px: np.ndarray, last_px: float, last_sign: float) -> np.ndarray:
    """The tick rule over a run of prices that follows a print at last_px with sign last_sign."""
    if not len(px):
        return np.zeros(0)
    d = np.diff(np.r_[last_px if last_px == last_px else px[0], px])
    sg = np.sign(d)
    idx = np.where(sg != 0, np.arange(len(sg)), -1)
    np.maximum.accumulate(idx, out=idx)
    return np.where(idx >= 0, sg[np.maximum(idx, 0)], last_sign)


def new_day():
    A = np.zeros((NBUCK, len(COLS)))
    for c in ("first", "high", "low", "last", "iexlast"):
        A[:, K[c]] = np.nan
    return A, {"px": float("nan"), "sign": 0.0, "ipx": float("nan"), "isign": 0.0, "rows": 0}


def reduce(rows: list, open_ns: int, A: np.ndarray, st: dict) -> None:
    """Add one time-ordered run of Alpaca's raw trades (t, p, s, x, c, z) to the day's buckets."""
    n = len(rows)
    if not n:
        return
    st["rows"] += n
    ts = pd.to_datetime([r["t"] for r in rows], utc=True, format="ISO8601").as_unit("ns").asi8
    p = np.fromiter((float(r.get("p") or 0) for r in rows), float, n)
    s = np.fromiter((float(r.get("s") or 0) for r in rows), float, n)
    x = np.array([r.get("x") or "" for r in rows])
    bad, swp = np.zeros(n, bool), np.zeros(n, bool)
    irregular = TD.IRREGULAR
    for i, r in enumerate(rows):
        c = r.get("c")
        if c:
            cs = set(c) if not isinstance(c, str) else set(c)
            if cs & irregular or ("B" in cs and r.get("z") in ("A", "B")):
                bad[i] = True
            elif "F" in cs:
                swp[i] = True
    b = (ts - open_ns) // (SEC * 1_000_000_000)
    ok = (b >= 0) & (b < NBUCK) & (p > 0) & (s > 0) & ~bad
    off = x == TD.OFF_EXCHANGE
    lit = ok & ~off
    if lit.any():
        pl, sl, bl = p[lit], s[lit], b[lit].astype(int)
        sg = tick_signs(pl, st["px"], st["sign"])
        st["px"], st["sign"] = float(pl[-1]), float(sg[-1])
        up, dn = sl * (sg > 0), sl * (sg < 0)
        add = lambda col, w: A.__setitem__((slice(None), K[col]), A[:, K[col]] + np.bincount(bl, weights=w, minlength=NBUCK))
        add("vol", sl)
        add("n", np.ones(len(sl)))
        add("buy", up)
        add("sell", dn)
        big, odd, sw = sl >= BIG, sl < ODD, swp[lit]
        add("bigbuy", up * big)
        add("bigsell", dn * big)
        add("oddbuy", up * odd)
        add("oddsell", dn * odd)
        add("swpbuy", up * sw)
        add("swpsell", dn * sw)
        g = pd.Series(pl).groupby(bl)
        o = g.agg(["first", "max", "min", "last"])
        i = o.index.values
        fresh = np.isnan(A[i, K["first"]])
        A[i[fresh], K["first"]] = o["first"].values[fresh]
        A[i, K["high"]] = np.fmax(A[i, K["high"]], o["max"].values)
        A[i, K["low"]] = np.fmin(A[i, K["low"]], o["min"].values)
        A[i, K["last"]] = o["last"].values
        iex = x[lit] == "V"
        if iex.any():
            pi, si, bi = pl[iex], sl[iex], bl[iex]
            sgi = tick_signs(pi, st["ipx"], st["isign"])
            st["ipx"], st["isign"] = float(pi[-1]), float(sgi[-1])
            A[:, K["iexbuy"]] += np.bincount(bi, weights=si * (sgi > 0), minlength=NBUCK)
            A[:, K["iexsell"]] += np.bincount(bi, weights=si * (sgi < 0), minlength=NBUCK)
            li = pd.Series(pi).groupby(bi).last()
            A[li.index.values, K["iexlast"]] = li.values
    trf = ok & off
    if trf.any():
        pt, s_t, bt = p[trf], s[trf], b[trf].astype(int)
        z = np.round(np.mod(pt * 100.0, 1.0), 4)
        z[z >= 1.0] = 0.0
        A[:, K["trfvol"]] += np.bincount(bt, weights=s_t, minlength=NBUCK)
        A[:, K["rbuy"]] += np.bincount(bt, weights=s_t * ((z > 0.6) & (z < 1.0)), minlength=NBUCK)
        A[:, K["rsell"]] += np.bincount(bt, weights=s_t * ((z > 0.0) & (z < 0.4)), minlength=NBUCK)


def day_path(sym: str, day) -> Path:
    return STORE / sym / f"{day}.npz"


def save_day(sym: str, day, A: np.ndarray | None, rows: int) -> None:
    path = day_path(sym, day)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp.npz")
    np.savez_compressed(tmp, a=(A if A is not None else np.zeros((0, len(COLS)))).astype(np.float32), rows=np.array([rows]))
    os.replace(tmp, path)


def load_day(sym: str, day) -> np.ndarray | None:
    """The day's buckets (4,680 x 20), or None for a day with no file or no trades."""
    path = day_path(sym, day)
    if not path.exists():
        return None
    with np.load(path) as f:
        a = f["a"]
    return a.astype(float) if len(a) else None


def stored_days(sym: str) -> list:
    d = STORE / sym
    return sorted(pd.Timestamp(p.name[:10]).date() for p in d.glob("????-??-??.npz")) if d.exists() else []


# ---------------------------------------------------------------- reading the tape from Alpaca

class PagedTape:
    """Alpaca trades with every page of every answer throttled (a full day of QQQ is 40 to 80 pages)."""

    def __init__(self, per_minute: float, stop_at: pd.Timestamp | None = None):
        self.throttle, self.stop_at = TD.Throttle(per_minute), stop_at
        self.local, self.requests, self.lock = threading.local(), 0, threading.Lock()

    def expired(self) -> bool:
        return self.stop_at is not None and pd.Timestamp.now(tz=ET) >= self.stop_at

    def _client(self):
        if not hasattr(self.local, "c"):
            from alpaca.data.historical import StockHistoricalDataClient
            c = StockHistoricalDataClient(os.environ["ALPACA_KEY"], os.environ["ALPACA_SECRET"], raw_data=True)
            send = c._session.request

            def request(method, url, **kw):
                self.throttle.wait()
                with self.lock:
                    self.requests += 1
                kw.setdefault("timeout", 60)
                return send(method, url, **kw)

            c._session.request = request
            self.local.c = c
        return self.local.c

    def rows(self, sym: str, start: pd.Timestamp, end: pd.Timestamp) -> list:
        from alpaca.data.enums import DataFeed
        from alpaca.data.requests import StockTradesRequest
        req = StockTradesRequest(symbol_or_symbols=sym, start=start.to_pydatetime(), end=end.to_pydatetime(), feed=DataFeed.SIP)
        for k in range(6):
            try:
                return (self._client().get_stock_trades(req) or {}).get(sym) or []
            except Exception as e:
                msg = str(e).lower()
                again = any(w in msg for w in ("too many requests", "timed out", "timeout", "connection", "502", "503", "504", "429"))
                if k == 5 or not again:
                    raise
                time.sleep(random.uniform(5, 15) * (k + 1))


def pull_day(tape, sym: str, day) -> dict:
    A, st = new_day()
    open_ns = TK.at(day, "09:30:00").tz_convert("UTC").value
    for a, b in zip(HOURS[:-1], HOURS[1:]):
        rows = tape.rows(sym, TK.at(day, a), TK.at(day, b) - pd.Timedelta(microseconds=1))
        reduce(rows, open_ns, A, st)
    save_day(sym, day, A if st["rows"] else None, st["rows"])
    lit, trf = A[:, K["vol"]].sum(), A[:, K["trfvol"]].sum()
    return {"rows": st["rows"], "lit": lit, "trf": trf, "buy": A[:, K["buy"]].sum(), "sell": A[:, K["sell"]].sum(),
            "sweep": A[:, K["swpbuy"]].sum() + A[:, K["swpsell"]].sum(), "iex": A[:, K["iexbuy"]].sum() + A[:, K["iexsell"]].sum(),
            "retail": A[:, K["rbuy"]].sum() + A[:, K["rsell"]].sum(), "empty": int(np.isnan(A[:, K["last"]]).sum())}


def pull(sym: str, first: str, rate: float, hours: float, stop_clock: str, workers: int = 4, log=print) -> None:
    stop = TK.stop_time(hours, stop_clock)
    tape = PagedTape(rate, stop)
    have = set(stored_days(sym))
    today = pd.Timestamp.now(tz=ET).date()
    days = [d for d in TK.weekdays(first, today - pd.Timedelta(days=1)) if d not in have]
    log(f"{sym}: {len(have):,} days stored, {len(days):,} weekdays to read back to {first}, {rate:g} requests a minute, stops at {stop:%a %H:%M} New York")
    t0, seen, tot = time.time(), [0], {"rows": 0, "lit": 0.0, "trf": 0.0, "buy": 0.0, "sell": 0.0, "sweep": 0.0, "iex": 0.0, "retail": 0.0}

    def one(day):
        r = pull_day(tape, sym, day)
        with tape.lock:
            seen[0] += 1
            for k in tot:
                tot[k] += r[k]
            if seen[0] % 25 == 0 or seen[0] <= 3:
                v = max(tot["lit"], 1.0)
                log(f"{seen[0]:,} days read ({(time.time() - t0) / 60:.0f} min, {tape.requests:,} requests, back to {day}): {tot['rows'] / seen[0]:,.0f} trades a day; "
                    f"of on-exchange shares {tot['buy'] / v:.1%} buys, {tot['sell'] / v:.1%} sells, {tot['sweep'] / v:.1%} sweeps, {tot['iex'] / v:.1%} signed on IEX; "
                    f"off-exchange {tot['trf'] / (v + tot['trf']):.1%} of all shares, {tot['retail'] / max(tot['trf'], 1.0):.1%} of it marked retail")
        return r

    got = TK.run_all(days, one, tape, workers=workers, log=lambda *a: None)
    bad = {k: v for k, v in got.items() if isinstance(v, dict) and "error" in v}
    done = stored_days(sym)
    traded = [d for d in done if load_day(sym, d) is not None]
    log(f"read this run: {len(got) - len(bad):,} days, {tape.requests:,} requests, {(time.time() - t0) / 60:.0f} minutes. Problems: {len(bad)}")
    for k, v in list(bad.items())[:8]:
        log(f"  {v['error']}")
    left = [d for d in TK.weekdays(first, today - pd.Timedelta(days=1)) if d not in set(done)]
    log(f"stored now: {len(done):,} weekdays, {len(traded):,} with trades" + (f", {traded[0]} to {traded[-1]}" if traded else "")
        + f". Still to read: {len(left):,}" + (f" (the oldest, back to {first})" if left else ""))


# ---------------------------------------------------------------- self-test on made-up trades

def made_up_rows(day, seed: int = 1, per_sec: float = 3.0, start: float = 500.0) -> list:
    """A day of raw trades shaped like Alpaca's: a random walk, a third of it off exchange, some on IEX."""
    rng = np.random.default_rng(seed)
    n = int(NBUCK * SEC * per_sec)
    t = np.sort(rng.uniform(0, NBUCK * SEC, n))
    px = np.round(start + np.cumsum(rng.normal(0, 0.004, n)), 2)
    t0 = TK.at(day, "09:30:00").tz_convert("UTC")
    xs = rng.choice(["Q", "P", "Z", "V", "D"], n, p=[0.3, 0.2, 0.12, 0.05, 0.33])
    sz = rng.choice([1, 10, 50, 100, 200, 500, 1500], n, p=[0.2, 0.2, 0.15, 0.25, 0.1, 0.07, 0.03])
    rows = []
    for i in range(n):
        c = ["@"] + (["F"] if rng.random() < 0.1 else []) + (["I"] if sz[i] < 100 else [])
        p = float(px[i]) + (float(rng.choice([0.0, 0.0001, 0.0099, 0.005])) if xs[i] == "D" else 0.0)
        rows.append({"t": (t0 + pd.Timedelta(seconds=float(t[i]))).isoformat().replace("+00:00", "Z"), "p": p, "s": int(sz[i]), "x": str(xs[i]), "c": c, "z": "C"})
    return rows


def write_made_up(sym: str, days: list, seed: int = 1) -> None:
    for i, d in enumerate(days):
        A, st = new_day()
        reduce(made_up_rows(d, seed + i), TK.at(d, "09:30:00").tz_convert("UTC").value, A, st)
        save_day(sym, d, A, st["rows"])


def selftest() -> int:
    fails = []

    def check(name, ok, detail=""):
        print(f"{'ok  ' if ok else 'FAIL'} {name}" + (f"  ({detail})" if detail and not ok else ""))
        if not ok:
            fails.append(name)

    day = "2026-12-04"
    t0 = TK.at(day, "09:30:00").tz_convert("UTC")
    row = lambda sec, p, s=100, x="Q", c=("@",): {"t": (t0 + pd.Timedelta(seconds=sec)).isoformat().replace("+00:00", "Z"), "p": p, "s": s, "x": x, "c": list(c), "z": "C"}
    rows = [row(0.5, 100.00), row(1.0, 100.01), row(2.0, 100.01, 50), row(3.0, 100.00, 2000), row(4.9, 100.00, 10, "Q", ("@", "F")),
            row(5.0, 100.02, 300, "V"), row(6.0, 100.02, 100, "D"), row(6.5, 100.0199, 400, "D"), row(7.0, 100.0201, 600, "D"),
            row(7.5, 100.025, 700, "D"), row(8.0, 99.00, 100, "Q", ("@", "Z")), row(9.0, 100.03, 100, "V"), row(11.0, 100.01, 100, "V"),
            row(-1.0, 99.0), row(23400.5, 101.0)]
    A, st = new_day()
    open_ns = t0.value
    reduce(rows[:6], open_ns, A, st)                    # two chunks: the tick rule must carry across them
    reduce(rows[6:], open_ns, A, st)
    g = lambda b, c: A[b, K[c]]
    check("bucket 0: first, high, low, last and volume of the on-exchange prints",
          (g(0, "first"), g(0, "high"), g(0, "low"), g(0, "last"), g(0, "vol"), g(0, "n")) == (100.00, 100.01, 100.00, 100.00, 2260.0, 5.0))
    check("tick rule: up-tick buys, the same price keeps the sign, down-tick sells", (g(0, "buy"), g(0, "sell")) == (150.0, 2010.0))
    check("large prints, odd lots and sweeps are counted on their own", (g(0, "bigsell"), g(0, "oddbuy"), g(0, "oddsell"), g(0, "swpsell")) == (2000.0, 50.0, 10.0, 10.0))
    check("the tick rule carries over a chunk edge and a bucket edge", (g(1, "buy"), g(1, "sell")) == (400.0, 0.0) and g(2, "sell") == 100.0)
    check("an out-of-sequence print is left out", g(1, "low") == 100.02 and g(1, "vol") == 400.0)
    check("off-exchange shares, and the sub-penny mark of a retail buy and sell", (g(1, "trfvol"), g(1, "rbuy"), g(1, "rsell")) == (1800.0, 400.0, 600.0))
    check("IEX on its own: its tick rule and its last price", (g(1, "iexbuy"), g(1, "iexlast"), g(2, "iexsell"), g(2, "iexlast")) == (100.0, 100.03, 100.0, 100.01))
    check("prints before 9:30 and after 16:00 are left out", A[:, K["vol"]].sum() == 2260.0 + 400.0 + 100.0 and st["rows"] == len(rows))
    check("an empty bucket has no price and no volume", np.isnan(g(3, "last")) and g(3, "vol") == 0.0)
    s = tick_signs(np.array([10.0, 10.0, 10.1, 10.1, 10.0]), float("nan"), 0.0)
    check("tick rule from a cold start", list(s) == [0.0, 0.0, 1.0, 1.0, -1.0])
    global STORE
    keep, STORE = STORE, Path("/tmp/tape_selftest")
    try:
        write_made_up("TEST", [pd.Timestamp("2026-12-03").date(), pd.Timestamp("2026-12-04").date()])
        save_day("TEST", pd.Timestamp("2026-12-07").date(), None, 0)
        a = load_day("TEST", pd.Timestamp("2026-12-04").date())
        check("a day is stored and read back; a day with no trades reads as none", a is not None and a.shape == (NBUCK, len(COLS)) and len(stored_days("TEST")) == 3
              and load_day("TEST", pd.Timestamp("2026-12-07").date()) is None and load_day("TEST", pd.Timestamp("2026-12-08").date()) is None)
        v = a[:, K["vol"]].sum()
        check("made-up day: buys and sells are both there and add up to no more than the volume",
              0 < a[:, K["buy"]].sum() and 0 < a[:, K["sell"]].sum() and a[:, K["buy"]].sum() + a[:, K["sell"]].sum() <= v + 1e-6
              and a[:, K["rbuy"]].sum() > 0 and a[:, K["iexbuy"]].sum() > 0)
    finally:
        STORE = keep
    print(f"\n{'ALL CHECKS PASS' if not fails else str(len(fails)) + ' FAILED: ' + '; '.join(fails)}")
    return 1 if fails else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pull", action="store_true")
    ap.add_argument("--symbol", default="QQQ")
    ap.add_argument("--first", default="2020-07-01")
    ap.add_argument("--rate", type=float, default=170)
    ap.add_argument("--hours", type=float, default=5.4)
    ap.add_argument("--stop-clock", default="07:05")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        sys.exit(selftest())
    if args.pull:
        pull(args.symbol, args.first, args.rate, args.hours, args.stop_clock)


if __name__ == "__main__":
    main()
