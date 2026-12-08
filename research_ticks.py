"""
Trade-by-trade prices and quotes for the tick studies (Alpaca, free plan: full-market data older than 15 minutes).

  Tape      one throttled reader for a whole study: trades in a time window, the bid and ask at a moment,
            retries on a busy server, and a stop time so a long run ends before the bot's day begins
  Prints    the regular on-exchange prints of one window: the last price at a moment, and the highest and
            lowest print over a short stretch (what a market order sent then could have paid at worst)

The print filter is research_tickdelay's (regular, on-exchange, in sequence). Research only: no orders.
"""
from __future__ import annotations

import os
import random
import threading
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

import research_tickdelay as TD

ET = "America/New_York"


def stop_time(hours: float = 5.5, clock: str = "07:05") -> pd.Timestamp:
    """When a run must stop downloading: `hours` from now (GitHub ends a job at 6), and never past `clock` New
    York time on a weekday morning (research must be finished before the bot's day)."""
    now = pd.Timestamp.now(tz=ET)
    stop = now + pd.Timedelta(hours=hours)
    wall = now.normalize() + pd.Timedelta(clock + ":00")
    if now >= wall:
        wall += pd.Timedelta(days=1)
    return min(stop, wall)


class Tape:
    def __init__(self, per_minute: float = 140, feed: str = "sip", stop_at: pd.Timestamp | None = None):
        self.throttle, self.feed, self.stop_at = TD.Throttle(per_minute), feed, stop_at
        self.local, self.requests, self.lock = threading.local(), 0, threading.Lock()

    def expired(self) -> bool:
        return self.stop_at is not None and pd.Timestamp.now(tz=ET) >= self.stop_at

    def _client(self):
        if not hasattr(self.local, "c"):
            from alpaca.data.historical import StockHistoricalDataClient
            from data import with_timeout
            self.local.c = with_timeout(StockHistoricalDataClient(os.environ["ALPACA_KEY"], os.environ["ALPACA_SECRET"],
                                                                  raw_data=True), 30)
        return self.local.c

    def _call(self, fn):
        for k in range(7):
            self.throttle.wait()
            with self.lock:
                self.requests += 1
            try:
                return fn()
            except Exception as e:
                msg = str(e).lower()
                again = any(x in msg for x in ("too many requests", "timed out", "timeout", "connection", "502", "503", "504"))
                if k == 6 or not again:
                    raise
                time.sleep(random.uniform(4, 12) * (k + 1))

    def trades(self, sym: str, start: pd.Timestamp, end: pd.Timestamp) -> pd.DataFrame:
        """Every trade of `sym` from start to end (TD.TICK_COLS, timestamps in UTC)."""
        from alpaca.data.enums import DataFeed
        from alpaca.data.requests import StockTradesRequest
        req = StockTradesRequest(symbol_or_symbols=sym, start=start.to_pydatetime(), end=end.to_pydatetime(), feed=DataFeed(self.feed))
        raw = self._call(lambda: self._client().get_stock_trades(req))
        rows = (raw or {}).get(sym) or []
        if len(rows) > 10_000:
            extra = len(rows) // 10_000               # a long answer came in several pages: pay for them
            self.throttle.wait(extra)
            with self.lock:
                self.requests += extra
        return TD.trades_frame(rows)

    def quote(self, sym: str, t: pd.Timestamp, lookback: float = 30.0) -> dict | None:
        """The bid and ask in force at t: the newest quote from the `lookback` seconds before it. None if there is none."""
        from alpaca.common.enums import Sort
        from alpaca.data.enums import DataFeed
        from alpaca.data.requests import StockQuotesRequest
        req = StockQuotesRequest(symbol_or_symbols=sym, start=(t - pd.Timedelta(seconds=lookback)).to_pydatetime(), end=t.to_pydatetime(),
                                 limit=1, sort=Sort.DESC, feed=DataFeed(self.feed))
        raw = self._call(lambda: self._client().get_stock_quotes(req))
        return quote_row(((raw or {}).get(sym) or [None])[0])


def quote_row(q: dict | None) -> dict | None:
    """Alpaca's raw quote (bp, ap, t) as {bid, ask, time}; None for a missing, empty, locked-out or crossed quote."""
    if not q:
        return None
    bid, ask = float(q.get("bp") or 0), float(q.get("ap") or 0)
    if bid <= 0 or ask <= 0 or ask < bid:
        return None
    return {"bid": bid, "ask": ask, "time": pd.Timestamp(q["t"])}


class Prints:
    """The regular prints of one window, on-exchange when there are any (dark-pool prints can be 10 seconds late)."""

    def __init__(self, tr: pd.DataFrame | None):
        if tr is None or tr.empty:
            self.ts, self.px = np.array([], dtype="datetime64[ns]"), np.array([], dtype=float)
            return
        tr = TD.regular(tr)
        lit = tr[tr["exchange"].astype(str) != TD.OFF_EXCHANGE]
        tr = (lit if len(lit) else tr).sort_values("timestamp", kind="stable")
        self.ts, self.px = tr["timestamp"].values.astype("datetime64[ns]"), tr["price"].values.astype(float)

    @staticmethod
    def _t(t: pd.Timestamp) -> np.datetime64:
        return np.datetime64(t.tz_convert("UTC").tz_localize(None), "ns")

    def __len__(self) -> int:
        return len(self.px)

    def last(self, t: pd.Timestamp) -> float:
        """The last price at or before t (nan if none in the window)."""
        i = int(np.searchsorted(self.ts, self._t(t), side="right")) - 1
        return float(self.px[i]) if i >= 0 else float("nan")

    def between(self, t1: pd.Timestamp, t2: pd.Timestamp) -> np.ndarray:
        """Prices printed after t1 and up to t2."""
        a, b = np.searchsorted(self.ts, self._t(t1), side="right"), np.searchsorted(self.ts, self._t(t2), side="right")
        return self.px[a:b]

    def worst(self, t: pd.Timestamp, side: int, seconds: float = 2.0) -> float:
        """What a market order sent at t could have paid at worst: the highest print (side +1, a buy) or the lowest
        (side -1, a sell) in the `seconds` after t; with no print in that stretch, the last price at its end."""
        x = self.between(t, t + pd.Timedelta(seconds=seconds))
        if len(x):
            return float(x.max() if side > 0 else x.min())
        return self.last(t + pd.Timedelta(seconds=seconds))


def run_all(keys: list, fn, tape: Tape | None = None, workers: int = 4, log=print, every: int = 500) -> dict:
    """fn(key) for every key, a few at a time. A key whose call fails maps to {"error": text}; keys not reached
    before the tape's stop time are left out (the caller reports the run as cut short)."""
    out, done, t0 = {}, [0], time.time()

    def one(key):
        if tape is not None and tape.expired():
            return key, None
        try:
            r = fn(key)
        except Exception as e:
            r = {"error": f"{key}: {type(e).__name__}: {str(e)[:120]}"}
        done[0] += 1
        if done[0] % every == 0:
            log(f"{done[0]:,} of {len(keys):,} done ({time.time() - t0:.0f}s" + (f", {tape.requests:,} requests" if tape is not None else "") + ")")
        return key, r

    with ThreadPoolExecutor(max_workers=workers) as ex:
        for key, r in ex.map(one, keys):
            if r is not None:
                out[key] = r
    return out


def weekdays(first: str, last) -> list:
    """Monday to Friday dates from `first` to `last`, newest first (a run cut short keeps the newest days)."""
    return [d.date() for d in pd.bdate_range(first, str(last))][::-1]


def at(day, hms: str) -> pd.Timestamp:
    return pd.Timestamp(f"{day} {hms}").tz_localize(ET)


def selftest() -> int:
    fails = []

    def check(name, ok, detail=""):
        print(f"{'ok  ' if ok else 'FAIL'} {name}" + (f"  ({detail})" if detail and not ok else ""))
        if not ok:
            fails.append(name)

    t0 = at("2026-12-04", "15:55:00")
    row = lambda s, p, x="Q", c=("@",): (t0 + pd.Timedelta(seconds=s), p, x, list(c), "C")
    tr = pd.DataFrame([row(-2, 100.00), row(-1, 100.02), row(0.5, 100.10), row(1.0, 100.30, TD.OFF_EXCHANGE), row(1.5, 99.00, "Q", ("@", "Z")),
                       row(5.2, 100.12), row(5.9, 100.20), row(6.5, 100.08), row(7.5, 100.50)], columns=TD.TICK_COLS)
    tr["timestamp"] = pd.to_datetime(tr["timestamp"], utc=True)
    p = Prints(tr)
    s = lambda sec: t0 + pd.Timedelta(seconds=sec)
    check("the last price at a moment, wrong prints left out", p.last(t0) == 100.02 and p.last(s(3)) == 100.10 and len(p) == 7)
    check("no price before the first print", p.last(s(-5)) != p.last(s(-5)))
    check("the worst print for a buy is the highest of the next two seconds, for a sell the lowest",
          p.worst(s(5), +1) == 100.20 and p.worst(s(5), -1) == 100.08)
    check("with no print in the stretch, the last price at its end", p.worst(s(2), +1) == 100.10 and p.worst(s(2), -1) == 100.10)
    check("prints after the stretch are not used", p.worst(s(5), +1, 2.0) < 100.50)
    dark = pd.DataFrame([row(-1, 50.0, TD.OFF_EXCHANGE)], columns=TD.TICK_COLS)
    dark["timestamp"] = pd.to_datetime(dark["timestamp"], utc=True)
    check("only off-exchange prints: they are used; an empty window has no price", Prints(dark).last(t0) == 50.0 and len(Prints(None)) == 0
          and Prints(pd.DataFrame(columns=TD.TICK_COLS)).last(t0) != Prints(None).last(t0))
    check("quotes: a good one is read; empty, one-sided and crossed ones are not",
          quote_row({"bp": 99.99, "ap": 100.01, "t": "2026-12-04T20:55:00Z"})["ask"] == 100.01 and quote_row(None) is None
          and quote_row({"bp": 0, "ap": 100.0, "t": "x"}) is None and quote_row({"bp": 100.02, "ap": 100.0, "t": "x"}) is None)
    wd = weekdays("2026-11-30", "2026-12-07")
    check("weekdays, newest first", [str(d) for d in wd] == ["2026-12-07", "2026-12-04", "2026-12-03", "2026-12-02", "2026-12-01", "2026-11-30"])
    now = pd.Timestamp.now(tz=ET)
    st = stop_time(5.5)
    check("the stop time is within 5.5 hours and never after 7:05 on the next morning",
          st <= now + pd.Timedelta(hours=5.5, minutes=1) and (st - now).total_seconds() > 0
          and st <= (now.normalize() + pd.Timedelta(days=1, hours=7, minutes=5)))

    class Fake(Tape):
        def __init__(self, stop_at=None):
            super().__init__(6000, stop_at=stop_at)
    got = run_all(list(range(10)), lambda k: (_ for _ in ()).throw(ValueError("boom")) if k == 3 else k * 2, Fake(), log=lambda *a: None)
    check("a failed key is reported, the rest carry on", got[4] == 8 and "ValueError" in got[3]["error"] and len(got) == 10)
    late = run_all(list(range(10)), lambda k: k, Fake(stop_at=now - pd.Timedelta(seconds=1)), log=lambda *a: None)
    check("after the stop time nothing more is fetched", late == {})
    print(f"\n{'ALL CHECKS PASS' if not fails else str(len(fails)) + ' FAILED: ' + '; '.join(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(selftest())
