"""
Seats 2 and 3: 0DTE option variants on real option prices, walk-forward. SPY by default.

  python backtest_options.py                 # SPY; needs ALPACA_KEY / ALPACA_SECRET (+ DATABENTO_KEY)
  python backtest_options.py --symbol QQQ    # QQQ (daily expirations also began Nov 14, 2022)
Writes results/options_summary.md, results/options_trades.csv, results/live_params.json
(other symbols: results/options_<sym>_summary.md, options_<sym>_trades.csv, live_params_<sym>.json)

Walk-forward: every variant is scored on the FIRST half of the data only. The best one per seat
is then run, with the bet size picked on the first half, on the SECOND half it has never seen.
That second-half result is the honest number. live_params.json tells the live bot what to trade.

Fills: option 1-minute bar close at the decision minute, plus slippage and fees per leg per side.
No trade in the 10 minutes before an entry = skipped. Entries end at the 15:00 check (Alpaca rejects
new 0DTE SPY orders after 3:30 PM ET). Exits at the 15:30 check at the latest (before Alpaca's
3:45 PM expiration auto-liquidation for SPY).
"""
from __future__ import annotations

import argparse
import json
import os
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

import config as C
import options_util as U
import signals
import sizing
from backtest import load_bars

OUT = Path(__file__).parent / "results"
ALPACA_START = pd.Timestamp("2024-02-01").date()     # Alpaca option history begins Feb 2024
DATABENTO_START = pd.Timestamp("2022-11-14").date()  # SPY and QQQ got expirations every weekday from Nov 14, 2022
SYMBOL = C.SYMBOL                                    # set by --symbol
DTE = 0                                              # set by --dte: 0 = same-day expiry, 1 = next trading day (Study 11)
EXPIRY: dict = {}                                    # trading day -> expiry of the contracts traded that day


def exp(date):
    return EXPIRY.get(date, date) if DTE else date
STALE_MIN = 10
LAST_ENTRY, FLAT = 330, 360
VMS = [1.0, 1.5]
LONG_OFFSETS = [0, 1, 2, 3, 5]
CREDIT_SET = [(0, 1), (1, 1), (2, 1)]
MIN_TRADES = 30


def variants():
    for vm in VMS:
        for off in LONG_OFFSETS:
            yield "long", vm, {"strike_offset": off}
        for so, w in CREDIT_SET:
            yield "credit", vm, {"short_offset": so, "width": w}


def vkey(seat, vm, p):
    return f"{seat} vm{vm} " + " ".join(f"{k}={v}" for k, v in p.items())


def option_prices(day_df: pd.DataFrame) -> dict:
    """symbol -> {minute: (bid, ask)} for Databento quotes, or {minute: last trade} for Alpaca bars."""
    out = {}
    if day_df is None or day_df.empty:
        return out
    if "bid" in day_df.columns:
        for sym, g in day_df.groupby("symbol"):
            out[sym] = {int(m): (0.0 if pd.isna(b) else float(b), 0.0 if pd.isna(a) else float(a))
                        for m, b, a in zip(g["m"], g["bid"], g["ask"])}
    else:
        for sym, g in day_df.groupby("symbol"):
            mins = [(t.hour - 9) * 60 + t.minute - 30 + 1 for t in g.index]
            out[sym] = dict(zip(mins, g["close"].values))
    return out


def quote(prices, sym, m, cost, spot=None, allow_stale=False):
    """Executable (bid, ask, age_minutes). Quotes: real bid/ask. Trade bars: last trade -/+ slippage.
    Entries need data from the last STALE_MIN minutes. Exits fall back to stale data, then intrinsic value."""
    series = prices.get(sym, {})
    for back in range(0, m):
        v = series.get(m - back)
        if v is None:
            continue
        if back > STALE_MIN and not allow_stale:
            break
        if isinstance(v, tuple):
            b, a = v
            s = cost.get("quote_slip", 0.0)
            if a <= 0 and not allow_stale:
                return None, None, None
        else:
            b = a = float(v)
            s = cost["slip"]
        return max(b - s, 0.0), a + s, back
    if allow_stale and spot is not None:
        iv = U.intrinsic(sym, spot)
        return iv, iv, -1
    return None, None, None


def needed_symbols(day_sigs: dict, date) -> set:
    syms = set()
    for vm, ds in day_sigs.items():
        for r in ds.itertuples():
            if r.target != 0 and r.target != r.pos_before and r.m <= LAST_ENTRY:
                for off in LONG_OFFSETS:
                    syms.add(U.long_contract(SYMBOL, exp(date), r.price, r.target, off))
                for so, w in CREDIT_SET:
                    syms.update(U.credit_spread(SYMBOL, exp(date), r.price, r.target, so, w))
    return syms


def simulate_day(day_sig, date, prices, closes, seat, p, cost, min_credit=0.10):
    """One contract (or one spread) per trade. r = P&L / money at risk."""
    fee = cost["fee"]
    out, open_t = [], None

    def close(m, reason):
        nonlocal open_t
        t, spot = open_t, closes[m - 1]
        if seat == "long":
            bid, _, age = quote(prices, t["sym"], m, cost, spot, True)
            proceeds = bid * 100 - fee
            pnl = proceeds - t["outlay"]
            r = pnl / t["outlay"]
        else:
            _, ask_s, a1 = quote(prices, t["short"], m, cost, spot, True)
            bid_l, _, a2 = quote(prices, t["long"], m, cost, spot, True)
            debit = min(max(ask_s - bid_l, 0.0), t["width"])
            pnl = (t["credit"] - debit) * 100 - 4 * fee
            r = pnl / t["risk"]
            age = min(a1, a2)
        out.append({**t, "date": date, "exit_m": m, "reason": reason, "pnl": round(pnl, 2),
                    "r": round(r, 5), "stale_exit": age == -1})
        open_t = None

    for row in day_sig.itertuples():
        m = row.m
        if row.target != row.pos_before:
            if open_t:
                close(m, "signal")
            if row.target != 0 and m <= LAST_ENTRY:
                if seat == "long":
                    sym = U.long_contract(SYMBOL, exp(date), row.price, row.target, p["strike_offset"])
                    _, ask, _ = quote(prices, sym, m, cost)
                    if ask:
                        open_t = {"sym": sym, "side": row.target, "entry_m": m, "entry": ask,
                                  "outlay": ask * 100 + fee}
                else:
                    s_sym, l_sym = U.credit_spread(SYMBOL, exp(date), row.price, row.target, p["short_offset"], p["width"])
                    bid_s, _, _ = quote(prices, s_sym, m, cost)
                    _, ask_l, _ = quote(prices, l_sym, m, cost)
                    if bid_s is not None and ask_l:
                        credit = bid_s - ask_l
                        if min_credit <= credit < p["width"]:
                            open_t = {"short": s_sym, "long": l_sym, "side": row.target, "entry_m": m,
                                      "credit": credit, "width": p["width"],
                                      "risk": (p["width"] - credit) * 100 + 4 * fee}
        if m >= FLAT and open_t:
            close(m, "flat_1530")
    return out


def daily_lists(tr: pd.DataFrame, days: list) -> list[list[float]]:
    g = tr.sort_values(["date", "entry_m"]).groupby("date")["r"].apply(list).to_dict() if len(tr) else {}
    return [g.get(d, []) for d in days]


def fx(x: float) -> str:
    return f"{x:.2f}x" if x < 100 else (f"{x:,.0f}x" if x < 1e6 else f"{x:.1e}x")


def growth_per_year(g_trade: float, n_trades: int, n_days: int) -> float:
    return float(np.exp(g_trade * n_trades / max(n_days, 1) * 252)) if n_trades else 1.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv")
    ap.add_argument("--symbol", default=C.SYMBOL)
    ap.add_argument("--dte", type=int, default=0, choices=[0, 1],
                    help="1 = trade next-day contracts on the same signal and timing (Study 11)")
    ap.add_argument("--step", type=int, default=30, choices=[30, 60],
                    help="minutes between decisions; 60 = hourly, 10:00 to 15:00, flat 15:30 (Study 28)")
    args = ap.parse_args()
    global SYMBOL, DTE
    SYMBOL = args.symbol.upper()
    DTE = args.dte
    suffix = ("_1dte" if DTE else "") + (f"_step{args.step}" if args.step != 30 else "")
    tag = ("" if SYMBOL == "SPY" and not suffix else f"_{SYMBOL.lower()}") + suffix   # workflow commits options_<sym><suffix>_*
    seat_root = ("mom" if SYMBOL == "SPY" else f"mom_{SYMBOL.lower()}") + suffix

    use_db = bool(os.environ.get("DATABENTO_KEY")) and not args.csv
    start = DATABENTO_START if use_db else ALPACA_START
    source = "Databento OPRA minute quotes (fills at bid/ask)" if use_db else "Alpaca option trade bars (fills at last trade +/- slippage)"
    # raw prices: strikes must come from the price that actually traded (SPY and QQQ have had no splits)
    bars = load_bars(args.csv, start.year - 1 if start.month <= 2 else start.year, SYMBOL, adjust="raw")
    OPTIONS_START = start
    sigs, wide = {}, None
    for vm in VMS:
        # Study 28 (rules fixed 2026-12-05 before the run): hourly decisions 10:00 to 15:00, options flat by
        # the 15:30 row as always; same grid, costs and walk-forward as Study 7.
        s, w, _ = signals.simulate(bars, vm, FLAT if args.step != 30 else None, args.step)
        sigs[vm] = s[s["date"] >= OPTIONS_START]
        wide = w if wide is None else wide
    days = sorted(sigs[VMS[0]]["date"].unique())
    # Historical option data stops at the previous session: today's needs a live data license.
    today = pd.Timestamp.now(tz="America/New_York").date()
    days = [d for d in days if d < today]
    if DTE:
        # Study 11 (rules fixed 2026-12-05 before the run): same signal, grid, entries (to 15:00) and exits
        # (by 15:30) as Study 7; only the contract changes to the one expiring the next trading day.
        EXPIRY.update(zip(days[:-1], days[1:]))
        days = days[:-1]
    if len(days) < 60:
        raise SystemExit("not enough option history")

    if use_db:
        from data_databento import BudgetExceeded, Databento
        dbn = Databento()
        loader = dbn.day
        # Price the whole download before buying any of it.
        est, plan_days = 0.0, 0
        for d in days:
            syms = needed_symbols({vm: sigs[vm][sigs[vm]["date"] == d] for vm in VMS}, d)
            if syms:
                est += dbn.estimate(sorted(syms), d)
                plan_days += 1
        OUT.mkdir(exist_ok=True)
        msg = (f"Databento option quotes needed: {plan_days} days, estimated ${est:.2f} "
               f"(budget ${dbn.budget:.0f}; new accounts get $125 free).")
        (OUT / f"databento_estimate{tag}.md").write_text(msg + "\n")
        print(msg, flush=True)
        if est > dbn.budget:
            (OUT / f"options{tag}_summary.md").write_text(f"# Options backtest not run\n\n{msg}\nRaise the repo variable "
                                                    "DATABENTO_BUDGET or shorten the date range.\n")
            raise SystemExit(msg)
    else:
        from data import load_option_day as loader
        BudgetExceeded = RuntimeError
    rows, stopped = [], None
    for i, date in enumerate(days):
        day_sigs = {vm: sigs[vm][sigs[vm]["date"] == date] for vm in VMS}
        syms = needed_symbols(day_sigs, date)
        if not syms:
            continue
        try:
            prices = option_prices(loader(sorted(syms), date))
        except BudgetExceeded as e:
            stopped = f"Data budget reached at {date}: {e}"
            print(stopped)
            days = [d for d in days if d < date]
            break
        except Exception as e:                      # e.g. a day not yet released to historical data
            if "license" not in str(e).lower():
                raise
            stopped = f"Data not available from {date} on: {str(e).splitlines()[0]}"
            print(stopped)
            days = [d for d in days if d < date]
            break
        closes = wide.loc[date].values
        for cname, cost in C.OPTION_COSTS.items():
            for seat, vm, p in variants():
                for t in simulate_day(day_sigs[vm], date, prices, closes, seat, p, cost):
                    rows.append({"cost": cname, "key": vkey(seat, vm, p), "seat": seat, "vm": vm,
                                 "params": json.dumps(p), **t})
        if i % 50 == 0:
            print(f"{date} ({i}/{len(days)})", flush=True)

    tr = pd.DataFrame(rows)
    OUT.mkdir(exist_ok=True)
    tr.to_csv(OUT / f"options{tag}_trades.csv", index=False)

    split = days[len(days) // 2]
    sel_days, test_days = [d for d in days if d < split], [d for d in days if d >= split]
    base = tr[tr["cost"] == "alpaca"]

    L = [f"# {SYMBOL} {'1DTE (next-day expiry)' if DTE else '0DTE'} options walk-forward", "", f"Source: {source}." + (f" {stopped}" if stopped else ""), "",
         f"Real {SYMBOL} 0DTE prices {days[0]} to {days[-1]}. **Pick half:** {sel_days[0]} to {sel_days[-1]}. "
         f"**Test half (unseen):** {test_days[0]} to {test_days[-1]}.", "",
         "r = profit / money at risk per trade. Kelly = growth-maximizing % of bankroll to risk per trade.", "",
         "## Every variant (Alpaca costs)", "",
         "| Variant | Pick: trades | win % | avg r | Kelly | growth/yr at Kelly | Test: trades | avg r | growth/yr at pick-half Kelly |",
         "|---|---|---|---|---|---|---|---|---|"]
    scored = []
    for key, g in base.groupby("key"):
        a = g[g["date"] < split]
        b = g[g["date"] >= split]
        f, gt = sizing.kelly(a["r"].values)
        gy = growth_per_year(gt, len(a), len(sel_days))
        fb = min(f, C.MAX_RISK_PCT)
        test_res = sizing.compound(daily_lists(b, test_days), fb) if fb > 0 else {"final": 1.0}
        test_gy = test_res["final"] ** (252 / len(test_days))
        scored.append((key, g["seat"].iloc[0], g["vm"].iloc[0], json.loads(g["params"].iloc[0]), len(a), f, gy))
        L.append(f"| {key} | {len(a)} | {(a.r > 0).mean() if len(a) else 0:.0%} | {a.r.mean() if len(a) else 0:+.3f} | "
                 f"{f:.1%} | {fx(gy)} | {len(b)} | {b.r.mean() if len(b) else 0:+.3f} | {fx(test_gy)} |")

    params = {"generated": datetime.utcnow().isoformat(timespec="seconds") + "Z",
              "pick_half": [str(sel_days[0]), str(sel_days[-1])], "test_half": [str(test_days[0]), str(test_days[-1])]}
    for seat, live_name in [("long", f"{seat_root}_long_0dte"), ("credit", f"{seat_root}_credit_0dte")]:
        cands = [s for s in scored if s[1] == seat and s[4] >= MIN_TRADES and s[5] > 0]
        L += ["", f"## Seat {live_name}", ""]
        if not cands:
            L.append("No variant showed an edge on the pick half. Seat sits at probe size.")
            params[live_name] = {"risk_pct": C.PROBE_RISK_PCT, "oos_pass": False, "note": "no edge in pick half"}
            continue
        key, _, vm, p, n, f, gy = max(cands, key=lambda s: s[6])
        f_live = min(f, C.MAX_RISK_PCT)
        L += [f"**Picked on first half:** `{key}` | Kelly {f:.1%} -> risk {f_live:.1%} of bankroll per trade", ""]
        test_ok = True
        for cname in C.OPTION_COSTS:
            b = tr[(tr["cost"] == cname) & (tr["key"] == key) & (tr["date"] >= split)]
            res = sizing.compound(daily_lists(b, test_days), f_live)
            if cname == "alpaca":
                test_ok = res["final"] > 1.0
            end = 1000 * res["final"]
            L.append(f"- Test half, {cname} costs, {len(b)} trades: $1,000 -> {'$' + format(end, ',.0f') if end < 1e9 else format(end, '.1e')} | "
                     f"max drawdown {res['mdd']:.0%} | +100% days {res['up100']} | -50% days {res['down50']} | "
                     f"{'BUSTED on day ' + str(res['busted_day']) if res['busted_day'] is not None else 'never busted'}")
        b = base[(base["key"] == key) & (base["date"] >= split)]
        L += ["", "Bet-size menu on the test half (2,000 reshuffled years, Alpaca costs):", ""]
        L += sizing.table(daily_lists(b, test_days), f)
        params[live_name] = {"vm": vm, **p, "risk_pct": round(f_live if test_ok else C.PROBE_RISK_PCT, 4),
                             "kelly_pick_half": round(f, 4), "oos_pass": bool(test_ok)}
        if not test_ok:
            L.append("")
            L.append(f"**Failed on unseen data.** Live seat drops to probe size ({C.PROBE_RISK_PCT:.0%}).")

    (OUT / f"live_params{tag}.json").write_text(json.dumps(params, indent=2))
    (OUT / f"options{tag}_summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
