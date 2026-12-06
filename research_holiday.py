"""
Study 36: the pre-holiday effect. Stocks have tended to rise on the last trading day before a market
holiday (Ariel 1990; Lakonishok and Smidt 1988). Daily data, very few trades a year.

Rules (written 2026-12-05, before the first run):
  Holiday   a weekday with no trading (found from the trading calendar itself, so no list is needed).
  A  buy SPY at the close two trading days before the holiday, sell at the close of the last day
     before it (one day held: the pre-holiday day)
  B  hold the last TWO trading days before the holiday                                   (2 trials)
  Costs     2 bp per side realistic, 5 bp harsh. Flat (zero return) on all other days.

  python research_holiday.py                     # on GitHub; writes results/holiday_*
  python research_holiday.py --csv-dir DIR       # offline: DIR/SPY.csv daily bars; writes to /tmp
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


def run(px: pd.Series, hold: int, bps: float) -> pd.Series:
    ret = px.pct_change(fill_method=None).fillna(0.0)
    days = list(px.index)
    out = pd.Series(0.0, index=days)
    for i in range(len(days) - 1):
        gap = pd.bdate_range(days[i], days[i + 1])[1:-1]       # weekdays skipped between two trading days
        if len(gap) == 0 or i - hold < 0:
            continue
        for j in range(i - hold + 1, i + 1):                   # the last `hold` trading days before the holiday
            out.iloc[j] += ret.iloc[j]
        out.iloc[i - hold + 1] -= bps / 1e4                    # bought at the close before the first held day
        out.iloc[i] -= bps / 1e4
    return out[[d.year >= 2016 for d in days]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/holiday_offline") if args.csv_dir else ROOT / "results"
    px, _ = load(["SPY"], args.csv_dir)
    spy = px["SPY"].dropna()
    cols = {}
    for c, b in COSTS.items():
        cols[f"A: hold the day before a holiday ({c})"] = run(spy, 1, b)
        cols[f"B: hold the two days before a holiday ({c})"] = run(spy, 2, b)
    df = pd.DataFrame(cols)
    n_hol = int((df.iloc[:, 0] != 0).sum())
    L = ["# Study 36: the pre-holiday effect on SPY", "",
         f"Holidays found from the trading calendar (weekdays with no trading): {n_hol} pre-holiday days since 2016. Costs per side: "
         f"2 bp realistic, 5 bp harsh. Split at {R.UNSEEN_FROM}. Sharpe is over all days (flat days count as zero). "
         "Rules fixed before the run (top of research_holiday.py).", "",
         "| Trial | Sharpe before May 2024 (2 bp) | Sharpe since (2 bp) | Since at 5 bp | Average return per held day |", "|---|---|---|---|---|"]
    for n in ("A: hold the day before a holiday", "B: hold the two days before a holiday"):
        r = df[f"{n} (2 bp)"]
        a, u = R.split(r)
        h = R.split(df[f"{n} (5 bp)"])[1]
        held = r[r != 0]
        L.append(f"| {n} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {held.mean():+.2%} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "holiday_summary.md").write_text("\n".join(L) + "\n")
    df.to_csv(out / "holiday_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
