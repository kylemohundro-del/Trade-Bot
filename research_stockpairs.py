"""
Study 44: classic pairs trading on stocks (Gatev, Goetzmann and Rouwenhorst 2006). Two companies in the
same business usually move together; when the price ratio strays far from normal, bet on it coming
back. Daily data, holding days to weeks: a different horizon from Study 15's intraday ETF pairs.

Rules (written 2026-12-05, before the first run):
  Pairs     fixed in advance, same industry: KO/PEP, V/MA, JPM/BAC, XOM/CVX, GS/MS, MRK/PFE, T/VZ,
            WMT/COST, C/WFC, CAT/GE.                                                      (10 pairs)
  Spread    log(A / B); z = (spread - its 60-day average) / its 60-day standard deviation, both up to day t.
  Trade     at the close of t+1: if z > Z short A, buy B; if z < -Z buy A, short B. Exit when z crosses 0
            or after 20 trading days. Equal money in each open pair; flat when none are open.
  A  Z = 2.0      B  Z = 1.5                                                            (2 trials)
  Costs     3 bp per side per leg realistic, 6 bp harsh.

  python research_stockpairs.py                  # on GitHub; writes results/stockpairs_*
  python research_stockpairs.py --csv-dir DIR    # offline: DIR/<SYMBOL>.csv daily bars; writes to /tmp
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
from research_reversal import load

ROOT = Path(__file__).parent
PAIRS = [("KO", "PEP"), ("V", "MA"), ("JPM", "BAC"), ("XOM", "CVX"), ("GS", "MS"), ("MRK", "PFE"), ("T", "VZ"),
         ("WMT", "COST"), ("C", "WFC"), ("CAT", "GE")]
LOOKBACK, MAX_HOLD = 60, 20
COSTS = {"3 bp": 3.0, "6 bp": 6.0}


def pair_returns(a: pd.Series, b: pd.Series, z_in: float, bps: float) -> pd.Series:
    df = pd.concat([a, b], axis=1, keys=["a", "b"]).dropna()
    sp = np.log(df["a"] / df["b"])
    z = (sp - sp.rolling(LOOKBACK).mean()) / sp.rolling(LOOKBACK).std()
    ra, rb = df["a"].pct_change().fillna(0.0), df["b"].pct_change().fillna(0.0)
    days = list(df.index)
    pos, held, pending = 0, 0, None
    out = pd.Series(np.nan, index=days)          # NaN = no position that day
    for i in range(LOOKBACK, len(days)):
        if pos:
            out.iloc[i] = pos * (ra.iloc[i] - rb.iloc[i]) / 2
            held += 1
        if pending is not None:                  # decided yesterday, trade at today's close
            new = pending
            pending = None
            if new != pos:
                c = abs(new - pos) * 2 * bps / 1e4 / 2       # both legs, half the money each
                out.iloc[i] = (0.0 if np.isnan(out.iloc[i]) else out.iloc[i]) - c
                pos, held = new, 0
        zi = z.iloc[i]
        if not np.isfinite(zi):
            continue
        if pos == 0:
            if zi > z_in:
                pending = -1
            elif zi < -z_in:
                pending = 1
        elif (pos > 0 and zi >= 0) or (pos < 0 and zi <= 0) or held >= MAX_HOLD:
            pending = 0
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/stockpairs_offline") if args.csv_dir else ROOT / "results"
    pairs = PAIRS
    if args.csv_dir:
        syms = sorted(p.stem for p in Path(args.csv_dir).glob("*.csv"))
        pairs = list(zip(syms[0::2], syms[1::2]))
    px, _ = load(sorted({s for p in pairs for s in p}), args.csv_dir)
    cols = {}
    for name, z_in in (("A: enter at 2.0", 2.0), ("B: enter at 1.5", 1.5)):
        for c, b in COSTS.items():
            per = pd.DataFrame({f"{x}/{y}": pair_returns(px[x], px[y], z_in, b) for x, y in pairs if x in px and y in px})
            cols[f"{name} ({c})"] = per.mean(axis=1, skipna=True).fillna(0.0)   # equal money in each open pair
    df = pd.DataFrame(cols)
    df = df[[d.year >= 2016 for d in df.index]]
    L = ["# Study 44: pairs trading on stocks (daily)", "",
         f"Pairs: {', '.join(f'{x}/{y}' for x, y in pairs)}. Bet on a pair's price ratio returning to its 60-day average when it "
         "strays past the entry level; exit at the average or after 20 days. Costs per side per leg: 3 bp realistic, 6 bp harsh. "
         f"Split at {R.UNSEEN_FROM}. Rules fixed before the run (top of research_stockpairs.py).", "",
         "| Trial | Sharpe before May 2024 (3 bp) | Sharpe since (3 bp) | Since at 6 bp | Return per year since | Days with a position |",
         "|---|---|---|---|---|---|"]
    for n in ("A: enter at 2.0", "B: enter at 1.5"):
        r = df[f"{n} (3 bp)"]
        a, u = R.split(r)
        h = R.split(df[f"{n} (6 bp)"])[1]
        L.append(f"| {n} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | {R.stats(h).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(u).get('cagr', np.nan):.1%} | {(r != 0).mean():.0%} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "stockpairs_summary.md").write_text("\n".join(L) + "\n")
    df.to_csv(out / "stockpairs_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
