"""
Study 43: overnight and intraday persistence across large stocks (Lou, Polk and Skouras 2019, "A Tug
of War: Overnight Versus Intraday Expected Returns"). Stocks whose recent returns came overnight keep
earning overnight; the same holds within the trading day. This trades the hours the bot never holds.

Rules (written 2026-12-05, before the first run):
  Universe  each January, the 50 most traded stocks of the prior year (as Studies 14, 24, 41).
  A  overnight, 20 days: at each close, rank by the average overnight return (open / previous close)
     of the last 20 days including today's open; buy the top 10 and short the bottom 10 at the close,
     exit at the next open
  B  the same with a 60-day average
  C  intraday, 20 days: at each open, rank by the average intraday return (close / open) of the last
     20 days up to yesterday; buy the top 10, short the bottom 10 at the open, exit at the close (3 trials)
  Costs     every position is opened and closed each day in the opening or closing auction: 2 bp per side
            realistic, 5 bp harsh. Split-adjusted prices.

  python research_overnight.py                   # on GitHub; writes results/overnight_*
  python research_overnight.py --csv-dir DIR     # offline: DIR/<SYMBOL>.csv with open, close, volume, adj_open, adj_close
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
from research_liquid import POOL
from research_reversal import FIRST_YEAR, members_by_year

ROOT = Path(__file__).parent
N = 10
COSTS = {"2 bp": 2.0, "5 bp": 5.0}


def load(pool, csv_dir):
    o, c, dollar = {}, {}, {}
    for sym in pool:
        try:
            if csv_dir:
                d = pd.read_csv(Path(csv_dir) / f"{sym}.csv", index_col=0, parse_dates=True)
                d.index = pd.Index(d.index.date)
            else:
                from data import daily_bars
                d = daily_bars(sym, FIRST_YEAR - 1)
        except Exception as e:
            print(f"{sym}: skipped ({type(e).__name__})", flush=True)
            continue
        if d.empty:
            continue
        o[sym], c[sym], dollar[sym] = d["adj_open"], d["adj_close"], d["close"] * d["volume"]
    return pd.DataFrame(o).sort_index(), pd.DataFrame(c).sort_index(), pd.DataFrame(dollar).sort_index()


def run(op, cl, members, mode: str, lookback: int, bps: float) -> pd.Series:
    on = op / cl.shift(1) - 1            # overnight return realised at today's open
    intra = cl / op - 1                  # today's open to close
    out = {}
    days = list(cl.index)
    for i in range(lookback + 1, len(days) - 1):
        d = days[i]
        names = [s for s in members.get(d.year, []) if s in cl.columns]
        if mode == "overnight":
            score = on[names].iloc[i - lookback + 1:i + 1].mean()       # includes today's open, known at the close
            fwd = on[names].iloc[i + 1]                                  # close today -> open tomorrow
            when = days[i + 1]
        else:
            score = intra[names].iloc[i - lookback:i].mean()             # up to yesterday, known at today's open
            fwd = intra[names].iloc[i]
            when = d
        ok = score.dropna().index.intersection(fwd.dropna().index)
        if len(ok) < 2 * N:
            continue
        s = score[ok].sort_values()
        r = fwd[s.index[-N:]].mean() - fwd[s.index[:N]].mean()
        out[when] = r / 2 - 2 * bps / 1e4        # $0.50 long + $0.50 short per $1; in and out each day
    r = pd.Series(out)
    return r[[x.year >= FIRST_YEAR for x in r.index]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/overnight_offline") if args.csv_dir else ROOT / "results"
    pool = sorted(p.stem for p in Path(args.csv_dir).glob("*.csv")) if args.csv_dir else POOL
    op, cl, dollar = load(pool, args.csv_dir)
    members = members_by_year(dollar)
    trials = {"A: overnight, 20 days": ("overnight", 20), "B: overnight, 60 days": ("overnight", 60), "C: intraday, 20 days": ("intraday", 20)}
    cols = {f"{n} ({c})": run(op, cl, members, m, lb, b) for n, (m, lb) in trials.items() for c, b in COSTS.items()}
    df = pd.DataFrame(cols).sort_index().fillna(0.0)
    L = ["# Study 43: overnight and intraday persistence on the 50 most traded stocks", "",
         f"{len(cl.columns)} of {len(pool)} pool stocks had data. Long the 10 with the best recent overnight (or intraday) returns, "
         "short the 10 worst, over the matching hours only. Costs per side: 2 bp realistic, 5 bp harsh, paid twice a day. "
         f"Split at {R.UNSEEN_FROM}. Rules fixed before the run (top of research_overnight.py).", "",
         "| Trial | Sharpe before May 2024 (2 bp) | Sharpe since (2 bp) | Since at 5 bp | Return per year since | Same, before costs (since) |",
         "|---|---|---|---|---|---|"]
    for n in trials:
        r = df[f"{n} (2 bp)"]
        a, u = R.split(r)
        h = R.split(df[f"{n} (5 bp)"])[1]
        gross = u + 4e-4
        L.append(f"| {n} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | {R.stats(h).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(u).get('cagr', np.nan):.1%} | {R.stats(gross).get('sharpe', np.nan):.2f} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "overnight_summary.md").write_text("\n".join(L) + "\n")
    df.to_csv(out / "overnight_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
