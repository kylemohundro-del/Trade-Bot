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

Study 59 (written 2026-12-06, before its run; --pricing; Kyle's question about the options' own price and
  decay): at each hourly entry, the price of the at-the-money straddle (call + put, mid) divided by QQQ's
  price is the move the options expect by expiry. Compare it with QQQ's actual move from that minute to
  15:30 averaged over the previous 14 days. ratio = expected / actual.
    H  buy only when ratio < 1 (options cheap for the moves QQQ has been making)
    I  buy only when ratio > 1 (options expensive)                                       2 trials
  Exits as the base seat.

Study 61 (written 2026-12-06, before its run; --sizing; Study 59's lead): every signal is traded as the
  base seat, but the bet is sized by the same ratio: 1.5x when ratio < 1 (cheap), 0.5x when ratio > 1
  (expensive), 1x when the ratio cannot be computed.
    J  that sizing; r is reported per dollar of the normal (1x) bet, so a 1.5x trade counts 1.5x   1 trial

Studies 101 to 104 (written 2026-12-06, before their run; --batch2; contracts already downloaded only, so
  no new data cost): the base seat with
    K  (101) the QQQ buying-pressure filter on entries (Study 71: last 30 minute bars closing on the side's
       half of their range)
    L  (102) entries only at 10:00 to 13:00 (no 14:00 or 15:00 entries, when same-day options decay fastest)
    N  (103) hold to 15:45 in place of 15:30
    O  (104) entries only when QQQ is past the band edge by at least 0.1 of a normal 30-minute move
                                                                                                  4 trials

Study 199 (written 2026-12-06, before its run; --batch3; contracts already downloaded): the base seat with
    P  no entries the day after a shock (yesterday's QQQ range over twice its 14-day average)
    Q  entries only when QQQ's 14-day volatility is below its 1-year median
    R  entries only at 10:00 and 11:00
    S  entries only on the side the 10:00 decision took
    T  sold at 15:00 in place of 15:30                                                            5 trials

  python research_optexits.py [--vwap | --pricing | --sizing]           # on GitHub (Databento + Alpaca keys); writes results/optexits_* (or optexits_vwap_*)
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
import strategy as S
from backtest import load_bars

ROOT = Path(__file__).parent
RULES = {"base: Study 28 seat": {}, "A: stop at -30%": {"stop": 0.30}, "B: stop at -50%": {"stop": 0.50},
         "C: take profit at +50%": {"take": 0.50}, "D: take profit at +100%": {"take": 1.00},
         "E: stop -50%, take profit +100%": {"stop": 0.50, "take": 1.00}, "F: add one contract at +50%": {"add": 0.50}}
SYMBOL, STEP = "QQQ", 60


def simulate_day(day_sig: pd.DataFrame, date, prices: dict, rule: dict, cost: dict, closes, under=None, ratio=None) -> list[dict]:
    """under: minute -> (QQQ price, VWAP), needed only for the VWAP rule."""
    fee = cost["fee"]
    rows = {int(r.m): r for r in day_sig.itertuples()}
    out, t, blocked_side = [], None, 0
    flat = rule.get("flat", BO.FLAT)

    def close(m, reason):
        nonlocal t
        bid, _, _ = BO.quote(prices, t["sym"], m, cost, closes[m - 1], True)
        bid = bid or 0.0
        pnl = bid * 100 * t["qty"] - fee * t["qty"] - t["outlay"]
        w = t.get("w", 1.0)
        out.append({"date": date, "entry_m": t["m"], "exit_m": m, "reason": reason, "qty": t["qty"], "sym": t["sym"], "entry": t["entry"],
                    "pnl": round(pnl * w, 2), "r": round(pnl / t["outlay"] * w, 5), "w": w})
        t = None

    for m in range(30, flat + 1):
        is_dec = m in rows and not (m == BO.FLAT and flat != BO.FLAT)
        if not is_dec and m == flat:
            if t:
                close(m, "flat")
            continue
        if t and not is_dec and rule.get("vwap") and under and m in under:
            up, uv = under[m]
            if (t["side"] > 0 and up < uv) or (t["side"] < 0 and up > uv):
                close(m, "vwap")                         # may buy again at the next decision
                continue
        if t and not is_dec:                             # watch between decisions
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
        if not is_dec:
            continue
        r = rows[m]
        if m >= flat or int(r.target) == 0:
            blocked_side = 0 if int(r.target) == 0 else blocked_side
            if t:
                close(m, "flat" if m >= flat else "signal")
            continue
        if int(r.target) != blocked_side:
            blocked_side = 0
        if t and t["side"] != int(r.target):
            close(m, "signal")
        if not t and not blocked_side and m <= rule.get("last_entry", BO.LAST_ENTRY):
            if rule.get("pressure") and not S.pressure_ok(float(getattr(r, "press", 0.5)), int(r.target)):
                continue
            if rule.get("skipcol") and bool(getattr(r, rule["skipcol"], False)):
                continue
            if rule.get("dayside") and int(r.target) != int(getattr(r, "side10", 0)):
                continue
            if rule.get("strength"):
                s30 = float(getattr(r, "s30", np.nan))
                ok = r.price > r.ub * (1 + 0.1 * s30) if int(r.target) > 0 else r.price < r.lb * (1 - 0.1 * s30)
                if not (np.isfinite(s30) and ok):
                    continue
            if rule.get("filter"):
                x = (ratio or {}).get(m)
                if x is None or (rule["filter"] == "cheap" and not x < 1) or (rule["filter"] == "rich" and not x > 1):
                    continue
            sym = U.long_contract(SYMBOL, date, r.price, int(r.target), 0)
            _, ask, _ = BO.quote(prices, sym, m, cost)
            if ask:
                t = {"sym": sym, "side": int(r.target), "m": m, "entry": ask, "qty": 1, "outlay": ask * 100 + fee, "added": False}
                if rule.get("size"):
                    x = (ratio or {}).get(m)
                    t["w"] = 1.0 if x is None else rule["size"][0] if x < 1 else rule["size"][1] if x > 1 else 1.0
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
    ap.add_argument("--pricing", action="store_true")
    ap.add_argument("--sizing", action="store_true")
    ap.add_argument("--batch2", action="store_true")
    ap.add_argument("--batch3", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        return selftest()
    rules = ({"base: Study 28 seat": {}, "G: sell when QQQ crosses VWAP": {"vwap": True}} if args.vwap else
             {"base: Study 28 seat": {}, "H: buy only when options are cheap": {"filter": "cheap"},
              "I: buy only when options are expensive": {"filter": "rich"}} if args.pricing else
             {"base: Study 28 seat": {}, "J: 1.5x when options cheap, 0.5x when expensive": {"size": (1.5, 0.5)}} if args.sizing else
             {"base: Study 28 seat": {}, "K: pressure filter": {"pressure": True}, "L: entries 10:00 to 13:00": {"last_entry": 210},
              "N: hold to 15:45": {"flat": 375}, "O: 0.1 x 30-min move past the band": {"strength": True}} if args.batch2 else
             {"base: Study 28 seat": {}, "P: skip the day after a shock": {"skipcol": "after_shock"}, "Q: low volatility only": {"skipcol": "high_vol"},
              "R: entries at 10:00 and 11:00": {"last_entry": 90}, "S: with the 10:00 side": {"dayside": True},
              "T: sold at 15:00": {"flat": 330}} if args.batch3 else RULES)
    priced = args.pricing or args.sizing
    from data_databento import BudgetExceeded, Databento
    bars = load_bars(None, BO.DATABENTO_START.year, SYMBOL, adjust="raw")
    sig, wide, _ = signals.simulate(bars, 1.0, BO.FLAT, STEP)
    if args.batch3:
        dl = S.daily_table(bars).loc[wide.index]
        hi = bars.groupby((bars.index + pd.Timedelta(minutes=1)).date)["high"].max().reindex(dl.index)
        lo = bars.groupby((bars.index + pd.Timedelta(minutes=1)).date)["low"].min().reindex(dl.index)
        rg = (hi - lo) / dl["open"]
        shock = (rg > 2 * rg.rolling(14).mean().shift(1)).shift(1, fill_value=False)
        v14 = dl["ret"].rolling(14).std()
        high_vol = (v14 > v14.rolling(252, min_periods=120).median()).shift(1, fill_value=False)
        side10 = sig[sig["m"] == 30].set_index("date")["target"]
        sig["after_shock"], sig["high_vol"] = sig["date"].map(shock).fillna(False), sig["date"].map(high_vol).fillna(False)
        sig["side10"] = sig["date"].map(side10).fillna(0).astype(int)
    if args.batch2:
        sig = signals.add_pressure(sig, bars)
        s30 = np.log(wide[390]).diff().rolling(14).std().shift(1) * np.sqrt(30 / 390)
        sig["s30"] = sig["date"].map(s30)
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
    # actual move from minute m to 15:30, averaged over the previous 14 days (Study 59)
    fwd = {m: (wide[BO.FLAT] / wide[m] - 1).abs().rolling(14, min_periods=10).mean().shift(1) for m in range(30, BO.LAST_ENTRY + 1, STEP)}
    for i, d in enumerate(days):
        ds = sig[sig["date"] == d]
        syms = {U.long_contract(SYMBOL, d, r.price, int(r.target), 0) for r in ds.itertuples() if int(r.target) != 0 and r.m <= BO.LAST_ENTRY}
        if priced:
            syms |= {U.long_contract(SYMBOL, d, r.price, side, 0) for r in ds.itertuples() if int(r.target) != 0 and r.m <= BO.LAST_ENTRY for side in (1, -1)}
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
        ratio = {}
        if priced:
            for r in ds.itertuples():
                m = int(r.m)
                if int(r.target) == 0 or m > BO.LAST_ENTRY or m not in fwd:
                    continue
                c = BO.quote(prices, U.long_contract(SYMBOL, d, r.price, 1, 0), m, C.OPTION_COSTS["alpaca"])
                pq = BO.quote(prices, U.long_contract(SYMBOL, d, r.price, -1, 0), m, C.OPTION_COSTS["alpaca"])
                act = fwd[m].get(d, np.nan)
                if c[0] and c[1] and pq[0] and pq[1] and np.isfinite(act) and act > 0:
                    ratio[m] = ((c[0] + c[1]) / 2 + (pq[0] + pq[1]) / 2) / r.price / act
        for cname, cost in C.OPTION_COSTS.items():
            for name, rule in rules.items():
                for t in simulate_day(ds, d, prices, rule, cost, closes, under_all.get(d), ratio):
                    rows.append({"cost": cname, "key": name, **t})
        if i % 100 == 0:
            print(f"{d} ({i}/{len(days)})", flush=True)
    tr = pd.DataFrame(rows)
    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    fname = ("optexits_vwap" if args.vwap else "optexits_pricing" if args.pricing else "optexits_sizing" if args.sizing else
             "optexits_batch2" if args.batch2 else "optexits_batch3" if args.batch3 else "optexits")
    tr.to_csv(out / f"{fname}_trades.csv", index=False)
    split = days[len(days) // 2]
    title = ("Study 199: five entry and exit changes" if args.batch3 else "Studies 101 to 104: four entry and exit changes" if args.batch2 else "Study 61: bet size by option price" if args.sizing else "Study 59: option pricing filter" if args.pricing else
             "Study 57: VWAP exit" if args.vwap else "Study 50: when to sell and when to add")
    L = [f"# {title}, QQQ options seat", "",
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
