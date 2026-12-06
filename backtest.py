"""
Seat 1 backtest: SPY shares, 2016 to today (Alpaca minute data).

  python backtest.py                 # needs ALPACA_KEY / ALPACA_SECRET
  python backtest.py --csv bars.csv  # local CSV: timestamp,open,high,low,close,volume

Writes results/shares_summary.md, results/shares_equity.csv
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import config as C
import signals

COMMISSION = 0.0035  # $/share/side
SLIPPAGE = 0.001     # $/share/side
PUBLISHED_THROUGH = pd.Timestamp("2024-04-30").date()  # after this = true out-of-sample
OUT = Path(__file__).parent / "results"


def load_bars(csv: str | None, start_year: int, symbol: str | None = None, adjust: str = "split") -> pd.DataFrame:
    if csv:
        bars = pd.read_csv(csv, index_col="timestamp")
        bars.index = pd.to_datetime(bars.index, utc=True).tz_convert("America/New_York")
        return bars
    from data import load_history
    return load_history(symbol or C.SYMBOL, start_year, adjust)


def run_shares(sig: pd.DataFrame, cost_mult: float = 1.0, start_equity: float = 100_000.0,
               share_factor=None, slip_bps: float = 0.0) -> pd.DataFrame:
    """share_factor: date -> split factor (data.split_factors). Costs are per share actually traded that
    day (split-adjusted shares x factor), so an old 10-for-1 split does not multiply old costs by 10.
    slip_bps: extra cost per side in basis points of the traded value (a stress test for worse fills)."""
    per_share = (COMMISSION + SLIPPAGE) * cost_mult
    equity, rows = start_equity, []
    for date, day in sig.groupby("date", sort=True):
        shares = int(equity * day["mult"].iloc[0] / day["open"].iloc[0])
        cost = shares * per_share * (float(share_factor.get(date, 1.0)) if share_factor is not None else 1.0)
        pos, entry, pnl = 0, 0.0, 0.0
        for r in day.itertuples():
            if r.target == pos:
                continue
            slip = shares * r.price * slip_bps / 1e4
            if pos:
                pnl += pos * shares * (r.price - entry) - cost - slip
            if r.target:
                entry = r.price
                pnl -= cost + slip
            pos = r.target
        rows.append((date, pnl, equity))
        equity += pnl
    eq = pd.DataFrame(rows, columns=["date", "pnl", "start_equity"]).set_index("date")
    eq["ret"] = eq["pnl"] / eq["start_equity"]
    eq["equity"] = eq["start_equity"] + eq["pnl"]
    return eq


def stats(r: pd.Series) -> dict:
    if len(r) < 2:
        return {}
    years = len(r) / 252
    total = (1 + r).prod() - 1
    curve = (1 + r).cumprod()
    weekly = (1 + r).groupby([pd.Timestamp(d).to_period("W") for d in r.index]).prod() - 1
    return {
        "days": len(r), "total": total, "cagr": (1 + total) ** (1 / years) - 1,
        "sharpe": r.mean() / r.std() * np.sqrt(252) if r.std() > 0 else np.nan,
        "mdd": (curve / curve.cummax() - 1).min(),
        "weeks_up": (weekly > 0).mean(), "worst_day": r.min(),
    }


def fmt(d: dict) -> str:
    if not d:
        return "n/a"
    return (f"{d['days']} days | total {d['total']:.1%} | CAGR {d['cagr']:.1%} | Sharpe {d['sharpe']:.2f} | "
            f"maxDD {d['mdd']:.1%} | weeks up {d['weeks_up']:.0%} | worst day {d['worst_day']:.1%}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv")
    ap.add_argument("--start-year", type=int, default=2016)
    args = ap.parse_args()

    bars = load_bars(args.csv, args.start_year)
    sig, _, _ = signals.simulate(bars, C.VM)
    OUT.mkdir(exist_ok=True)
    sig.to_csv(OUT / "signals.csv", index=False)

    eq = run_shares(sig)
    eq.to_csv(OUT / "shares_equity.csv")
    idx = pd.Index(eq.index)
    lines = ["# Seat 1: SPY shares backtest", "",
             f"Data {bars.index[0].date()} to {bars.index[-1].date()}. Costs $0.0045/share/side.", "",
             f"- Full: {fmt(stats(eq['ret']))}",
             f"- Paper's sample window (to Apr 2024): {fmt(stats(eq['ret'][idx <= PUBLISHED_THROUGH]))}",
             f"- **Out-of-sample (May 2024 on): {fmt(stats(eq['ret'][idx > PUBLISHED_THROUGH]))}**", "",
             "| Year | Return | Sharpe | Max DD |", "|---|---|---|---|"]
    years = pd.Series([d.year for d in eq.index], index=eq.index)
    for y in sorted(years.unique()):
        s = stats(eq["ret"][years == y])
        if s:
            lines.append(f"| {y} | {s['total']:.1%} | {s['sharpe']:.2f} | {s['mdd']:.1%} |")
    lines += ["", "Robustness (out-of-sample):"]
    for label, cm, vm in [("costs x2", 2.0, C.VM), ("costs x3", 3.0, C.VM), ("VM 1.5", 1.0, 1.5)]:
        s2 = sig if vm == C.VM else signals.simulate(bars, vm)[0]
        e2 = run_shares(s2, cost_mult=cm)
        lines.append(f"- {label}: {fmt(stats(e2['ret'][pd.Index(e2.index) > PUBLISHED_THROUGH]))}")
    (OUT / "shares_summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
