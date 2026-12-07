"""
Shadow test: every lead from the February review, scored on each new trading day. No orders are placed and
the live bot's code is not involved: this reads prices after the close and works out what each rule would
have done.

Why. After 5,000 backtests on the same ten years, one more backtest mostly raises the luck bar. The only new
evidence is new days, and they arrive one a day. So every lead collects them at the same time, from the same
first unseen day (Monday Dec 7, 2026), under rules frozen the night before. No end date.

What it is not. Not a new study: every rule below is a trial already on record (results/trials.csv, study
and variant named on each line). Running a registered rule on days nobody has seen adds no trials (as
Studies 45, 99, 100, zoo 7, zoo 8). A NEW rule may not be added here without the research protocol.

FROZEN on 2026-12-06, before the first unseen day: RULES, CONTROLS, the sizes, the costs, the reading rule.
tests/test_shadow.py pins the fingerprint, so any change fails the tests until the ledger says why. To retire a
line (adopted or dropped), give it "until": "YYYY-MM-DD"; never delete or edit it.

The control for each seat is the rule that went live on Dec 7 ("LIVE": decisions every 30 minutes from 10:00
to 15:30, sell the minute price crosses VWAP against the trade, flat at 15:55; QQQ also needs the buying
pressure filter, read the way the bot reads it: IEX prices for the newest 15 minutes). It stays the control
even if the bot's rule changes later. Seat rules are built from signals.py, the code the bot's own tracking
backtest uses. Sizes: the bot's, min(4, 3 x 2% / 14-day volatility) on fixed money per seat.

The reading rule (set now, so it cannot be bent later). A lead is read only at day 40, 80, 120, 250 and
every 250 after. At a reading, its daily dollar difference from the control (for a new seat: its own daily
dollars) must be more than 2.5 standard errors from zero to count as better or worse; anything less is "no
verdict" and the evidence in the ledger decides. The difference is taken at the same risk: the lead's
dollars are first multiplied by its "risk" number, the control's daily swing divided by the lead's over
May 2024 to Dec 4, 2026 (measured once by --history and frozen here). The studies judged every rule on
return per unit of risk (Sharpe); without this, a lead that sits out days (the shock skip) would be marked
down for making fewer dollars with smaller swings. Forty days cannot prove a small edge (--history says how
long each lead would take); they can catch a rule that has stopped working.

  python shadow.py                 # on GitHub after the close: results/shadow.md, shadow_daily.csv, shadow_trades.csv
  python shadow.py --offline       # made-up prices, writes to /tmp/shadow_offline only
  python shadow.py --history       # on GitHub, once: every rule over 2016 on against its registered trial, and
                                   # what the backtest says each lead is worth (results/shadow_reference.*)
  python shadow.py --dryrun 2025-12-08   # plumbing test on days already seen (results/shadow_dryrun.md)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

import signals
import strategy as S

ROOT = Path(__file__).parent
OUT = ROOT / "results"
ET = ZoneInfo("America/New_York")

# ---------------------------------------------------------------- frozen on 2026-12-06

SHADOW_START = "2026-12-07"          # the first day no backtest has seen
REFERENCE_END = "2026-12-04"         # the last day the backtests saw: --history stops here, so it never changes
SIZE_MULT = 3.0                      # the bot's size on Dec 7: min(4, 3 x 2% / 14-day volatility)
VM = 1.0                             # noise-band width
PER_SHARE = 0.0045                   # commission + slippage per share, each buy or sell (backtest.py)
CHECKPOINTS = (40, 80, 120, 250)     # trading days; then every 250
T_CLEAR = 2.5                        # standard errors from zero before a reading counts

SEAT_MONEY = {"QQQ": 60_000, "SPY": 5_000, "XLK": 5_000, "SMH": 5_000, "TSLA": 5_000}
HARSH_BP = {"QQQ": 1.0, "SPY": 1.0, "XLK": 1.0, "SMH": 1.0, "TSLA": 3.0}     # extra cost per buy or sell
LIVE = dict(exit="B", step=30, pressure=False, view="bot")
LIVE_Q = dict(exit="B", step=30, pressure=True, view="bot")
CONTROLS = {"QQQ": LIVE_Q, "SPY": LIVE, "XLK": LIVE, "SMH": LIVE, "TSLA": LIVE}
# The registered trial each control reproduces on full-market prices (history check).
CONTROL_TRIALS = {"QQQ": ("study71-pressure-filter", "close location agrees (real)"),
                  "SPY": ("study55-exits-spy", "B: exit on a VWAP cross (real)"),
                  "XLK": ("study55-exits-xlk", "B: exit on a VWAP cross (real)"),
                  "SMH": ("study55-exits-smh", "B: exit on a VWAP cross (real)"),
                  "TSLA": ("study55-exits-tsla", "B: exit on a VWAP cross (real)")}
RECORD_HARSH_BP = {"study55-exits-tsla": 1.0}     # Study 55 predates the 3 bp harsh cost for single stocks


def _seat(rid, sym, label, trial, risk=1.0, **change):
    """risk: the control's daily swing / this rule's, May 2024 to Dec 4, 2026 (see the reading rule above)."""
    return dict(id=rid, kind="seat", symbol=sym, label=label, trial=list(trial), risk=risk, **{**CONTROLS[sym], **change})


RULES = [
    # Review question 1: the buying-pressure filter on the four small seats (Studies 81, 83).
    _seat("spy_press", "SPY", "SPY seat with the pressure filter", ("study81-pressure-other", "SPY: close location agrees (real)"), pressure=True, risk=1.014),
    _seat("xlk_press", "XLK", "XLK seat with the pressure filter", ("study81-pressure-other", "XLK: close location agrees (real)"), pressure=True, risk=1.035),
    _seat("smh_press", "SMH", "SMH seat with the pressure filter", ("study81-pressure-other", "SMH: close location agrees (real)"), pressure=True, risk=1.038),
    _seat("tsla_press", "TSLA", "TSLA seat with the pressure filter", ("study81-pressure-other", "TSLA: close location agrees (real)"), pressure=True, risk=1.016),
    # Question 2: sit out the day after a shock day (Studies 129, 188). shock = yesterday's high-low range over
    # k times its 14-day average as of the day before.
    _seat("qqq_shock_2x", "QQQ", "QQQ seat, no trading the day after a shock day (range over 2x normal)",
          ("study129-skip-after-shock", "skip after a 2x-range day (real)"), shock=2.0, risk=1.263),
    _seat("qqq_shock_1_5x", "QQQ", "QQQ seat, no trading the day after a shock day (range over 1.5x normal)",
          ("study186-204-zoo3-leads-intraday", "188 shock 1.5x (real)"), shock=1.5, risk=1.337),
    # Question 3: is the minute exit worth keeping? The old rule = half-hour decisions only (Studies 1, 9, 220).
    _seat("qqq_old", "QQQ", "QQQ seat on its old rule (no minute exit, no pressure filter)",
          ("study219-223-zoo6-freq-0", "220 QQQ no minute exit (real)"), exit=None, pressure=False, risk=0.996),
    _seat("spy_old", "SPY", "SPY seat without the minute exit", ("study219-223-zoo6-freq-0", "220 SPY no minute exit (real)"), exit=None, risk=0.940),
    _seat("xlk_old", "XLK", "XLK seat without the minute exit", ("study219-223-zoo6-freq-0", "220 XLK no minute exit (real)"), exit=None, risk=0.962),
    _seat("smh_old", "SMH", "SMH seat without the minute exit", ("study219-223-zoo6-freq-1", "220 SMH no minute exit (real)"), exit=None, risk=0.961),
    _seat("tsla_old", "TSLA", "TSLA seat without the minute exit", ("study9-megacaps", "TSLA momentum"), exit=None, risk=0.947),
    # Question 4: hourly decisions with the filter and no minute exit (Study 98; the most cost-proof in zoo 7).
    _seat("qqq_hourly", "QQQ", "QQQ seat deciding hourly, pressure filter, no minute exit",
          ("study98-hourly-press", "hourly + pressure (real)"), exit=None, step=60, risk=1.071),
    # Question 8: the same seat reading pressure from the whole market in real time ($99 a month data).
    _seat("qqq_paid", "QQQ", "QQQ seat as paid real-time data would trade it",
          ("study71-pressure-filter", "close location agrees (real)"), view="full", risk=1.000),
    # Question 6: Study 178. Any minute to 15:30: long when price is above VWAP by more than a normal 30-minute
    # move, short when below by as much; out the minute price is back across VWAP; re-entries allowed; flat 15:55.
    dict(id="tsla_band", kind="band", symbol="TSLA", label="TSLA VWAP band rule, a $5k seat", money=5_000, k=1.0,
         trial=["study138-185-zoo2-intraday", "178 VWAP band trend TSLA (real)"]),
    # Question 7: IBS on prices an order could get (Dec 6 audit). At 15:55, buy a fund whose price sits in the
    # bottom 20% of the day's range so far; sell at 15:55 the next day. A quarter of the money per fund, no
    # leverage, 2 bp per buy or sell (5 bp harsh). Held overnight, which the bot cannot do today.
    dict(id="ibs_tech", kind="ibs", symbols=["QQQ", "SMH", "XLK", "SOXX"], label="IBS on four tech funds, $5k, held overnight",
         money=5_000, thr=0.2, bps=2.0, harsh=5.0, expect=[1.10, 1.02, 0.88]),
    # Real money later (Studies 20, 47): QQQ's hourly signal bought as TQQQ (long) or SQQQ (short) in a cash
    # account: a third of the QQQ exposure, never more than the account; $0.0045 a share plus 1 bp (3 bp harsh).
    dict(id="tqqq_hourly", kind="vehicle", symbols=["QQQ", "TQQQ", "SQQQ"], label="QQQ hourly signal through TQQQ / SQQQ, a $10k cash account",
         money=10_000, step=60, bps=1.0, harsh=3.0, expect=[1.14, 1.28, 1.01]),
]

# The scoreboard: one row per decision in results/february_review.md. (title, rule ids, control seats, review row)
ARMS = [
    ("Pressure filter on the SPY, XLK, SMH and TSLA seats", ["spy_press", "xlk_press", "smh_press", "tsla_press"], ["SPY", "XLK", "SMH", "TSLA"], 1),
    ("QQQ seat sits out the day after a shock day (range over 2x normal)", ["qqq_shock_2x"], ["QQQ"], 2),
    ("The same with a shock set at 1.5x normal", ["qqq_shock_1_5x"], ["QQQ"], 2),
    ("SPY, XLK, SMH and TSLA seats without the minute exit", ["spy_old", "xlk_old", "smh_old", "tsla_old"], ["SPY", "XLK", "SMH", "TSLA"], 3),
    ("QQQ seat on its old rule (no minute exit, no pressure filter)", ["qqq_old"], ["QQQ"], 3),
    ("QQQ seat deciding hourly, pressure filter, no minute exit", ["qqq_hourly"], ["QQQ"], 4),
    ("TSLA VWAP band rule, a $5k seat", ["tsla_band"], [], 6),
    ("IBS on four tech funds, $5k, held overnight", ["ibs_tech"], [], 7),
    ("QQQ seat as paid real-time data would trade it", ["qqq_paid"], ["QQQ"], 8),
    ("For real money later: QQQ hourly through TQQQ / SQQQ, $10k cash", ["tqqq_hourly"], [], 4),
]
SEAT_SYMBOLS = list(CONTROLS)
ALL_SYMBOLS = ["QQQ", "SPY", "XLK", "SMH", "TSLA", "SOXX", "TQQQ", "SQQQ"]


def fingerprint() -> str:
    """Everything that decides a number: rules, controls, sizes, costs, the reading rule. Wording is left out."""
    rules = [{k: v for k, v in r.items() if k != "label"} for r in RULES]
    frozen = dict(start=SHADOW_START, ref_end=REFERENCE_END, size=SIZE_MULT, vm=VM, per_share=PER_SHARE, checkpoints=CHECKPOINTS, t=T_CLEAR,
                  money=SEAT_MONEY, harsh=HARSH_BP, controls=CONTROLS, rules=rules, arms=[a[1:] for a in ARMS])
    return hashlib.sha256(json.dumps(frozen, sort_keys=True).encode()).hexdigest()[:12]


# ---------------------------------------------------------------- the rules

def session(bars: pd.DataFrame) -> pd.DataFrame:
    b = bars.copy()
    end = b.index + pd.Timedelta(minutes=1)
    b["date"] = end.date
    b["m"] = (end.hour * 60 + end.minute) - (9 * 60 + 30)
    return b[(b["m"] >= 1) & (b["m"] <= S.SESSION_MINUTES)]


def frame(bars: pd.DataFrame, iex: pd.DataFrame | None = None) -> pd.DataFrame:
    """One row per minute from 10:00 to 15:30 plus the 15:55 close-out (signals.simulate), with the pressure
    reading twice: "press" as the bot has it (IEX for the newest 15 minutes) when IEX bars are given, and
    "press_full" from the whole market."""
    sig1, _, _ = signals.simulate(bars, VM, None, 1)
    if sig1.empty:
        return sig1.assign(press=[], press_full=[])
    sig1 = signals.add_pressure(sig1, bars)
    sig1["press_full"] = sig1["press"]
    if iex is not None and len(iex):
        sig1 = signals.add_bot_pressure(sig1, bars, iex)
    return sig1


def shock_days(bars: pd.DataFrame, k: float) -> set:
    """Days to sit out: yesterday's high-low range (as a share of its open) was over k times the 14-day
    average range as of the day before (research_zoo3.shock, Studies 129 and 188)."""
    g = session(bars).groupby("date")
    rng = (g["high"].max() - g["low"].min()) / g["open"].first()
    flag = rng.shift(1) > k * rng.rolling(14).mean().shift(2)
    return set(flag[flag].index)


def seat_sig(fr: pd.DataFrame, p: dict, skip=()) -> pd.DataFrame:
    """A seat rule on a frame: p = exit ("B" = sell on a VWAP cross, None = hold to the next decision),
    step (minutes between decisions), pressure (the entry filter), view ("bot" or "full" pressure reading)."""
    s = fr if p.get("view", "bot") == "bot" else fr.assign(press=fr["press_full"])
    out = signals.watched_exits(s, p["exit"] or "-", p["step"], pressure=p["pressure"])
    if len(skip):
        out.loc[out["date"].isin(set(skip)), "target"] = 0
        out["pos_before"] = out.groupby("date")["target"].shift(1).fillna(0).astype(int)
    return out


def vwap_matrix(bars: pd.DataFrame, index) -> pd.DataFrame:
    b = session(bars)
    b["tpv"] = (b["high"] + b["low"] + b["close"]) / 3 * b["volume"]
    cols = range(1, S.SESSION_MINUTES + 1)
    piv = lambda f: b.pivot_table(index="date", columns="m", values=f, aggfunc="sum").reindex(index=index, columns=cols).fillna(0.0)
    vw = piv("tpv").cumsum(axis=1) / piv("volume").cumsum(axis=1).replace(0, np.nan)
    return vw.ffill(axis=1).bfill(axis=1)


def band_sig(bars: pd.DataFrame, k: float = 1.0) -> pd.DataFrame:
    """Study 178 (research_zoo2.i_vwband) as rows the share backtest can read."""
    wide = S.day_matrix(bars)
    daily = S.daily_table(bars).loc[wide.index]
    vw = vwap_matrix(bars, wide.index)
    s30 = np.log(daily["close"]).diff().rolling(14).std().shift(1) * np.sqrt(30 / 390)
    rows = []
    for date in wide.index:
        bands = S.bands_for_day(wide, daily, date, 1.0)
        mult = S.size_multiplier(daily, date) if bands else None
        s = float(s30.get(date, np.nan))
        if bands is None or mult is None or not np.isfinite(s):
            continue
        c, v, o = wide.loc[date].values, vw.loc[date].values, bands[2]
        side = 0
        for m in range(30, S.FLAT_MINUTE):
            px, w, was = c[m - 1], v[m - 1], side
            if side and m <= 360 and side * (px - w) < 0:
                side = 0
            elif not side and m <= 360:
                side = 1 if px > w * (1 + k * s) else -1 if px < w * (1 - k * s) else 0
            rows.append((date, m, px, np.nan, np.nan, w, was, side, o, mult))
        rows.append((date, S.FLAT_MINUTE, c[S.FLAT_MINUTE - 1], np.nan, np.nan, v[S.FLAT_MINUTE - 1], side, 0, o, mult))
    return pd.DataFrame(rows, columns=signals.COLUMNS)


def seat_dollars(sig: pd.DataFrame, money: float, mult: float = SIZE_MULT, slip_bps: float = 0.0,
                 cost_mult: float = 1.0) -> pd.Series:
    """Dollars a day for a seat with fixed money: backtest.run_shares' arithmetic, without compounding."""
    out = {}
    for date, day in sig.groupby("date", sort=True):
        shares = int(money * min(S.MAX_LEV, day["mult"].iloc[0] * mult) / day["open"].iloc[0])
        cost = shares * PER_SHARE * cost_mult
        pos, entry, pnl = 0, 0.0, 0.0
        for t, px in zip(day["target"].values, day["price"].values):
            if t == pos:
                continue
            slip = shares * px * slip_bps / 1e4
            if pos:
                pnl += pos * shares * (px - entry) - cost - slip
            if t:
                entry = px
                pnl -= cost + slip
            pos = t
        out[date] = pnl
    return pd.Series(out, dtype=float)


def clock(m: int) -> str:
    return f"{9 + (30 + int(m)) // 60}:{(30 + int(m)) % 60:02d}"


def seat_trades(sig: pd.DataFrame, rid: str, sym: str, money: float, mult: float = SIZE_MULT) -> list:
    rows = []
    for date, day in sig.groupby("date", sort=True):
        shares = int(money * min(S.MAX_LEV, day["mult"].iloc[0] * mult) / day["open"].iloc[0])
        pos, em, ep = 0, 0, 0.0
        for m, t, px in zip(day["m"].values, day["target"].values, day["price"].values):
            if t == pos:
                continue
            if pos:
                rows.append((str(date), rid, sym, "long" if pos > 0 else "short", clock(em), str(date), clock(m), round(ep, 4),
                             round(px, 4), shares, round(pos * shares * (px - ep) - 2 * shares * PER_SHARE, 2)))
            if t:
                em, ep = m, px
            pos = t
    return rows


def ibs_legs(bars: pd.DataFrame, thr: float = 0.2, dm: int = S.FLAT_MINUTE) -> pd.DataFrame:
    """Per day for one fund: was the 15:55 price in the bottom `thr` of the day's range so far, the 15:55
    price, and the next day's 15:55 price (research_checks.part_ibs, "decide and fill at 15:55")."""
    px = S.day_matrix(bars)[dm]
    g = session(bars)
    g = g[g["m"] <= dm].groupby("date")
    hi, lo = g["high"].max().reindex(px.index), g["low"].min().reindex(px.index)
    ibs = (px - lo) / (hi - lo).replace(0, np.nan)
    out = pd.DataFrame({"sig": ibs < thr, "entry": px, "exit": px.shift(-1)})
    out["gross"] = (out["exit"] / out["entry"] - 1).where(out["sig"], 0.0).fillna(0.0)
    return out


def ibs_returns(bars_by_fund: dict, thr: float, bps: float, first=None) -> pd.Series:
    """Daily return on the whole stake, booked on the day the position is sold. first: count only positions
    bought on or after this date."""
    parts = []
    for f, b in bars_by_fund.items():
        L = ibs_legs(b, thr)
        sig = L["sig"] if first is None else L["sig"] & (pd.Index(L.index) >= first)
        parts.append((L["gross"].where(sig, 0.0) - sig.astype(float) * 2 * bps / 1e4).shift(1).fillna(0.0))
    idx = parts[0].index
    for p in parts[1:]:
        idx = idx.union(p.index)
    return sum(p.reindex(idx).fillna(0.0) for p in parts) / len(parts)


def ibs_trades(bars_by_fund: dict, rid: str, thr: float, bps: float, money: float, first) -> list:
    rows, stake = [], money / len(bars_by_fund)
    for f, b in bars_by_fund.items():
        L = ibs_legs(b, thr)
        days = list(L.index)
        for i, d in enumerate(days):
            if not L["sig"].iloc[i] or d < first:
                continue
            sold = np.isfinite(L["exit"].iloc[i])
            rows.append((str(d), rid, f, "long", "15:55", str(days[i + 1]) if sold else "", "15:55" if sold else "",
                         round(float(L["entry"].iloc[i]), 4), round(float(L["exit"].iloc[i]), 4) if sold else "",
                         int(stake / L["entry"].iloc[i]), round(stake * (L["gross"].iloc[i] - 2 * bps / 1e4), 2) if sold else ""))
    return rows


def vehicle_returns(qsig: pd.DataFrame, wide: dict, k: float, bps: float, rid: str = "", money: float = 0.0):
    """Study 20 / 47 (research_tqqq.run, the "lev" vehicle): QQQ's signal bought as TQQQ (long) or SQQQ (short),
    a third of the QQQ exposure and never more than the account. Returns (daily return on the account, trades)."""
    out, trades = {}, []
    for d, g in qsig.groupby("date"):
        if not all(d in wide[s].index for s in ("TQQQ", "SQQQ")):
            continue
        pos, inst, size, ret, last_px, em, ep, tr = 0, None, 0.0, 0.0, None, 0, 0.0, 0.0
        for m, want, mult in zip(g["m"].values, g["target"].values, g["mult"].values):
            m, want = int(m), int(want)
            if pos:
                p = wide[inst].at[d, m]
                step_ret = size * (p / last_px - 1)
                ret += step_ret
                tr += step_ret
            if want != pos:
                if pos:
                    p = wide[inst].at[d, m]
                    cost = size * (bps / 1e4 + PER_SHARE / p)
                    ret -= cost
                    trades.append((str(d), rid, inst, "long", clock(em), str(d), clock(m), round(ep, 4), round(p, 4),
                                   int(money * size / ep) if ep else 0, round(money * (tr - cost), 2)))
                pos = want
                if want:
                    inst, size = ("TQQQ" if want > 0 else "SQQQ"), min(1.0, min(S.MAX_LEV, mult * k) / 3)
                    p = wide[inst].at[d, m]
                    cost = size * (bps / 1e4 + PER_SHARE / p)
                    ret -= cost
                    em, ep, tr = m, p, -cost
            if pos:
                last_px = wide[inst].at[d, m]
        out[d] = ret
    return pd.Series(out, dtype=float), trades


# ---------------------------------------------------------------- one run: every rule over the days given

def active(rule: dict, day) -> bool:
    return "until" not in rule or str(day) <= rule["until"]


def compute(B: dict, IEX: dict, start, last, cost_mult: float = 1.0, frames: dict | None = None):
    """B: full-market minute bars per symbol (split-adjusted); IEX: the bot's real-time bars per seat symbol
    (may be empty). Scores every control and rule on the days start..last.
    Returns (rows: date, id, pnl, harsh, trades), the trade list, and a list of problems."""
    rows, trades, problems = [], [], []
    keep = lambda s: s[(pd.Index(s.index) >= start) & (pd.Index(s.index) <= last)]
    frames = {} if frames is None else frames

    def count(tr, col=0):
        n = pd.Series([t[col] for t in tr if t[col]], dtype=object).value_counts()
        n.index = [pd.Timestamp(x).date() for x in n.index]
        return n

    def put(rid, pnl, harsh, n):
        pnl, harsh = keep(pnl), keep(harsh)
        for d in pnl.index:
            rows.append((str(d), rid, round(float(pnl[d]), 2), round(float(harsh.get(d, np.nan)), 2), int(n.get(d, 0))))

    def seat(rid, sym, p, money):
        if sym not in frames:
            frames[sym] = frame(B[sym], IEX.get(sym))
        skip = shock_days(B[sym], p["shock"]) if p.get("shock") else ()
        sig = seat_sig(frames[sym], p, skip)
        sig = sig[(sig["date"] >= start) & (sig["date"] <= last)]
        tr = seat_trades(sig, rid, sym, money)
        put(rid, seat_dollars(sig, money, cost_mult=cost_mult), seat_dollars(sig, money, slip_bps=HARSH_BP[sym], cost_mult=cost_mult), count(tr))
        return tr

    for sym, p in CONTROLS.items():
        try:
            seat(f"control_{sym}", sym, p, SEAT_MONEY[sym])
        except Exception as e:
            problems.append(f"control {sym}: {type(e).__name__}: {str(e)[:120]}")
    for r in RULES:
        try:
            if r["kind"] == "seat":
                trades += seat(r["id"], r["symbol"], r, SEAT_MONEY[r["symbol"]])
            elif r["kind"] == "band":
                sig = band_sig(B[r["symbol"]], r["k"])
                sig = sig[(sig["date"] >= start) & (sig["date"] <= last)]
                tr = seat_trades(sig, r["id"], r["symbol"], r["money"])
                put(r["id"], seat_dollars(sig, r["money"], cost_mult=cost_mult),
                    seat_dollars(sig, r["money"], slip_bps=HARSH_BP[r["symbol"]], cost_mult=cost_mult), count(tr))
                trades += tr
            elif r["kind"] == "ibs":
                funds = {f: B[f] for f in r["symbols"]}
                tr = ibs_trades(funds, r["id"], r["thr"], r["bps"], r["money"], start)
                put(r["id"], ibs_returns(funds, r["thr"], r["bps"] * cost_mult, start) * r["money"],
                    ibs_returns(funds, r["thr"], r["harsh"] * cost_mult, start) * r["money"], count(tr, 5))   # counted the day it is sold
                trades += tr
            elif r["kind"] == "vehicle":
                qsig = signals.simulate(B["QQQ"], VM, S.FLAT_MINUTE, r["step"])[0]
                qsig = qsig[(qsig["date"] >= start) & (qsig["date"] <= last)]
                wide = {s: S.day_matrix(B[s]) for s in ("TQQQ", "SQQQ")}
                ret, tr = vehicle_returns(qsig, wide, SIZE_MULT, r["bps"] * cost_mult, r["id"], r["money"])
                put(r["id"], ret * r["money"], vehicle_returns(qsig, wide, SIZE_MULT, r["harsh"] * cost_mult)[0] * r["money"], count(tr))
                trades += tr
        except Exception as e:
            problems.append(f"{r['id']}: {type(e).__name__}: {str(e)[:120]}")
    D = pd.DataFrame(rows, columns=["date", "id", "pnl", "harsh", "trades"])
    D = D[[active(BY_ID[i], d) if i in BY_ID else True for i, d in zip(D["id"], D["date"])]] if len(D) else D
    return D.reset_index(drop=True), trades, problems


BY_ID = {r["id"]: r for r in RULES}
TRADE_COLS = ["date", "id", "symbol", "side", "entry_time", "exit_date", "exit_time", "entry", "exit", "shares", "pnl"]


# ---------------------------------------------------------------- reading the numbers

def checkpoint(n: int) -> int:
    marks = [c for c in CHECKPOINTS if c <= n]
    if n >= 500:
        marks.append(n // 250 * 250)
    return max(marks) if marks else 0


def next_checkpoint(n: int) -> int:
    later = [c for c in CHECKPOINTS if c > n]
    return later[0] if later else (n // 250 + 1) * 250


def luck_band(x: pd.Series) -> float:
    """How far the total can sit from zero on luck alone: T_CLEAR standard errors of the sum."""
    sd = float(x.std(ddof=1)) if len(x) > 2 else float("nan")
    return T_CLEAR * sd * math.sqrt(len(x)) if sd == sd else float("nan")


def reading(x: pd.Series, paired: bool) -> str:
    """The pre-registered reading of a daily series (difference from the control, or a new seat's own dollars)."""
    n = len(x)
    cp = checkpoint(n)
    if not cp:
        return f"Too early: day {n} of {CHECKPOINTS[0]}"
    y = x.iloc[:cp]
    band, total = luck_band(y), float(y.sum())
    if not band > 0:
        return f"No difference in {cp} days" if paired else f"No trades in {cp} days"
    if total >= band:
        return f"Day {cp}: better than the live rule, beyond luck" if paired else f"Day {cp}: making money beyond luck"
    if total <= -band:
        return f"Day {cp}: worse than the live rule, beyond luck. Drop it" if paired else f"Day {cp}: losing money beyond luck. Drop it"
    return f"Day {cp}: no verdict, inside what luck explains"


def years(days: float) -> str:
    y = days / 252
    return f"{y:.1f} years" if y < 10 else f"{y:,.0f} years"


def usd(v: float, sign: bool = True) -> str:
    if v != v:
        return "n/a"
    if abs(v) < 0.5:
        return "$0"
    return f"{'-' if v < 0 else '+' if sign else ''}${abs(v):,.0f}"


def render(D: pd.DataFrame, problems: list, changed: list, title: str, note: str, ref: pd.DataFrame | None) -> list:
    L = [f"# {title}", ""]
    if D.empty:
        return L + [note, "", f"No shadow days yet. The first is {SHADOW_START}.", "",
                    f"Rules frozen 2026-12-06 (fingerprint {fingerprint()})."] + ([""] + [f"- Problem: {p}" for p in problems] if problems else [])
    refs_all = {} if ref is None or ref.empty else ref.set_index("id").to_dict("index")
    P = D.pivot_table(index="date", columns="id", values="pnl", aggfunc="sum").sort_index()
    H = D.pivot_table(index="date", columns="id", values="harsh", aggfunc="sum").sort_index()
    N = D.pivot_table(index="date", columns="id", values="trades", aggfunc="sum").sort_index()
    days = list(P.index)
    n = len(days)
    L += [note, "",
          f"**Day {n}, through {days[-1]}.** Next reading at day {next_checkpoint(n)}. Each lead is read only at day "
          f"{', '.join(str(c) for c in CHECKPOINTS)} and every 250 after, and counts as better or worse only when its "
          "difference is bigger than luck explains. Until then the numbers are a running tally.", ""]
    arm_days = [refs_all[k]["days_needed"] for k in refs_all if k.startswith("arm:") and refs_all[k]["days_needed"] == refs_all[k]["days_needed"]]
    if arm_days:
        L += [f"**What to expect.** At the pace the backtests found, the quickest lead here needs about {years(min(arm_days))} of fresh "
              f"days to stand clear of luck (last column), and {sum(1 for d in arm_days if d > 2520)} of the {len(ARMS)} need more than ten years. "
              "So this page is a tripwire for a rule that breaks and a record that keeps growing. It will not settle the "
              "February questions; the ten-year tests in the ledger and the paper test's measured fill cost do that.", ""]
    L += [
          "| Lead | Days | Lead made, at the live rule's risk | Live rule made | Difference | Luck explains up to | Reading | Backtest pace: days to a verdict |",
          "|---|---|---|---|---|---|---|---|"]
    refs = refs_all

    def verdict_days(key):
        rf = refs.get(key)
        if not rf or rf["per_day"] != rf["per_day"]:
            return "n/a"
        return f"{int(rf['days_needed']):,} ({years(rf['days_needed'])})" if rf["days_needed"] == rf["days_needed"] else "never at this pace"

    for title_, ids, ctrl, _ in ARMS:
        key = "arm:" + "+".join(ids)
        ids = [i for i in ids if i in P.columns]
        cs = [f"control_{c}" for c in ctrl if f"control_{c}" in P.columns]
        if not ids or (ctrl and len(cs) != len(ctrl)):
            L.append(f"| {title_} | 0 | n/a | n/a | n/a | n/a | No data | {verdict_days(key)} |")
            continue
        lead = P[ids].dropna(how="all").fillna(0.0)
        if ctrl:
            base = P[cs].reindex(lead.index).fillna(0.0).sum(axis=1)
            same_risk = sum(lead[i] * BY_ID[i].get("risk", 1.0) for i in ids)
            diff = same_risk - base
            L.append(f"| {title_} | {len(lead)} | {usd(same_risk.sum())} | {usd(base.sum())} | {usd(diff.sum())} | "
                     f"{usd(luck_band(diff), False)} | {reading(diff, True)} | {verdict_days(key)} |")
        else:
            own = lead.sum(axis=1)
            L.append(f"| {title_} | {len(lead)} | {usd(own.sum())} | new seat | {usd(own.sum())} | "
                     f"{usd(luck_band(own), False)} | {reading(own, False)} | {verdict_days(key)} |")
    L += ["", "How to read it. \"Live rule made\" is the backtest of the rule that went live Dec 7, on the same days, at the "
          "same size. \"Lead made, at the live rule's risk\": the lead's dollars, scaled so its day-to-day swings match the "
          "live rule's. The studies judged every rule on return per unit of risk, and a lead that sits out days makes fewer "
          "dollars with smaller swings; the scale (fixed from the backtest on Dec 6, listed below with the unscaled dollars) "
          "puts both on the same footing. A difference smaller than the luck column says nothing either way. "
          "The last column is how long the backtest's own pace would take to clear the luck column: fresh days settle "
          "these questions slowly, if ever. What this page can do sooner is catch a rule that has stopped working. "
          "\"Minute exit\": selling the minute price crosses back through VWAP, the day's average price. \"Pressure "
          "filter\": a new trade needs the last 30 minutes of bars closing on its side. No orders are placed for any of this.", "",
          "## Each line", "",
          "| Line | Days | Made | Live rule | Risk scale | Difference at the same risk | The same at harsh costs | Trades | Backtest: difference per 40 days | Backtest pace: days to a verdict |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for r in RULES:
        i = r["id"]
        if i not in P.columns:
            L.append(f"| {r['label']} | 0 | n/a | n/a | n/a | n/a | n/a | 0 | n/a | n/a |")
            continue
        x = P[i].dropna()
        c = f"control_{r['symbol']}" if r["kind"] == "seat" else None
        k = r.get("risk", 1.0)
        base = P[c].reindex(x.index).fillna(0.0) if c in P.columns else None
        hb = H[c].reindex(x.index).fillna(0.0) if c in H.columns else None
        d = k * x - base if base is not None else x
        dh = k * H[i].reindex(x.index).fillna(0.0) - hb if hb is not None else H[i].reindex(x.index).fillna(0.0)
        rf = refs.get(i)
        pace = usd(40 * rf["per_day"]) if rf and rf["per_day"] == rf["per_day"] else "n/a"
        L.append(f"| {r['label']}{' (ended ' + r['until'] + ')' if 'until' in r else ''} | {len(x)} | {usd(x.sum())} | "
                 f"{usd(base.sum()) if base is not None else 'new seat'} | {f'{k:.2f}' if base is not None else 'n/a'} | {usd(d.sum())} | {usd(dh.sum())} | "
                 f"{int(N[i].reindex(x.index).fillna(0).sum())} | {pace} | {verdict_days(i)} |")
    L += ["", "The last two columns come from the same rules over May 2024 to Dec 4, 2026 (`shadow.py --history`, "
          "`results/shadow_reference.md`): what the backtest says the change is worth at the same risk, and how many trading "
          "days of that pace it takes to stand clear of luck. They set expectations; they are not part of the reading.", "",
          "## The controls", "",
          "The Dec 7 live rules on full-market prices, the same thing `results/tracking.md` compares the paper account with.", "",
          "| Seat | Money | Days | Made | Made at harsh costs | Trades |", "|---|---|---|---|---|---|"]
    for sym in CONTROLS:
        c = f"control_{sym}"
        if c in P.columns:
            x = P[c].dropna()
            L.append(f"| {sym} | ${SEAT_MONEY[sym]:,} | {len(x)} | {usd(x.sum())} | {usd(H[c].reindex(x.index).sum())} | {int(N[c].reindex(x.index).fillna(0).sum())} |")
    L += ["", "## Checks", "",
          f"- Rules frozen 2026-12-06, fingerprint {fingerprint()} (pinned in tests/test_shadow.py).",
          f"- Past days whose numbers changed since the last run: {len(changed)}" + ("" if not changed else " (late price corrections or a code change; look before trusting the tally)"),
          f"- Problems this run: {len(problems)}"]
    L += [f"  - {c}" for c in changed[:10]] + [f"  - {p}" for p in problems]
    return L


def changed_history(old: pd.DataFrame, new: pd.DataFrame) -> list:
    """Past rows that no longer match what was recorded (more than $1 and 2%)."""
    if old is None or old.empty or new.empty:
        return []
    m = old.merge(new, on=["date", "id"], suffixes=("_old", "_new"))
    gap = (m["pnl_new"] - m["pnl_old"]).abs()
    bad = m[(gap > 1.0) & (gap > 0.02 * m["pnl_old"].abs())]
    return [f"{r.date} {r.id}: was {r.pnl_old:+,.2f}, now {r.pnl_new:+,.2f}" for r in bad.itertuples()]


# ---------------------------------------------------------------- data

def market_hours(now: datetime | None = None) -> bool:
    """Monday to Friday 7:55 to 16:10 New York time: the bot's hours (CLAUDE.md rule 6)."""
    now = (now or datetime.now(ET)).astimezone(ET)
    return now.weekday() < 5 and (7, 55) <= (now.hour, now.minute) < (16, 10)


def last_complete_day(days: list, now: datetime | None = None):
    """Today counts once full-market prices are in (16:16 New York time); earlier days always do."""
    now = (now or datetime.now(ET)).astimezone(ET)
    done = [d for d in days if d < now.date() or (d == now.date() and (now.hour, now.minute) >= (16, 16))]
    return done[-1] if done else None


def retry(fn, what: str, tries: int = 6):
    for k in range(tries):
        try:
            return fn()
        except Exception as e:
            if "too many requests" not in str(e).lower() or k == tries - 1:
                raise
            w = random.uniform(15, 45)
            print(f"rate limited loading {what}; retry in {w:.0f}s", flush=True)
            time.sleep(w)


def load_live(start_day: str):
    """Full-market bars for every symbol from 75 days before start_day, and IEX bars for the seat symbols."""
    import tracking
    first = pd.Timestamp(start_day)
    end = pd.Timestamp(datetime.now(ET).date()) + timedelta(days=1)
    B, IEX, problems = {}, {}, []
    for s in ALL_SYMBOLS:
        try:
            B[s] = retry(lambda: tracking.load_bars(s, (first - timedelta(days=75)).to_pydatetime(), end.to_pydatetime(), None), s)
            print(f"{s}: {len(B[s]):,} full-market bars", flush=True)
        except Exception as e:
            problems.append(f"no prices for {s}: {type(e).__name__}: {str(e)[:120]}")
    for s in SEAT_SYMBOLS:
        try:
            IEX[s] = retry(lambda: tracking.load_iex(s, first, end), f"{s} IEX")
        except Exception as e:      # without them the pressure reading falls back to the whole market
            problems.append(f"no IEX bars for {s} (pressure read from the whole market): {type(e).__name__}: {str(e)[:100]}")
    return B, IEX, problems


def made_up(seed: int, days: int = 75, end: str = "2026-12-18", price: float = 400.0) -> pd.DataFrame:
    """Offline prices: days that trend or chop, quiet and wild days, bars with wicks."""
    rng = np.random.default_rng(seed)
    out, px = [], price
    for d in pd.bdate_range(end=end, periods=days):
        vol = 0.0006 * float(np.exp(rng.normal(0, 0.45)))
        drift = float(rng.normal(0, 0.00003))
        o = px * (1 + rng.normal(0, 0.004))
        c = o * np.cumprod(1 + drift + rng.normal(0, vol, 390))
        op = np.r_[o, c[:-1]]
        hi = np.maximum(op, c) * (1 + np.abs(rng.normal(0, vol / 2, 390)))
        lo = np.minimum(op, c) * (1 - np.abs(rng.normal(0, vol / 2, 390)))
        u = 1 + 1.5 * (np.abs(np.arange(390) - 195) / 195) ** 2
        idx = pd.date_range(pd.Timestamp(d.date()).tz_localize(ET) + pd.Timedelta(hours=9, minutes=30), periods=390, freq="min")
        out.append(pd.DataFrame({"open": op, "high": hi, "low": lo, "close": c,
                                 "volume": (u * rng.integers(50_000, 200_000, 390)).astype(float)}, index=idx))
        px = c[-1]
    return pd.concat(out)


def made_up_iex(b: pd.DataFrame, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    x = b[rng.random(len(b)) > 0.3].copy()
    noise = 1 + rng.normal(0, 0.0002, len(x))
    for c in ("open", "high", "low", "close"):
        x[c] = x[c] * noise
    x["volume"] = x["volume"] * 0.03
    return x


def load_offline():
    B = {s: made_up(11 + k, price=100.0 + 60 * k) for k, s in enumerate(ALL_SYMBOLS)}
    return B, {s: made_up_iex(B[s], 50 + k) for k, s in enumerate(SEAT_SYMBOLS)}, []


# ---------------------------------------------------------------- history: the frozen rules against the ledger

def history(csv_dir: str | None, out: Path) -> int:
    """Every rule over 2016 to REFERENCE_END, the way its study ran it (1x volatility size, compounding,
    full-market prices), beside the Sharpe on record; then, at the bot's size, each lead's risk scale and what
    the backtest says it is worth a day at the same risk. Stops at REFERENCE_END, so a rerun never changes."""
    import research_common as R
    from backtest import run_shares

    cut = pd.Timestamp(REFERENCE_END, tz=ET) + pd.Timedelta(days=1)

    def bars(sym):
        if csv_dir:
            b = pd.read_csv(Path(csv_dir) / f"{sym}.csv", index_col="timestamp")
            b.index = pd.to_datetime(b.index, utc=True).tz_convert("America/New_York")
        else:
            from data import load_history
            b = retry(lambda: load_history(sym, 2016), sym)
        keep = b[b.index < cut]
        keep.attrs = dict(b.attrs)
        return keep

    path = ROOT / "results" / "trials.csv"
    trials = pd.read_csv(path) if path.exists() else pd.DataFrame(columns=["study", "variant", "pick_sharpe", "unseen_sharpe", "unseen_harsh"])
    look = {(r.study, r.variant): (r.pick_sharpe, r.unseen_sharpe, r.unseen_harsh) for r in trials.itertuples()}
    sharpe = lambda r: R.stats(r).get("sharpe", float("nan"))
    B = {s: bars(s) for s in ALL_SYMBOLS}
    for s, b in B.items():
        print(f"{s}: {len(b):,} bars, {b.index[0].date()} to {b.index[-1].date()}", flush=True)
    frames = {s: frame(B[s]) for s in SEAT_SYMBOLS}
    checks, money, ok_all = [], {}, True

    def as_study(sig, sym, harsh_bp=None):
        f = B[sym].attrs.get("split_factors")
        return run_shares(sig, share_factor=f)["ret"], run_shares(sig, share_factor=f, slip_bps=harsh_bp or HARSH_BP[sym])["ret"]

    def check(name, trial, real, harsh, expect=None):
        nonlocal ok_all
        a, u = R.split(real)
        mine = (sharpe(a), sharpe(u), sharpe(R.split(harsh)[1]))
        rec = expect if expect else look.get(tuple(trial)) if trial else None
        if rec is None:
            checks.append((name, "not on record", mine, None, "no record"))
            ok_all = ok_all and bool(csv_dir)
            return
        gaps = [abs(m - r) for m, r in zip(mine, rec) if r == r and m == m]
        ok = bool(gaps) and max(gaps) <= (0.03 if expect else 0.02)
        ok_all = ok_all and (ok or bool(csv_dir))
        checks.append((name, " / ".join(str(x) for x in trial) if trial else "Dec 6 audit / Study 47 files", mine, rec, "matches" if ok else "DIFFERS"))

    full = lambda p: {**p, "view": "full"}
    for sym, p in CONTROLS.items():
        sig = seat_sig(frames[sym], full(p))
        check(f"control: {sym} live rule", CONTROL_TRIALS[sym], *as_study(sig, sym, RECORD_HARSH_BP.get(CONTROL_TRIALS[sym][0])))
        money[f"control_{sym}"] = seat_dollars(sig, SEAT_MONEY[sym])
    for r in RULES:
        if r["kind"] == "seat":
            sym = r["symbol"]
            sig = seat_sig(frames[sym], full(r), shock_days(B[sym], r["shock"]) if r.get("shock") else ())
            check(r["label"], r["trial"], *as_study(sig, sym))
            money[r["id"]] = seat_dollars(sig, SEAT_MONEY[sym])
        elif r["kind"] == "band":
            sig = band_sig(B[r["symbol"]], r["k"])
            check(r["label"], r["trial"], *as_study(sig, r["symbol"]))
            money[r["id"]] = seat_dollars(sig, r["money"])
        elif r["kind"] == "ibs":
            funds = {f: B[f] for f in r["symbols"]}
            begin = max(S.day_matrix(b).index.min() for b in funds.values())
            real, harsh = ibs_returns(funds, r["thr"], r["bps"]), ibs_returns(funds, r["thr"], r["harsh"])
            real, harsh = real[real.index >= begin], harsh[harsh.index >= begin]
            check(r["label"], None, real, harsh, r["expect"])
            money[r["id"]] = real * r["money"]
        elif r["kind"] == "vehicle":
            qsig = signals.simulate(B["QQQ"], 1.0, S.FLAT_MINUTE, r["step"])[0]
            wide = {s: S.day_matrix(B[s]) for s in ("TQQQ", "SQQQ")}
            real, harsh = vehicle_returns(qsig, wide, SIZE_MULT, r["bps"])[0], vehicle_returns(qsig, wide, SIZE_MULT, r["harsh"])[0]
            check(r["label"], None, real, harsh, r["expect"])
            money[r["id"]] = real * r["money"]
        print(f"{r['id']} done", flush=True)

    M = pd.DataFrame(money)
    M.index = pd.Index(M.index)
    W = M[M.index >= R.UNSEEN_FROM]                   # May 2024 to REFERENCE_END, the bot's size, full-market prices
    ann = lambda x: float(x.mean() / x.std(ddof=1) * math.sqrt(252)) if len(x) > 2 and x.std(ddof=1) > 0 else float("nan")

    def pace(d):
        d = d.dropna()
        mean, sd = float(d.mean()), float(d.std(ddof=1)) if len(d) > 2 else float("nan")
        if not sd > 0:
            return float("nan"), 0.0, len(d), float("nan")
        need = (T_CLEAR * sd / abs(mean)) ** 2 if abs(mean) > 1e-9 else float("nan")
        return round(mean, 3), round(sd, 3), len(d), round(need, 0) if need == need else need

    ref, lines, risk_ok = [], [], True
    for r in RULES:
        c = f"control_{r['symbol']}" if r["kind"] == "seat" else None
        x = W[[r["id"]] + ([c] if c else [])].dropna()
        lead = x[r["id"]]
        if c:
            k, sd_l = r.get("risk", 1.0), float(lead.std(ddof=1))
            measured = float(x[c].std(ddof=1)) / sd_l if sd_l > 0 else float("nan")
            good = measured == measured and abs(measured - k) <= 0.006
            risk_ok = risk_ok and good
            row = pace(k * lead - x[c])
            lines.append((r["label"], usd(40 * lead.mean()), usd(40 * x[c].mean()), f"{ann(lead):.2f} / {ann(x[c]):.2f}",
                          f"{k:.3f} / {measured:.3f} {'ok' if good else 'DIFFERS'}", row))
        else:
            row = pace(lead)
            lines.append((r["label"], usd(40 * lead.mean()), "new seat", f"{ann(lead):.2f}", "n/a", row))
        ref.append((r["id"],) + row)
    arms = []
    for title_, ids, ctrl, _ in ARMS:
        cs = [f"control_{c}" for c in ctrl]
        x = W[ids + cs].dropna()
        d = sum(x[i] * BY_ID[i].get("risk", 1.0) for i in ids) - (x[cs].sum(axis=1) if cs else 0.0)
        row = pace(d)
        arms.append((title_, row))
        ref.append(("arm:" + "+".join(ids),) + row)
    ref = pd.DataFrame(ref, columns=["id", "per_day", "sd_day", "days", "days_needed"])
    ok_all = ok_all and (risk_ok or bool(csv_dir))

    f3 = lambda t: " / ".join("n/a" if x != x else f"{x:.2f}" for x in t)
    need_txt = lambda row: ("n/a: the same as the live rule on full-market prices (see results/rehearsal_250day.md)" if row[0] != row[0]
                            else "never at this pace" if row[3] != row[3] else f"{int(row[3]):,} ({years(row[3])})")
    L = ["# Shadow test: the frozen rules against the ledger", "",
         f"Each rule in `shadow.py`, run over 2016 to {REFERENCE_END} (the last day the backtests saw) the way its study ran it: "
         "full-market prices, the study's size and costs. Beside it, the Sharpe on record for the registered trial it claims to "
         "be. Three numbers each: before May 2024 / since / since at harsh costs. A match means the shadow test scores the "
         f"rule the ledger tested, so it adds no trials. Fingerprint {fingerprint()}.", "",
         "| Rule | Registered trial | Shadow code | On record | |", "|---|---|---|---|---|"]
    L += [f"| {n} | {t} | {f3(m)} | {f3(rec) if rec else 'n/a'} | {v} |" for n, t, m, rec, v in checks]
    L += ["", f"**{sum(1 for c in checks if c[4] == 'matches')} of {len(checks)} match.** "
          "(The TSLA control's harsh number is compared at 1 bp, the cost Study 55 used before single stocks moved to 3 bp.)", "",
          "## What the backtest says each lead is worth, and how long fresh days would take to show it", "",
          f"At the bot's size on the shadow test's money, May 2024 to {REFERENCE_END}, full-market pressure reading. "
          "\"Return per unit of risk\" is the Sharpe of the daily dollars. \"Risk scale\" is the live rule's daily swing divided "
          "by the lead's: the frozen number in `shadow.py` / the number measured here. The difference is the lead's dollars times "
          f"its risk scale, minus the live rule's (a new seat: its own dollars). The last column: trading days at that pace before "
          f"the total stands {T_CLEAR:g} standard errors clear of zero, which is what a reading needs.", "",
          "| Lead | Lead per 40 days | Live rule per 40 days | Return per unit of risk: lead / live rule | Risk scale: frozen / measured | "
          "Difference at the same risk, per 40 days | A normal day's swing in it | Days to a verdict |", "|---|---|---|---|---|---|---|---|"]
    for label, lead40, base40, sh, kk, row in lines:
        L.append(f"| {label} | {lead40} | {base40} | {sh} | {kk} | {usd(40 * row[0]) if row[0] == row[0] else 'n/a'} | "
                 f"{usd(row[1], False) if row[0] == row[0] else 'n/a'} | {need_txt(row)} |")
    L += ["", "## The scoreboard's rows", "", "| Row | Difference at the same risk, per 40 days | A normal day's swing in it | Days to a verdict |", "|---|---|---|---|"]
    L += [f"| {t} | {usd(40 * row[0]) if row[0] == row[0] else 'n/a'} | {usd(row[1], False) if row[0] == row[0] else 'n/a'} | {need_txt(row)} |" for t, row in arms]
    out.mkdir(parents=True, exist_ok=True)
    (out / "shadow_reference.md").write_text("\n".join(L) + "\n")
    ref.to_csv(out / "shadow_reference.csv", index=False)
    print("\n".join(L))
    return 0 if ok_all else 1


def rehearsal_check(D: pd.DataFrame) -> list:
    """Dry run only: the controls and the paid-data line before costs, beside the backtest columns of the
    one-year rehearsal (results/rehearsal_250day.md), which were checked against the live bot code."""
    path = ROOT / "results" / "rehearsal_250day.md"
    if not path.exists() or D.empty:
        return ["- one-year rehearsal file not found: no cross-check"]
    seat_of = {"mom_shares": "SPY", "mom_qqq": "QQQ", "mom_xlk": "XLK", "mom_smh": "SMH", "mom_tsla": "TSLA"}
    want, paid = {}, {}
    for line in path.read_text().splitlines():
        c = [x.strip() for x in line.split("|")]
        if len(c) >= 9 and c[2] in seat_of and c[1][:2] == "20":
            want[(c[1], f"control_{seat_of[c[2]]}")] = float(c[6].replace(",", ""))
            if c[2] == "mom_qqq":
                paid[(c[1], "qqq_paid")] = float(c[7].replace(",", ""))
    mine = {(r.date, r.id): r.pnl for r in D.itertuples()}
    out = []
    for name, ref in (("controls vs the rehearsal's backtest column", want), ("paid-data line vs the rehearsal's paid-data column", paid)):
        both = [(k, mine[k], v) for k, v in ref.items() if k in mine]
        off = [(k, a, b) for k, a, b in both if abs(a - b) > max(1.0, 0.01 * abs(b))]
        out.append(f"- {name}: {len(both) - len(off):,} of {len(both):,} seat-days agree to the dollar")
        out += [f"  - {k[0]} {k[1]}: shadow {a:+,.0f}, rehearsal {b:+,.0f}" for k, a, b in off[:8]]
    return out


# ---------------------------------------------------------------- main

def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--history", action="store_true")
    ap.add_argument("--csv-dir")
    ap.add_argument("--dryrun", metavar="START", help="plumbing test from this past date; writes shadow_dryrun.md")
    args = ap.parse_args(argv)
    offline = args.offline or bool(args.csv_dir)
    out = Path("/tmp/shadow_offline") if offline else OUT
    if args.history:
        return history(args.csv_dir, out)
    if not offline and market_hours():
        print("Held: the shadow test reads prices only outside market hours (Monday to Friday 7:55-16:10 New York time).")
        return 0
    start_day = args.dryrun or SHADOW_START
    B, IEX, problems = load_offline() if offline else load_live(start_day)
    missing = [s for s in ALL_SYMBOLS if s not in B or B[s].empty]
    if "QQQ" in missing:
        print("No QQQ prices: nothing to score. " + "; ".join(problems))
        return 1
    start = pd.Timestamp(start_day).date()
    days = [d for d in sorted(set(session(B["QQQ"])["date"])) if d >= start]
    last = days[-1] if offline and days else last_complete_day(days)
    out.mkdir(parents=True, exist_ok=True)
    stem = "shadow_dryrun" if args.dryrun else "shadow"
    if args.dryrun:
        title = "Shadow test DRY RUN on days the backtests already saw. Not evidence"
        note = (f"A plumbing test of `shadow.py` from {start_day}: real prices, real IEX bars, the frozen rules. Every day here is "
                "inside the data the backtests were built on, so nothing below says whether a lead works.")
    else:
        title = "Shadow test: every lead, scored on days no backtest has seen"
        note = ("What each February-review lead would have made on each trading day since Dec 7, 2026, beside the live rule it "
                "would replace. No orders are placed; the paper test is untouched.")
    if last is None:
        (out / f"{stem}.md").write_text("\n".join(render(pd.DataFrame(), problems, [], title, note, None)) + "\n")
        print(f"No complete shadow day yet (first: {SHADOW_START}).")
        return 0
    cache = {}
    D, trades, more = compute(B, IEX, start, last, frames=cache)
    problems += more
    old_path = out / f"{stem}_daily.csv"
    old = pd.read_csv(old_path, dtype={"date": str}) if old_path.exists() else None
    changed = changed_history(old, D) if not args.dryrun else []
    if old is not None and not args.dryrun:           # a line that could not be scored today keeps its record
        lost = old[~old["id"].isin(set(D["id"]))]
        if len(lost):
            problems.append("not scored this run, earlier record kept: " + ", ".join(sorted(set(lost["id"]))))
            D = pd.concat([D, lost], ignore_index=True)
    ref_path = ROOT / "results" / "shadow_reference.csv"
    ref = pd.read_csv(ref_path) if ref_path.exists() else None
    L = render(D, problems, changed, title, note, ref)
    if args.dryrun:
        L += ["", "## Cross-check (before trading costs)", ""] + rehearsal_check(compute(B, IEX, start, last, cost_mult=0.0, frames=cache)[0])
    (out / f"{stem}.md").write_text("\n".join(L) + "\n")
    D.sort_values(["date", "id"]).to_csv(out / f"{stem}_daily.csv", index=False)
    if not args.dryrun:
        pd.DataFrame(trades, columns=TRADE_COLS).sort_values(["date", "id", "entry_time"]).to_csv(out / "shadow_trades.csv", index=False)
    print("\n".join(L[:20]))
    print(f"... written to {out / (stem + '.md')}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
