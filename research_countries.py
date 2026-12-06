"""
Study 29: cross-sectional momentum across country ETFs (Asness, Moskowitz and Pedersen 2013, "Value
and Momentum Everywhere"; Richards 1997). Countries that did best over the past year tend to keep
doing better than the worst over the next month. Monthly trading, so costs are small, and it has
nothing to do with the bot's intraday signal.

Rules (written 2026-12-05, before the first run):
  Universe  19 single-country ETFs: EWJ EWG EWU EWC EWA EWZ EWW FXI EWT EWY INDA EWH EWS EWL EWQ EWP
            EWI EWN EWD (a fund joins once it has the history the lookback needs).
  Signal    every 21 trading days, rank by the return from t-L to t-21 (skipping the last month, the
            standard way to avoid short-term reversal), split-adjusted closes up to day t.
  Trade     at the close of t+1: buy the 4 best, short the 4 worst, equal weight, hold 21 days.
  A  L = 252 (12-month momentum)       B  L = 126 (6-month momentum)                     (2 trials)
  Costs     5 bp per side realistic, 10 bp harsh.

Studies 31 and 32 (written 2026-12-05, before their first run): the same rules, unchanged, on
  --universe sectors   the 11 SPDR sector funds, top/bottom 3 instead of 4 (Study 31, 2 trials)
  --universe assets    16 asset-class funds: SPY QQQ IWM EFA EEM TLT IEF HYG LQD GLD SLV USO DBA VNQ UUP
                       TIP, top/bottom 4 (Study 32, 2 trials). Study 6 tested each asset's own trend;
                       this ranks them against each other.

  python research_countries.py [--universe sectors|assets]   # on GitHub; writes results/countries_* or xsmom_<universe>_*
  python research_countries.py --csv-dir DIR     # offline: DIR/<SYMBOL>.csv daily bars; writes to /tmp
  then: python research_score.py study29-countries results/countries_daily_returns.csv --only "(5 bp)" --harsh "(10 bp)"
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
from research_reversal import load

COUNTRIES = "EWJ EWG EWU EWC EWA EWZ EWW FXI EWT EWY INDA EWH EWS EWL EWQ EWP EWI EWN EWD".split()
UNIVERSES = {"countries": (COUNTRIES, 4),
             "sectors": ("XLK XLF XLE XLY XLV XLI XLP XLU XLB XLRE XLC".split(), 3),
             "assets": ("SPY QQQ IWM EFA EEM TLT IEF HYG LQD GLD SLV USO DBA VNQ UUP TIP".split(), 4)}
N, HOLD, SKIP = 4, 21, 21
COSTS = {"5 bp": 5.0, "10 bp": 10.0}
ROOT = Path(__file__).parent


def xs_momentum(px: pd.DataFrame, lookback: int, bps: float) -> pd.Series:
    ret = px.pct_change(fill_method=None).fillna(0.0)
    days = px.index
    w = pd.DataFrame(0.0, index=days, columns=px.columns)
    cost = pd.Series(0.0, index=days)
    prev = pd.Series(0.0, index=px.columns)
    for i in range(lookback, len(days) - 1, HOLD):
        past = px.iloc[i - SKIP] / px.iloc[i - lookback] - 1
        past = past.dropna()
        if len(past) < 2 * N:
            continue
        past = past.sort_values()
        new = pd.Series(0.0, index=px.columns)
        new[past.index[-N:]] += 1.0 / N
        new[past.index[:N]] -= 1.0 / N
        trade = i + 1
        w.iloc[trade + 1:min(trade + 1 + HOLD, len(days))] = new.values
        cost.iloc[trade] += (new - prev).abs().sum() * bps / 1e4
        prev = new
    s = (w * ret).sum(axis=1) - cost
    return s[[d.year >= 2017 for d in s.index]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    ap.add_argument("--universe", default="countries", choices=list(UNIVERSES))
    args = ap.parse_args()
    global N
    names, N = UNIVERSES[args.universe]
    uni = args.universe
    fname = uni if uni == "countries" else f"xsmom_{uni}"     # Study 19 already owns results/sectors_*
    out = Path(f"/tmp/{fname}_offline") if args.csv_dir else ROOT / "results"
    pool = sorted(p.stem for p in Path(args.csv_dir).glob("*.csv")) if args.csv_dir else names
    px, _ = load(pool, args.csv_dir)
    cols = {}
    for c, b in COSTS.items():
        cols[f"A: 12-month momentum ({c})"] = xs_momentum(px, 252, b)
        cols[f"B: 6-month momentum ({c})"] = xs_momentum(px, 126, b)
    df = pd.DataFrame(cols)
    title = {"countries": "Study 29: momentum across country ETFs", "sectors": "Study 31: momentum across sector ETFs",
             "assets": "Study 32: momentum across asset-class ETFs"}[uni]
    L = [f"# {title}", "",
         f"{len(px.columns)} of {len(pool)} funds had data. Every 21 trading days: buy the {N} with the best return from "
         f"L days ago to a month ago, short the {N} worst, hold a month. Costs per side: 5 bp realistic, 10 bp harsh. "
         f"Split at {R.UNSEEN_FROM}. Rules fixed before the run (top of research_countries.py).", "",
         "| Trial | Sharpe before May 2024 (5 bp) | Sharpe since (5 bp) | Since at 10 bp | Return per year since | Worst drop since |",
         "|---|---|---|---|---|---|"]
    for n in ("A: 12-month momentum", "B: 6-month momentum"):
        a, u = R.split(df[f"{n} (5 bp)"])
        h = R.split(df[f"{n} (10 bp)"])[1]
        su = R.stats(u)
        L.append(f"| {n} | {R.stats(a).get('sharpe', np.nan):.2f} | {su.get('sharpe', np.nan):.2f} | {R.stats(h).get('sharpe', np.nan):.2f} | "
                 f"{su.get('cagr', np.nan):.1%} | {su.get('mdd', np.nan):.0%} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{fname}_summary.md").write_text("\n".join(L) + "\n")
    df.to_csv(out / f"{fname}_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
