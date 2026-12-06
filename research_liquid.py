"""
Study 10: does intraday momentum work on heavily traded single stocks when the list is picked
WITHOUT hindsight?

Why: Study 9 ran the bot's momentum rule on today's ten largest stocks. TSLA cleared both bars and
NFLX came close, but that list was chosen knowing which companies became giants, and the stocks where
it worked best were the most volatile ones. Here the list is rebuilt every January from the prior
year's data only, and the idea "momentum lives where attention and speculation are highest" is
tested directly.

Rules (written 2026-12-05, before the first run):
  Pool      POOL below: about 80 stocks that were heavily traded at some point since 2015, winners
            and losers alike. Names that no longer trade cannot be downloaded and are left out.
  Each Jan  rank the pool by the prior calendar year's dollar volume and keep the 30 most traded.
            Within those 30, rank by the prior year's daily volatility.
  Trials    A  the 10 most volatile of the 30 most traded   (the hypothesis)
            B  the 5 most volatile of the 30 most traded    (the hypothesis, concentrated)
            C  the 10 most traded, whatever their volatility (the plain "biggest names" baseline)
            Each list is traded for that calendar year with the bot's momentum rule, unchanged
            (noise band + VWAP, band multiplier 1.0, exit 15:55, volatility-sized up to 4x), equal
            money in every name, from 2017 to today.
  Costs     $0.0045 per share plus slippage in basis points (bp, 0.01%) of the trade's value on
            every buy and sell. Realistic for volatile single stocks: +2 bp (about a 4 bp quoted
            spread). Harsh: +5 bp. +0 and +1 bp are shown for comparison with Study 9.
  Gate      At +2 bp: luck-adjusted score above 0.95 on the pick half (before 2024-05-01) against
            every trial on record (research_score.py), then Sharpe >= 1.0 on the unseen half, and
            still above 0 on the unseen half at +5 bp.
  Counts as 3 trials. Single names are listed for information only: picking one from that table
  would repeat the hindsight mistake this study exists to avoid.

  python research_liquid.py                      # on GitHub (needs Alpaca keys); writes results/liquid_*
  python research_liquid.py --csv-dir DIR        # offline: DIR/<SYMBOL>.csv minute bars; writes to /tmp
  then: python research_score.py study10-liquid-stocks results/liquid_daily_returns.csv --only "(+2 bp)"
"""
from __future__ import annotations

import argparse
import time
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
import signals
import strategy as S
from backtest import run_shares

POOL = ("AAPL MSFT AMZN GOOGL META NVDA TSLA NFLX AMD AVGO INTC CSCO MU QCOM ORCL CRM ADBE PYPL XYZ SHOP UBER SNAP "
        "ROKU ZM PLTR COIN HOOD SMCI MSTR SNOW ABNB RBLX BABA BIDU JD NIO PDD BAC JPM C WFC GS MS V MA BRK.B XOM CVX "
        "BA GE CAT JNJ PFE MRK UNH GILD ABBV LLY MRNA AMGN BMY DIS HD WMT COST NKE SBUX MCD CMG PG KO T VZ CMCSA "
        "GME AMC RIVN LCID").split()
FIRST_YEAR = 2017          # first year traded (its list comes from 2016)
LIQUID_N = 30
MIN_DAYS = 120             # trading days a stock needs in the ranking year
TRIALS = {                 # name: (how the 30 most traded are ranked, how many are kept)
    "A: 10 most volatile of the 30 most traded": ("vol", 10),
    "B: 5 most volatile of the 30 most traded": ("vol", 5),
    "C: 10 most traded": ("dollar", 10),
}
SLIPS = [0.0, 1.0, 2.0, 5.0]
REALISTIC, HARSH = 2.0, 5.0
TIME_BUDGET_MIN = 280      # stop starting new downloads after this, so the job ends cleanly and keeps its cache
ROOT = Path(__file__).parent


def daily(sym: str, csv_dir: str | None) -> pd.DataFrame:
    """Daily close and volume as traded, plus the split-adjusted close."""
    if csv_dir:
        b = minute_csv(sym, csv_dir)
        g = b.groupby(b.index.date)
        return pd.DataFrame({"close": g["close"].last(), "volume": g["volume"].sum(), "adj_close": g["close"].last()})
    from data import daily_bars
    return daily_bars(sym, FIRST_YEAR - 1)


def minute_csv(sym: str, csv_dir: str) -> pd.DataFrame:
    b = pd.read_csv(Path(csv_dir) / f"{sym}.csv", index_col="timestamp")
    b.index = pd.to_datetime(b.index, utc=True).tz_convert("America/New_York")
    return b


def yearly_stats(pool: list[str], csv_dir: str | None) -> tuple[pd.DataFrame, pd.DataFrame, list[str]]:
    """(dollar volume, daily volatility), each year x symbol; a year counts only with MIN_DAYS of trading."""
    dollar, vol, notes = {}, {}, []
    for sym in pool:
        try:
            d = daily(sym, csv_dir)
        except Exception as e:
            notes.append(f"{sym}: no daily data ({type(e).__name__}: {str(e)[:80]})")
            continue
        if d.empty:
            notes.append(f"{sym}: no daily data")
            continue
        yr = pd.Index([x.year for x in d.index])
        full = d["close"].groupby(yr).count().loc[lambda n: n >= MIN_DAYS].index
        dollar[sym] = (d["close"] * d["volume"]).groupby(yr).sum().reindex(full)
        vol[sym] = np.log(d["adj_close"]).diff().groupby(yr).std().reindex(full)
    return pd.DataFrame(dollar), pd.DataFrame(vol), notes


def universes(dollar: pd.DataFrame, vol: pd.DataFrame, years: list[int]) -> dict[int, dict[str, list[str]]]:
    """year -> trial -> the names traded that year, chosen from the year before only."""
    out = {}
    for y in years:
        if y - 1 not in dollar.index:
            continue
        liquid = list(dollar.loc[y - 1].dropna().sort_values(ascending=False).index[:LIQUID_N])
        by_vol = list(vol.loc[y - 1, liquid].sort_values(ascending=False).index)
        out[y] = {name: (by_vol if how == "vol" else liquid)[:n] for name, (how, n) in TRIALS.items()}
    return out


def sleeve(sym: str, years: list[int], csv_dir: str | None) -> dict[float, pd.Series]:
    """The momentum rule on one stock at each cost level: date -> daily return on the money in that name."""
    if csv_dir:
        bars = minute_csv(sym, csv_dir)
    else:
        from data import load_history
        bars = load_history(sym, max(min(years) - 1, FIRST_YEAR - 1), end_year=max(years))
    factor = bars.attrs.get("split_factors")
    sig, _, _ = signals.simulate(bars, 1.0, S.FLAT_MINUTE)
    out = {}
    for bps in SLIPS:
        r = run_shares(sig, share_factor=factor, slip_bps=bps)["ret"]
        r.index = pd.Index(r.index)
        out[bps] = r
    return out


def portfolio(rets: dict[str, pd.Series], members: dict[int, list[str]], days: pd.Index) -> pd.Series:
    """Equal money in every listed name that has data that day."""
    df = pd.DataFrame(rets).reindex(days)
    yr = np.array([d.year for d in days])
    out = pd.Series(0.0, index=days)
    for y, names in members.items():
        cols = [n for n in names if n in df.columns]
        if cols and (yr == y).any():
            out[yr == y] = df.loc[yr == y, cols].mean(axis=1, skipna=True).fillna(0.0).values
    return out


def sharpe(r: pd.Series) -> float:
    return R.stats(r).get("sharpe", float("nan"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    t0 = time.time()
    offline = bool(args.csv_dir)
    out_dir = Path("/tmp/liquid_offline") if offline else ROOT / "results"
    pool = sorted(p.stem for p in Path(args.csv_dir).glob("*.csv")) if offline else POOL

    dollar, vol, notes = yearly_stats(pool, args.csv_dir)
    first = max(FIRST_YEAR, int(dollar.index.min()) + 1)
    years = list(range(first, int(dollar.index.max()) + 2))
    uni = universes(dollar, vol, years)
    need: dict[str, list[int]] = {}
    for y, lists in uni.items():
        for names in lists.values():
            for n in names:
                need.setdefault(n, []).append(y)
    print(f"{len(dollar.columns)} of {len(pool)} pool stocks have data; {len(need)} are traded in at least one year", flush=True)

    rets: dict[float, dict[str, pd.Series]] = {b: {} for b in SLIPS}
    complete = True
    for sym in sorted(need, key=lambda s: (-len(set(need[s])), s)):   # the most-used names first
        if (time.time() - t0) / 60 > TIME_BUDGET_MIN:
            complete = False
            notes.append(f"{sym}: not run (out of time)")
            continue
        t1 = time.time()
        try:
            got = sleeve(sym, need[sym], args.csv_dir)
            for b in SLIPS:
                rets[b][sym] = got[b]
            print(f"{sym}: years {min(need[sym])}-{max(need[sym])}, {len(got[SLIPS[0]])} days ({time.time() - t1:.0f}s)", flush=True)
        except Exception as e:
            notes.append(f"{sym}: skipped ({type(e).__name__}: {str(e)[:100]})")
            print(notes[-1], flush=True)

    last_year = max(max(v) for v in need.values())
    days = pd.Index(sorted({d for s in rets[REALISTIC].values() for d in s.index if first <= d.year <= last_year}))
    cols = {}
    for name in TRIALS:
        members = {y: lists[name] for y, lists in uni.items()}
        for b in SLIPS:
            cols[f"{name} (+{b:g} bp)"] = portfolio(rets[b], members, days)
    df = pd.DataFrame(cols)

    def col(name, b):
        return df[f"{name} (+{b:g} bp)"]

    L = ["# Study 10: momentum on heavily traded stocks, list picked without hindsight", ""]
    if not complete:
        L += ["**INCOMPLETE: the run hit its time budget. Run it again; downloads so far are cached.**", ""]
    L += [f"Every January the list is rebuilt from the year before only: the {LIQUID_N} most traded stocks of a pool of "
          f"{len(pool)}, then ranked by how volatile they were. Each list trades the bot's momentum rule for one year, "
          f"equal money in every name, {first} to today. Costs: $0.0045 a share plus slippage on every buy and sell "
          f"(1 bp = 0.01% of the trade). Realistic for these stocks: +{REALISTIC:g} bp. Harsh: +{HARSH:g} bp. "
          f"Unseen period starts {R.UNSEEN_FROM}. Rules were fixed before the run (see the top of research_liquid.py).", ""]
    L += notes and ["Left out: " + "; ".join(notes), ""] or []
    L += ["## Result", "",
          f"| List | Sharpe before May 2024 (+{REALISTIC:g} bp) | Sharpe since (+{REALISTIC:g} bp) | Since at +{HARSH:g} bp (harsh) | "
          "Return per year since | Worst drop since |", "|---|---|---|---|---|---|"]
    for name in TRIALS:
        a, u = R.split(col(name, REALISTIC))
        su = R.stats(u)
        L.append(f"| {name} | {sharpe(a):.2f} | {sharpe(u):.2f} | {sharpe(R.split(col(name, HARSH))[1]):.2f} | "
                 + (f"{su['cagr']:.1%} | {su['mdd']:.0%} |" if su else "n/a | n/a |"))
    L += ["", "The pass/fail call is made by research_score.py against every trial on record: luck-adjusted score above "
          "0.95 on the first column, then 1.0 or better on the second and above 0 on the third.", "",
          "## Cost ladder: Sharpe before May 2024 / since", "",
          "| List | " + " | ".join(f"+{b:g} bp" for b in SLIPS) + " |", "|---|" + "---|" * len(SLIPS)]
    for name in TRIALS:
        cells = []
        for b in SLIPS:
            a, u = R.split(col(name, b))
            cells.append(f"{sharpe(a):.2f} / {sharpe(u):.2f}")
        L.append(f"| {name} | " + " | ".join(cells) + " |")
    L += ["", f"## Sharpe by year (+{REALISTIC:g} bp)", "", "| Year | " + " | ".join(n.split(":")[0] for n in TRIALS) + " |",
          "|---|" + "---|" * len(TRIALS)]
    yr = np.array([d.year for d in days])
    for y in sorted(set(yr)):
        L.append(f"| {y} | " + " | ".join(f"{sharpe(col(n, REALISTIC)[yr == y]):.2f}" for n in TRIALS) + " |")
    a_name, c_name = list(TRIALS)[0], list(TRIALS)[2]
    L += ["", "## The lists, year by year", "", "| Year | A: most volatile of the most traded (first 5 are list B) | C: most traded |", "|---|---|---|"]
    for y in sorted(uni):
        L.append(f"| {y} | {' '.join(uni[y][a_name])} | {' '.join(uni[y][c_name])} |")
    L += ["", "## Each stock while it was on list A", "",
          "For information only. Picking a stock from this table would repeat the hindsight mistake this study avoids.", "",
          f"| Stock | Years on list A | Sharpe while listed (+{REALISTIC:g} bp) | Sharpe while listed (+{HARSH:g} bp) |", "|---|---|---|---|"]
    on_a = {}
    for y, lists in uni.items():
        for n in lists[a_name]:
            on_a.setdefault(n, []).append(y)
    for n in sorted(on_a, key=lambda s: (-len(on_a[s]), s)):
        if n not in rets[REALISTIC]:
            continue
        held = lambda b: rets[b][n][[d.year in on_a[n] for d in rets[b][n].index]]
        L.append(f"| {n} | {len(on_a[n])} ({min(on_a[n])}-{max(on_a[n])}) | {sharpe(held(REALISTIC)):.2f} | {sharpe(held(HARSH)):.2f} |")

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "liquid_summary.md").write_text("\n".join(L) + "\n")
    df.to_csv(out_dir / "liquid_daily_returns.csv")
    print("\n".join(L[:22]))
    print(f"\nwrote {out_dir / 'liquid_summary.md'} ({(time.time() - t0) / 60:.1f} min)")


if __name__ == "__main__":
    main()
