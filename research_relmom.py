"""
Study 18: intraday relative momentum, the mirror image of Study 15. Study 15 bet that a gap opening
between two related ETFs during the day would close, and lost money on every pair in both halves:
the gaps kept widening. This study bets on the widening.

CAVEAT: this idea was chosen after seeing both halves of Study 15, so its unseen half is not truly
unseen. It counts as trials like any other, and even if it passes the usual gates it must ALSO pass on
data from 2026-12-06 on (paper or a later rerun) before it gets any seat.

Rules (written 2026-12-05, before the first run):
  Gap       as Study 15: g(m) = log(A_m / A_open) - log(B_m / B_open); s(m) = its standard deviation at
            that minute over the previous 14 days.
  Decide    every half hour 10:00 to 15:30: z = g / s.
            z > K: long A, short B (the leader keeps leading).  z < -K: short A, long B.
            Flat when z crosses back through 0, and at 15:55.
  Trials    K = 2 on the four pairs of Study 15 (A: QQQ/XLK  B: QQQ/SMH  C: SPY/QQQ  D: XLK/SMH),
            and K = 1 on the same pairs: 8 trials.
  Costs     $0.0045 a share plus 1 bp per leg per trade realistic, 3 bp harsh.

  python research_relmom.py                      # on GitHub; writes results/relmom_*
  python research_relmom.py --csv-dir DIR --pairs AAA/BBB    # offline; writes to /tmp
  then: python research_score.py study18-relmom results/relmom_daily_returns.csv --only "(1 bp)" --harsh "(3 bp)"
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
import strategy as S
from research_pairs import COSTS, DECIDE, FLAT, LOOKBACK, PAIRS, PER_SHARE, bars

THRESHOLDS = [2.0, 1.0]
ROOT = Path(__file__).parent


def relmom_returns(wa: pd.DataFrame, wb: pd.DataFrame, k: float, bps: float) -> pd.Series:
    days = wa.index.intersection(wb.index)
    a, b = wa.loc[days], wb.loc[days]
    g = np.log(a.div(a[1], axis=0)) - np.log(b.div(b[1], axis=0))
    s = g.rolling(LOOKBACK, min_periods=LOOKBACK).std().shift(1)      # previous days only
    pts = DECIDE + [FLAT]
    out = {}
    for d in days[LOOKBACK + 1:]:
        pos, ret = 0, 0.0
        for i, m in enumerate(pts):
            pa, pb = a.at[d, m], b.at[d, m]
            if i:
                pm = pts[i - 1]
                ret += pos * (pa / a.at[d, pm] - 1 - (pb / b.at[d, pm] - 1)) / 2
            if m == FLAT:
                new = 0
            else:
                sd = s.at[d, m]
                z = g.at[d, m] / sd if sd and np.isfinite(sd) and sd > 0 else 0.0
                if z > k:
                    new = 1
                elif z < -k:
                    new = -1
                elif pos * z <= 0:      # crossed back through zero
                    new = 0
                else:
                    new = pos
            if new != pos:
                ret -= abs(new - pos) * (bps / 1e4 + PER_SHARE / pa / 2 + PER_SHARE / pb / 2)
                pos = new
        out[d] = ret
    return pd.Series(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    ap.add_argument("--pairs")
    args = ap.parse_args()
    pairs = {chr(65 + i): tuple(p.split("/")) for i, p in enumerate(args.pairs.split(","))} if args.pairs else PAIRS
    out = Path("/tmp/relmom_offline") if args.csv_dir else ROOT / "results"
    wide = {sym: S.day_matrix(bars(sym, args.csv_dir)) for sym in sorted({s for p in pairs.values() for s in p})}
    cols = {}
    for key, (x, y) in pairs.items():
        for k in THRESHOLDS:
            for c, b in COSTS.items():
                cols[f"{key}: {x} vs {y}, K={k:g} ({c})"] = relmom_returns(wide[x], wide[y], k, b)
        print(f"{key}: {x}/{y} done", flush=True)
    df = pd.DataFrame(cols)
    df.index = pd.Index(df.index)
    L = ["# Study 18: intraday relative momentum (the mirror of Study 15)", "",
         "**Caveat:** chosen after seeing both halves of Study 15, so the 'since' column is not truly unseen. "
         "A pass here also needs a pass on data from 2026-12-06 on.", "",
         "When two related ETFs drift apart by more than K times the normal gap for that minute, buy the leader and short the "
         "laggard; flat when the gap crosses back through zero, and at 15:55. Costs: $0.0045/share plus 1 bp (realistic) or "
         f"3 bp (harsh) per leg per trade. Split at {R.UNSEEN_FROM}.", "",
         "| Pair, threshold | Sharpe before May 2024 (1 bp) | Sharpe since (1 bp) | Since at 3 bp | Days with a trade |", "|---|---|---|---|---|"]
    for key, (x, y) in pairs.items():
        for k in THRESHOLDS:
            r = df[f"{key}: {x} vs {y}, K={k:g} (1 bp)"].dropna()
            a, u = R.split(r)
            h = R.split(df[f"{key}: {x} vs {y}, K={k:g} (3 bp)"].dropna())[1]
            L.append(f"| {key}: {x} vs {y}, K={k:g} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                     f"{R.stats(h).get('sharpe', np.nan):.2f} | {(r != 0).mean():.0%} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "relmom_summary.md").write_text("\n".join(L) + "\n")
    df.to_csv(out / "relmom_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
