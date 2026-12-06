"""
Studies 24 and 25: two well-documented stock anomalies on daily data, on the 50 most traded stocks
(list from the prior year only, as Study 14).

Study 24, event drift. Big news (earnings above all) moves a stock on heavy volume, and the move tends
to keep going for weeks (post-earnings-announcement drift, Bernard and Thomas 1989; Chan 2003). No
earnings calendar is needed: an event is a day whose return is more than 3 times the stock's normal
daily move (60-day standard deviation, up to the day before) on more than 3 times its 60-day average
volume.
  Trade     at the close of the NEXT day, in the direction of the event day's move (up: buy, down: short).
  A  hold 20 trading days        B  hold 5 trading days                                  (2 trials)
  Each open position gets equal weight; the book is flat when nothing is open.
Study 25, 52-week high (George and Hwang 2004). Stocks near their 52-week high keep outperforming those
far from it. Every 21 trading days, rank by close / highest close of the past 252 days (up to day t);
at the close of t+1 buy the 10 nearest their high, short the 10 farthest, hold 21 days.  (1 trial: C)
Costs: 5 bp (0.05%) per side realistic, 10 bp harsh. Split-adjusted closes for signals.

  python research_events.py                      # on GitHub; writes results/events_*
  python research_events.py --csv-dir DIR        # offline: DIR/<SYMBOL>.csv daily bars; writes to /tmp
  then: python research_score.py study24-25-events results/events_daily_returns.csv --only "(5 bp)" --harsh "(10 bp)"
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
from research_liquid import POOL
from research_reversal import FIRST_YEAR, load, members_by_year

ROOT = Path(__file__).parent
COSTS = {"5 bp": 5.0, "10 bp": 10.0}


def event_drift(px: pd.DataFrame, vol: pd.DataFrame, members: dict, hold: int, bps: float) -> pd.Series:
    ret = px.pct_change(fill_method=None)
    sd = ret.rolling(60, min_periods=40).std().shift(1)
    av = vol.rolling(60, min_periods=40).mean().shift(1)
    event = (ret.abs() > 3 * sd) & (vol > 3 * av)
    days = list(px.index)
    pos = {}                                   # day index -> list of (symbol, direction)
    for i in range(1, len(days) - 2):
        d = days[i]
        for s in members.get(d.year, []):
            if s in event.columns and bool(event.at[d, s]) and np.isfinite(ret.at[d, s]):
                start = i + 1                  # enter at the close of the next day
                for j in range(start + 1, min(start + 1 + hold, len(days))):
                    pos.setdefault(j, []).append((s, np.sign(ret.at[d, s]), j == start + 1, j == start + hold))
    out = {}
    for j, items in pos.items():
        r = []
        for s, sgn, first, last in items:
            x = ret.iat[j, px.columns.get_loc(s)]
            if np.isfinite(x):
                r.append(sgn * x - (bps / 1e4 if first else 0) - (bps / 1e4 if last else 0))
        if r:
            out[days[j]] = float(np.mean(r))
    s = pd.Series(out).reindex(days, fill_value=0.0)
    return s[[d.year >= FIRST_YEAR for d in s.index]]


def high52(px: pd.DataFrame, members: dict, bps: float, n=10, hold=21) -> pd.Series:
    ret = px.pct_change(fill_method=None).fillna(0.0)
    hi = px.rolling(252, min_periods=200).max()
    days = px.index
    w = pd.DataFrame(0.0, index=days, columns=px.columns)
    cost = pd.Series(0.0, index=days)
    prev = pd.Series(0.0, index=px.columns)
    for i in range(252, len(days) - 1, hold):
        t = days[i]
        names = [s for s in members.get(t.year, []) if np.isfinite(px.at[t, s]) and np.isfinite(hi.at[t, s])]
        if len(names) < 2 * n:
            continue
        score = (px.loc[t, names] / hi.loc[t, names]).sort_values()
        new = pd.Series(0.0, index=px.columns)
        new[score.index[-n:]] += 1.0 / n
        new[score.index[:n]] -= 1.0 / n
        trade = i + 1
        w.iloc[trade + 1:min(trade + 1 + hold, len(days))] = new.values
        cost.iloc[trade] += (new - prev).abs().sum() * bps / 1e4
        prev = new
    s = (w * ret).sum(axis=1) - cost
    return s[[d.year >= FIRST_YEAR for d in s.index]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/events_offline") if args.csv_dir else ROOT / "results"
    pool = sorted(p.stem for p in Path(args.csv_dir).glob("*.csv")) if args.csv_dir else POOL
    px, dollar = load(pool, args.csv_dir)
    shares = dollar / px                       # volume in shares (split-adjusted price; only ratios matter)
    members = members_by_year(dollar)
    cols = {}
    for c, b in COSTS.items():
        cols[f"24 A: event drift, hold 20 days ({c})"] = event_drift(px, shares, members, 20, b)
        cols[f"24 B: event drift, hold 5 days ({c})"] = event_drift(px, shares, members, 5, b)
        cols[f"25 C: 52-week high, top vs bottom 10 ({c})"] = high52(px, members, b)
    df = pd.DataFrame(cols)
    names = ["24 A: event drift, hold 20 days", "24 B: event drift, hold 5 days", "25 C: 52-week high, top vs bottom 10"]
    L = ["# Studies 24 and 25: event drift and 52-week highs on the 50 most traded stocks", "",
         f"List rebuilt each January from the prior year ({len(px.columns)} of {len(pool)} pool stocks had data). Costs per side: "
         f"5 bp realistic, 10 bp harsh. Split at {R.UNSEEN_FROM}. Rules fixed before the run (top of research_events.py).", "",
         "| Trial | Sharpe before May 2024 (5 bp) | Sharpe since (5 bp) | Since at 10 bp | Return per year since | Days with a position |",
         "|---|---|---|---|---|---|"]
    for n in names:
        r = df[f"{n} (5 bp)"]
        a, u = R.split(r)
        h = R.split(df[f"{n} (10 bp)"])[1]
        su = R.stats(u)
        L.append(f"| {n} | {R.stats(a).get('sharpe', np.nan):.2f} | {su.get('sharpe', np.nan):.2f} | {R.stats(h).get('sharpe', np.nan):.2f} | "
                 f"{su.get('cagr', np.nan):.1%} | {(r != 0).mean():.0%} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "events_summary.md").write_text("\n".join(L) + "\n")
    df.to_csv(out / "events_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
