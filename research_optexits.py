"""
Study 50: when to sell, and when to add, for the QQQ options seat. The seat decides hourly whether to be
in a trade (Study 28). Here the open contract is also WATCHED every minute between those decisions, and
sold (or added to) the moment a rule fires. Watching costs nothing; only a rule that fires trades.

Rules (written 2026-12-05, before the first run). Base: Study 28's seat exactly (QQQ same-day, at the
money, hourly decisions 10:00 to 15:00, flat 15:30, entries at the ask, exits at the bid, real minute
quotes from Databento). Each minute between decisions, with the bid of the contract held:
  A  stop-loss: sell if the bid falls to 70% of the entry price (down 30%)
  B  stop-loss: sell if the bid falls to 50% of the entry price (down 50%)
  C  take-profit: sell if the bid reaches 150% of the entry price (up 50%)
  D  take-profit: sell if the bid reaches 200% (up 100%)
  E  both B and D
  F  add to a winner: when the bid first reaches 150% of entry, buy one more contract at the ask (once per
     trade, not after 15:00); both are sold together by the normal rule
After a stop or a take-profit the seat waits for the next change of signal before buying again.
r = profit / money paid for the contracts (for F, all contracts bought). 6 trials, scored with
research_score.py --trades (5% of bankroll per trade, own two halves).

Study 57 (written 2026-12-06, before its run; --vwap): one more rule, G: sell the option the minute QQQ's
  own price crosses back through VWAP against the trade (a signal-based exit; A to F were premium-based);
  the seat may buy again at the next hourly decision if the signal still says so. 1 trial.

  python research_optexits.py [--vwap]           # on GitHub (Databento + Alpaca keys); writes results/optexits_* (or optexits_vwap_*)
  python research_optexits.py --selftest         # offline check of the exit logic on made-up quotes
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import backtest_options as BO
import config as C
import options_util as U
import signals
from backtest import load_bars

ROOT = Path(__file__).parent
RULES = {"base: Study 28 seat": {}, "A: stop at -30%": {"stop": 0.30}, "B: stop at -50%": {"stop": 0.50},
         "C: take profit at +50%": {"take": 0.50}, "D: take profit at +100%": {"take": 1.00},
         "E: stop -50%, take profit +100%": {"stop": 0.50, "take": 1.00}, "F: add one contract at +50%": {"add": 0.50}}
SYMBOL, STEP = "QQQ", 60


def simulate_day(day_sig: pd.DataFrame, date, prices: dict, rule: dict, cost: dict, closes, under=None) -> list[dict]:
    """under: minute -> (QQQ price, VWAP), needed only for the VWAP rule."""
    fee = cost["fee"]
    rows = {int(r.m): r for r in day_sig.itertuples()}
    out, t, blocked_side = [], None, 0

    def close(m, reason):
        nonlocal t
        bid, _, _ = BO.quote(prices, t["sym"], m, cost, closes[m - 1], True)
        bid = bid or 0.0
        pnl = bid * 100 * t["qty"] - fee * t["qty"] - t["outlay"]
        out.append({"date": date, "entry_m": t["m"], "exit_m": m, "reason": reason, "qty": t["qty"],
                    "pnl": round(pnl, 2), "r": round(pnl / t["outlay"], 5)})
        t = None

    for m in range(30, BO.FLAT + 1):
        if t and m not in rows and rule.get("vwap") and under and m in under:
            up, uv = under[m]
            if (t["side"] > 0 and up < uv) or (t["side"] < 0 and up > uv):
                close(m, "vwap")                         # may buy again at the next decision
                continue
        if t and m not in rows:                          # watch between decisions
            bid, ask, _ = BO.quote(prices, t["sym"], m, cost)
            if bid:
                if rule.get("stop") and bid <= (1 - rule["stop"]) * t["entry"]:
                    blocked_side = t["side"]
                    close(m, "stop")
                    continue
                if rule.get("take") and bid >= (1 + rule["take"]) * t["entry"]:
                    blocked_side = t["side"]
                    close(m, "take")
                    continue
                if rule.get("add") and not t["added"] and bid >= (1 + rule["add"]) * t["entry"] and ask and m <= BO.LAST_ENTRY:
                    t["qty"] += 1
                    t["outlay"] += ask * 100 + fee
                    t["added"] = True
        if m not in rows:
            continue
        r = rows[m]
        if m >= BO.FLAT or int(r.target) == 0:
            blocked_side = 0 if int(r.target) == 0 else blocked_side
            if t:
                close(m, "flat" if m >= BO.FLAT else "signal")
            continue
        if int(r.target) != blocked_side:
            blocked_side = 0
        if t and t["side"] != int(r.target):
            close(m, "signal")
        if not t and not blocked_side and m <= BO.LAST_ENTRY:
            sym = U.long_contract(SYMBOL, date, r.price, int(r.target), 0)
            _, ask, _ = BO.quote(prices, sym, m, cost)
            if ask:
                t = {"sym": sym, "side": int(r.target), "m": m, "entry": ask, "qty": 1, "outlay": ask * 100 + fee, "added": False}
    return out


def selftest():
    """Made-up day: long signal at 10:00, contract up 120% by 10:30, then down to 10% of its price by 10:50."""
    sig = pd.DataFrame({"m": [30, 90, 150, 210, 270, 330, 360], "target": [1, 1, 1, 1, 1, 1, 0],
                        "pos_before": [0, 1, 1, 1, 1, 1, 1], "price": [500.0] * 7})
    day = pd.Timestamp("2025-01-02").date()
    sym = U.long_contract(SYMBOL, day, 500.0, 1, 0)
    q = {}
    for m in range(1, 391):
        mid = 1.0 if m <= 30 else 1.0 + (m - 30) / 30 * 1.2 if m <= 60 else max(0.1, 2.2 - (m - 60) / 20 * 1.8)
        q[m] = (round(mid - 0.01, 2), round(mid + 0.01, 2))
    prices = {sym: q}
    cost = {"fee": 0.0, "slip": 0.0, "quote_slip": 0.0}
    closes = np.full(390, 500.0)
    res = {name: simulate_day(sig, day, prices, rule, cost, closes) for name, rule in RULES.items()}
    for name, tr in res.items():
        print(f"{name:34} " + ", ".join(f"{x['reason']}@{x['exit_m']} r={x['r']:+.2f} qty={x['qty']}" for x in tr))
    assert res["D: take profit at +100%"][0]["reason"] == "take" and res["D: take profit at +100%"][0]["r"] > 0.9
    assert res["B: stop at -50%"][0]["reason"] == "stop" and -0.55 < res["B: stop at -50%"][0]["r"] < -0.45
    assert res["base: Study 28 seat"][0]["exit_m"] == 360
    assert res["F: add one contract at +50%"][0]["qty"] == 2
    print("selftest passed")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--vwap", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        return selftest()
    rules = {"base: Study 28 seat": {}, "G: sell when QQQ crosses VWAP": {"vwap": True}} if args.vwap else RULES
    from data_databento import BudgetExceeded, Databento
    bars = load_bars(None, BO.DATABENTO_START.year, SYMBOL, adjust="raw")
    sig, wide, _ = signals.simulate(bars, 1.0, BO.FLAT, STEP)
    under_all = {}
    if args.vwap:
        s1, _, _ = signals.simulate(bars, 1.0, BO.FLAT, 1)
        for d, g in s1.groupby("date"):
            under_all[d] = dict(zip(g["m"].astype(int), zip(g["price"], g["vwap"])))
    today = pd.Timestamp.now(tz="America/New_York").date()
    sig = sig[(sig["date"] >= BO.DATABENTO_START) & (sig["date"] < today)]
    dbn = Databento()
    rows, stopped = [], None
    days = sorted(sig["date"].unique())
    for i, d in enumerate(days):
        ds = sig[sig["date"] == d]
        syms = {U.long_contract(SYMBOL, d, r.price, int(r.target), 0) for r in ds.itertuples() if int(r.target) != 0 and r.m <= BO.LAST_ENTRY}
        if not syms:
            continue
        try:
            prices = BO.option_prices(dbn.day(sorted(syms), d))
        except BudgetExceeded as e:
            stopped = f"data budget reached at {d}: {e}"
            break
        except Exception as e:
            if "license" not in str(e).lower():
                raise
            stopped = f"data not available from {d}"
            break
        closes = wide.loc[d].values
        for cname, cost in C.OPTION_COSTS.items():
            for name, rule in rules.items():
                for t in simulate_day(ds, d, prices, rule, cost, closes, under_all.get(d)):
                    rows.append({"cost": cname, "key": name, **t})
        if i % 100 == 0:
            print(f"{d} ({i}/{len(days)})", flush=True)
    tr = pd.DataFrame(rows)
    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    fname = "optexits_vwap" if args.vwap else "optexits"
    tr.to_csv(out / f"{fname}_trades.csv", index=False)
    split = days[len(days) // 2]
    L = ["# Study 50: when to sell and when to add, QQQ options seat", "",
         f"Real QQQ same-day quotes {days[0]} to {days[-1]}; halves split at {split}. Hourly entries as the live seat; the contract is "
         "watched every minute in between. r = profit per dollar paid. Rules fixed before the run (top of research_optexits.py)."
         + (f" Stopped early: {stopped}." if stopped else ""), "",
         "| Rule | Trades | Avg r, first half | Avg r, second half | Avg r, Schwab costs (second half) | Exits by the rule |", "|---|---|---|---|---|---|"]
    for name in rules:
        a = tr[(tr["cost"] == "alpaca") & (tr["key"] == name)]
        s = tr[(tr["cost"] == "schwab") & (tr["key"] == name)]
        d = pd.to_datetime(a["date"]).dt.date
        ds_ = pd.to_datetime(s["date"]).dt.date
        fired = (a["reason"].isin(["stop", "take", "vwap"])).mean() if len(a) else 0
        L.append(f"| {name} | {len(a)} | {a[d < split]['r'].mean():+.3f} | {a[d >= split]['r'].mean():+.3f} | "
                 f"{s[ds_ >= split]['r'].mean():+.3f} | {fired:.0%} |")
    (out / f"{fname}_summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
