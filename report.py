"""Per-seat scoreboard -> logs/report.md

Counts the paper test from config.TEST_START: enabled seats only, each from the later of TEST_START and its own
"since" day. Trades from before the test and from seats that are switched off are listed apart at the bottom,
so the 40-trade gates and the profit shown are the test's own.

The bot calls write() at the 15:55 close-out. It never raises: a failure is written into report.md instead.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import pandas as pd

import config as C

GATES = {"min_trades": 40, "min_profit_factor": 1.3}
TEST_DAYS = 40
PACE_FROM_DAY = 10      # the trades-per-day pace is too noisy to show before this many test days


def seat_block(t: pd.DataFrame, s: dict, capital=None) -> dict:
    """capital: a shares seat trades a fixed amount, so its returns are profit / that amount (one number, or
    one per trade when the seat's size changed). Without it (options seats, whose bankroll compounds) returns
    are profit / the bankroll before each trade."""
    t = t.copy()
    if capital is None:
        t["bank_before"] = t["bankroll_after"] - t["pnl"]
    else:
        t["bank_before"] = np.asarray(capital, dtype=float) if np.ndim(capital) else float(capital)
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


def gate(b: dict, days_run: int = 0) -> str:
    miss = []
    if b["trades"] < GATES["min_trades"]:
        need = GATES["min_trades"] - b["trades"]
        pace = ""
        if days_run >= PACE_FROM_DAY and b["trades"] > 0:
            pace = f" (about {math.ceil(need * days_run / b['trades'])} trading days at this pace)"
        miss.append(f"{need} more trades{pace}")
    if b["trades"] and b["pf"] < GATES["min_profit_factor"]:
        miss.append(f"PF {b['pf']:.2f}")
    if b["busts"]:
        miss.append(f"{b['busts']} bust(s)")
    return "PASS" if not miss else "not yet: " + ", ".join(miss)


def first_day(seat: str) -> str:
    """The first day a seat's trades count: the test's start, or the seat's own first day if that is later."""
    return max(C.TEST_START, str(C.SEATS.get(seat, {}).get("since", "")))


def in_test(tr: pd.DataFrame) -> pd.Series:
    """True for the trades that count: an enabled seat, on or after its first day."""
    first = {s: first_day(s) for s, c in C.SEATS.items() if c.get("enabled")}
    return pd.Series([s in first and d >= first[s] for s, d in zip(tr["seat"], tr["date"].astype(str))], index=tr.index, dtype=bool)


def days_run(logs: Path, tr: pd.DataFrame) -> list:
    """Trading days the bot has run since the test started: from its decision log, and from its trades."""
    days = {d for d in tr["date"].astype(str) if d >= C.TEST_START}
    try:
        d = pd.read_csv(logs / "decisions.csv", usecols=["time"])["time"].astype(str).str[:10]
        days |= set(d[d >= C.TEST_START])
    except Exception:
        pass
    return sorted(days)


def money(v: float) -> str:
    return f"{'-' if v < 0 else '+'}${abs(v):,.2f}"


def build(logs: Path, seats: dict) -> list:
    tr = pd.read_csv(logs / "trades.csv")
    tr["date"] = tr["date"].astype(str)
    counted = in_test(tr)
    test, days = tr[counted], days_run(logs, tr)
    L = ["# Paper scoreboard", "",
         f"The paper test started {C.TEST_START}: day {len(days)} of {TEST_DAYS}. Profit since then: {money(test['pnl'].sum())} "
         f"on {len(test)} trades. Only trades from that day on count below.", "",
         "| Seat | Bankroll (start) | Busts | Trades | Win % | Avg r | PF | +100% days | -50% days | Best day | Worst day | Max DD | Weeks up | Gate |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for seat, cfg in C.SEATS.items():
        if not cfg.get("enabled"):
            continue
        t, s = test[test["seat"] == seat], dict(seats.get(seat, {}))
        shares = cfg.get("kind", "shares") == "shares"
        start = float(cfg.get("capital" if shares else "bankroll", s.get("start", 0)) or 0)
        # A shares seat trades a fixed amount: its line is that amount plus the test's profit. An options seat's
        # bankroll compounds and sizes its bets, so its line is the bankroll on the books.
        bank = start + float(t["pnl"].sum()) if shares else float(s.get("bankroll", start + float(t["pnl"].sum())))
        if t.empty:
            b = {"trades": 0, "pf": np.nan, "busts": s.get("busts", 0)}
            L.append(f"| {seat} | ${bank:,.0f} (${start:,.0f}) | {b['busts']} | 0 | n/a | n/a | n/a | 0 | 0 | n/a | n/a | n/a | n/a | {gate(b, len(days))} |")
            continue
        b = seat_block(t, s, capital=[C.seat_capital(seat, d) for d in t["date"]] if shares else None)
        L.append(f"| {seat} | ${bank:,.0f} (${start:,.0f}) | {b['busts']} | {b['trades']} | {b['win']:.0%} | "
                 f"{b['avg_r']:+.2f} | {b['pf']:.2f} | {b['up100']} | {b['down50']} | {b['best_day']:+.1%} | "
                 f"{b['worst_day']:+.1%} | {b['mdd']:.1%} | {b['weeks_up']:.0%} | {gate(b, len(days))} |")
    audit = logs / "data_audit.csv"
    if audit.exists():
        a = pd.read_csv(audit)
        a = a[a["time"].astype(str).str[:10] >= C.TEST_START]
        if len(a):
            L += ["", f"**Data check:** {int(a['different'].sum())} of {len(a)} decisions since the test started would have gone the "
                  "other way with full-market prices (the $99/month data). Near zero means the free data is good enough."]
    L += ["", "r = profit / money at risk on that trade. A shares seat's bankroll is its fixed size plus its profit in the test; "
          "an options seat's bankroll compounds, and a bust resets it to its start (paper only). "
          f"Gate: {GATES['min_trades']} trades and a profit factor (PF: dollars won / dollars lost) of {GATES['min_profit_factor']} or better."]
    old = tr[~counted]
    if len(old):
        L += ["", "## Not counted in the test", "",
              f"Trades from before {C.TEST_START} (warm-up days at the old sizes and rules) and from seats that are switched off.", "",
              "| Seat | Days | Trades | Profit | Why |", "|---|---|---|---|---|"]
        for seat, t in old.groupby("seat", sort=False):
            why = "seat switched off" if not C.SEATS.get(seat, {}).get("enabled") else f"before {first_day(seat)}"
            L.append(f"| {seat} | {t['date'].nunique()} | {len(t)} | {money(t['pnl'].sum())} | {why} |")
    L += ["", "## Last 15 trades", "", tr.tail(15).to_markdown(index=False)]
    return L


def write(logs: Path = Path(__file__).parent / "logs", seats: dict | None = None):
    path = logs / "trades.csv"
    if not path.exists():
        return
    try:
        seats = seats or json.loads((logs / "seats.json").read_text())
        lines = build(logs, seats)
    except Exception as e:          # the scoreboard must never stop the bot's close-out bookkeeping
        lines = ["# Paper scoreboard", "", f"The scoreboard could not be built: {type(e).__name__}: {str(e)[:200]}"]
        print(lines[-1], flush=True)
    try:
        (logs / "report.md").write_text("\n".join(lines) + "\n")
    except Exception as e:
        print(f"report.md not written: {type(e).__name__}: {str(e)[:200]}", flush=True)


if __name__ == "__main__":
    write()
