"""
Study 2: depth across many stocks. 5-minute Opening Range Breakout on "Stocks in Play"
(Zarattini, Barbon, Aziz 2024, "A Profitable Day Trading Strategy For The U.S. Equity Market").

Rules as published (no tuning):
  Universe each day   price > $5, 14-day avg volume >= 1M shares, 14-day ATR > $0.50 (all known before the open)
  Stocks in Play      relative volume = first-5-minute volume / its 14-day average; keep RVOL >= 100%, top 20
  Direction           first 5-min candle up -> long only, down -> short only, flat -> skip
  Entry               stop order at the 5-min high (long) or low (short)
  Stop loss           10% of the 14-day ATR from entry
  Exit                stop, or the 15:59 close
  Size                risk 1% of equity per trade, total exposure capped at 4x (each position <= 4x/20)

The paper's sample is 2016-2023, so 2024 on is unseen. Three cost tiers, because replications report
that fills at the open on stop orders are where this strategy loses its edge. 1-minute bars also hide
the order of prices inside the entry minute; with a stop only 10% of ATR away that assumption can decide
the result, so three stop conventions are reported (STOP_MODES).

Known biases (both make results look BETTER than reality): today's listed stocks only
(delisted names are missing), and every stock is assumed shortable.

  python research_orb.py               # Alpaca keys; caches everything under data/orb
  python research_orb.py --synthetic   # offline smoke test
Writes results/orb_summary.md, results/orb_daily_returns.csv
"""
from __future__ import annotations

import argparse
import json
import os
import time
from datetime import date, datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R

ET = "America/New_York"
CACHE = Path(__file__).parent / "data" / "orb"
OUT = Path(__file__).parent / "results"
START = date(2016, 1, 1)
PAPER_END = date(2023, 12, 31)
TOP_N, RISK, MAX_LEV, STOP_ATR = 20, 0.01, 4.0, 0.10
MIN_PRICE, MIN_ADV, MIN_ATR, MIN_RVOL = 5.0, 1_000_000, 0.50, 1.0
COMMISSION = 0.0035
TIERS = {"paper costs (commission only)": 0.0, "realistic (+5 bps slippage per side)": 0.0005,
         "harsh (+15 bps per side)": 0.0015}
STOP_MODES = {
    "path": "entry minute read as open-low-high-close if it closed in the trade's favor, else open-high-low-close",
    "next": "stop active from the minute after entry, as event-driven backtesters do",
    "worst": "any entry minute whose range reached the stop counts as stopped",
}
MAIN_MODE = "path"


# ---------------------------------------------------------------- data
class Alpaca:
    def __init__(self):
        from alpaca.data.historical import StockHistoricalDataClient
        self.key, self.secret = os.environ["ALPACA_KEY"], os.environ["ALPACA_SECRET"]
        self.c = StockHistoricalDataClient(self.key, self.secret)

    def universe(self) -> list[str]:
        from alpaca.trading.client import TradingClient
        from alpaca.trading.enums import AssetClass, AssetStatus
        from alpaca.trading.requests import GetAssetsRequest
        tc = TradingClient(self.key, self.secret, paper=True)
        assets = tc.get_all_assets(GetAssetsRequest(status=AssetStatus.ACTIVE, asset_class=AssetClass.US_EQUITY))
        ok = {"NYSE", "NASDAQ", "ARCA", "AMEX", "BATS", "NYSEARCA"}
        return sorted(a.symbol for a in assets
                      if a.tradable and str(getattr(a.exchange, "value", a.exchange)) in ok and a.symbol.isalpha())

    def bars(self, symbols, minutes: int | None, start, end) -> pd.DataFrame:
        """minutes=None -> daily bars. Split-adjusted, consolidated (SIP). Index (symbol, ET timestamp)."""
        from alpaca.data.enums import Adjustment, DataFeed
        from alpaca.data.requests import StockBarsRequest
        from alpaca.data.timeframe import TimeFrame, TimeFrameUnit
        tf = TimeFrame.Day if minutes is None else TimeFrame(minutes, TimeFrameUnit.Minute)
        for attempt in range(3):
            try:
                df = self.c.get_stock_bars(StockBarsRequest(
                    symbol_or_symbols=list(symbols), timeframe=tf, start=start, end=end,
                    adjustment=Adjustment.SPLIT, feed=DataFeed.SIP)).df
                break
            except Exception as e:
                print(f"retry after {type(e).__name__}: {str(e)[:80]}", flush=True)
                time.sleep(5 * (attempt + 1))
        else:
            return pd.DataFrame()
        time.sleep(0.31)  # free plan: 200 requests/minute
        if df.empty:
            return df
        df = df.reset_index()
        df["timestamp"] = df["timestamp"].dt.tz_convert(ET)
        return df.set_index(["symbol", "timestamp"])[["open", "high", "low", "close", "volume"]]


def chunks(xs, n):
    xs = list(xs)
    for i in range(0, len(xs), n):
        yield xs[i:i + n]


def build_candidates(p, end: date) -> pd.DataFrame:
    """(date, symbol, atr) rows that pass the price / volume / ATR filters, using data before that day."""
    path = CACHE / "candidates.parquet"
    if path.exists():
        return pd.read_parquet(path)
    syms = p.universe()
    print(f"universe: {len(syms)} symbols", flush=True)
    rows = []
    for i, batch in enumerate(chunks(syms, 200)):
        df = p.bars(batch, None, datetime.combine(START, datetime.min.time()), datetime.combine(end, datetime.min.time()))
        if df.empty:
            continue
        for sym, g in df.groupby(level=0):
            g = g.droplevel(0)
            g.index = [t.date() for t in g.index]
            pc = g["close"].shift(1)
            tr = pd.concat([g["high"] - g["low"], (g["high"] - pc).abs(), (g["low"] - pc).abs()], axis=1).max(axis=1)
            atr = tr.rolling(14).mean().shift(1)
            adv = g["volume"].rolling(14).mean().shift(1)
            ok = (pc > MIN_PRICE) & (adv >= MIN_ADV) & (atr > MIN_ATR)
            if ok.any():
                rows.append(pd.DataFrame({"date": g.index[ok.values], "symbol": sym, "atr": atr[ok].values}))
        print(f"daily batch {i + 1}: {sum(len(r) for r in rows):,} candidate rows", flush=True)
    cand = pd.concat(rows, ignore_index=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    cand.to_parquet(path)
    return cand


def cached_day(kind: str, day: date, symbols: set, fetch) -> pd.DataFrame:
    """Per-day cache that only fetches symbols it has not tried before."""
    folder = CACHE / kind
    folder.mkdir(parents=True, exist_ok=True)
    fp, tp = folder / f"{day}.parquet", folder / f"{day}.json"
    have = pd.read_parquet(fp) if fp.exists() else None
    tried = set(json.loads(tp.read_text())) if tp.exists() else set()
    missing = sorted(set(symbols) - tried)
    if missing:
        new = [fetch(b) for b in chunks(missing, 500)]
        new = [n for n in new if n is not None and len(n)]
        if new:
            have = pd.concat(([have] if have is not None else []) + new)
            have.to_parquet(fp)
        tp.write_text(json.dumps(sorted(tried | set(missing))))
    return have if have is not None else pd.DataFrame()


def opening_bars(p, day: date, symbols: set) -> pd.DataFrame:
    t0 = pd.Timestamp(day).tz_localize(ET) + pd.Timedelta(hours=9, minutes=30)

    def fetch(batch):
        df = p.bars(batch, 5, t0.to_pydatetime(), (t0 + pd.Timedelta(minutes=5)).to_pydatetime())
        if df.empty:
            return df
        df = df.reset_index()
        df = df[df["timestamp"] == t0]
        return df.drop(columns="timestamp").set_index("symbol")
    return cached_day("open", day, symbols, fetch)


def minute_bars(p, day: date, symbols: set) -> pd.DataFrame:
    t0 = pd.Timestamp(day).tz_localize(ET) + pd.Timedelta(hours=9, minutes=35)

    def fetch(batch):
        df = p.bars(batch, 1, t0.to_pydatetime(), (t0 + pd.Timedelta(hours=6, minutes=25)).to_pydatetime())
        return df.reset_index() if not df.empty else df
    return cached_day("min", day, symbols, fetch)


# ---------------------------------------------------------------- simulation
def trade(bars: pd.DataFrame, side: int, trigger: float, atr: float, mode: str = MAIN_MODE):
    """bars: regular-session 1-min bars from 9:35, in time order.
    Returns (entry, exit, stopped_in_entry_minute) in raw prices, or None if the trigger never traded."""
    hi, lo, op, cl = (bars[c].values for c in ("high", "low", "open", "close"))
    hit = np.nonzero(hi >= trigger)[0] if side > 0 else np.nonzero(lo <= trigger)[0]
    if not len(hit):
        return None
    k = hit[0]
    gap = op[k] >= trigger if side > 0 else op[k] <= trigger       # minute opened through the trigger
    entry = op[k] if gap else trigger
    stop = entry - side * STOP_ATR * atr
    touched = lo[k] <= stop if side > 0 else hi[k] >= stop
    if mode == "worst" or (mode == "path" and gap):
        quick = touched                                  # the whole minute traded after the entry
    elif mode == "path":
        favorable = cl[k] > op[k] if side > 0 else cl[k] < op[k]
        # favorable minute: its adverse extreme came before the entry, so only the close can sit past the stop
        quick = (cl[k] <= stop if side > 0 else cl[k] >= stop) if favorable else touched
    else:                                                # "next"
        quick = False
    if quick:
        return entry, stop, True
    rest = np.arange(k + 1, len(cl))
    breach = (lo[rest] <= stop) if side > 0 else (hi[rest] >= stop)
    if breach.any():
        j = rest[np.argmax(breach)]
        return entry, (min(stop, op[j]) if side > 0 else max(stop, op[j])), False   # a gap through the stop fills at the open
    return entry, cl[-1], False


def run(days, picks_by_day, minutes_by_day, slip: float, mode: str = MAIN_MODE, start_equity=100_000.0):
    """Compounds one account through `days`. Returns daily returns and per-trade results in R
    (multiples of the planned risk: shares x stop distance)."""
    equity, rows, trades = start_equity, [], []
    for d in days:
        pnl, ntr = 0.0, 0
        cap = MAX_LEV * equity / TOP_N
        for sym, side, trigger, atr in (picks_by_day.get(d, []) if equity > 0 else []):
            b = minutes_by_day.get(d, {}).get(sym)
            if b is None or b.empty:
                continue
            res = trade(b, side, trigger, atr, mode)
            if res is None:
                continue
            entry, exitp, quick = res
            e = entry * (1 + side * slip)
            x = exitp * (1 - side * slip)
            shares = int(min(RISK * equity / (STOP_ATR * atr), cap / entry))
            if shares <= 0:
                continue
            p = shares * side * (x - e) - 2 * COMMISSION * shares
            pnl += p
            ntr += 1
            trades.append((p / (shares * STOP_ATR * atr), quick))
        rows.append((d, pnl / equity if equity > 0 else 0.0, ntr))
        equity += pnl
    daily = pd.DataFrame(rows, columns=["date", "ret", "trades"]).set_index("date")
    return daily, pd.DataFrame(trades, columns=["r", "quick"])


# ---------------------------------------------------------------- main
def prepare(p, end: date):
    cand = build_candidates(p, end)
    cand = cand[cand["date"] < end]
    by_date = cand.groupby("date")["symbol"].apply(set)
    atr_of = {(d, s): a for d, s, a in cand[["date", "symbol", "atr"]].itertuples(index=False)}
    dates = sorted(by_date.index)
    print(f"{len(dates)} days, avg {np.mean([len(s) for s in by_date]):.0f} candidates/day", flush=True)

    # Opening 5-min bars: each day, every symbol that is a candidate today or in the next 14 days,
    # so every candidate has 14 days of opening-volume history.
    vol_open, ohlc = {}, {}
    for i, d in enumerate(dates):
        need = set().union(*[by_date[dates[j]] for j in range(i, min(i + 15, len(dates)))])
        ob = opening_bars(p, d, need)
        if len(ob):
            vol_open[d] = ob["volume"]
            ohlc[d] = ob
        if i % 100 == 0:
            print(f"opening bars {d} ({i}/{len(dates)})", flush=True)
    vol = pd.DataFrame(vol_open).T.sort_index()
    avg = vol.rolling(14, min_periods=5).mean().shift(1)

    picks_by_day, minutes_by_day = {}, {}
    for i, d in enumerate(dates):
        if d not in ohlc or d not in avg.index:
            continue
        cands = [s for s in by_date[d] if s in vol.columns]
        rv = (vol.loc[d, cands] / avg.loc[d, cands]).dropna()
        rv = rv[rv >= MIN_RVOL].sort_values(ascending=False).head(TOP_N)
        picks = []
        for s in rv.index:
            o = ohlc[d].loc[s]
            side = 1 if o["close"] > o["open"] else (-1 if o["close"] < o["open"] else 0)
            if side:
                picks.append((s, side, float(o["high"] if side > 0 else o["low"]), float(atr_of[(d, s)])))
        if not picks:
            continue
        picks_by_day[d] = picks
        mb = minute_bars(p, d, {s for s, *_ in picks})
        if len(mb):
            mb = mb[mb["timestamp"].dt.hour < 16]       # regular session only: exits at the 15:59 close
            minutes_by_day[d] = {s: g.sort_values("timestamp") for s, g in mb.groupby("symbol")}
        if i % 100 == 0:
            print(f"minute bars {d} ({i}/{len(dates)})", flush=True)
    return dates, picks_by_day, minutes_by_day


def summarize(dates, picks_by_day, minutes_by_day):
    periods = {"2016-2023 (paper)": [d for d in dates if d <= PAPER_END],
               "2024 on (unseen)": [d for d in dates if d > PAPER_END]}
    real_tier, harsh_tier = list(TIERS)[1], list(TIERS)[2]
    L = ["# Study 2: 5-minute ORB on Stocks in Play", "",
         f"Paper's sample: {START} to {PAPER_END}. **Unseen: 2024 on.** {len(dates)} trading days. "
         "Risk 1% per trade, up to 20 trades a day, exposure capped at 4x. Each period starts fresh at $100,000.",
         "Biases that flatter results: only stocks listed today, all assumed shortable.",
         f"Main stop convention: {MAIN_MODE} ({STOP_MODES[MAIN_MODE]}).", "",
         f"| Costs | Period | Sharpe | CAGR | Max DD | Median week | Weeks >= {R.TARGET_LABEL} | Trades/day |",
         "|---|---|---|---|---|---|---|---|"]
    out = {}
    for tier, slip in TIERS.items():
        for label, ds in periods.items():
            daily, _ = run(ds, picks_by_day, minutes_by_day, slip)
            out[(tier, label)] = daily
            s = R.stats(daily["ret"])
            if s:
                L.append(f"| {tier} | {label} | {s['sharpe']:.2f} | {s['cagr']:.1%} | {s['mdd']:.0%} | "
                         f"{s['median_week']:+.2%} | {s['weeks_target']:.0%} | {daily['trades'].mean():.1f} |")
    s_u = R.stats(out[(real_tier, "2024 on (unseen)")]["ret"])
    s_h = R.stats(out[(harsh_tier, "2024 on (unseen)")]["ret"])
    passed = bool(s_u and s_h and s_u["sharpe"] >= 1.0 and s_h["sharpe"] > 0)
    L += ["", f"Realistic costs, unseen: {R.fmt(s_u)}",
          f"Gate (unseen Sharpe >= 1.0 at realistic costs, positive at harsh): **{'PASS' if passed else 'FAIL'}**", "",
          "## Stop convention check (realistic costs)", "",
          "1-minute bars cannot show whether the stop traded before or after the entry inside the entry minute.",
          "With a stop only 10% of ATR away, that assumption can decide the result, so all three are shown.", ""]
    L += [f"- {m}: {txt}" for m, txt in STOP_MODES.items()]
    L += ["", "| Convention | Period | Sharpe | CAGR | Max DD | Trades/day | Win rate | Avg trade (R) | Stopped in entry minute |",
          "|---|---|---|---|---|---|---|---|---|"]
    for mode in STOP_MODES:
        for label, ds in periods.items():
            daily, tr = run(ds, picks_by_day, minutes_by_day, TIERS[real_tier], mode)
            s = R.stats(daily["ret"])
            if s and len(tr):
                L.append(f"| {mode} | {label} | {s['sharpe']:.2f} | {s['cagr']:.1%} | {s['mdd']:.0%} | "
                         f"{daily['trades'].mean():.1f} | {(tr['r'] > 0).mean():.0%} | {tr['r'].mean():+.3f} | "
                         f"{tr['quick'].mean():.0%} |")
    L += ["", "## By year (main convention, realistic costs)", "",
          f"| Year | Return | Sharpe | Max DD | Weeks >= {R.TARGET_LABEL} |", "|---|---|---|---|---|"]
    real = pd.concat([out[(real_tier, lab)] for lab in periods])
    yrs = pd.Series([d.year for d in real.index], index=real.index)
    for y in sorted(yrs.unique()):
        s = R.stats(real["ret"][yrs == y])
        if s:
            L.append(f"| {y} | {s['total']:.1%} | {s['sharpe']:.2f} | {s['mdd']:.0%} | {s['weeks_target']:.0%} |")
    OUT.mkdir(exist_ok=True)
    pd.DataFrame({t: pd.concat([out[(t, lab)]["ret"] for lab in periods]) for t in TIERS}).to_csv(OUT / "orb_daily_returns.csv")
    (OUT / "orb_summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


class Synthetic:
    """Offline smoke test: random stocks, some with volume spikes and trending days."""
    def __init__(self, n=60, seed=3):
        self.rng = np.random.default_rng(seed)
        self.syms = [f"S{chr(65 + i // 26)}{chr(65 + i % 26)}" for i in range(n)]
        self.days = [d.date() for d in pd.bdate_range("2023-06-01", "2024-03-29")]
        self.px = {s: 20 + 80 * self.rng.random() for s in self.syms}
        self.daily, self.trend = {}, {}
        for s in self.syms:
            p, rows = self.px[s], []
            for d in self.days:
                o = p * (1 + self.rng.normal(0, 0.01)); c = o * (1 + self.rng.normal(0, 0.02))
                rows.append((d, o, max(o, c) * 1.01, min(o, c) * 0.99, c, int(self.rng.integers(5e5, 4e6))))
                p = c
            self.daily[s] = pd.DataFrame(rows, columns=["d", "open", "high", "low", "close", "volume"]).set_index("d")

    def universe(self):
        return self.syms

    def bars(self, symbols, minutes, start, end):
        start = pd.Timestamp(start); out = []
        for s in symbols:
            if minutes is None:
                g = self.daily[s].copy()
                g["timestamp"] = [pd.Timestamp(d).tz_localize(ET) for d in g.index]
                g["symbol"] = s
                out.append(g.reset_index(drop=True))
                continue
            d = start.tz_convert(ET).date() if start.tzinfo else start.date()
            if d not in self.daily[s].index:
                continue
            row = self.daily[s].loc[d]
            seed = abs(hash((s, d))) % (2**32)
            r = np.random.default_rng(seed)
            if minutes == 5:
                o = row["open"]; c = o * (1 + r.normal(0, 0.004))
                v = int(row["volume"] * 0.05 * (6 if r.random() < 0.08 else 1))
                out.append(pd.DataFrame([{"symbol": s, "timestamp": pd.Timestamp(start).tz_convert(ET),
                                          "open": o, "high": max(o, c) * 1.001, "low": min(o, c) * 0.999,
                                          "close": c, "volume": v}]))
            else:
                n = 385; drift = r.normal(0, 0.0004)
                closes = row["open"] * np.exp(np.cumsum(r.normal(drift, 0.001, n)))
                ts = [pd.Timestamp(start).tz_convert(ET) + pd.Timedelta(minutes=k) for k in range(n)]
                opens = np.r_[closes[0], closes[:-1]]
                out.append(pd.DataFrame({"symbol": s, "timestamp": ts, "open": opens,
                                         "high": np.maximum(opens, closes) * 1.0005,
                                         "low": np.minimum(opens, closes) * 0.9995, "close": closes, "volume": 1000}))
        if not out:
            return pd.DataFrame()
        return pd.concat(out).set_index(["symbol", "timestamp"])


def main():
    global CACHE, PAPER_END, OUT
    ap = argparse.ArgumentParser()
    ap.add_argument("--synthetic", action="store_true")
    args = ap.parse_args()
    if args.synthetic:
        CACHE, OUT = Path("/tmp/orb_test_cache"), Path("/tmp/orb_test_out")   # never touch results/
        PAPER_END = date(2023, 12, 31)
        p, end = Synthetic(), date(2024, 3, 29)
    else:
        p, end = Alpaca(), (pd.Timestamp.now(tz=ET) - pd.Timedelta(days=1)).date()
    dates, picks, mins = prepare(p, end)
    summarize(dates, picks, mins)


if __name__ == "__main__":
    main()
