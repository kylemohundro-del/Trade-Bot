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
import strategy as S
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
    # The free plan serves full-market (SIP) bars only once they are 15+ minutes old.
    et = "America/New_York"
    start = pd.Timestamp(start).tz_localize(et)
    end = min(pd.Timestamp(end).tz_localize(et), pd.Timestamp.now(tz=et) - pd.Timedelta(minutes=16))
    return fetch_minutes(sym, start.to_pydatetime(), end.to_pydatetime(), feed="sip")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv")
    ap.add_argument("--logs", default=str(ROOT / "logs"))
    args = ap.parse_args()

    path = Path(args.logs) / "trades.csv"
    dec_path = Path(args.logs) / "decisions.csv"
    tr = pd.read_csv(path) if path.exists() else pd.DataFrame(columns=["date", "seat", "pnl"])
    dec = pd.read_csv(dec_path) if dec_path.exists() else pd.DataFrame(columns=["time", "minute", "symbol"])
    tr["date"] = tr["date"].astype(str)
    run_days = sorted({str(x)[:10] for x in dec["time"]} | set(tr["date"]))   # every day the bot ran
    L = ["# Paper vs backtest tracking", ""]
    if not run_days:
        L.append("No paper trading days yet.")
    else:
        L += ["Each row re-runs the backtest on the days the bot ran. Good tracking: correlation near 1, "
              "small gap per day, no missed days.", "",
              "Dollar figures are daily returns times the seat's capital.", "",
              "| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days |",
              "|---|---|---|---|---|---|---|---|"]
        details, checks = [], []
        first, last = pd.Timestamp(run_days[0]), pd.Timestamp(run_days[-1])
        for seat, cfg in C.SEATS.items():
            if not cfg.get("enabled") or cfg.get("kind", "shares") != "shares":
                continue
            t = tr[tr["seat"] == seat]
            bars = load_bars(cfg["symbol"], (first - timedelta(days=45)).to_pydatetime(),
                             (last + timedelta(days=1)).to_pydatetime(), args.csv)
            sig, _, _ = signals.simulate(bars, cfg.get("vm", C.VM))
            # Same size the bot used each day: the paper's size before SIZE_MULT_FROM, SIZE_MULT x after (cap unchanged).
            k = np.where(sig["date"].astype(str) >= C.SIZE_MULT_FROM, C.SIZE_MULT, 1.0)
            sig["mult"] = np.minimum(S.MAX_LEV, sig["mult"] * k)
            bt = run_shares(sig, start_equity=float(cfg["capital"]))
            bt.index = [str(d) for d in bt.index]
            days = [d for d in bt.index if d in run_days]
            if not days:
                continue
            cap = float(cfg["capital"])
            # Compare daily returns on the seat's capital, so backtest compounding can't distort the scale.
            paper = t.groupby("date")["pnl"].sum().reindex(days, fill_value=0.0)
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
                    details.append(f"- {seat} {d}: paper {paper[d]:+,.2f} vs backtest {back[d]:+,.2f}")
            # Decision by decision on the latest day: did the bot see what the backtest sees?
            dd = dec[(dec["time"].astype(str).str[:10] == run_days[-1]) & (dec["symbol"] == cfg["symbol"])]
            s = sig[sig["date"].astype(str) == run_days[-1]].set_index("m")
            for r in dd.itertuples():
                if r.minute not in s.index:
                    continue
                b = s.loc[r.minute]
                flag = " **differs**" if int(r.target) != int(b["target"]) else ""
                checks.append(f"| {str(r.time)[11:16]} | {cfg['symbol']} | {r.price:.2f} / {b['price']:.2f} | "
                              f"{r.ub:.2f} / {b['ub']:.2f} | {r.lb:.2f} / {b['lb']:.2f} | {r.vwap:.2f} / {b['vwap']:.2f} | "
                              f"{int(r.target):+d} / {int(b['target']):+d}{flag} | {r.leverage:.2f} / {b['mult']:.2f} |")
        if details:
            L += ["", "Biggest daily gaps:", ""] + details
        if checks:
            L += ["", f"## Decisions on {run_days[-1]}: bot / backtest", "",
                  "Bot values come from free real-time data at the moment it ran (a late run shows its clock time); "
                  "backtest values come from full-market minute bars at the scheduled time.", "",
                  "| Time | ETF | Price | Upper band | Lower band | VWAP | Target | Leverage |",
                  "|---|---|---|---|---|---|---|---|"] + checks
    OUT.mkdir(exist_ok=True)
    (OUT / "tracking.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
