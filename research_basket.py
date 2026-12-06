"""
Study 1: breadth. Same rules, no tuning, across 12 liquid ETFs.

Sleeve A  noise-band + VWAP momentum (Zarattini/Aziz/Barbon 2024), exactly as the SPY bot trades it
Sleeve B  last-half-hour momentum (Gao/Han/Li/Zhou 2018; Baltussen/Da/Lammers/Martens 2021):
          sign of the return from yesterday's close to 15:30 -> hold that direction 15:30 to 16:00

Why: a portfolio of N uncorrelated edges has roughly sqrt(N) times the Sharpe of one, and Sharpe is
what sets the ceiling on weekly returns (see research_common). No parameter is tuned here, so the
"before May 2024" vs "since" comparison stays honest.

  python research_basket.py [--csv-dir DIR]     # DIR/<SYMBOL>.csv for offline tests
  python research_basket.py --symbols AAPL,MSFT,NVDA --tag megacaps   # any list (Study 9: QQQ's biggest stocks)
Writes results/basket_summary.md (with --tag: results/basket_<tag>_summary.md)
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

SYMBOLS = ["SPY", "QQQ", "IWM", "DIA", "XLK", "XLF", "XLE", "SMH", "EEM", "GLD", "TLT", "USO"]
COST_PER_SHARE = 0.0045   # $/share/side, same as the SPY backtest
STRESS_BPS = [1.0, 3.0]   # extra slippage per side for the cost stress table (basis points of trade value)
SLEEVE_VOL = 0.10         # each sleeve scaled to 10%/yr using FIRST-half volatility only
OUT = Path(__file__).parent / "results"


def load(symbol: str, csv_dir: str | None) -> pd.DataFrame:
    if csv_dir:
        b = pd.read_csv(Path(csv_dir) / f"{symbol}.csv", index_col="timestamp")
        b.index = pd.to_datetime(b.index, utc=True).tz_convert("America/New_York")
        return b
    from data import load_history
    return load_history(symbol, 2016)


def last_half_hour(wide: pd.DataFrame, daily: pd.DataFrame, factor=None) -> pd.Series:
    p360, p390 = wide[360], wide[390]
    prev = daily["prev_close"].reindex(wide.index)
    sig = np.sign(p360 / prev - 1)
    k = factor.reindex(wide.index).fillna(1.0) if factor is not None else 1.0   # cost per share actually traded
    ret = sig * (p390 / p360 - 1) - (sig != 0) * 2 * COST_PER_SHARE * k / p360
    return ret.dropna()


def breakeven(levels: list[float], sharpes: list[float]) -> float | None:
    """Extra slippage per side (bp) at which the Sharpe reaches zero: straight line between the tested
    levels, or through the last two when it is still positive at the harshest one."""
    pts = list(zip(levels, sharpes))
    if not all(np.isfinite(y) for _, y in pts):
        return None
    if pts[0][1] <= 0:
        return 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if y1 <= 0 < y0:
            return x0 + (x1 - x0) * y0 / (y0 - y1)
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    return x1 + (x1 - x0) * y1 / (y0 - y1) if y1 < y0 else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    ap.add_argument("--symbols", help="comma-separated list (default: the 12 ETFs)")
    ap.add_argument("--tag", default="", help="output name suffix, e.g. megacaps")
    ap.add_argument("--flat-m", type=int, default=None,
                    help="exit minute for the momentum sleeve (default 385 = 15:55, as the live bot; 390 = the close)")
    ap.add_argument("--step", type=int, default=30, help="minutes between momentum decisions (30 = live; 60 = Studies 33-34)")
    args = ap.parse_args()
    flat_m = S.FLAT_MINUTE if args.flat_m is None else args.flat_m
    symbols = [x.strip().upper() for x in args.symbols.split(",")] if args.symbols else SYMBOLS
    out_tag = f"_{args.tag}" if args.tag else ""

    sleeves, notes, stress = {}, [], {}
    for sym in symbols:
        t0 = time.time()
        try:
            bars = load(sym, args.csv_dir)
            factor = bars.attrs.get("split_factors")
            sig, wide, daily = signals.simulate(bars, 1.0, flat_m, args.step)
            eq = run_shares(sig, share_factor=factor)
            sleeves[f"{sym} momentum"] = eq["ret"]
            sleeves[f"{sym} last-30min"] = last_half_hour(wide, daily, factor)
            stress[sym] = {bps: run_shares(sig, share_factor=factor, slip_bps=bps)["ret"] for bps in STRESS_BPS}
            print(f"{sym}: {len(eq)} days ({time.time() - t0:.0f}s)", flush=True)
        except Exception as e:
            notes.append(f"{sym}: skipped ({type(e).__name__}: {str(e)[:120]})")
            print(notes[-1], flush=True)

    df = pd.DataFrame(sleeves).sort_index()
    df.index = pd.Index(df.index)
    pick = df[df.index < R.UNSEEN_FROM]
    # Scale every sleeve to the same risk using first-half volatility only (no peeking).
    scale = SLEEVE_VOL / (pick.std() * np.sqrt(252))
    scaled = df * scale

    L = [f"# Same rules across {len(symbols)} symbols" + (f" ({args.tag})" if args.tag else " (Study 1)"), "",
         f"Unseen period starts {R.UNSEEN_FROM}. Nothing was tuned. Costs ${COST_PER_SHARE}/share/side. "
         f"Split-adjusted prices. Momentum decides every {args.step} minutes and exits at minute {flat_m} "
         f"({'15:55, as the live bot does' if flat_m == 385 else 'the close' if flat_m == 390 else 'custom'}).", ""]
    L += notes and ["Skipped: " + "; ".join(notes), ""] or []
    L += ["## Every sleeve", ""] + R.TABLE_HEAD
    for name in df.columns:
        L.append(R.table_row(name, df[name].dropna()))

    L += ["", "## Cost stress: momentum sleeves with worse fills", "",
          "Same trades, with extra slippage charged on every buy and sell (1 bp = 0.01% of the trade's value). "
          "Harsh costs for the gate: +1 bp for an ETF (ten times its usual spread cost), +3 bp for a single stock. "
          "The last column is the slippage at which the profit since May 2024 is gone.", "",
          "| Sleeve | Sharpe since, as tested | " + " | ".join(f"+{b:g} bp per side" for b in STRESS_BPS) +
          " | Sharpe before May 2024 at +" + f"{STRESS_BPS[-1]:g} bp | Edge gone at |", "|---|---|" + "---|" * (len(STRESS_BPS) + 2)]
    for sym, runs in stress.items():
        base = R.stats(R.split(df[f"{sym} momentum"].dropna())[1])
        cells = []
        for bps in STRESS_BPS:
            r = runs[bps]
            r.index = pd.Index(r.index)
            cells.append(R.stats(R.split(r)[1]).get("sharpe", float("nan")))
        first = R.stats(R.split(runs[STRESS_BPS[-1]])[0]).get("sharpe", float("nan"))
        be = breakeven([0.0] + STRESS_BPS, [base.get("sharpe", float("nan"))] + cells)
        L.append(f"| {sym} momentum | {base.get('sharpe', float('nan')):.2f} | " + " | ".join(f"{c:.2f}" for c in cells) +
                 f" | {first:.2f} | " + ("n/a" if be is None else "no edge" if be == 0 else f"about {be:.1f} bp") + " |")

    def portfolio(cols):
        return scaled[cols].mean(axis=1, skipna=True).dropna()

    all_cols = list(df.columns)
    good_cols = [c for c in all_cols if R.stats(pick[c].dropna()).get("sharpe", 0) > 0.5]
    mom_cols = [c for c in all_cols if c.endswith("momentum")]
    lh_cols = [c for c in all_cols if c.endswith("last-30min")]
    ports = {f"All {len(all_cols)} sleeves, equal risk": all_cols, "Momentum sleeves only": mom_cols,
             "Last-30min sleeves only": lh_cols,
             f"Sleeves with Sharpe > 0.5 before May 2024 ({len(good_cols)})": good_cols}

    L += ["", "## Portfolios (unlevered, each sleeve at 10%/yr risk)", ""] + R.TABLE_HEAD
    port_series = {}
    for name, cols in ports.items():
        if cols:
            port_series[name] = portfolio(cols)
            L.append(R.table_row(name, port_series[name]))

    L += ["", "## Levered to the first-half Kelly leverage, scored on the unseen half", "",
          f"| Portfolio | Leverage | CAGR since | Max DD since | Median week | Weeks >= {R.TARGET_LABEL} | Worst week |",
          "|---|---|---|---|---|---|---|"]
    for name, p in port_series.items():
        a, b = R.split(p)
        k = R.kelly_leverage(a)
        for lev, tag in [(k, "Kelly"), (min(k, 4.0), "capped 4x"), (k / 2, "half Kelly")]:
            if lev <= 0:
                continue
            s = R.stats(R.levered(b, lev))
            if s:
                L.append(f"| {name} | {lev:.1f}x ({tag}) | {s['cagr']:.1%} | {s['mdd']:.0%} | "
                         f"{s['median_week']:+.2%} | {s['weeks_target']:.0%} | {s['worst_week']:+.1%} |")

    corr = pick.corr()
    avg_corr = (corr.values[np.triu_indices_from(corr.values, 1)]).mean()
    L += ["", f"Average correlation between sleeves (before May 2024): {avg_corr:.2f}. "
          "Lower is better: it is what lets a portfolio's Sharpe beat its parts.", ""]
    mc = [c for c in mom_cols]
    if mc:
        L += ["Momentum sleeve correlations (before May 2024):", "", pick[mc].corr().round(2).to_markdown(), ""]

    OUT.mkdir(exist_ok=True)
    df.to_csv(OUT / f"basket{out_tag}_daily_returns.csv")
    (OUT / f"basket{out_tag}_summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
