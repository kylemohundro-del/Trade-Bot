"""
Study 19: cross-sectional intraday sector momentum. Money rotates between sectors during the day; the
sectors leading in the morning may keep leading into the close. The bot's signal looks at one fund at
a time; this compares funds with each other and is market neutral, so it should not move with it.

Rules (written 2026-12-05, before the first run):
  Universe  the 11 SPDR sector funds: XLK XLF XLE XLY XLV XLI XLP XLU XLB XLRE XLC (a fund joins once it
            has 30 days of history; XLC starts mid-2018, XLRE late 2015).
  Rank      at the decision minute, by return since the open (A, B) or since the previous close (C, D),
            split-adjusted prices up to that minute only.
  Trade     buy the 3 leaders, short the 3 laggards, equal dollars, at the decision minute's price;
            everything flat at 15:55.
  Trials    A: since open, decide 10:00   B: since open, decide 12:00
            C: since prior close, 10:00   D: since prior close, 12:00                   (4 trials)
  Costs     $0.0045 a share plus 1 bp per side realistic, 3 bp harsh.

  python research_sectors.py                     # on GitHub; writes results/sectors_*
  python research_sectors.py --csv-dir DIR       # offline: DIR/<SYMBOL>.csv minute bars; writes to /tmp
  then: python research_score.py study19-sectors results/sectors_daily_returns.csv --only "(1 bp)" --harsh "(3 bp)"
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
import strategy as S
from research_pairs import PER_SHARE, bars

SECTORS = ["XLK", "XLF", "XLE", "XLY", "XLV", "XLI", "XLP", "XLU", "XLB", "XLRE", "XLC"]
TRIALS = {"A: since open, 10:00": ("open", 30), "B: since open, 12:00": ("open", 150),
          "C: since prior close, 10:00": ("close", 30), "D: since prior close, 12:00": ("close", 150)}
N_LEG = 3
FLAT = S.FLAT_MINUTE
COSTS = {"1 bp": 1.0, "3 bp": 3.0}
ROOT = Path(__file__).parent


def run(wide: dict[str, pd.DataFrame], base: str, m: int, bps: float) -> pd.Series:
    days = sorted(set().union(*[w.index for w in wide.values()]))
    out = {}
    prev_close = {s: w[390].shift(1) for s, w in wide.items()}
    for d in days:
        score, entry, exit_ = {}, {}, {}
        for s, w in wide.items():
            if d not in w.index or w.index.get_loc(d) < 30:
                continue
            ref = w.at[d, 1] if base == "open" else prev_close[s].get(d, np.nan)
            pm, pf = w.at[d, m], w.at[d, FLAT]
            if np.isfinite(ref) and np.isfinite(pm) and np.isfinite(pf) and ref > 0:
                score[s], entry[s], exit_[s] = pm / ref - 1, pm, pf
        if len(score) < 2 * N_LEG:
            continue
        ranked = sorted(score, key=score.get)
        longs, shorts = ranked[-N_LEG:], ranked[:N_LEG]
        r = np.mean([exit_[s] / entry[s] - 1 for s in longs]) - np.mean([exit_[s] / entry[s] - 1 for s in shorts])
        per_side = bps / 1e4 + np.mean([PER_SHARE / entry[s] for s in longs + shorts])
        out[d] = r / 2 - 2 * per_side      # $0.50 long + $0.50 short per $1; in and out of both legs
    return pd.Series(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/sectors_offline") if args.csv_dir else ROOT / "results"
    syms = sorted(p.stem for p in Path(args.csv_dir).glob("*.csv")) if args.csv_dir else SECTORS
    wide = {}
    for s in syms:
        try:
            wide[s] = S.day_matrix(bars(s, args.csv_dir))
            print(f"{s}: {len(wide[s])} days", flush=True)
        except Exception as e:
            print(f"{s}: skipped ({type(e).__name__}: {str(e)[:80]})", flush=True)
    cols = {f"{name} ({c})": run(wide, base, m, b) for name, (base, m) in TRIALS.items() for c, b in COSTS.items()}
    df = pd.DataFrame(cols)
    df.index = pd.Index(df.index)
    L = ["# Study 19: intraday sector momentum", "",
         f"Buy the {N_LEG} strongest of {len(wide)} sector funds, short the {N_LEG} weakest, at the decision time; flat at 15:55. "
         "Costs: $0.0045/share plus 1 bp (realistic) or 3 bp (harsh) per side. "
         f"Split at {R.UNSEEN_FROM}. Rules fixed before the run (top of research_sectors.py).", "",
         "| Trial | Sharpe before May 2024 (1 bp) | Sharpe since (1 bp) | Since at 3 bp | Return per year since |", "|---|---|---|---|---|"]
    for name in TRIALS:
        a, u = R.split(df[f"{name} (1 bp)"].dropna())
        h = R.split(df[f"{name} (3 bp)"].dropna())[1]
        su = R.stats(u)
        L.append(f"| {name} | {R.stats(a).get('sharpe', np.nan):.2f} | {su.get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {su.get('cagr', np.nan):.1%} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "sectors_summary.md").write_text("\n".join(L) + "\n")
    df.to_csv(out / "sectors_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
