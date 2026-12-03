"""
Weekly check: is the paper bot doing what the backtest says it should, day by day?

For each shares seat, the backtest is re-run over the same days the bot traded, with the same rules
and capital, and daily P&L is compared. Large gaps point to bugs, missed runs, or slippage the
backtest doesn't charge. The paper test can only be trusted if the two track closely.

  python tracking.py                       # Alpaca keys, logs/trades.csv
  python tracking.py --csv bars.csv --logs DIR   # offline test
Writes results/tracking.md
"""
from __future__ import annotations

import argparse
from datetime import timedelta
from pathlib import Path

import numpy as np
import pandas as pd

import config as C
import signals
from backtest import run_shares

ROOT = Path(__file__).parent
OUT = ROOT / "results"


def load_bars(sym: str, start, end, csv: str | None) -> pd.DataFrame:
    if csv:
        b = pd.read_csv(csv, index_col="timestamp")
        b.index = pd.to_datetime(b.index, utc=True).tz_convert("America/New_York")
        return b
    from data import fetch_minutes
    return fetch_minutes(sym, start, end, feed="sip")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv")
    ap.add_argument("--logs", default=str(ROOT / "logs"))
    args = ap.parse_args()

    path = Path(args.logs) / "trades.csv"
    L = ["# Paper vs backtest tracking", ""]
    if not path.exists():
        L.append("No paper trades yet.")
    else:
        tr = pd.read_csv(path)
        L += ["Each row re-runs the backtest on the days the bot traded. Good tracking: correlation near 1, "
              "small gap per day, no missed days.", "",
              "Dollar figures are daily returns times the seat's capital.", "",
              "| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days |",
              "|---|---|---|---|---|---|---|---|"]
        details = []
        for seat, cfg in C.SEATS.items():
            if not cfg.get("enabled") or cfg.get("kind", "shares") != "shares":
                continue
            t = tr[tr["seat"] == seat]
            if t.empty:
                continue
            first, last = pd.Timestamp(t["date"].min()), pd.Timestamp(t["date"].max())
            bars = load_bars(cfg["symbol"], (first - timedelta(days=45)).to_pydatetime(),
                             (last + timedelta(days=1)).to_pydatetime(), args.csv)
            sig, _, _ = signals.simulate(bars, cfg.get("vm", C.VM))
            bt = run_shares(sig, start_equity=float(cfg["capital"]))
            bt.index = [str(d) for d in bt.index]
            days = [d for d in bt.index if first.strftime("%Y-%m-%d") <= d <= last.strftime("%Y-%m-%d")]
            if not days:
                continue
            cap = float(cfg["capital"])
            # Compare daily returns on the seat's capital, so backtest compounding can't distort the scale.
            paper = t.groupby("date")["pnl"].sum().reindex(days, fill_value=0.0) / cap * cap
            back = bt["ret"].reindex(days, fill_value=0.0) * cap
            gap = paper - back
            corr = np.corrcoef(paper, back)[0, 1] if len(days) > 2 and paper.std() > 0 and back.std() > 0 else np.nan
            missed = int(((paper == 0) & (back != 0)).sum())
            opposite = int(((np.sign(paper) * np.sign(back)) < 0).sum())
            L.append(f"| {seat} ({cfg['symbol']}) | {len(days)} | {paper.sum():,.0f} | {back.sum():,.0f} | "
                     f"{gap.mean():+,.0f} | {corr:.2f} | {missed} | {opposite} |")
            worst = gap.abs().sort_values(ascending=False).head(3)
            for d in worst.index:
                if abs(gap[d]) > 0:
                    details.append(f"- {seat} {d}: paper {paper[d]:+,.0f} vs backtest {back[d]:+,.0f}")
        if details:
            L += ["", "Biggest daily gaps:", ""] + details
    OUT.mkdir(exist_ok=True)
    (OUT / "tracking.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
