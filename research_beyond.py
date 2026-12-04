"""
Study 6: outside tech, three classic return sources with rules fixed in advance (no tuning).

A  Calm-market volatility selling: hold SVXY (short VIX futures, -0.5x) only while the VIX curve
   slopes up (VIX < VIX3M at the close), else cash. The curve is read after the close; the trade is a
   market-on-open order next morning (Simon & Campasano 2014: the VIX futures basis predicts returns).
   SVXY ran at -1x before 2018-02-28; its earlier daily returns are halved to match today's fund.
B  Cross-asset trend (time-series momentum, Moskowitz, Ooi & Pedersen 2012): GLD, TLT, IEF, DBC, EFA,
   EEM, UUP, VNQ. At each month end, long or short each by the sign of its 12-month return, sized by
   1/volatility (63 days), traded the next day, held a month. Shorting ETFs is allowed on Alpaca.
C  Overnight drift (Cliff, Cooper & Gulen 2008; Lou, Polk & Skouras 2019): buy SPY at the close,
   sell at the next open, every day.

Same gate as every study: Sharpe > 0.5 before May 2024, then >= 1.0 since at realistic costs and
positive at harsh costs. The last section adds each sleeve to the live tech seats.

  python research_beyond.py              # Alpaca keys + Cboe CSVs (runs on GitHub Actions)
  python research_beyond.py --offline    # synthetic data: plumbing test only
Writes results/beyond_summary.md and results/beyond_daily_returns.csv
"""
from __future__ import annotations

import argparse
import io
from datetime import date, datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

import config as C
import research_common as R

ROOT = Path(__file__).parent
OUT = ROOT / "results"
TREND = ["GLD", "TLT", "IEF", "DBC", "EFA", "EEM", "UUP", "VNQ"]
SYMBOLS = ["SVXY", "SPY"] + TREND
CBOE = "https://cdn.cboe.com/api/global/us_indices/daily_prices/{}_History.csv"
SVXY_HALF_BEFORE = date(2018, 2, 28)
ACCOUNT = 100_000.0
COSTS = {   # per side, as a fraction of the notional traded
    "SVXY when calm": {"realistic": 0.0005, "harsh": 0.0015},
    "Cross-asset trend": {"realistic": 0.0003, "harsh": 0.0010},
    "SPY overnight": {"realistic": 0.0001, "harsh": 0.0003},
}


# ------------------------------------------------------------------ data
def alpaca_daily(symbols: list[str]) -> dict[str, pd.DataFrame]:
    """Split- and dividend-adjusted daily bars, indexed by trading date."""
    import os
    from alpaca.data.enums import Adjustment, DataFeed
    from alpaca.data.historical import StockHistoricalDataClient
    from alpaca.data.requests import StockBarsRequest
    from alpaca.data.timeframe import TimeFrame
    cl = StockHistoricalDataClient(os.environ["ALPACA_KEY"], os.environ["ALPACA_SECRET"])
    end = datetime.now() - timedelta(days=1)
    req = StockBarsRequest(symbol_or_symbols=symbols, timeframe=TimeFrame.Day, start=datetime(2015, 1, 1), end=end,
                           adjustment=Adjustment.ALL, feed=DataFeed.SIP)
    df = cl.get_stock_bars(req).df
    out = {}
    for s in symbols:
        if s not in df.index.get_level_values(0):
            continue
        d = df.xs(s, level=0)[["open", "high", "low", "close", "volume"]].copy()
        d.index = d.index.tz_convert("America/New_York").date
        out[s] = d.sort_index()
    return out


def cboe(index: str) -> pd.Series:
    import requests
    r = requests.get(CBOE.format(index), timeout=60, headers={"User-Agent": "trade-bot-research"})
    r.raise_for_status()
    d = pd.read_csv(io.StringIO(r.text))
    d.columns = [c.strip().upper() for c in d.columns]
    s = pd.Series(d["CLOSE"].astype(float).values, index=pd.to_datetime(d["DATE"]).dt.date)
    return s.sort_index()


def synthetic():
    days = [d.date() for d in pd.bdate_range("2015-01-02", "2026-12-02")]
    rng = np.random.default_rng(5)
    bars = {}
    for s in SYMBOLS:
        c = 100 * np.exp(np.cumsum(rng.normal(0.0002, 0.012, len(days))))
        o = c * np.exp(rng.normal(0.0001, 0.004, len(days)))
        bars[s] = pd.DataFrame({"open": o, "high": np.maximum(o, c), "low": np.minimum(o, c), "close": c,
                                "volume": 1e6}, index=days)
    vix = pd.Series(18 + np.cumsum(rng.normal(0, 0.8, len(days))).clip(-8, 40), index=days)
    vix3m = vix + rng.normal(1.0, 1.5, len(days))
    return bars, vix, vix3m


# ------------------------------------------------------------------ sleeves
def svxy_calm(b: pd.DataFrame, vix: pd.Series, vix3m: pd.Series, fee: float) -> pd.Series:
    """Position set from day t's closing curve, held open(t+1) -> open(t+2). Indexed by t+1."""
    days = [d for d in b.index if d in vix.index and d in vix3m.index]
    o = b["open"]
    sig = pd.Series([1.0 if vix[d] < vix3m[d] else 0.0 for d in days], index=days)
    idx = list(b.index)
    pos_of = {}
    for d in days:
        i = idx.index(d) if d in idx else None
        if i is not None and i + 1 < len(idx):
            pos_of[idx[i + 1]] = sig[d]
    out, prev = {}, 0.0
    for i in range(len(idx) - 1):
        d, nxt = idx[i], idx[i + 1]
        p = pos_of.get(d, 0.0)
        r = o[nxt] / o[d] - 1
        if d < SVXY_HALF_BEFORE:
            r *= 0.5
        out[d] = p * r - fee * abs(p - prev)
        prev = p
    return pd.Series(out, dtype=float)


def cross_trend(bars: dict[str, pd.DataFrame], fee: float) -> pd.Series:
    close = pd.DataFrame({s: bars[s]["close"] for s in TREND if s in bars}).sort_index()
    rets = close.pct_change()
    dates = list(close.index)
    month_end = [d for i, d in enumerate(dates[:-1]) if dates[i + 1].month != d.month]
    w_at, prev_w = {}, pd.Series(0.0, index=close.columns)
    for d in month_end:
        i = dates.index(d)
        if i < 252 or i + 1 >= len(dates):
            continue
        mom = close.iloc[i] / close.iloc[i - 252] - 1
        vol = rets.iloc[i - 62:i + 1].std() * np.sqrt(252)
        # Each asset sized to the same volatility (10%/yr split across the assets), as in the paper.
        w = (np.sign(mom) * 0.10 / vol / len(close.columns)).replace([np.inf, -np.inf], 0).fillna(0)
        w_at[dates[i + 1]] = w                          # traded at the next day's close
    out, cur = {}, prev_w
    for i in range(1, len(dates)):
        d = dates[i]
        r = float((cur * rets.iloc[i].fillna(0)).sum())
        if d in w_at:
            new = w_at[d]
            r -= fee * float((new - cur).abs().sum())
            cur = new
        out[d] = r
    s = pd.Series(out, dtype=float)
    first = s[s != 0].index.min()
    return s[s.index >= first] if first is not None else s


def spy_overnight(b: pd.DataFrame, fee: float) -> pd.Series:
    """Close(t) -> open(t+1), indexed by t+1."""
    c, o = b["close"], b["open"]
    idx = list(b.index)
    return pd.Series({idx[i]: o[idx[i]] / c[idx[i - 1]] - 1 - 2 * fee for i in range(1, len(idx))}, dtype=float)


def to_vol(r: pd.Series, target=0.10) -> pd.Series:
    """Scale a sleeve to `target` annual volatility using first-half (pre-May 2024) volatility only."""
    a, _ = R.split(r)
    v = a.std() * np.sqrt(252)
    return r * (target / v) if v > 0 else r


# ------------------------------------------------------------------ report
def main():
    global OUT
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true")
    args = ap.parse_args()
    if args.offline:
        bars, vix, vix3m = synthetic()
        OUT = Path("/tmp/beyond_test_out")             # never touch results/
    else:
        bars = alpaca_daily(SYMBOLS)
        vix, vix3m = cboe("VIX"), cboe("VIX3M")
    for s, b in bars.items():
        print(f"{s}: {len(b)} days from {b.index.min()}", flush=True)
    print(f"VIX {len(vix)} days, VIX3M {len(vix3m)} days", flush=True)

    sleeves = {}
    for tier in ("realistic", "harsh"):
        sleeves[("SVXY when calm", tier)] = svxy_calm(bars["SVXY"], vix, vix3m, COSTS["SVXY when calm"][tier])
        sleeves[("Cross-asset trend", tier)] = cross_trend(bars, COSTS["Cross-asset trend"][tier])
        sleeves[("SPY overnight", tier)] = spy_overnight(bars["SPY"], COSTS["SPY overnight"][tier])
    names = list(dict.fromkeys(n for n, _ in sleeves))

    L = ["# Study 6: outside tech (volatility, cross-asset trend, overnight)", "",
         f"Unseen period starts {R.UNSEEN_FROM}. Rules fixed in advance; see research_beyond.py for each one.",
         "Costs per side: " + "; ".join(f"{n} {c['realistic']:.2%} realistic, {c['harsh']:.2%} harsh"
                                         for n, c in COSTS.items()) + ".", "",
         "## Every sleeve (as traded: SVXY and SPY at 1x, trend scaled to 10%/yr with first-half volatility)", "",
         "| Strategy | Costs | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | "
         f"Worst week since | Weeks >= {R.TARGET_LABEL} since | Days |",
         "|---|---|---|---|---|---|---|---|---|"]
    verdict = {}
    for n in names:
        for tier in ("realistic", "harsh"):
            r = sleeves[(n, tier)]
            if n == "Cross-asset trend":
                r = to_vol(r)
                sleeves[(n, tier)] = r
            a, b = R.split(r)
            sa, sb = R.stats(a), R.stats(b)
            if not sa or not sb:
                L.append(f"| {n} | {tier} | n/a | n/a | n/a | n/a | n/a | n/a | {len(r)} |")
                continue
            L.append(f"| {n} | {tier} | {sa['sharpe']:.2f} | {sb['sharpe']:.2f} | {sb['cagr']:.1%} | {sb['mdd']:.0%} | "
                     f"{sb['worst_week']:.1%} | {sb['weeks_target']:.0%} | {len(r)} |")
        sa = R.stats(R.split(sleeves[(n, "realistic")])[0])
        su = R.stats(R.split(sleeves[(n, "realistic")])[1])
        sh = R.stats(R.split(sleeves[(n, "harsh")])[1])
        first = bool(sa) and sa["sharpe"] > 0.5
        ok = first and bool(su) and bool(sh) and su["sharpe"] >= 1.0 and sh["sharpe"] > 0
        verdict[n] = ("PASS" if ok else "FAIL") + ("" if first else ": filtered out before May 2024")
    L += ["", "## Verdicts", "", "Gate: Sharpe > 0.5 before May 2024, then >= 1.0 since at realistic costs and "
          "positive at harsh costs.", ""] + [f"- {n}: **{v}**" for n, v in verdict.items()]

    tech = pd.read_csv(ROOT / "results" / "basket_daily_returns.csv", index_col=0, parse_dates=True)
    seats = [c for c in C.SEATS.values() if c.get("enabled") and c.get("kind", "shares") == "shares"]
    cols = [f"{c['symbol']} momentum" for c in seats]
    tech = tech[cols].dropna()
    tech.index = tech.index.date
    tech_acct = sum(c["capital"] for c in seats) / ACCOUNT * C.SIZE_MULT * tech.mean(axis=1)
    base = R.stats(R.split(tech_acct)[1])
    L += ["", f"## Whole account since May 2024: tech seats at {C.SIZE_MULT:g}x plus one sleeve", "",
          "Share of account = the sleeve's capital as a share of the account, at the sizing in the first table.", "",
          "| Sleeve | Share of account | Correlation with tech | Sharpe | CAGR | Max DD | Worst week | "
          f"Weeks >= {R.TARGET_LABEL} | Best-case weekly at Kelly |",
          "|---|---|---|---|---|---|---|---|---|",
          f"| none | 0% | n/a | {base['sharpe']:.2f} | {base['cagr']:.1%} | {base['mdd']:.0%} | {base['worst_week']:.1%} | "
          f"{base['weeks_target']:.0%} | {base['ceiling_week']:+.2%} |"]
    for n in names:
        both = pd.concat([tech_acct.rename("t"), sleeves[(n, "realistic")].rename("s")], axis=1).fillna({"s": 0.0}).dropna()
        u = both[pd.Index(both.index) >= R.UNSEEN_FROM]
        corr = u["t"].corr(u["s"])
        for w in (0.25, 0.5, 1.0):
            s = R.stats(R.split(both["t"] + w * both["s"])[1])
            L.append(f"| {n} | {w:.0%} | {corr:.2f} | {s['sharpe']:.2f} | {s['cagr']:.1%} | {s['mdd']:.0%} | "
                     f"{s['worst_week']:.1%} | {s['weeks_target']:.0%} | {s['ceiling_week']:+.2%} |")

    OUT.mkdir(parents=True, exist_ok=True)
    pd.DataFrame({f"{n} | {t}": s for (n, t), s in sleeves.items()}).to_csv(OUT / "beyond_daily_returns.csv")
    (OUT / "beyond_summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
