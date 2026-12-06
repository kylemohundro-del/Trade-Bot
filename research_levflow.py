"""
Study 40: leveraged-ETF rebalancing flow. Leveraged ETFs (TQQQ, SQQQ, SPXL...) must buy after up days
and sell after down days near the close to reset their leverage, and that flow is largest on big-move
days (Cheng and Madhavan 2009; Shum et al. 2016). Study 1's last-30-minute momentum traded every day
and died after 2024; this tests it only on the days the flow should matter.

Rules (written 2026-12-05, before the first run):
  Signal    at 15:30, the return from yesterday's close to 15:30 (split-adjusted).
  Trade     if |return| > T, buy (up day) or short (down day) at the 15:30 price, exit at 15:55 (the
            bot's close-out minute; the last 5 minutes are not traded).
  Trials    A: SPY, T = 1%   B: QQQ, T = 1%   C: SPY, T = 2%   D: QQQ, T = 2%            (4 trials)
  Costs     $0.0045 a share plus 1 bp per side realistic, 3 bp harsh.

  python research_levflow.py                     # on GitHub; writes results/levflow_*
  python research_levflow.py --csv-dir DIR       # offline: DIR/SPY.csv, QQQ.csv minute bars; writes to /tmp
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
import strategy as S
from research_pairs import PER_SHARE, bars

ROOT = Path(__file__).parent
COSTS = {"1 bp": 1.0, "3 bp": 3.0}
TRIALS = {"A: SPY, moves over 1%": ("SPY", 0.01), "B: QQQ, moves over 1%": ("QQQ", 0.01),
          "C: SPY, moves over 2%": ("SPY", 0.02), "D: QQQ, moves over 2%": ("QQQ", 0.02)}


def run(wide: pd.DataFrame, t: float, bps: float) -> pd.Series:
    prev = wide[390].shift(1)
    move = wide[360] / prev - 1
    sig = np.sign(move).where(move.abs() > t, 0.0)
    r = sig * (wide[S.FLAT_MINUTE] / wide[360] - 1) - (sig != 0) * 2 * (bps / 1e4 + PER_SHARE / wide[360])
    return r.dropna()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/levflow_offline") if args.csv_dir else ROOT / "results"
    wide = {s: S.day_matrix(bars(s, args.csv_dir)) for s in ("SPY", "QQQ")}
    cols = {f"{n} ({c})": run(wide[s], t, b) for n, (s, t) in TRIALS.items() for c, b in COSTS.items()}
    df = pd.DataFrame(cols)
    df.index = pd.Index(df.index)
    L = ["# Study 40: leveraged-ETF rebalancing flow on big-move days", "",
         "At 15:30, if the day's move from yesterday's close passes the threshold, trade in its direction until 15:55. "
         f"Costs: $0.0045/share plus 1 bp (realistic) or 3 bp (harsh) per side. Split at {R.UNSEEN_FROM}. Sharpe is over all days "
         "(no-trade days count as zero). Rules fixed before the run (top of research_levflow.py).", "",
         "| Trial | Sharpe before May 2024 (1 bp) | Sharpe since (1 bp) | Since at 3 bp | Days traded |", "|---|---|---|---|---|"]
    for n in TRIALS:
        r = df[f"{n} (1 bp)"].dropna()
        a, u = R.split(r)
        h = R.split(df[f"{n} (3 bp)"].dropna())[1]
        L.append(f"| {n} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {(r != 0).mean():.0%} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "levflow_summary.md").write_text("\n".join(L) + "\n")
    df.to_csv(out / "levflow_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
