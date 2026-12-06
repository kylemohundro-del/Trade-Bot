"""
Study 26: month-end pension rebalancing. Pension funds hold fixed stock/bond mixes. When stocks beat
bonds over a month, they sell stocks and buy bonds near month end, and the reverse when bonds win.
Harvey, Mazzoleni and Melone (2023, "The Unintended Consequences of Rebalancing") find stocks lag in
the last days of months when they outperformed. Daily data, two ETFs, very low turnover.

Rules (written 2026-12-05, before the first run):
  Signal    at the close of the 5th-to-last trading day of each month, spread = SPY's month-to-date
            return minus TLT's (split-adjusted closes up to that day).
  Trade     at the NEXT day's close (4th-to-last), so the signal never trades at the price it used. Spread > 0 (stocks won): short SPY, buy TLT. Spread < 0: the reverse.
            Equal dollars each side. Close at the first trading day of the next month's close.
  A  every month                      B  only months where |spread| is above the median |spread| of
                                         the previous 12 months                           (2 trials)
  Costs     2 bp per side per leg realistic, 5 bp harsh.

  python research_rebalance.py                   # on GitHub; writes results/rebalance_*
  python research_rebalance.py --csv-dir DIR     # offline: DIR/SPY.csv and TLT.csv daily bars; writes to /tmp
  then: python research_score.py study26-rebalance results/rebalance_daily_returns.csv --only "(2 bp)" --harsh "(5 bp)"
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
from research_reversal import load

ROOT = Path(__file__).parent
COSTS = {"2 bp": 2.0, "5 bp": 5.0}


def run(px: pd.DataFrame, filt: bool, bps: float) -> pd.Series:
    ret = px.pct_change(fill_method=None).fillna(0.0)
    days = list(px.index)
    month = pd.Series([(d.year, d.month) for d in days], index=days)
    out = pd.Series(0.0, index=days)
    hist = []
    for key, idx in month.groupby(month).groups.items():
        idx = list(idx)
        if len(idx) < 10:
            continue
        sig_day = idx[-5]
        i0 = days.index(idx[0]) - 1          # last close of the previous month
        if i0 < 0:
            continue
        p0, p1 = px.iloc[i0], px.loc[sig_day]
        spread = (p1["SPY"] / p0["SPY"] - 1) - (p1["TLT"] / p0["TLT"] - 1)
        take = (not filt) or (len(hist) >= 12 and abs(spread) > np.median(np.abs(hist[-12:])))
        hist.append(spread)
        if not take or spread == 0:
            continue
        sgn = -np.sign(spread)               # stocks won -> short SPY, long TLT
        start = days.index(sig_day) + 1      # enter at this day's close
        end = days.index(idx[-1]) + 1        # first trading day of next month
        if end >= len(days):
            continue
        for j in range(start + 1, end + 1):
            out.iloc[j] += sgn * (ret["SPY"].iloc[j] - ret["TLT"].iloc[j]) / 2
        out.iloc[start] -= 2 * bps / 1e4     # two legs in (half the money each, both sides of the trade)
        out.iloc[end] -= 2 * bps / 1e4
    return out[[d.year >= 2016 for d in days]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/rebalance_offline") if args.csv_dir else ROOT / "results"
    px, _ = load(["SPY", "TLT"], args.csv_dir)
    px = px.dropna()
    cols = {}
    for c, b in COSTS.items():
        cols[f"A: every month ({c})"] = run(px, False, b)
        cols[f"B: big-spread months only ({c})"] = run(px, True, b)
    df = pd.DataFrame(cols)
    L = ["# Study 26: month-end pension rebalancing (SPY vs TLT)", "",
         "At the 4th-to-last close of each month, short SPY and buy TLT if stocks beat bonds month to date (the reverse if "
         "bonds won); close at the first close of the next month. Costs per side per leg: 2 bp realistic, 5 bp harsh. "
         f"Split at {R.UNSEEN_FROM}. Rules fixed before the run (top of research_rebalance.py).", "",
         "| Trial | Sharpe before May 2024 (2 bp) | Sharpe since (2 bp) | Since at 5 bp | Return per year since |", "|---|---|---|---|---|"]
    for n in ("A: every month", "B: big-spread months only"):
        a, u = R.split(df[f"{n} (2 bp)"])
        h = R.split(df[f"{n} (5 bp)"])[1]
        su = R.stats(u)
        L.append(f"| {n} | {R.stats(a).get('sharpe', np.nan):.2f} | {su.get('sharpe', np.nan):.2f} | {R.stats(h).get('sharpe', np.nan):.2f} | "
                 f"{su.get('cagr', np.nan):.1%} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "rebalance_summary.md").write_text("\n".join(L) + "\n")
    df.to_csv(out / "rebalance_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
