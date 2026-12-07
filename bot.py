"""
The paper bot: one signal family (intraday momentum), several seats, Alpaca PAPER account.
run_day.py calls main() once per decision (10:00, 10:30 ... 15:30 ET) and once at 15:55 to close everything.

Analyst  strategy.decide() on each seat's symbol (the same code the backtests run).
Seats    config.SEATS: shares seats (fixed capital, volatility-sized) and 0DTE option seats (compounding bankrolls).
Risk     shares sized by config.SIZE_MULT with a 4x cap per seat; option bets from config or results/live_params*.json;
         options flat at 15:30, everything flat at 15:55, malfunction breaker at -10% of the account in a day.
Ledger   logs/trades.csv, logs/seats.json (bankrolls, busts), logs/report.md (scoreboard), logs/decisions.csv.
"""
from __future__ import annotations

import csv
import json
import os
import time
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd

import broker as B
import config as C
import options_util as U
import strategy as S
from alpaca.trading.enums import PositionIntent
from data import fetch_minutes

ET = ZoneInfo("America/New_York")
ROOT = Path(__file__).parent
LOGS = ROOT / "logs"
STATE = LOGS / "state.json"
SEATS_FILE = LOGS / "seats.json"
PARAMS_DIR = ROOT / "results"          # live_params.json (SPY) plus live_params_<sym>.json per underlying
OPTION_KINDS = ("long_0dte", "credit_0dte")
OPTION_SEATS = tuple(s for s, c in C.SEATS.items() if c.get("kind") in OPTION_KINDS)
# credit seats first: when adopting lost positions, a spread's long leg must not be taken for a lone long
OPTION_SEATS = tuple(sorted(OPTION_SEATS, key=lambda s: C.SEATS[s]["kind"] != "credit_0dte"))


# ---------------- files ----------------
def log(name: str, row: dict):
    """Append a row to logs/<name>. Never raises: a logging problem must not stop a decision or an exit."""
    try:
        _log(name, row)
    except Exception as e:
        print(f"log ERROR {name}: {type(e).__name__}: {e} | row {row}", flush=True)


def _log(name: str, row: dict):
    LOGS.mkdir(exist_ok=True)
    path = LOGS / name
    new = not path.exists() or path.stat().st_size == 0
    fields = list(row.keys())
    if not new:
        with path.open(newline="") as f:
            head = next(csv.reader(f), [])
        if head and set(fields) - set(head):
            # a new column (e.g. decisions.csv "press"): rewrite the file once with the wider header.
            # Written to a temporary file and swapped in, so a failure cannot leave a half-written log.
            with path.open(newline="") as f:
                old = list(csv.DictReader(f))
            head += [k for k in fields if k not in head]
            tmp = path.with_suffix(path.suffix + ".tmp")
            with tmp.open("w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=head, restval="", extrasaction="ignore")
                w.writeheader()
                w.writerows(old)
            os.replace(tmp, path)
        fields = head or fields
    with path.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, restval="", extrasaction="ignore")
        if new:
            w.writeheader()
        w.writerow(row)


def read_json(path: Path, default):
    try:
        return json.loads(path.read_text())
    except Exception:
        return default


def write_json(path: Path, obj):
    """Written to a temporary file and swapped in: an interrupted write cannot leave a broken state file."""
    LOGS.mkdir(exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, indent=2))
    os.replace(tmp, path)


def option_root(sym: str) -> str:
    """OCC symbol -> underlying: ROOT + YYMMDD + C/P + 8-digit strike."""
    return sym[:-15]


def is_option(sym: str) -> bool:
    return len(sym) > 15 and sym[-8:].isdigit()


def all_params() -> dict:
    p = {}
    for f in sorted(PARAMS_DIR.glob("live_params*.json")):
        p.update(read_json(f, {}))
    return p


def seat_cfg(seat: str) -> dict:
    cfg = dict(C.SEATS[seat])
    if cfg.get("auto"):
        p = all_params().get(seat)
        if p:
            cfg.update({k: v for k, v in p.items() if k in ("vm", "strike_offset", "short_offset", "width", "risk_pct")})
            if p.get("oos_pass") and p.get("kelly_pick_half"):
                cfg["risk_pct"] = p["kelly_pick_half"] * C.KELLY_MULT
            cfg["risk_pct"] = min(float(cfg["risk_pct"]), C.MAX_RISK_PCT)
            cfg["oos_pass"] = p.get("oos_pass")
    cfg.setdefault("vm", C.VM)
    cfg.setdefault("symbol", C.SYMBOL)
    cfg.setdefault("kind", "shares")
    return cfg


def load_seats() -> dict:
    s = read_json(SEATS_FILE, {})
    for seat, cfg in C.SEATS.items():
        start = float(cfg.get("bankroll", cfg.get("capital", 0)))
        s.setdefault(seat, {"bankroll": start, "start": start, "peak": start, "busts": 0})
        if "capital" in cfg and s[seat]["start"] != start:
            # A shares seat was re-sized in config: move its books to the new size, keeping its profit so far.
            shift = start - s[seat]["start"]
            s[seat].update(bankroll=s[seat]["bankroll"] + shift, peak=s[seat]["peak"] + shift, start=start)
    return s


# ---------------- timing ----------------
def wait_for_decision(now: datetime, flatten_m: int):
    m = S.minute_index(now)
    if m >= flatten_m - 16:
        target = now.replace(hour=9, minute=30, second=0, microsecond=0) + timedelta(minutes=flatten_m)
        if (target - now).total_seconds() > 0:
            time.sleep((target - now).total_seconds())
        return datetime.now(ET), flatten_m
    nxt, prev = ((m // 30) + 1) * 30, (m // 30) * 30
    target_m = prev if (m - prev) <= 20 and prev >= 30 else nxt
    if target_m > 360:
        return now, -1
    target = now.replace(hour=9, minute=30, second=0, microsecond=0) + timedelta(minutes=target_m)
    wait = (target - now).total_seconds() + 15   # give the data feed time to publish the decision bar
    if wait > 6 * 60:
        return now, -1
    if wait > 0:
        time.sleep(wait)
    return datetime.now(ET), target_m


# ---------------- market data ----------------
def today_bars(now: datetime, symbol: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    """(history before today, today). Today = SIP up to 16 min ago + IEX for the last 16 min,
    with IEX volume scaled to SIP so VWAP stays consolidated-volume weighted."""
    today0 = now.replace(hour=0, minute=0, second=0, microsecond=0)
    hist = fetch_minutes(symbol, today0 - timedelta(days=30), today0, feed="sip", adjustment="split")
    return hist, intraday_bars(now, symbol)


def intraday_bars(now: datetime, symbol: str) -> pd.DataFrame:
    """Today's minute bars only (the stitched SIP + IEX feed described in today_bars)."""
    today0 = now.replace(hour=0, minute=0, second=0, microsecond=0)
    iex = fetch_minutes(symbol, today0, now, feed="iex")
    cutoff = now - timedelta(minutes=16)
    sip = fetch_minutes(symbol, today0, cutoff, feed="sip") if cutoff.hour * 60 + cutoff.minute > 9 * 60 + 31 else iex.iloc[0:0]
    if len(sip):
        last = sip.index[-1]
        overlap = iex[iex.index <= last]["volume"].sum()
        ratio = sip["volume"].sum() / overlap if overlap > 0 else 1.0
        tail = iex[iex.index > last].copy()
        tail["volume"] = tail["volume"] * ratio
        today = pd.concat([sip, tail])
    else:
        today = iex
    return today[~today.index.duplicated()].sort_index()


# ---------------- ledger ----------------
def record_close(ctx, seat: str, t: dict, qty: int, exit_px: float, pnl: float, reason: str):
    seats = ctx["seats"][seat]
    seats["bankroll"] = round(seats["bankroll"] + pnl, 2)
    seats["peak"] = max(seats["peak"], seats["bankroll"])
    log("trades.csv", {
        "date": ctx["today"], "seat": seat, "side": t["side"], "symbols": t["symbols"], "qty": qty,
        "entry_time": t["time"], "entry": round(t["entry"], 4), "exit_time": ctx["stamp"],
        "exit": round(exit_px, 4), "pnl": round(pnl, 2), "risked": round(t["risked"] * qty / t["qty"], 2),
        "r": round(pnl / (t["risked"] * qty / t["qty"]), 4) if t["risked"] else 0.0,
        "bankroll_after": seats["bankroll"], "reason": reason,
    })
    t["qty"] -= qty
    t["risked"] = t["risked"] * t["qty"] / (t["qty"] + qty) if t["qty"] else 0
    if t["qty"] <= 0:
        ctx["state"]["open"].pop(seat, None)
    if seat in OPTION_SEATS and seats["bankroll"] < 0.10 * seats["start"]:
        seats["busts"] += 1
        log("busts.csv", {"time": ctx["stamp"], "seat": seat, "bankroll": seats["bankroll"], "bust_no": seats["busts"]})
        seats["bankroll"] = seats["peak"] = seats["start"]


def held_qty(ctx, symbol: str) -> int:
    return abs(ctx["positions"].get(symbol, 0))


# ---------------- reconciliation ----------------
def reconcile(ctx):
    """Make each shares seat's ledger match what the broker actually holds. Guards against a lost
    state file (e.g. a failed git push between the morning and afternoon jobs) double-buying."""
    held = B.position_details(ctx["tc"])
    for seat, cfg in C.SEATS.items():
        if not cfg.get("enabled") or cfg.get("kind", "shares") != "shares":
            continue
        sym = cfg["symbol"]
        t = ctx["state"]["open"].get(seat)
        ledger = (t["side"] * t["qty"]) if t else 0
        qty, avg = held.get(sym, (0, 0.0))
        if qty == ledger:
            continue
        log("reconcile.csv", {"time": ctx["stamp"], "seat": seat, "symbol": sym, "ledger_qty": ledger, "broker_qty": qty})
        if qty == 0:
            ctx["state"]["open"].pop(seat, None)
        else:
            ctx["state"]["open"][seat] = {"side": 1 if qty > 0 else -1, "symbols": sym, "qty": abs(qty), "entry": avg,
                                          "risked": float(cfg["capital"]), "time": ctx["stamp"] + " (reconciled)"}
    adopt_options(ctx, held)


def adopt_options(ctx, held: dict):
    """Option positions the ledger doesn't know (lost state file), matched to seats by underlying:
    a short leg plus a long leg of the same expiry and type is that underlying's credit seat's spread;
    a lone long contract is its long seat's."""
    st = ctx["state"]["open"]
    known = set()
    for seat in OPTION_SEATS:
        if seat in st:
            known.update(st[seat]["symbols"].split("|"))
    unknown = {s: v for s, v in held.items() if is_option(s) and s not in known}
    for seat in OPTION_SEATS:               # credit seats come first
        if not unknown or seat in st:
            continue
        cfg = C.SEATS[seat]
        mine = {s: v for s, v in unknown.items() if option_root(s) == cfg.get("symbol", C.SYMBOL)}
        if cfg["kind"] == "credit_0dte":
            for short in [s for s, (q, _) in mine.items() if q < 0]:
                longs = [s for s, (q, _) in mine.items() if q > 0 and s[:-8] == short[:-8]]
                if not longs:
                    continue
                lng = longs[0]
                qty = abs(mine[short][0])
                credit = mine[short][1] - mine[lng][1]
                width = abs(int(short[-8:]) - int(lng[-8:])) / 1000
                st[seat] = {"side": 1 if short[-9] == "P" else -1, "symbols": f"{short}|{lng}", "qty": qty,
                            "entry": credit, "risked": (width - credit) * 100 * qty, "time": ctx["stamp"] + " (adopted)"}
                unknown.pop(short)
                unknown.pop(lng)
                log("reconcile.csv", {"time": ctx["stamp"], "seat": seat, "symbol": f"{short}|{lng}", "ledger_qty": 0, "broker_qty": qty})
                break
        else:
            for sym, (q, avg) in mine.items():
                if q > 0:
                    st[seat] = {"side": 1 if sym[-9] == "C" else -1, "symbols": sym, "qty": q, "entry": avg,
                                "risked": avg * 100 * q, "time": ctx["stamp"] + " (adopted)"}
                    unknown.pop(sym)
                    log("reconcile.csv", {"time": ctx["stamp"], "seat": seat, "symbol": sym, "ledger_qty": 0, "broker_qty": q})
                    break


def rebuild_signals(state: dict, held: dict):
    """After a lost state file mid-day, restart each signal from the side the shares seat is holding,
    so seats don't read a fake 'new signal' and open duplicate trades."""
    for seat, cfg in C.SEATS.items():
        if cfg.get("enabled") and cfg.get("kind", "shares") == "shares":
            q = held.get(cfg["symbol"], (0, 0.0))[0]
            if q:
                state["signal"][f"{cfg['symbol']}|{seat_cfg(seat)['vm']}"] = 1 if q > 0 else -1
    for seat in OPTION_SEATS:
        cfg = seat_cfg(seat)
        key = f"{cfg['symbol']}|{cfg['vm']}"
        if key not in state["signal"]:
            # options seat on a band width no shares seat uses: infer from any held contract's type
            for sym, (q, _) in held.items():
                if is_option(sym) and q and option_root(sym) == cfg["symbol"]:
                    state["signal"][key] = (1 if sym[-9] == "C" else -1) * (1 if q > 0 else -1)
                    break


# ---------------- seats ----------------
def seat_shares(ctx, seat, cfg, sig, force_close=False):
    """Shares follow the signal exactly (like the backtest), so a missed fill is retried at the next check."""
    st, sym = ctx["state"], cfg["symbol"]
    mk = ctx["mk"].get(sym, {})
    t = st["open"].get(seat)
    want = 0 if force_close else sig["target"]
    have = t["side"] if t else 0
    if want and want != have and cfg.get("entry_filter") == "pressure" and not S.pressure_ok(mk.get("press", 0.5), want):
        # Study 71/83: a new entry needs the last 30 minutes' bars closing on its side of their range
        log("skips.csv", {"time": ctx["stamp"], "seat": seat, "detail": f"pressure filter: no new {'long' if want > 0 else 'short'} "
                                                                        f"(close location {mk.get('press', 0.5):.2f})"})
        want = 0
        if have == want:
            return
    if have == want:
        return
    if t:
        px, filled = B.market(ctx["tc"], sym, t["qty"], "sell" if t["side"] > 0 else "buy", seat[:6])
        if filled:
            px = px or mk.get("price") or t["entry"]
            record_close(ctx, seat, t, filled, px, t["side"] * filled * (px - t["entry"]),
                         ctx.get("close_reason") or ("eod" if force_close else "signal"))
        if seat in st["open"]:
            log("skips.csv", {"time": ctx["stamp"], "seat": seat, "detail": "close not fully filled, retry"})
            return
    if want:
        qty = int(cfg["capital"] * mk["mult"] / mk["open"])
        if qty <= 0:
            return
        px, filled = B.market(ctx["tc"], sym, qty, "buy" if want > 0 else "sell", seat[:6])
        if not filled:
            log("skips.csv", {"time": ctx["stamp"], "seat": seat, "detail": "entry unfilled, retry next check"})
            return
        px = px or mk["price"]
        st["open"][seat] = {"side": want, "symbols": sym, "qty": filled, "entry": px,
                            "risked": filled * px / max(mk["mult"], 1e-9), "time": ctx["stamp"]}


def seat_long_0dte(ctx, seat, cfg, sig, force_close=False):
    st, tc = ctx["state"], ctx["tc"]
    t = st["open"].get(seat)
    changing = sig["target"] != sig["pos_before"]
    if t and (changing or force_close):
        sym = t["symbols"]
        if held_qty(ctx, sym) == 0:  # broker already closed it (e.g. expiration auto-liquidation)
            bid, ask = B.quotes([sym]).get(sym, (0, 0))
            px = (bid + ask) / 2 if ask else U.intrinsic(sym, ctx["mk"].get(cfg["symbol"], {}).get("price", 0))
            record_close(ctx, seat, t, t["qty"], px, (px - t["entry"]) * 100 * t["qty"], "closed_by_broker")
        else:
            px, filled = B.market(tc, sym, t["qty"], "sell", "lo", PositionIntent.SELL_TO_CLOSE)
            if filled:
                px = px if px is not None else B.quotes([sym]).get(sym, (0, 0))[0]
                record_close(ctx, seat, t, filled, px, (px - t["entry"]) * 100 * filled,
                             ctx.get("close_reason") or ("flat" if force_close else "signal"))
        if seat in st["open"]:
            log("skips.csv", {"time": ctx["stamp"], "seat": seat, "detail": "close not fully filled, retry"})
            return
    if changing:
        st["retry"].pop(seat, None)
    retry = st["retry"].get(seat) == sig["target"] and seat not in st["open"]
    if not ((changing or retry) and sig["target"]) or force_close or ctx["dm"] > C.OPTIONS_LAST_ENTRY:
        return
    if st["trades_today"].get(seat, 0) >= cfg["max_trades_per_day"]:
        return
    sym = U.long_contract(cfg["symbol"], ctx["date"], ctx["mk"][cfg["symbol"]]["price"], sig["target"], cfg["strike_offset"])
    bid, ask = B.quotes([sym]).get(sym, (0, 0))
    bank = ctx["seats"][seat]["bankroll"]
    budget = cfg["risk_pct"] * bank
    n = int(budget // (ask * 100)) if ask > 0 else 0
    if n == 0 and ask > 0 and cfg.get("oos_pass") is False:
        n = 1  # probe mode: one contract so the failed seat keeps producing live evidence
    if n == 0:
        log("skips.csv", {"time": ctx["stamp"], "seat": seat,
                          "detail": f"{sym} ask {ask}: budget ${budget:.0f} ({cfg['risk_pct']:.0%} of ${bank:.0f}) under 1 contract"})
        return
    px, filled = B.market(tc, sym, n, "buy", "lo", PositionIntent.BUY_TO_OPEN)
    if not filled:
        st["retry"][seat] = sig["target"]
        log("skips.csv", {"time": ctx["stamp"], "seat": seat, "detail": f"{sym} buy unfilled, retry next check"})
        return
    st["retry"].pop(seat, None)
    px = px or ask
    st["open"][seat] = {"side": sig["target"], "symbols": sym, "qty": filled, "entry": px,
                        "risked": px * 100 * filled, "time": ctx["stamp"]}
    st["trades_today"][seat] = st["trades_today"].get(seat, 0) + 1


def seat_credit_0dte(ctx, seat, cfg, sig, force_close=False):
    st, tc = ctx["state"], ctx["tc"]
    t = st["open"].get(seat)
    changing = sig["target"] != sig["pos_before"]
    if t and (changing or force_close):
        short_sym, long_sym = t["symbols"].split("|")
        if held_qty(ctx, short_sym) == 0:
            q = B.quotes([short_sym, long_sym])
            debit = max(sum(q[short_sym]) / 2 - sum(q[long_sym]) / 2, 0) if short_sym in q and long_sym in q else 0.0
            record_close(ctx, seat, t, t["qty"], debit, (t["entry"] - debit) * 100 * t["qty"], "closed_by_broker")
        else:
            debit, filled = B.spread(tc, short_sym, long_sym, t["qty"], "cr", opening=False)
            if filled:
                if debit is None:
                    q = B.quotes([short_sym, long_sym])
                    debit = q[short_sym][1] - q[long_sym][0]
                record_close(ctx, seat, t, filled, debit, (t["entry"] - debit) * 100 * filled, "flat" if force_close else "signal")
        if seat in st["open"]:
            log("skips.csv", {"time": ctx["stamp"], "seat": seat, "detail": "spread close not fully filled, retry"})
            return
    if changing:
        st["retry"].pop(seat, None)
    retry = st["retry"].get(seat) == sig["target"] and seat not in st["open"]
    if not ((changing or retry) and sig["target"]) or force_close or ctx["dm"] > C.OPTIONS_LAST_ENTRY:
        return
    if st["trades_today"].get(seat, 0) >= cfg["max_trades_per_day"]:
        return
    short_sym, long_sym = U.credit_spread(cfg["symbol"], ctx["date"], ctx["mk"][cfg["symbol"]]["price"], sig["target"],
                                          cfg["short_offset"], cfg["width"])
    q = B.quotes([short_sym, long_sym])
    if short_sym not in q or long_sym not in q:
        log("skips.csv", {"time": ctx["stamp"], "seat": seat, "detail": f"{short_sym} no quote"})
        return
    credit = q[short_sym][0] - q[long_sym][1]
    if not (cfg["min_credit"] <= credit < cfg["width"]):
        log("skips.csv", {"time": ctx["stamp"], "seat": seat, "detail": f"{short_sym} credit {credit:.2f} outside range"})
        return
    bank = ctx["seats"][seat]["bankroll"]
    budget = cfg["risk_pct"] * bank
    n = int(budget // ((cfg["width"] - credit) * 100))
    if n == 0 and cfg.get("oos_pass") is False:
        n = 1  # probe mode: one spread so the failed seat keeps producing live evidence
    if n == 0:
        log("skips.csv", {"time": ctx["stamp"], "seat": seat, "detail": f"budget ${budget:.0f} under 1 spread"})
        return
    filled_credit, filled = B.spread(tc, short_sym, long_sym, n, "cr", opening=True)
    if not filled:
        st["retry"][seat] = sig["target"]
        log("skips.csv", {"time": ctx["stamp"], "seat": seat, "detail": f"{short_sym} spread unfilled, retry next check"})
        return
    st["retry"].pop(seat, None)
    c = filled_credit if filled_credit is not None else credit
    st["open"][seat] = {"side": sig["target"], "symbols": f"{short_sym}|{long_sym}", "qty": filled, "entry": c,
                        "risked": (cfg["width"] - c) * 100 * filled, "time": ctx["stamp"]}
    st["trades_today"][seat] = st["trades_today"].get(seat, 0) + 1


KIND_FUNCS = {"shares": seat_shares, "long_0dte": seat_long_0dte, "credit_0dte": seat_credit_0dte}
SEAT_FUNCS = {seat: KIND_FUNCS[cfg.get("kind", "shares")] for seat, cfg in C.SEATS.items()}


def close_seats(ctx, seats_to_close, reason: str):
    for seat in seats_to_close:
        if seat in ctx["state"]["open"]:
            cfg = seat_cfg(seat)
            sig = ctx["sig"].get((cfg["symbol"], cfg["vm"]), {"target": 0, "pos_before": 0})
            SEAT_FUNCS[seat](ctx, seat, cfg, sig, force_close=True)


def sweep(ctx, reason: str, options_only: bool = False):
    left = B.positions(ctx["tc"])
    if options_only:
        left = {s: q for s, q in left.items() if len(s) > 6 and s[-8:].isdigit()}   # OCC option symbols only
    if not left:
        return
    for s in left:
        try:
            ctx["tc"].close_position(s)
        except Exception as e:
            log("skips.csv", {"time": ctx["stamp"], "seat": "sweep", "detail": f"{s}: {e}"})
    log("orders.csv", {"time": ctx["stamp"], "action": f"sweep_{reason}", "detail": json.dumps(left)})


def close_everything(reason: str):
    """Close every seat through its own ledger logic, then sweep what is left, and stop trading for the day.
    For emergencies outside the normal 15:55 close (the trading job is about to hit GitHub's time limit)."""
    tc = B.trading()
    now = datetime.now(ET)
    today = now.date().isoformat()
    state = read_json(STATE, {})
    if state.get("date") != today:
        state = {"date": today, "signal": {}, "open": {}, "halted": False, "done": [], "trades_today": {}, "retry": {}}
    seats = load_seats()
    ctx = {"tc": tc, "state": state, "seats": seats, "today": today, "date": now.date(), "dm": S.minute_index(now),
           "stamp": now.strftime("%Y-%m-%d %H:%M:%S"), "sig": {}, "positions": B.positions(tc), "mk": {}}
    try:
        reconcile(ctx)
        close_seats(ctx, list(SEAT_FUNCS), reason)
        sweep(ctx, reason)
        state["halted"] = True
        log("orders.csv", {"time": ctx["stamp"], "action": "close_everything", "detail": reason})
    finally:
        write_json(STATE, state)
        write_json(SEATS_FILE, seats)


# ---------------- minute watcher ----------------
_HIST: dict = {}   # (symbol, date) -> history before today, fetched once per job


def watch():
    """Kyle's standing rule: every seat is watched every minute between decisions. Each minute this logs
    price, VWAP, band and position for every enabled seat to watch.csv, and for seats with
    "exit_watch": "vwap" closes the position the minute price crosses VWAP against it (Studies 51, 55, 57).
    The seat then waits for its next decision (an options seat may buy again there if the signal still
    says so). Entries only ever happen at decisions. Acts only between 10:00 and the last decision (15:30),
    the window the studies tested; after that it keeps logging and the 15:55 close-out does the rest."""
    now = datetime.now(ET)
    tc = B.trading()
    clock = tc.get_clock()
    if not clock.is_open:
        return
    session_end = S.minute_index(clock.next_close.astimezone(ET))
    flatten_m = session_end - 5
    opt_flat_m = min(C.OPTIONS_FLAT_MINUTE, session_end - 30)
    m = S.minute_index(now)
    if m <= 30 or m >= flatten_m:
        return
    last_dec = max(x for x in range(30, 361, 30) if x < flatten_m - 16)     # same list run_day.py uses
    today = now.date().isoformat()
    state = read_json(STATE, {})
    if state.get("date") != today or state.get("halted"):
        return
    stamp = now.strftime("%Y-%m-%d %H:%M:%S")
    cfgs = {seat: seat_cfg(seat) for seat in SEAT_FUNCS if C.SEATS[seat]["enabled"]}
    looks = {}
    for sym in sorted({c["symbol"] for c in cfgs.values()}):
        try:
            key = (sym, today)
            if key not in _HIST:
                today0 = now.replace(hour=0, minute=0, second=0, microsecond=0)
                _HIST[key] = fetch_minutes(sym, today0 - timedelta(days=30), today0, feed="sip", adjustment="split")
            intraday = intraday_bars(now, sym)
            price = float(intraday["close"].iloc[-1])
            tp = (intraday["high"] + intraday["low"] + intraday["close"]) / 3
            vwap = float((tp * intraday["volume"]).sum() / intraday["volume"].sum())
            bkey = (sym, today, "bands")
            if bkey not in _HIST:          # the day's bands depend only on past days and today's open: once a day
                bars = pd.concat([_HIST[key], intraday]).sort_index()
                wide = S.day_matrix(bars)
                daily = S.daily_table(bars).loc[wide.index]
                _HIST[bkey] = {vm: S.bands_for_day(wide, daily, now.date(), vm) for vm in {c["vm"] for c in cfgs.values() if c["symbol"] == sym}}
            bands = {vm: (float(bd[0][m - 1]), float(bd[1][m - 1])) for vm, bd in _HIST[bkey].items() if bd is not None}
            looks[sym] = {"price": price, "vwap": vwap, "bands": bands}
        except Exception as e:
            log("errors.csv", {"time": stamp, "minute": m, "error": f"watch {sym}: {type(e).__name__}: {str(e)[:200]}"})
    exits = []
    for seat, cfg in cfgs.items():
        lk = looks.get(cfg["symbol"])
        if not lk:
            continue
        t = state["open"].get(seat)
        side = t["side"] if t else 0
        ub, lb = lk["bands"].get(cfg["vm"], (float("nan"), float("nan")))
        bid = ""
        if t and is_option(t["symbols"]):
            try:
                bid = B.quotes([t["symbols"]]).get(t["symbols"], (0, 0))[0]
            except Exception:
                bid = ""
        fire = bool(cfg.get("exit_watch") == "vwap" and side and
                    ((side > 0 and lk["price"] < lk["vwap"]) or (side < 0 and lk["price"] > lk["vwap"])))
        if fire and seat in OPTION_SEATS and m >= opt_flat_m:
            fire = False
        if fire and seat not in OPTION_SEATS and m >= last_dec:
            fire = False       # Studies 51/55 watched exits only up to the last decision (15:30); after it, log only
        log("watch.csv", {"time": stamp, "seat": seat, "symbol": cfg["symbol"], "price": round(lk["price"], 2),
                          "vwap": round(lk["vwap"], 2), "ub": round(ub, 2), "lb": round(lb, 2), "position": side,
                          "held": t["symbols"] if t else "", "option_bid": bid, "action": "vwap_exit" if fire else ""})
        if fire:
            exits.append((seat, cfg, side))
    if not exits:
        return
    seats = load_seats()
    ctx = {"tc": tc, "state": state, "seats": seats, "today": today, "date": now.date(), "dm": m, "stamp": stamp,
           "sig": {}, "positions": B.positions(tc), "mk": {s: {"price": l["price"], "vwap": l["vwap"]} for s, l in looks.items()},
           "close_reason": "vwap_exit"}
    try:
        for seat, cfg, side in exits:
            try:
                SEAT_FUNCS[seat](ctx, seat, cfg, {"target": 0, "pos_before": side})
                if seat in OPTION_SEATS and seat not in state["open"]:
                    state["retry"][seat] = side   # may buy again at the next decision if the signal still says so
            except Exception as e:
                log("errors.csv", {"time": stamp, "minute": m, "error": f"watch {seat}: {type(e).__name__}: {str(e)[:200]}"})
    finally:
        write_json(STATE, state)
        write_json(SEATS_FILE, seats)


# ---------------- data audit ----------------
def audit_data(ctx, now: datetime):
    """End of day: redo each of today's decisions with full-market (SIP) prices, which the free plan
    releases 15 minutes late, and log any decision the free IEX prices got wrong. This is the evidence
    for whether the $99/month real-time data plan would change anything."""
    path = LOGS / "decisions.csv"
    if not path.exists():
        return
    d = pd.read_csv(path)
    d = d[d["time"].astype(str).str.startswith(ctx["today"])]
    if d.empty or "symbol" not in d.columns:
        return
    today0 = now.replace(hour=0, minute=0, second=0, microsecond=0)
    flips = 0
    for sym, rows in d.groupby("symbol"):
        hist = fetch_minutes(sym, today0 - timedelta(days=30), today0, feed="sip", adjustment="split")
        sip = fetch_minutes(sym, today0, now - timedelta(minutes=16), feed="sip")
        if sip.empty:
            continue
        bars = pd.concat([hist, sip]).sort_index()
        wide = S.day_matrix(bars)
        daily = S.daily_table(bars).loc[wide.index]
        end_m = [S.minute_index(t + timedelta(minutes=1)) for t in sip.index]
        tpv = ((sip["high"] + sip["low"] + sip["close"]) / 3 * sip["volume"]).cumsum().values
        cv = sip["volume"].cumsum().values
        for r in rows.itertuples():
            m = int(r.minute)
            if m not in end_m:
                continue
            k = end_m.index(m)
            bands = S.bands_for_day(wide, daily, now.date(), float(r.vm))
            if bands is None:
                continue
            ub, lb, _ = bands
            sip_px = float(sip["close"].iloc[k])
            sip_vwap = float(tpv[k] / cv[k]) if cv[k] else sip_px
            sip_target = S.decide(sip_px, ub[m - 1], lb[m - 1], sip_vwap)
            flipped = int(sip_target != int(r.target))
            flips += flipped
            log("data_audit.csv", {"time": r.time, "symbol": sym, "minute": m, "free_price": r.price,
                                   "full_market_price": round(sip_px, 2), "free_vwap": r.vwap,
                                   "full_market_vwap": round(sip_vwap, 2), "bot_decision": int(r.target),
                                   "full_market_decision": sip_target, "different": flipped})
    print(f"data audit: {flips} of {len(d)} decisions differ with full-market data")


# ---------------- main ----------------
def main():
    tc = B.trading()
    clock = tc.get_clock()
    if not clock.is_open:
        print("market closed")
        return
    session_end = S.minute_index(clock.next_close.astimezone(ET))   # 390 normally, 210 on half days
    flatten_m = session_end - 5
    opt_flat_m = min(C.OPTIONS_FLAT_MINUTE, session_end - 30)

    now, dm = wait_for_decision(datetime.now(ET), flatten_m)
    if dm < 0:
        print("not near a decision time")
        return
    today = now.date().isoformat()
    state = read_json(STATE, {})
    if state.get("date") != today:
        state = {"date": today, "signal": {}, "open": {}, "halted": False, "done": [], "trades_today": {}, "retry": {}}
        if dm > 30:  # a new state file after the first decision means the old one was lost
            rebuild_signals(state, B.position_details(tc))
            state["rebuilt"] = True
    if dm != flatten_m and dm in state["done"]:
        print(f"decision {dm} already processed")
        return
    seats = load_seats()
    acct = tc.get_account()
    equity, last_equity = float(acct.equity), float(acct.last_equity)
    ctx = {"tc": tc, "state": state, "seats": seats, "today": today, "date": now.date(), "dm": dm,
           "stamp": now.strftime("%Y-%m-%d %H:%M:%S"), "sig": {}, "positions": B.positions(tc), "mk": {}}

    try:
        if dm == 30 and not state["open"] and ctx["positions"]:
            sweep(ctx, "overnight_leftover")
            ctx["positions"] = B.positions(tc)
        reconcile(ctx)

        if dm >= flatten_m:
            close_seats(ctx, list(SEAT_FUNCS), "eod")
            sweep(ctx, "eod")
            if state.get("eod_done"):
                print("end-of-day bookkeeping already done")
                return
            state["eod_done"] = True
            if not (LOGS / "equity.csv").exists() or today not in (LOGS / "equity.csv").read_text():
                acct = tc.get_account()
                log("equity.csv", {"date": today, "equity": float(acct.equity),
                                   "day_pnl": round(float(acct.equity) - last_equity, 2),
                                   **{f"{k}_bankroll": v["bankroll"] for k, v in seats.items()}})
            try:
                audit_data(ctx, now)
            except Exception as e:
                log("errors.csv", {"time": ctx["stamp"], "minute": dm, "error": f"data audit: {type(e).__name__}: {str(e)[:200]}"})
            import report
            report.write(LOGS, seats)
            return

        if state["halted"]:
            return
        if equity < last_equity * (1 - C.BUG_STOP_PCT / 100):
            close_seats(ctx, list(SEAT_FUNCS), "breaker")
            sweep(ctx, "breaker")
            state["halted"] = True
            log("orders.csv", {"time": ctx["stamp"], "action": "malfunction_breaker", "detail": f"equity {equity}"})
            return

        # Analyst: the same math as the backtests, once per symbol (and per band width in use).
        cfgs = {seat: seat_cfg(seat) for seat in SEAT_FUNCS if C.SEATS[seat]["enabled"]}
        i = dm - 1
        ctx["mk"] = {}
        for sym in sorted({c["symbol"] for c in cfgs.values()}):
            try:
                hist, intraday = today_bars(now, sym)
                bars = pd.concat([hist, intraday]).sort_index()
                wide = S.day_matrix(bars)
                daily = S.daily_table(bars).loc[wide.index]
                mult = S.size_multiplier(daily, now.date(), S.TARGET_VOL * C.SIZE_MULT)
                price = float(intraday["close"].iloc[-1])
                tp = (intraday["high"] + intraday["low"] + intraday["close"]) / 3
                vwap = float((tp * intraday["volume"]).sum() / intraday["volume"].sum())
                press = S.close_location(intraday, dm)      # Study 71/83 entry filter, last 30 minutes
            except Exception as e:
                log("errors.csv", {"time": ctx["stamp"], "minute": dm, "error": f"{sym} data: {type(e).__name__}: {str(e)[:200]}"})
                continue
            if mult is None:
                print(f"{sym}: not enough history")
                continue
            o_, pc_ = float(daily.at[now.date(), "open"]), float(daily.at[now.date(), "prev_close"])
            if not (0.8 < o_ / pc_ < 1.25):
                # A split the data feed has not adjusted for yet would wreck the band and the size. Sit out.
                log("errors.csv", {"time": ctx["stamp"], "minute": dm, "error":
                                   f"{sym}: open {o_:.2f} vs previous close {pc_:.2f} looks like an unadjusted split; not trading it today"})
                continue
            for vm in sorted({c["vm"] for c in cfgs.values() if c["symbol"] == sym}):
                bands = S.bands_for_day(wide, daily, now.date(), vm)
                if bands is None:
                    continue
                ub, lb, o = bands
                key = f"{sym}|{vm}"
                before = state["signal"].get(key, 0)
                target = S.decide(price, ub[i], lb[i], vwap)
                ctx["sig"][(sym, vm)] = {"target": target, "pos_before": before}
                ctx["mk"][sym] = {"price": price, "mult": mult, "open": o, "vwap": vwap, "press": press}
                log("decisions.csv", {"time": ctx["stamp"], "minute": dm, "symbol": sym, "vm": vm,
                                      "price": round(price, 2), "ub": round(ub[i], 2), "lb": round(lb[i], 2),
                                      "vwap": round(vwap, 2), "pos_before": before, "target": target,
                                      "leverage": round(mult, 2), "press": round(press, 4)})

        for seat, cfg in cfgs.items():
            sig = ctx["sig"].get((cfg["symbol"], cfg["vm"]))
            if sig is None:
                continue  # no data for this symbol this time; positions stay as they are
            force = seat in OPTION_SEATS and dm >= opt_flat_m
            if cfg.get("step", 30) == 60 and not force:
                # Hourly seat (Study 28): acts at 10:00, 11:00 ... 15:00 only. Its own previous decision is the
                # "before", so skipped half-hours don't look like signal changes. After a lost state file,
                # the side of the position it holds stands in.
                if dm % 60 != 30:
                    continue
                held = state["open"].get(seat, {}).get("side", 0)
                sig = {"target": sig["target"], "pos_before": state.setdefault("seat_signal", {}).get(seat, held)}
                state["seat_signal"][seat] = sig["target"]
            try:
                SEAT_FUNCS[seat](ctx, seat, cfg, sig, force_close=force)
            except Exception as e:
                log("errors.csv", {"time": ctx["stamp"], "minute": dm, "error": f"{seat}: {type(e).__name__}: {str(e)[:200]}"})
        if dm >= opt_flat_m:
            ctx["positions"] = B.positions(tc)
            sweep(ctx, "options_1530", options_only=True)

        for (sym, vm), sg in ctx["sig"].items():
            state["signal"][f"{sym}|{vm}"] = sg["target"]
        state["done"].append(dm)
        print(f"{ctx['stamp']} " + " | ".join(f"{sym}: {sg['pos_before']}->{sg['target']}" for (sym, vm), sg in ctx["sig"].items())
              + f" | open {list(state['open'])}")
    finally:
        write_json(STATE, state)
        write_json(SEATS_FILE, seats)


if __name__ == "__main__":
    main()
