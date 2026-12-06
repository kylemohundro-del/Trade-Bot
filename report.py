"""Per-seat scoreboard -> logs/report.md"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

GATES = {"min_trades": 40, "min_profit_factor": 1.3}


def seat_block(t: pd.DataFrame, s: dict) -> dict:
    t = t.copy()
    t["bank_before"] = t["bankroll_after"] - t["pnl"]
    days = t.groupby("date").agg(pnl=("pnl", "sum"), start=("bank_before", "first"))
    day_ret = days["pnl"] / days["start"].where(days["start"] > 0)
    weekly = days["pnl"].groupby([pd.Timestamp(d).to_period("W") for d in days.index]).sum()
    # Compounded trade returns, starting at 1: money added to or taken from a seat is not a gain or a loss.
    ret = (t["pnl"] / t["bank_before"].where(t["bank_before"] > 0)).fillna(0.0)
    curve = pd.concat([pd.Series([1.0]), (1 + ret).cumprod()], ignore_index=True)
    wins, losses = t.pnl[t.pnl > 0], t.pnl[t.pnl <= 0]
    return {
        "trades": len(t), "net": t.pnl.sum(), "win": len(wins) / len(t), "avg_r": t["r"].mean(),
        "pf": wins.sum() / -losses.sum() if losses.sum() < 0 else np.inf,
        "weeks_up": (weekly > 0).mean() if len(weekly) else 0.0,
        "up100": int((day_ret >= 1.0).sum()), "down50": int((day_ret <= -0.5).sum()),
        "best_day": day_ret.max(), "worst_day": day_ret.min(),
        "mdd": (curve / curve.cummax() - 1).min() if len(curve) else 0.0,
        "bankroll": s.get("bankroll", np.nan), "start": s.get("start", np.nan), "busts": s.get("busts", 0),
    }


def gate(b: dict) -> str:
    miss = []
    if b["trades"] < GATES["min_trades"]:
        miss.append(f"{GATES['min_trades'] - b['trades']} more trades")
    if b["pf"] < GATES["min_profit_factor"]:
        miss.append(f"PF {b['pf']:.2f}")
    if b["busts"]:
        miss.append(f"{b['busts']} bust(s)")
    return "PASS" if not miss else "not yet: " + ", ".join(miss)


def write(logs: Path = Path(__file__).parent / "logs", seats: dict | None = None):
    path = logs / "trades.csv"
    if not path.exists():
        return
    seats = seats or json.loads((logs / "seats.json").read_text())
    tr = pd.read_csv(path)
    lines = ["# Paper scoreboard", "",
             "| Seat | Bankroll (start) | Busts | Trades | Win % | Avg r | PF | +100% days | -50% days | Best day | Worst day | Max DD | Weeks up | Gate |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for seat, t in tr.groupby("seat"):
        b = seat_block(t, seats.get(seat, {}))
        lines.append(f"| {seat} | ${b['bankroll']:,.0f} (${b['start']:,.0f}) | {b['busts']} | {b['trades']} | {b['win']:.0%} | "
                     f"{b['avg_r']:+.2f} | {b['pf']:.2f} | {b['up100']} | {b['down50']} | {b['best_day']:+.0%} | "
                     f"{b['worst_day']:+.0%} | {b['mdd']:.0%} | {b['weeks_up']:.0%} | {gate(b)} |")
    audit = logs / "data_audit.csv"
    if audit.exists():
        a = pd.read_csv(audit)
        lines += ["", f"**Data check:** {int(a['different'].sum())} of {len(a)} decisions so far would have gone the other way "
                  "with full-market prices (the $99/month data). Near zero means the free data is good enough."]
    lines += ["", "r = profit / money at risk on that trade. Bankrolls compound; a bust resets the seat to its start (paper only).", "",
              "## Last 15 trades", "", tr.tail(15).to_markdown(index=False)]
    (logs / "report.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    write()
