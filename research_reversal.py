"""
Study 14: short-term reversal on large US stocks. Last week's (or month's) biggest losers tend to bounce
and the biggest winners tend to give some back (Jegadeesh 1990; Lehmann 1990; Nagel 2012). A different
kind of edge from the bot's intraday momentum, so it could add to it rather than repeat it.

Rules (written 2026-12-05, before the first run):
  Universe  each January, the 50 most traded stocks (dollar volume, prior calendar year only) of the
            pool in research_liquid.POOL. No hindsight about which companies grew.
  Signal    every 5 trading days, rank the 50 by their return over the lookback, using split-adjusted
            closes up to day t. Trade at the close of day t+1 (one day skipped, so the signal never uses
            the price it trades at), hold 5 trading days.
  Trials    A  1-week lookback, long the 10 biggest losers, short the 10 biggest winners
            B  1-week lookback, long the 10 biggest losers, short all 50 equally (a market hedge)
            C  1-month (21-day) lookback, long the 10 biggest losers, short the 10 biggest winners
            Equal weight, one unit long and one unit short.
  Costs     5 bp (0.05%) of traded value per side, realistic for large stocks plus short borrow.
            Harsh: 10 bp.
  Gate      research_score.py at 5 bp: luck-adjusted score above 0.95 on the pick half (before
            2024-05-01), Sharpe >= 1.0 since, above 0 since at 10 bp. Counts as 3 trials.

Study 35 (written 2026-12-05, before its first run): the same three trials, unchanged, on 25 large
ETFs instead of stocks (--universe etfs): SPY QQQ IWM DIA XLK XLF XLE XLY XLV XLI XLP XLU XLB SMH
EEM EFA GLD TLT IEF HYG LQD USO VNQ EWJ FXI, top/bottom 5, every fund that has data (no yearly
ranking). Costs 2 bp per side realistic, 5 bp harsh (ETFs trade tighter than stocks). 3 trials.

  python research_reversal.py [--universe etfs]  # on GitHub (Alpaca keys); writes results/reversal_* (etfs: reversal_etfs_*)
  python research_reversal.py --csv-dir DIR      # offline: DIR/<SYMBOL>.csv daily bars; writes to /tmp
  then: python research_score.py study14-reversal results/reversal_daily_returns.csv --only "(5 bp)" --harsh "(10 bp)"
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
from research_liquid import POOL

FIRST_YEAR = 2017
UNIVERSE_N, LEG_N, HOLD, SKIP = 50, 10, 5, 1
TRIALS = {"A: 1-week, losers vs winners": (5, "winners"),
          "B: 1-week, losers vs all 50": (5, "all"),
          "C: 1-month, losers vs winners": (21, "winners")}
COSTS = {"5 bp": 5.0, "10 bp": 10.0}
ROOT = Path(__file__).parent


def load(pool, csv_dir):
    closes, dollar = {}, {}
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
        closes[sym] = d["adj_close"]
        dollar[sym] = d["close"] * d["volume"]
    return pd.DataFrame(closes).sort_index(), pd.DataFrame(dollar).sort_index()


def members_by_year(dollar: pd.DataFrame) -> dict[int, list[str]]:
    yr = pd.Index([d.year for d in dollar.index])
    counts = dollar.notna().groupby(yr).sum()
    total = dollar.groupby(yr).sum().where(counts >= 120)
    return {y + 1: list(total.loc[y].dropna().sort_values(ascending=False).index[:UNIVERSE_N]) for y in total.index}


def backtest(px: pd.DataFrame, members: dict[int, list[str]], lookback: int, short: str, bps: float) -> pd.Series:
    ret = px.pct_change(fill_method=None)
    days = px.index
    w = pd.DataFrame(0.0, index=days, columns=px.columns)    # weights held DURING each day (earned on that day's return)
    prev = pd.Series(0.0, index=px.columns)
    cost = pd.Series(0.0, index=days)
    start = lookback + 1
    for i in range(start, len(days) - SKIP, HOLD):
        t, trade = days[i], i + SKIP
        names = [s for s in members.get(t.year, []) if pd.notna(px.at[t, s]) and pd.notna(px[s].iloc[i - lookback])]
        if len(names) < 2 * LEG_N:
            continue
        past = (px.loc[t, names] / px[names].iloc[i - lookback] - 1).sort_values()
        new = pd.Series(0.0, index=px.columns)
        new[past.index[:LEG_N]] += 1.0 / LEG_N
        shorts = past.index[-LEG_N:] if short == "winners" else past.index
        new[shorts] -= 1.0 / len(shorts)
        end = min(trade + HOLD, len(days))
        w.iloc[trade + 1:end + 1 if end < len(days) else end] = new.values   # position taken at day `trade`'s close
        cost.iloc[trade] += (new - prev).abs().sum() * bps / 1e4
        prev = new
    daily = (w * ret.fillna(0.0)).sum(axis=1) - cost
    first = next((d for d in days if d.year >= FIRST_YEAR), days[0])
    return daily[daily.index >= first]


ETFS = ("SPY QQQ IWM DIA XLK XLF XLE XLY XLV XLI XLP XLU XLB SMH EEM EFA GLD TLT IEF HYG LQD USO VNQ EWJ FXI").split()


def main():
    global LEG_N, COSTS
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    ap.add_argument("--universe", default="stocks", choices=["stocks", "etfs"])
    args = ap.parse_args()
    offline = bool(args.csv_dir)
    etfs = args.universe == "etfs"
    fname = "reversal_etfs" if etfs else "reversal"
    out = Path(f"/tmp/{fname}_offline") if offline else ROOT / "results"
    pool = sorted(p.stem for p in Path(args.csv_dir).glob("*.csv")) if offline else (ETFS if etfs else POOL)
    px, dollar = load(pool, args.csv_dir)
    if etfs:
        LEG_N, COSTS = 5, {"5 bp": 2.0, "10 bp": 5.0}     # labels kept so the scoring command stays the same
        members = {y: list(px.columns) for y in range(2010, 2031)}
    else:
        members = members_by_year(dollar)
    cols = {f"{name} ({c})": backtest(px, members, lb, sh, b) for name, (lb, sh) in TRIALS.items() for c, b in COSTS.items()}
    df = pd.DataFrame(cols)
    L = ["# Study 14: short-term reversal on the 50 most traded stocks", "",
         f"Each January: the {UNIVERSE_N} most traded stocks of the prior year ({len(px.columns)} of {len(pool)} pool stocks had data). "
         f"Every {HOLD} trading days: buy the {LEG_N} biggest losers over the lookback, short the {LEG_N} biggest winners "
         "(or all 50 for B), trade one day after the signal, hold a week. Costs per side: 5 bp realistic, 10 bp harsh. "
         f"Unseen period starts {R.UNSEEN_FROM}. Rules fixed before the run (top of research_reversal.py).", "",
         "| Trial | Sharpe before May 2024 (5 bp) | Sharpe since (5 bp) | Since at 10 bp | Return per year since | Worst drop since |",
         "|---|---|---|---|---|---|"]
    for name in TRIALS:
        a, u = R.split(df[f"{name} (5 bp)"])
        su, sa = R.stats(u), R.stats(a)
        h = R.stats(R.split(df[f"{name} (10 bp)"])[1])
        L.append(f"| {name} | {sa.get('sharpe', np.nan):.2f} | {su.get('sharpe', np.nan):.2f} | {h.get('sharpe', np.nan):.2f} | "
                 f"{su.get('cagr', np.nan):.1%} | {su.get('mdd', np.nan):.0%} |")
    yr = np.array([d.year for d in df.index])
    L += ["", "## Sharpe by year (5 bp)", "", "| Year | " + " | ".join(n.split(":")[0] for n in TRIALS) + " |", "|---|" + "---|" * len(TRIALS)]
    for y in sorted(set(yr)):
        L.append(f"| {y} | " + " | ".join(f"{R.stats(df[f'{n} (5 bp)'][yr == y]).get('sharpe', np.nan):.2f}" for n in TRIALS) + " |")
    out.mkdir(parents=True, exist_ok=True)
    if etfs:
        L[0] = "# Study 35: short-term reversal on 25 large ETFs"
        L[2] = (f"{len(px.columns)} of {len(pool)} ETFs had data. Every {HOLD} trading days: buy the {LEG_N} biggest losers over the "
                f"lookback, short the {LEG_N} biggest winners (or all funds for B), trade one day after the signal, hold a week. "
                f"Costs per side: 2 bp realistic, 5 bp harsh. Unseen period starts {R.UNSEEN_FROM}. Rules fixed before the run.")
        L.insert(1, "\nNote: on this universe the column labelled 5 bp is charged 2 bp per side and the one labelled 10 bp is charged 5 bp.")
    (out / f"{fname}_summary.md").write_text("\n".join(L) + "\n")
    df.to_csv(out / f"{fname}_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
