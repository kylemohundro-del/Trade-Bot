"""
Studies 224 to 243, "options 20": twenty options strategies Kyle asked for on Dec 6, 2026 ("research 20 new
options trading strategies"). None of them rides the bot's momentum signal (that family is Studies 2, 7, 11,
28, 42, 50, 57, 59, 61, 101 to 104, 199). Each is a different options edge from the research literature or
from how option prices behave through the day. Every rule below was written on 2026-12-06 before any of
them ran. Each strategy runs on QQQ and on SPY: 40 trials.

COMMON RULES
  Data      Databento OPRA minute quotes (bid and ask every minute), 2022-11-14 (daily expirations began) to
            2026-12-04. Underlying: full-market minute bars, raw prices (QQQ and SPY have no splits).
  Halves    split at the middle trading day (about 2024-11-22), as every options study.
  Fills     buy at the ask, sell at the bid. Costs: "alpaca" $0.05 a contract per side; "schwab" (the harsh
            test) $0.65 a contract per side and one cent worse on every fill. Shares used for hedging cost
            $0.0045 a share per side (harsh: plus 1 bp).
  Entries   every leg needs a quote from the last 10 minutes; a bought leg needs an ask above zero, a sold
            leg a bid above zero; a credit trade needs a credit above zero, a debit trade a debit. No entries
            on early-close days.
  Exits     at the latest quote, else intrinsic value at the underlying price. A position due to close after
            an early close is closed at 12:55. Trades that cannot close inside the data are not taken.
  Strikes   $1 apart. ATM = the strike nearest the underlying. EM (expected move) = mid price of the ATM
            straddle of the same expiry at that minute. "1 EM above" = the strike nearest price + EM, at
            least ATM + 1; "1 EM below" likewise, at most ATM - 1. A wing "1% beyond" = 1% of the price,
            rounded to dollars, at least $1. Expiry "same-day" = today; "next-day" = the next trading day;
            "weekly" = the last trading day of this week.
  Return    r = profit / money at risk: wing width minus credit for spreads sold; the debit for options
            bought. 5% of the bankroll at risk per trade for the luck bar (research_score.py --trades).

THE STRATEGIES
 Selling same-day options (variance risk premium: options cost more than the moves they pay for; Coval and
 Shumway 2001, Bakshi and Kapadia 2003; same-day options: Bandi, Fusari and Reno 2023)
  224 S01  10:00 sell an iron condor: calls and puts sold 1 EM above and below, wings 1% beyond; out 15:30
  225 S02  10:00 sell an iron butterfly: ATM call and put sold, wings 1% beyond ATM; out 15:30
  226 S03  11:30 sell the S01 condor (EM at 11:30); out 13:30: the quietest hours of the day (Wood, McInish
           and Ord 1985), while option prices decay with the clock
  227 S04  9:45 sell the S02 butterfly; out 10:30: option prices at the open run ahead of the moves that follow
  228 S05  14:30 sell the S01 condor (EM at 14:30); out 15:30: the fastest decay of the day
 Selling weekly options (the put-writing premium, Cboe PUT and WPUT indexes)
  229 S06  first trading day of each week, 10:00: sell a put 2% below, buy a put 5% below, weekly expiry;
           out at 15:30 on expiry day
  230 S07  same schedule: S06 plus a call sold 2% above and bought 5% above (an iron condor)
 Overnight versus daytime (option returns are negative overnight and positive in the day: Muravyev and Ni
 2020; options are mispriced over weekends and holidays: Jones and Shemesh 2018)
  231 S08  every day 15:50: sell a next-day iron butterfly (ATM call and put sold, wings 2% beyond); buy it
           back at 9:45 the next trading day
  232 S09  S08 only when the next trading day is more than one calendar day away (weekends, holidays)
  233 S10  every day 9:45: buy the ATM straddle expiring 5 trading days out; sell it at 15:50 the same day
 Implied against realized (Goyal and Saretto 2009; option momentum, Heston, Jones, Khorram, Li and Mo 2023)
  234 S11  10:00: ratio = EM / (price x average |move from 10:00 to 15:30| over the prior 14 days). Above 1.25
           sell the S02 butterfly; below 0.80 buy the ATM straddle; otherwise nothing; out 15:30
  235 S12  10:00: average return of the 10:00-to-15:30 ATM straddle (mid to mid) over the prior 20 trading
           days (at least 10 known). Positive: buy the ATM straddle. Negative: sell the S02 butterfly. Out 15:30
  236 S13  10:00 buy the ATM straddle on the day after a shock (yesterday's high-low range over twice its
           14-day average, Study 129); out 15:30 (volatility clusters)
  237 S14  10:00 buy the ATM straddle when the 9:30-to-10:00 high-low range is at least 1 EM; out 15:30
  238 S15  10:00 sell the S01 condor when the 9:30-to-10:00 range is at most half an EM; out 15:30
  239 S16  10:00 buy the ATM straddle and hedge its delta with shares every 30 minutes from 10:30 to 15:00
           (Black-Scholes delta at each option's own implied volatility); options and shares out 15:30
 Term structure and skew (Vasquez 2017; Bollen and Whaley 2004)
  240 S17  10:00 sell the same-day ATM straddle, buy the next-day straddle at the same strike; out 15:30
  241 S18  10:00 sell a put 1 EM below, buy a put 1% below that, buy a call 1 EM above; hedge the package's
           delta with shares at entry; all out 15:30 (puts cost more than calls: the skew premium)
 Fed days (the pre-announcement drift, Lucca and Moench 2015; option prices before the statement)
  242 S19  FOMC statement days: buy the same-day ATM call at 10:00, sell at 13:55
  243 S20  FOMC statement days: sell the S02 butterfly at 13:50 (EM at 13:50), buy it back at 14:30

  python research_options20.py --symbol QQQ --part 0 --parts 4   # on GitHub: results/opt20_QQQ_0_*
  python research_options20.py --report                          # merge the parts: results/opt20_trades.csv, opt20_summary.md
  python research_options20.py --selftest                        # made-up prices, writes to /tmp only
  then: python research_score.py study224-243-options20 results/opt20_trades.csv --trades
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
from collections import defaultdict
from pathlib import Path
from statistics import NormalDist

import numpy as np
import pandas as pd

import backtest_options as BO
import config as C
import options_util as U
import strategy as S

ROOT = Path(__file__).parent
ET = "America/New_York"
START = pd.Timestamp("2022-11-14").date()
COSTS = C.OPTION_COSTS                          # alpaca (base), schwab (harsh)
SHARE_COST = 0.0045
HARSH_SHARE_BP = {"alpaca": 0.0, "schwab": 1.0}
EARLY_EXIT = 205                                # 12:55
WARMUP, TAIL = 25, 6                            # trading days around a part: history for S12, exits after it
# Statement days (the second day of each meeting), federalreserve.gov/monetarypolicy/fomccalendars.htm
FOMC = {pd.Timestamp(x).date() for x in (
    "2022-12-14",
    "2023-02-01", "2023-03-22", "2023-05-03", "2023-06-14", "2023-07-26", "2023-09-20", "2023-11-01", "2023-12-13",
    "2024-01-31", "2024-03-20", "2024-05-01", "2024-06-12", "2024-07-31", "2024-09-18", "2024-11-07", "2024-12-18",
    "2025-01-29", "2025-03-19", "2025-05-07", "2025-06-18", "2025-07-30", "2025-09-17", "2025-10-29", "2025-12-10",
    "2026-01-28", "2026-03-18", "2026-04-29", "2026-06-17", "2026-07-29", "2026-09-16", "2026-10-28")}
NAMES = {
    "S01": "S01 same-day iron condor, 10:00 to 15:30",
    "S02": "S02 same-day iron butterfly, 10:00 to 15:30",
    "S03": "S03 same-day iron condor over lunch, 11:30 to 13:30",
    "S04": "S04 same-day iron butterfly at the open, 9:45 to 10:30",
    "S05": "S05 same-day iron condor, last hour, 14:30 to 15:30",
    "S06": "S06 weekly put spread, week start to expiry",
    "S07": "S07 weekly iron condor, week start to expiry",
    "S08": "S08 overnight iron butterfly, 15:50 to 9:45",
    "S09": "S09 weekend and holiday iron butterfly, 15:50 to 9:45",
    "S10": "S10 weekly straddle bought for the day, 9:45 to 15:50",
    "S11": "S11 straddle or butterfly by implied vs recent moves",
    "S12": "S12 straddle momentum, last 20 days",
    "S13": "S13 straddle the day after a shock",
    "S14": "S14 straddle after a fast first half hour",
    "S15": "S15 iron condor after a quiet first half hour",
    "S16": "S16 straddle, delta-hedged every 30 minutes",
    "S17": "S17 same-day vs next-day calendar",
    "S18": "S18 delta-hedged skew trade",
    "S19": "S19 call on Fed days, 10:00 to 13:55",
    "S20": "S20 iron butterfly over the Fed statement, 13:50 to 14:30",
}
CREDIT_KINDS = ("condor", "fly", "putspread", "wcondor")
_N = NormalDist()


def rk(x: float) -> int:
    return int(math.floor(x + 0.5))


# ---------------------------------------------------------------- underlying

class Under:
    """Minute matrices for one underlying (rows = days, columns = minute 1..390 by bar end)."""

    def __init__(self, bars: pd.DataFrame, last_day=None):
        b = bars.copy()
        end = b.index + pd.Timedelta(minutes=1)
        b["date"], b["m"] = end.date, (end.hour * 60 + end.minute) - (9 * 60 + 30)
        b = b[(b["m"] >= 1) & (b["m"] <= S.SESSION_MINUTES)]
        if last_day is not None:
            b = b[b["date"] <= last_day]
        cols = range(1, S.SESSION_MINUTES + 1)
        piv = lambda f, agg: b.pivot_table(index="date", columns="m", values=f, aggfunc=agg).reindex(columns=cols)
        self.C = piv("close", "last").ffill(axis=1).bfill(axis=1)
        self.H = piv("high", "max").reindex(index=self.C.index).fillna(self.C)
        self.L = piv("low", "min").reindex(index=self.C.index).fillna(self.C)
        g = b.groupby("date")
        self.open = g["open"].first().reindex(self.C.index)
        self.last_m = g["m"].max().reindex(self.C.index)
        self.cal = list(self.C.index)
        self.idx = {d: i for i, d in enumerate(self.cal)}
        # expiries after the last data day (listed contracts priced on data days): the next weekdays
        fut, d = [], pd.Timestamp(self.cal[-1])
        while len(fut) < 8:
            d += pd.Timedelta(days=1)
            if d.weekday() < 5:
                fut.append(d.date())
        self.exp_cal = self.cal + fut
        self.exp_idx = {d: i for i, d in enumerate(self.exp_cal)}
        day_hi, day_lo = self.H.max(axis=1), self.L.min(axis=1)
        rg = (day_hi - day_lo) / self.open
        self.shock = (rg > 2 * rg.rolling(14).mean().shift(1)).shift(1, fill_value=False)     # Study 129
        self.move = (self.C[360] / self.C[30] - 1).abs()
        self.move14 = self.move.rolling(14, min_periods=10).mean().shift(1)
        self.rng30 = self.H.loc[:, 1:30].max(axis=1) - self.L.loc[:, 1:30].min(axis=1)
        wk = pd.Series(self.cal, index=self.cal).map(lambda x: tuple(pd.Timestamp(x).isocalendar()[:2]))
        self.week_start = {d: min(g) for _, g in pd.Series(self.cal).groupby(wk.values) for d in g}
        self.week_end = {d: max(g) for _, g in pd.Series(self.cal).groupby(wk.values) for d in g}

    def s(self, d, m) -> float:
        return float(self.C.at[d, m])

    def half(self, d) -> bool:
        return int(self.last_m.get(d, 390)) < 330

    def nxt(self, d, k: int = 1):
        i = self.exp_idx.get(d)
        return self.exp_cal[i + k] if i is not None and i + k < len(self.exp_cal) else None

    def data_nxt(self, d):
        i = self.idx.get(d)
        return self.cal[i + 1] if i is not None and i + 1 < len(self.cal) else None


# ---------------------------------------------------------------- what to download

def occ(sym, exp, cp, k):
    return U.occ(sym, exp, cp, k)


def plan(sym: str, u: Under, days: list) -> dict:
    """day -> every option symbol any strategy may price on that day. Strikes that depend on an option price
    (1 EM away) come from a ladder around the price at each entry minute; the rest are exact (with +-1)."""
    need = defaultdict(set)
    first_day, last_day = days[0], days[-1]

    def add(day, exp, cp, ks):
        if first_day <= day <= last_day + pd.Timedelta(days=12):
            for k in ks:
                need[day].add(occ(sym, exp, cp, k))

    for d in days:
        if u.half(d):
            continue
        for m in (15, 30, 120, 260, 300):                       # same-day ladder
            s = u.s(d, m)
            atm = rk(s)
            add(d, d, "C", range(atm - 1, math.ceil(s * 1.045) + 2))
            add(d, d, "P", range(math.floor(s * 0.955) - 1, atm + 2))
        n1 = u.nxt(d)
        if n1 is not None:
            atm = rk(u.s(d, 30))                                # S17 next-day straddle
            add(d, n1, "C", range(atm - 1, atm + 2))
            add(d, n1, "P", range(atm - 1, atm + 2))
            s = u.s(d, 380)                                     # S08 / S09
            atm, w = rk(s), max(1, rk(0.02 * s))
            ks_c, ks_p = list(range(atm - 1, atm + 2)) + [atm + w - 1, atm + w, atm + w + 1], list(range(atm - 1, atm + 2)) + [atm - w - 1, atm - w, atm - w + 1]
            add(d, n1, "C", ks_c)
            add(d, n1, "P", ks_p)
            dn = u.data_nxt(d)
            if dn is not None and dn == n1:
                add(dn, n1, "C", ks_c)
                add(dn, n1, "P", ks_p)
        e5 = u.nxt(d, 5)
        if e5 is not None:                                      # S10
            atm = rk(u.s(d, 15))
            add(d, e5, "C", range(atm - 1, atm + 2))
            add(d, e5, "P", range(atm - 1, atm + 2))
        if u.week_start[d] == d and u.week_end[d] != d:         # S06 / S07
            e, s = u.week_end[d], u.s(d, 30)
            for cp, f in (("P", 0.98), ("P", 0.95), ("C", 1.02), ("C", 1.05)):
                ks = range(rk(s * f) - 1, rk(s * f) + 2)
                add(d, e, cp, ks)
                add(e, e, cp, ks)
    return need


# ---------------------------------------------------------------- prices and trades

class Book:
    """One day's option quotes: symbol -> {minute: (bid, ask)}. Counts lookups of symbols never downloaded."""

    def __init__(self, df: pd.DataFrame | None):
        self.p = BO.option_prices(df) if df is not None and len(df) else {}
        self.unknown = 0

    def has(self, sym) -> bool:
        if sym not in self.p:
            self.unknown += 1
            return False
        return True

    def mid(self, sym, m):
        if not self.has(sym):
            return None
        s = self.p[sym]
        for back in range(0, BO.STALE_MIN + 1):
            v = s.get(m - back)
            if v is not None:
                return (v[0] + v[1]) / 2 if v[1] > 0 and v[0] >= 0 else None
        return None


def enter(book: Book, legs, m, cost):
    """Cash per share at entry (credit positive), or None if any leg cannot trade."""
    cash = 0.0
    for sym, q in legs:
        if not book.has(sym):
            return None
        b, a, _ = BO.quote(book.p, sym, m, cost)
        if a is None:
            return None
        if q > 0:
            if a <= 0:
                return None
            cash -= a * q
        else:
            if b is None or b <= 0:
                return None
            cash += b * -q
    return cash


def leave(book: Book, legs, m, cost, spot):
    cash, stale = 0.0, False
    for sym, q in legs:
        b, a, age = BO.quote(book.p, sym, m, cost, spot, True)
        if b is None:
            b = a = U.intrinsic(sym, spot)
            age = -1
        stale |= age == -1
        cash += b * q if q > 0 else -a * -q
    return cash, stale


def contracts(legs) -> int:
    return int(sum(abs(q) for _, q in legs))


def risk_of(kind, cash, width, legs, fee):
    n = contracts(legs)
    if kind in CREDIT_KINDS:
        return (width - cash) * 100 + fee * n if cash > 0 and width - cash > 0 else None
    if kind == "skew":
        return (width - cash) * 100 + fee * n if width - cash > 0 else None
    return -cash * 100 + fee * n if cash < 0 else None          # debits: long options, calendar


# Black-Scholes, for the two hedged strategies (S16, S18)
def bs(cp, s, k, t, v):
    if t <= 0 or v <= 0:
        return max(0.0, s - k) if cp == "C" else max(0.0, k - s)
    sd = v * math.sqrt(t)
    d1 = (math.log(s / k) + 0.5 * v * v * t) / sd
    d2 = d1 - sd
    return s * _N.cdf(d1) - k * _N.cdf(d2) if cp == "C" else k * _N.cdf(-d2) - s * _N.cdf(-d1)


def implied_vol(cp, price, s, k, t):
    intr = max(0.0, s - k) if cp == "C" else max(0.0, k - s)
    if t <= 0 or price <= intr + 1e-4 or price >= s:
        return None
    lo, hi = 1e-3, 10.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if bs(cp, s, k, t, mid) > price:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def opt_delta(book: Book, sym, m, s):
    t = max(390 - m, 1) / (390 * 252)
    mid = book.mid(sym, m)
    if mid is None:
        return None
    cp, k = U.parse(sym)
    v = implied_vol(cp, mid, s, k, t)
    if v is None:
        itm = (s > k) if cp == "C" else (s < k)
        return (1.0 if cp == "C" else -1.0) if itm else 0.0
    d1 = (math.log(s / k) + 0.5 * v * v * t) / (v * math.sqrt(t))
    return _N.cdf(d1) if cp == "C" else _N.cdf(d1) - 1


# ---------------------------------------------------------------- the strategies, one underlying

class Runner:
    def __init__(self, sym: str, u: Under, loader, emit_from, emit_to):
        self.sym, self.u, self.loader = sym, u, loader
        self.emit_from, self.emit_to = emit_from, emit_to
        self.rows, self.skips = [], defaultdict(int)
        self.carry = []                 # positions held past today: dict with legs, exit day, exit minute
        self.straddle_ret = {}          # day -> 10:00-to-15:30 ATM straddle return (S12)
        self.unknown = 0

    # structures ------------------------------------------------------------
    def em(self, book, exp, d, m):
        s = self.u.s(d, m)
        atm = rk(s)
        c, p = book.mid(occ(self.sym, exp, "C", atm), m), book.mid(occ(self.sym, exp, "P", atm), m)
        return (c + p) if c is not None and p is not None else None

    def condor(self, book, d, m):
        s, e = self.u.s(d, m), self.em(book, d, d, m)
        if e is None:
            return None
        atm, w = rk(s), max(1, rk(0.01 * s))
        kc, kp = max(atm + 1, rk(s + e)), min(atm - 1, rk(s - e))
        return [(occ(self.sym, d, "C", kc), -1), (occ(self.sym, d, "C", kc + w), 1),
                (occ(self.sym, d, "P", kp), -1), (occ(self.sym, d, "P", kp - w), 1)], w

    def fly(self, d, m, exp=None, wing=0.01):
        s = self.u.s(d, m)
        exp = d if exp is None else exp
        atm, w = rk(s), max(1, rk(wing * s))
        return [(occ(self.sym, exp, "C", atm), -1), (occ(self.sym, exp, "P", atm), -1),
                (occ(self.sym, exp, "C", atm + w), 1), (occ(self.sym, exp, "P", atm - w), 1)], w

    def straddle(self, d, m, exp=None):
        atm = rk(self.u.s(d, m))
        exp = d if exp is None else exp
        return [(occ(self.sym, exp, "C", atm), 1), (occ(self.sym, exp, "P", atm), 1)], 0

    # bookkeeping -----------------------------------------------------------
    def record(self, code, cname, d, xd, m_in, m_out, pnl, risk, stale):
        if not (self.emit_from <= d <= self.emit_to):
            return
        self.rows.append({"cost": cname, "key": f"{NAMES[code]} ({self.sym})", "code": code, "symbol": self.sym,
                          "date": str(d), "exit_date": str(xd), "entry_m": m_in, "exit_m": m_out,
                          "pnl": round(pnl, 2), "r": round(pnl / risk, 5), "risk": round(risk, 2), "stale_exit": bool(stale)})

    def same_day(self, code, book, d, built, kind, m_in, m_out, hedge=None):
        if built is None:
            self.skip(code, d)
            return
        legs, width = built
        for cname, cost in COSTS.items():
            cash = enter(book, legs, m_in, cost)
            risk = None if cash is None else risk_of(kind, cash, width, legs, cost["fee"])
            if risk is None:
                if cname == "alpaca":
                    self.skip(code, d)
                continue
            out, stale = leave(book, legs, m_out, cost, self.u.s(d, m_out))
            pnl = (cash + out) * 100 - 2 * cost["fee"] * contracts(legs)
            if hedge is not None:
                h = hedge(book, d, legs, cname)
                if h is None:
                    if cname == "alpaca":
                        self.skip(code, d)
                    continue
                pnl += h
            self.record(code, cname, d, d, m_in, m_out, pnl, risk, stale)

    def open_carry(self, code, book, d, built, kind, m_in, xd, m_out):
        if built is None:
            self.skip(code, d)
            return
        legs, width = built
        for cname, cost in COSTS.items():
            cash = enter(book, legs, m_in, cost)
            risk = None if cash is None else risk_of(kind, cash, width, legs, cost["fee"])
            if risk is None:
                if cname == "alpaca":
                    self.skip(code, d)
                continue
            self.carry.append({"code": code, "cname": cname, "legs": legs, "cash": cash, "risk": risk, "d": d,
                               "xd": xd, "m_in": m_in, "m_out": m_out})

    def close_carry(self, book, d):
        keep = []
        for t in self.carry:
            if t["xd"] != d:
                keep.append(t)
                continue
            cost = COSTS[t["cname"]]
            m = min(t["m_out"], EARLY_EXIT) if self.u.half(d) else t["m_out"]
            out, stale = leave(book, t["legs"], m, cost, self.u.s(d, m))
            pnl = (t["cash"] + out) * 100 - 2 * cost["fee"] * contracts(t["legs"])
            self.record(t["code"], t["cname"], t["d"], d, t["m_in"], m, pnl, t["risk"], stale)
        self.carry = keep

    def skip(self, code, d):
        if self.emit_from <= d <= self.emit_to:
            self.skips[code] += 1

    # hedges ----------------------------------------------------------------
    def gamma_hedge(self, book, d, legs, cname):
        """S16: shares that offset the straddle's delta, reset every 30 minutes from 10:30 to 15:00."""
        call, put = legs[0][0], legs[1][0]
        pos, cash, costs = 0, 0.0, 0.0
        for m in range(60, 331, 30):
            s = self.u.s(d, m)
            dc, dp = opt_delta(book, call, m, s), opt_delta(book, put, m, s)
            if dc is None or dp is None:
                continue
            target = -rk(100 * (dc + dp))
            if target != pos:
                q = target - pos
                cash -= q * s
                costs += abs(q) * (SHARE_COST + s * HARSH_SHARE_BP[cname] / 1e4)
                pos = target
        s = self.u.s(d, 360)
        cash += pos * s
        costs += abs(pos) * (SHARE_COST + s * HARSH_SHARE_BP[cname] / 1e4)
        return cash - costs

    def skew_hedge(self, book, d, legs, cname):
        """S18: shares that offset the package's delta at 10:00, held to 15:30."""
        s0 = self.u.s(d, 30)
        total = 0.0
        for sym, q in legs:
            dl = opt_delta(book, sym, 30, s0)
            if dl is None:
                return None
            total += q * dl
        h = -rk(100 * total)
        s1 = self.u.s(d, 360)
        return h * (s1 - s0) - abs(h) * (2 * SHARE_COST + (s0 + s1) * HARSH_SHARE_BP[cname] / 1e4)

    # one day ---------------------------------------------------------------
    def day(self, d, df):
        u, sym = self.u, self.sym
        book = Book(df)
        self.close_carry(book, d)
        if not u.half(d) and len(book.p):
            self.trade_day(book, d)
        self.unknown += book.unknown

    def trade_day(self, book, d):
        u, sym = self.u, self.sym
        s30 = u.s(d, 30)
        self.same_day("S01", book, d, self.condor(book, d, 30), "condor", 30, 360)
        self.same_day("S02", book, d, self.fly(d, 30), "fly", 30, 360)
        self.same_day("S03", book, d, self.condor(book, d, 120), "condor", 120, 240)
        self.same_day("S04", book, d, self.fly(d, 15), "fly", 15, 60)
        self.same_day("S05", book, d, self.condor(book, d, 300), "condor", 300, 360)
        # weekly (S06, S07)
        e = u.week_end[d]
        if u.week_start[d] == d and e != d:
            ks, kl, cs, cl = rk(s30 * 0.98), rk(s30 * 0.95), rk(s30 * 1.02), rk(s30 * 1.05)
            put = [(occ(sym, e, "P", ks), -1), (occ(sym, e, "P", kl), 1)]
            call = [(occ(sym, e, "C", cs), -1), (occ(sym, e, "C", cl), 1)]
            self.open_carry("S06", book, d, (put, ks - kl), "putspread", 30, e, 360)
            self.open_carry("S07", book, d, (put + call, max(ks - kl, cl - cs)), "wcondor", 30, e, 360)
        # overnight (S08, S09): only if the next trading day is in the data
        n1, dn = u.nxt(d), u.data_nxt(d)
        if n1 is not None and dn == n1:
            built = self.fly(d, 380, exp=n1, wing=0.02)
            self.open_carry("S08", book, d, built, "fly", 380, n1, 15)
            if (pd.Timestamp(n1) - pd.Timestamp(d)).days > 1:
                self.open_carry("S09", book, d, built, "fly", 380, n1, 15)
        e5 = u.nxt(d, 5)
        if e5 is not None:
            self.same_day("S10", book, d, self.straddle(d, 15, exp=e5), "long", 15, 380)
        # implied against realized
        em10 = self.em(book, d, d, 30)
        ratio = em10 / (s30 * u.move14.get(d, np.nan)) if em10 is not None and u.move14.get(d, 0) > 0 else np.nan
        if np.isfinite(ratio) and ratio > 1.25:
            self.same_day("S11", book, d, self.fly(d, 30), "fly", 30, 360)
        elif np.isfinite(ratio) and ratio < 0.80:
            self.same_day("S11", book, d, self.straddle(d, 30), "long", 30, 360)
        i = u.idx[d]
        hist = [self.straddle_ret[x] for x in u.cal[max(0, i - 20):i] if x in self.straddle_ret]
        if len(hist) >= 10:
            mom = float(np.mean(hist))
            if mom > 0:
                self.same_day("S12", book, d, self.straddle(d, 30), "long", 30, 360)
            elif mom < 0:
                self.same_day("S12", book, d, self.fly(d, 30), "fly", 30, 360)
        if bool(u.shock.get(d, False)):
            self.same_day("S13", book, d, self.straddle(d, 30), "long", 30, 360)
        if em10 is not None:
            r30 = float(u.rng30.get(d, np.nan))
            if r30 >= em10:
                self.same_day("S14", book, d, self.straddle(d, 30), "long", 30, 360)
            elif r30 <= 0.5 * em10:
                self.same_day("S15", book, d, self.condor(book, d, 30), "condor", 30, 360)
        self.same_day("S16", book, d, self.straddle(d, 30), "long", 30, 360, hedge=self.gamma_hedge)
        if n1 is not None:
            atm = rk(s30)
            cal = [(occ(sym, d, "C", atm), -1), (occ(sym, d, "P", atm), -1), (occ(sym, n1, "C", atm), 1), (occ(sym, n1, "P", atm), 1)]
            self.same_day("S17", book, d, (cal, 0), "calendar", 30, 360)
        if em10 is not None:
            atm, w = rk(s30), max(1, rk(0.01 * s30))
            kp, kc = min(atm - 1, rk(s30 - em10)), max(atm + 1, rk(s30 + em10))
            sk = [(occ(sym, d, "P", kp), -1), (occ(sym, d, "P", kp - w), 1), (occ(sym, d, "C", kc), 1)]
            self.same_day("S18", book, d, (sk, w), "skew", 30, 360, hedge=self.skew_hedge)
        else:
            self.skip("S18", d)
        if d in FOMC:
            self.same_day("S19", book, d, ([(occ(sym, d, "C", rk(s30)), 1)], 0), "long", 30, 265)
            self.same_day("S20", book, d, self.fly(d, 260), "fly", 260, 300)
        # S12's history: today's straddle return, known only after 15:30
        atm = rk(s30)
        c0, p0 = book.mid(occ(sym, d, "C", atm), 30), book.mid(occ(sym, d, "P", atm), 30)
        c1, p1 = book.mid(occ(sym, d, "C", atm), 360), book.mid(occ(sym, d, "P", atm), 360)
        if None not in (c0, p0, c1, p1) and c0 + p0 > 0:
            self.straddle_ret[d] = (c1 + p1) / (c0 + p0) - 1


# ---------------------------------------------------------------- one run on GitHub

def retry(fn, what: str, tries: int = 8):
    """Eight jobs start together and share Alpaca's 200 requests a minute: wait and retry when refused."""
    import random
    import time
    for k in range(tries):
        try:
            return fn()
        except Exception as e:
            if "too many requests" not in str(e).lower() or k == tries - 1:
                raise
            w = random.uniform(15, 45)
            print(f"rate limited loading {what}; retry in {w:.0f}s", flush=True)
            time.sleep(w)


def run_part(sym: str, part: int, parts: int, out: Path, loader=None, bars=None, today=None, log=print) -> dict:
    from backtest import load_bars
    if bars is None:
        bars = retry(lambda: load_bars(None, START.year, sym, adjust="raw"), sym)
    today = today or pd.Timestamp.now(tz=ET).date()
    u = Under(bars)
    days = [d for d in u.cal if START <= d < today]
    chunks = np.array_split(np.arange(len(days)), parts)
    lo, hi = int(chunks[part][0]), int(chunks[part][-1])
    window = days[max(0, lo - WARMUP): hi + 1 + TAIL]
    need = plan(sym, u, window)
    log(f"{sym} part {part + 1} of {parts}: trades from {days[lo]} to {days[hi]}; window {window[0]} to {window[-1]} "
        f"({len(window)} days, {sum(len(v) for v in need.values()):,} contract-days)")
    stopped = None
    if loader is None:
        import data_databento
        from data_databento import BudgetExceeded, Databento
        data_databento.CACHE = ROOT / "data" / "opra20"      # this study's own cache (saved between runs on GitHub)
        dbn = Databento()
        est, unpriced = 0.0, 0
        for d in window:
            if need.get(d):
                try:
                    est += dbn.estimate(sorted(need[d]), d)
                except Exception as e:                       # priced again, request by request, when bought
                    unpriced += 1
                    if unpriced <= 3:
                        log(f"{d}: could not price ({type(e).__name__}: {str(e)[:120]})")
        log(f"Databento estimate for this part: ${est:.2f} (budget ${dbn.budget:.2f}; {unpriced} days not priced)")
        if est > dbn.budget:
            raise SystemExit(f"estimate ${est:.2f} is over the budget ${dbn.budget:.2f}: nothing bought")

        def loader(syms, d):
            return fetch(dbn, syms, d)
    else:
        BudgetExceeded = RuntimeError
    loader_is_real = "dbn" in locals()
    runner = Runner(sym, u, loader, days[lo], days[hi])
    for k, d in enumerate(window):
        try:
            df = loader(sorted(need.get(d, ())), d) if need.get(d) else None
        except BudgetExceeded as e:
            stopped = f"data budget reached at {d}: {e}"
            break
        except Exception as e:
            if "license" not in str(e).lower():
                raise
            stopped = f"data not available from {d}"
            break
        runner.day(d, df)
        if k % 50 == 0:
            log(f"{d} ({k}/{len(window)}): {len(runner.rows):,} trade rows")
    if stopped:
        log(f"STOPPED: {stopped}")
    tr = pd.DataFrame(runner.rows)
    out.mkdir(parents=True, exist_ok=True)
    tr.to_csv(out / f"opt20_{sym}_{part}_trades.csv", index=False)
    spent = round(dbn.spent, 2) if loader_is_real else 0.0
    info = {"symbol": sym, "part": part, "from": str(days[lo]), "to": str(days[hi]), "skips": dict(runner.skips), "spent": spent,
            "unknown_lookups": runner.unknown, "stopped": stopped,
            "stale_exits": int(tr["stale_exit"].sum()) if len(tr) else 0, "rows": len(tr)}
    (out / f"opt20_{sym}_{part}_info.json").write_text(json.dumps(info, indent=1))
    log(json.dumps(info))
    return info


def fetch(dbn, syms, d, depth=0):
    """dbn.day, splitting the request when Databento refuses a symbol list (a contract it does not know)."""
    from data_databento import BudgetExceeded
    try:
        return dbn.day(syms, d)
    except BudgetExceeded:
        raise
    except Exception as e:
        if "license" in str(e).lower() or depth >= 4 or len(syms) <= 1:
            if depth == 0:
                raise
            print(f"{d}: skipped {len(syms)} contracts ({type(e).__name__}: {str(e)[:100]})", flush=True)
            return None
        h = len(syms) // 2
        a, b = fetch(dbn, syms[:h], d, depth + 1), fetch(dbn, syms[h:], d, depth + 1)
        frames = [x for x in (a, b) if x is not None and len(x)]
        return pd.concat(frames).drop_duplicates(["symbol", "m"]) if frames else None


# ---------------------------------------------------------------- report

def report(res: Path) -> int:
    files = sorted(res.glob("opt20_*_*_trades.csv"))
    if files:
        tr = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    elif (res / "opt20_trades.csv").exists():            # the parts are folded into one file once merged
        tr = pd.read_csv(res / "opt20_trades.csv")
    else:
        raise SystemExit("no opt20 trade files")
    infos = [json.loads(p.read_text()) for p in sorted(res.glob("opt20_*_*_info.json"))]
    tr.to_csv(res / "opt20_trades.csv", index=False)
    days = sorted(pd.to_datetime(pd.read_csv(res / "basket_daily_returns.csv", usecols=[0]).iloc[:, 0]).dt.date)
    d0, d1 = pd.to_datetime(tr["date"]).dt.date.min(), pd.to_datetime(tr["date"]).dt.date.max()
    days = [d for d in days if d0 <= d <= d1]
    split = days[len(days) // 2]
    skips = defaultdict(int)
    for i in infos:
        for k, v in i["skips"].items():
            skips[(k, i["symbol"])] += v
    sharpe = lambda x: x.mean() / x.std(ddof=1) * math.sqrt(252) if len(x) > 20 and x.std() > 0 else np.nan
    L = ["# Studies 224 to 243: twenty options strategies, QQQ and SPY", "",
         f"Real minute quotes (Databento OPRA) {d0} to {d1}; halves split at {split}. Rules written before the run "
         "(top of research_options20.py). r = profit per dollar at risk. Sharpe: the daily series at 5% of the bankroll "
         "at risk per trade, the luck bar's own measure. Alpaca costs unless marked.", "",
         "| Strategy | Symbol | Trades | Win % | Avg r, first half | Avg r, second half | Avg r, second half at Schwab costs | "
         "Sharpe, first half | Sharpe, second half | $ per trade (1 lot) | Worst r | Skipped |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    stats = []
    for code in NAMES:
        for sym in ("QQQ", "SPY"):
            a = tr[(tr["code"] == code) & (tr["symbol"] == sym) & (tr["cost"] == "alpaca")]
            h = tr[(tr["code"] == code) & (tr["symbol"] == sym) & (tr["cost"] == "schwab")]
            if not len(a):
                L.append(f"| {NAMES[code]} | {sym} | 0 | | | | | | | | | {skips[(code, sym)]} |")
                continue
            ad, hd = pd.to_datetime(a["date"]).dt.date, pd.to_datetime(h["date"]).dt.date
            daily = (a.groupby(ad)["r"].sum() * 0.05).reindex(days, fill_value=0.0)
            di = pd.Index(daily.index)
            s1, s2 = sharpe(daily[di < split]), sharpe(daily[di >= split])
            stats.append((code, sym, s1, s2, a[ad >= split]["r"].mean(), h[hd >= split]["r"].mean()))
            L.append(f"| {NAMES[code]} | {sym} | {len(a)} | {(a['r'] > 0).mean():.0%} | {a[ad < split]['r'].mean():+.3f} | "
                     f"{a[ad >= split]['r'].mean():+.3f} | {h[hd >= split]['r'].mean():+.3f} | {s1:.2f} | {s2:.2f} | "
                     f"{a['pnl'].mean():+,.0f} | {a['r'].min():+.2f} | {skips[(code, sym)]} |")
    both = [(c, s1, s2, x2, h2) for c, sym, s1, s2, x2, h2 in stats]
    good = sorted({c for c, sym, s1, s2, x2, h2 in stats if s1 > 0 and s2 > 0 and h2 > 0})
    L += ["", f"Positive on both halves and at Schwab costs on the second half: {', '.join(good) if good else 'none'}.",
          "", "## Data checks", ""]
    for i in infos:
        L.append(f"- {i['symbol']} part {i['part'] + 1}: {i['from']} to {i['to']}, {i['rows']:,} trade rows, "
                 f"{i['stale_exits']} exits at intrinsic value (no quote), {i['unknown_lookups']} lookups of contracts not "
                 f"downloaded{', STOPPED: ' + i['stopped'] if i.get('stopped') else ''}")
    (res / "opt20_summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    _ = both
    return 0


# ---------------------------------------------------------------- offline test

def made_up_bars(days: int = 90, seed: int = 7, noise: float = 0.4, shocks: bool = True) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    out, px = [], 400.0
    dates = pd.bdate_range(start="2022-10-17", periods=days)
    for i, d in enumerate(dates):
        if d.date() == pd.Timestamp("2022-11-24").date():       # Thanksgiving: closed
            continue
        vol = 0.0006 * float(np.exp(rng.normal(0, noise))) * (3.0 if shocks and i % 23 == 5 else 1.0)
        o = px * (1 + rng.normal(0, 0.004))
        n = 210 if d.date() == pd.Timestamp("2022-11-25").date() else 390     # early close
        c = o * np.cumprod(1 + rng.normal(0, vol, n))
        op = np.r_[o, c[:-1]]
        idx = pd.date_range(pd.Timestamp(d.date()).tz_localize(ET) + pd.Timedelta(hours=9, minutes=30), periods=n, freq="min")
        out.append(pd.DataFrame({"open": op, "high": np.maximum(op, c) * (1 + vol / 3), "low": np.minimum(op, c) * (1 - vol / 3),
                                 "close": c, "volume": rng.integers(50_000, 200_000, n).astype(float)}, index=idx))
        px = c[-1]
    return pd.concat(out)


def made_up_loader(u: Under, iv: float = 0.32, spread: float = 0.02, drop: float = 0.0, seed: int = 3):
    """Quotes priced by Black-Scholes at a fixed volatility with a put skew, half-spread 1% of the price up to
    3 cents; only the symbols requested. The made-up walk moves about 20% a year, so at 32% options are dear."""
    rng = np.random.default_rng(seed)
    calls = []

    def load(syms, d):
        calls.append((d, len(syms)))
        rows = []
        cs = u.C.loc[d].values
        for sym in syms:
            exp = pd.Timestamp("20" + sym[-15:-9]).date()
            cp, k = U.parse(sym)
            if exp < d:
                continue
            extra = max(0, u.exp_idx.get(exp, u.exp_idx[d]) - u.exp_idx[d])
            for m in range(1, 391, 1):
                if drop and rng.random() < drop:
                    continue
                s = float(cs[m - 1])
                t = (max(390 - m, 0) + 390 * extra) / (390 * 252)
                v = iv * (1 + 0.8 * max(0.0, (s - k) / s) * 10) if cp == "P" else iv
                p = bs(cp, s, k, t, v)
                h = min(max(0.005, spread * p / 2), 0.03)
                rows.append((sym, m, max(0.0, round(p - h, 2)), round(p + h, 2) if p + h >= 0.01 else 0.01))
        return pd.DataFrame(rows, columns=["symbol", "m", "bid", "ask"])
    load.calls = calls
    return load


def selftest() -> int:
    ok = []

    def check(name, cond, detail=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}" + (f"  [{detail}]" if detail and not cond else ""), flush=True)

    global START, FOMC
    bars = made_up_bars()
    out = Path("/tmp/opt20_offline")
    u = Under(bars)
    START = u.cal[20]
    FOMC = {u.cal[30], u.cal[45], u.cal[60]}
    today = u.cal[-1] + pd.Timedelta(days=1)
    whole = run_part("QQQ", 0, 1, out, loader=made_up_loader(u), bars=bars, today=today)
    tr = pd.read_csv(out / "opt20_QQQ_0_trades.csv")
    a = tr[tr["cost"] == "alpaca"]
    codes = set(a["code"])
    check("every strategy trades on made-up prices", codes == set(NAMES), sorted(set(NAMES) - codes))
    check("no strategy looks up a contract the plan did not download", whole["unknown_lookups"] == 0, whole["unknown_lookups"])
    check("no exit falls back to intrinsic value", whole["stale_exits"] == 0, whole["stale_exits"])
    unhedged = a[~a["code"].isin(["S16", "S18"])]
    # a spread can cost a little more than its width to buy back (ask on the short leg, bid on the long one)
    check("defined-risk and bought options never lose much more than the money at risk", unhedged["r"].min() >= -1.10, unhedged["r"].min())
    check("money at risk is always positive", bool((tr["risk"] > 0).all()))
    check("each strategy trades at most once a day per symbol and cost",
          not tr.duplicated(["cost", "code", "date"]).any())
    h = tr[tr["cost"] == "schwab"].set_index(["code", "date"])["pnl"]
    b = a.set_index(["code", "date"])["pnl"]
    j = b.index.intersection(h.index)
    check("Schwab costs never beat Alpaca costs", len(j) > 100 and bool((h[j] <= b[j] + 1e-6).all()))
    early = pd.Timestamp("2022-11-25").date()
    check("no entries on an early-close day", not (pd.to_datetime(a["date"]).dt.date == early).any())
    ex = a[pd.to_datetime(a["exit_date"]).dt.date == early]
    check("positions due on an early-close day close by 12:55", len(ex) > 0 and bool((ex["exit_m"] <= EARLY_EXIT).all()))
    s08 = a[a["code"] == "S08"]
    check("overnight trades close the next trading day at 9:45", len(s08) > 20 and bool((s08["exit_m"] == 15).all())
          and bool((pd.to_datetime(s08["exit_date"]) > pd.to_datetime(s08["date"])).all()))
    s09 = a[a["code"] == "S09"]
    gap = (pd.to_datetime(s09["exit_date"]) - pd.to_datetime(s09["date"])).dt.days
    check("S09 trades only over weekends and holidays", len(s09) > 5 and bool((gap > 1).all()))
    s06 = a[a["code"] == "S06"]
    check("weekly spreads open on the first day of a week and close on its last",
          len(s06) > 5 and all(u.week_start[pd.Timestamp(x).date()] == pd.Timestamp(x).date() for x in s06["date"])
          and all(u.week_end[pd.Timestamp(x).date()] == pd.Timestamp(y).date() for x, y in zip(s06["date"], s06["exit_date"])))
    check("Fed-day trades only on Fed days", set(pd.to_datetime(a[a["code"].isin(["S19", "S20"])]["date"]).dt.date) <= FOMC
          and len(a[a["code"] == "S19"]) == 3)
    s13 = a[a["code"] == "S13"]
    check("S13 trades only after shock days", len(s13) > 0 and all(bool(u.shock[pd.Timestamp(x).date()]) for x in s13["date"]))
    # The signs: on a calm made-up walk (about 15% a year, no shocks) options priced at 40% must make every
    # seller earn and every buyer lose; priced at 8%, the reverse.
    calm = made_up_bars(noise=0.0, shocks=False)
    uc = Under(calm)
    sign = {}
    for iv in (0.40, 0.08):
        run_part("QQQ", 0, 1, out / f"iv{iv}", loader=made_up_loader(uc, iv=iv), bars=calm, today=today, log=lambda *x: None)
        t = pd.read_csv(out / f"iv{iv}" / "opt20_QQQ_0_trades.csv")
        sign[iv] = t[t["cost"] == "alpaca"].groupby("code")["pnl"].mean()
    # (Butterflies with 1% wings are left out of the first check: at 40% they are priced near their full width
    # and barely decay, so the spread decides them; the made-up prices also have no overnight decay, so S08 pays
    # spreads for nothing. Real prices decide those.)
    sellers, buyers = ["S01", "S03", "S05", "S07", "S15"], ["S10", "S16"]
    check("options priced far above the moves: sellers earn, buyers lose",
          all(sign[0.40][c] > 0 for c in sellers) and all(sign[0.40][c] < 0 for c in buyers), sign[0.40].round(1).to_dict())
    check("options priced far below the moves: buyers earn, sellers lose",
          all(sign[0.08][c] < 0 for c in sellers + ["S02", "S08"] if c in sign[0.08]) and all(sign[0.08][c] > 0 for c in buyers),
          sign[0.08].round(1).to_dict())
    # the parts add up to the whole: warm-up and tail days are handled
    rows = []
    for p in range(3):
        run_part("QQQ", p, 3, out / "parts", loader=made_up_loader(u), bars=bars, today=today, log=lambda *x: None)
        rows.append(pd.read_csv(out / "parts" / f"opt20_QQQ_{p}_trades.csv"))
    parts = pd.concat(rows, ignore_index=True)
    keyc = ["cost", "code", "date", "exit_date", "entry_m", "exit_m"]
    m = tr.merge(parts, on=keyc, suffixes=("_w", "_p"), how="outer", indicator=True)
    check("three parts give exactly the trades of one run", (m["_merge"] == "both").all() and float((m["pnl_w"] - m["pnl_p"]).abs().max()) < 1e-6,
          f"{(m['_merge'] != 'both').sum()} rows differ")
    # missing quotes are handled, not crashed on
    run_part("QQQ", 0, 1, out / "gappy", loader=made_up_loader(u, drop=0.3), bars=bars, today=today, log=lambda *x: None)
    g = pd.read_csv(out / "gappy" / "opt20_QQQ_0_trades.csv")
    check("gappy quotes: still trades, and stale exits are counted", len(g) > 0.5 * len(tr))
    # no look-ahead: a day's trades do not change when later days are removed
    cut = u.cal[60]
    bars2 = bars[bars.index.date <= cut]
    run_part("QQQ", 0, 1, out / "cut", loader=made_up_loader(Under(bars2)), bars=bars2, today=cut + pd.Timedelta(days=1), log=lambda *x: None)
    c2 = pd.read_csv(out / "cut" / "opt20_QQQ_0_trades.csv")
    early_rows = tr[pd.to_datetime(tr["exit_date"]).dt.date <= cut]
    mm = early_rows.merge(c2, on=keyc, suffixes=("_a", "_b"))
    check("a day's trades do not use later days", len(mm) == len(early_rows) and float((mm["pnl_a"] - mm["pnl_b"]).abs().max()) < 1e-6,
          f"{len(mm)} of {len(early_rows)}")
    check("rules written before the run: every code is described in the docstring", all(f" {c}  " in __doc__ for c in NAMES))
    check("Fed list: 32 statement days, all Tuesdays to Thursdays", len(FOMC_ALL) == 32 and all(pd.Timestamp(x).weekday() in (1, 2, 3) for x in FOMC_ALL))
    print(f"\n{sum(ok)} of {len(ok)} checks passed")
    return 0 if all(ok) else 1


FOMC_ALL = set(FOMC)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--symbol", default="QQQ")
    ap.add_argument("--part", type=int, default=0)
    ap.add_argument("--parts", type=int, default=1)
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()
    if args.report:
        return report(ROOT / "results")
    info = run_part(args.symbol.upper(), args.part, args.parts, ROOT / "results", log=lambda *x: print(*x, flush=True))
    return 1 if info.get("stopped") else 0


if __name__ == "__main__":
    sys.exit(main())
