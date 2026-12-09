"""
Studies 249 to 318, "small moves", the first 70 of the 100 studies Kyle asked for on Dec 8, 2026 ("focus 100 new
studies and strategies on catching the small moves ... if there's a big move to be had, it wouldn't be ideal to
sell early"). Every rule below was written on 2026-12-08 before any of them ran. Each variant is one trial (412).
The other 30 (Studies 319 to 348) read the trade-by-trade tape and are written into their own file before they run.

WHY THESE. Every small-time-frame test on record (19 minute-entry rules on QQQ, 5-minute decisions on 60 funds,
the 15:55 jump, the TSLA band rule at real fills) traded with market orders decided on a finished minute bar.
A small move is about the size of that order's cost. So this batch tests the three things the record has never
tested: RESTING orders (limit orders that collect the bid-ask spread, stop orders that get in while the move is
happening), EXITS THAT TRAIL so a small move can turn into a big one, and OTHER TICKERS a minute ahead.

TICKERS. Only the seven whose real bid-ask spread was measured on Dec 8 (Study 246): QQQ, SPY, XLK, SMH, TSLA,
TQQQ, SQQQ. NVDA, AAPL, MSFT are read as signals only, never traded.

FILLS AND COSTS, the same for every study (bar j = the minute bar that closes j+1 minutes after 9:30):
  * Market order decided at the close of bar j: filled 27 seconds into the next minute, at
    0.55 x open + 0.45 x close of bar j+1. Cost: $0.0045 a share plus half the measured bid-ask spread
    (bp: QQQ 0.16, SPY 0.13, XLK 0.51, SMH 1.17, TSLA 0.94, TQQQ 0.78, SQQQ 1.11). Harsh: +1 bp (+3 bp TSLA).
  * Resting LIMIT order: filled only when a bar trades THROUGH the limit by at least one cent (harsh: by 1 bp,
    3 bp TSLA), at the limit price, never better. Cost: $0.0045 a share, no spread.
  * Resting STOP order: triggered when a bar's high or low reaches it; filled at the worse of the stop and the
    bar's open, one cent worse again, plus the market-order cost.
  * The bot's lag: an order priced at the close of bar j rests from bar j+2 (a full minute for its 20 to 27
    seconds). A protective stop attached to an entry rests from the entry bar and counts as hit in that bar
    whenever the bar's range reaches it.
  * Ties go against the trade: stop-loss before profit limit in the same bar; when both sides of a straddle
    trigger in one bar, the side that is losing more at the bar's close.
  * Size: one unit = the research size min(4, 2% / 14-day volatility) of the account. No new entries after
    15:30. Everything is closed at 15:55 by a market order filled at the first print after 15:55:00.
  * Half days (1 PM closes: July 3, December 24 and the day after Thanksgiving) are left out: their minute bars
    run on with after-hours prints that a resting order would seem to fill on. (Corrected on Dec 8 after the
    first pass and before any scoring: the test written first, an afternoon with under 5% of the morning's
    volume, caught 0 of SPY's and 1 of QQQ's 22 half days. All 412 tests were rerun; only the rerun is scored.)
  * sig = a normal 30-minute move (14-day daily volatility x sqrt(30/390)); s1 = a normal one-minute move
    (sig / sqrt(30)). "chand a" = a trailing stop a x sig behind the best price since entry.
  Survivors are not believed until a real-fill check on trade-by-trade prices (the lesson of Study 247).

A. THE LIVE RULE WITH RESTING ORDERS (the rule each seat runs today; QQQ with its pressure filter)
249-253  Resting entry, one study per seat (QQQ, SPY, XLK, SMH, TSLA). When the rule wants in at a decision,
         rest a limit k x s1 better than the decision price for N minutes; unfilled, either pay the market or
         skip the trade. Cancelled if the rule changes its mind. Exits as live. (k, N, then): (0, 5, market),
         (0, 15, skip), (0.5, 10, market), (0.5, 10, skip), (1, 5, market), (1, 15, skip). (6 each)
254-258  Resting exit, one study per seat. When the rule exits (VWAP cross or decision), rest a limit at the
         trigger bar's close or at VWAP for N = 1, 3, 5 minutes, then pay the market. A limit already through
         the market goes as a market order. (6 each)

B. RESTING ORDERS THAT CATCH THE WICK (fade a sudden move; one position at a time)
259-265  One study per ticker (QQQ, SPY, XLK, SMH, TSLA, TQQQ, SQQQ). From 10:00 to 15:30, every minute, a
         buy limit k x s1 below and a sell limit k x s1 above the close two bars back. Filled: a stop k x s1
         further out, and one of three exits: "half" = limit half way back, else market after 10 minutes;
         "5 min" = market after 5 minutes; "run" = only a trailing stop 2k x s1 behind the best price.
         k = 3, 5. (6 each)
266      The same only while the live rule's last half-hour decision was flat (a range): QQQ, SPY, TSLA,
         k = 3, exits half and run. (6)
267      Trend side only: buy wicks while the last decision was long, sell wicks while it was short; exit
         "run". QQQ, SPY, TSLA, k = 2, 3. (6)
268      The first half hour only (9:35 to 10:00): QQQ, SPY, TSLA, k = 5, 8, exit "half". (6)

C. A CORE POSITION WITH SMALL TRADES AROUND IT (Kyle's idea: take the small moves, keep the big one)
269-273  Trim and reload, one study per seat. The live rule's full position is the core. Rest a limit to sell
         half a x sig above the entry; "pull": then rest a limit to buy it back a/2 x sig lower, and repeat from
         there; "none": trim once. Everything leaves when the rule exits. a = 1, 2, 3. (6 each)
274-278  Add on dips, one study per seat. While the core is on, rest a limit to add half just above VWAP
         (VWAP x (1 + b x sig)), only when price comes down to it. "high": sell the add by limit at the best
         price since the core's entry, then re-arm; "core": hold it until the rule exits. b = 0.25, 0.5. (4 each)

D. THE FIRST HALF HOUR (the bot starts at 10:00; the day's biggest minutes come before)
279-283  Opening range with stop orders, one study per seat. Range = first n minutes. Buy stop one cent above
         it, sell stop one cent below, from two bars after the range to 10:30, one trade a day. Stop-loss at the
         other side of the range. Exit: chand 1.0, or a minute close through VWAP. n = 1, 3, 5. (6 each)
284-286  First pullback, QQQ, SPY, TSLA. If the first 5 minutes moved at least 0.5 x sig from the open, rest a
         limit to join the move after it gives back q of it (q = 0.382, 0.5, 0.618), until 10:00. Stop one cent
         beyond the first 5 minutes' far extreme. Exit: chand 1.0, or hold to 15:55. (6 each)
287-288  Gap pullback, QQQ and SPY (287), TSLA and SMH (288). Gap of at least half a 14-day daily std: rest a
         limit to join the gap after price gives back q of it (q = 0.25, 0.5), until 10:30. Stop one cent
         beyond the prior close. Exit: chand 1.0, or hold to 15:55. (8 each)

E. OTHER TICKERS A MINUTE AHEAD (market entries, 10:00 to 15:30; exits: hold h minutes, or chand 1.0)
289      SPY leads QQQ: z = (SPY's 3-minute return x beta - QQQ's) / (s1 x sqrt 3); buy QQQ above k, short below
         -k. beta = ratio of 14-day daily volatilities. k = 1.5, 2, 2.5 x exits (5 min, chand). (6)
290      NVDA, AAPL, MSFT lead QQQ: the same with the leaders' average 3-minute z-score minus QQQ's. (6)
291      SMH leads QQQ: as 289. (6)
292      QQQ leads TSLA, SMH, XLK: as 289 with QQQ as the leader, k = 2, x exits. (6)
293      Breadth thrust: at least c of QQQ, SPY, XLK, SMH, TSLA close at a new 30-minute high (low) in the same
         minute: go with it, one entry per 30 minutes. QQQ: c = 4, 5 x (30 min, chand); SPY: c = 4, 5, chand. (6)
294      No confirmation: QQQ closes at a new N-minute high while SMH and XLK do not: short QQQ (mirror for
         lows), one entry per 30 minutes. N = 30, 60 x (15 min, chand). (4)
295-298  A fitted reader: QQQ (295), SPY (296), TSLA (297), QQQ over 15 minutes (298). Least squares on the last
         one-minute returns (in s1 units) of the ticker and its peers (QQQ: SPY SMH XLK NVDA AAPL MSFT; SPY: QQQ
         SMH XLK NVDA AAPL MSFT; TSLA: QQQ SPY SMH NVDA), predicting the tradable return over the next h minutes
         (h = 5; 15 for 298). Refit every 20 days on the 60 days before; never sees its own day. Trade when the
         forecast beats c x the round-trip cost, c = 1, 2, 3 x exits (h minutes, chand). (6 each)

F. STOP ORDERS ON BREAKOUTS, TRAILED (get in while it breaks, not a minute after)
299-303  Channel, one study per seat. From 10:00 to 15:30: buy stop one cent above the highest high of the last
         N minutes, sell stop below the lowest low. Stop-loss a x sig, then chand a. Up to 4 entries a day.
         N = 15, 30, 60 x a = 0.5, 1.0. (6 each)
304      TQQQ and SQQQ, long only: buy stop above each one's own N-minute high, a = 1.0, N = 15, 30, 60. (6)
305      299 with the pressure filter on the resting order (buy stop only while the last 30 minutes' close
         location is above 0.5, sell stop only below): QQQ, SPY, TSLA, N = 30, a = 0.5, 1.0. (6)
306      Squeeze: the N = 30 stops rest only while that 30-minute range is under 1.0 x sig: QQQ, SPY, TSLA,
         a = 0.5, 1.0. (6)
307      The day's high and low so far in place of the channel, up to 2 entries: QQQ, SPY, TSLA, a = 0.5, 1.0. (6)
308      The first half hour's high and low (fixed), stops from 10:00, up to 2 entries: QQQ, SPY, TSLA,
         a = 0.5, 1.0. (6)

G. THE CLOCK (QQQ, SPY, TSLA; chand a with a = 0.5, 1.0 unless said)
309-312  Straddle a time: buy stop 0.25 x sig above and sell stop 0.25 x sig below the price two bars before
         10:00 (309), 11:30 (310), 14:00 (311), 15:00 (312), resting 10 minutes, one trade, stop-loss at the
         other stop. (6 each)
313      Lunch wicks: block B's rule from 12:00 to 13:30, k = 3, exits half and run. (6)
314      Late wicks: block B's rule from 15:00 to 15:30, k = 3, exits half and 5 min. (6)
315      Half-hour marks: the first minute after each mark from 10:00 to 15:00 sets a small range; stops one cent
         beyond it for 10 minutes; stop-loss at its other side. (6)
316      Lunch range: stops one cent beyond the 12:00 to 13:30 range, from 13:32 to 15:30, one trade, stop-loss
         a x sig. (6)
317      First VWAP touch on a trend morning: at 10:30, if price is 1 x sig or more from the open and on that
         side of VWAP, rest a limit 0.1 x sig beyond VWAP until 13:00; stop-loss a x sig; hold to 15:55. (6)
318      The same read at 14:00, resting until 15:30. (6)

  python research_small.py --group A1            # A1 A2 B1 B2 C1 C2 D1 D2 E1 E2 F1 F2 G1 G2 (on GitHub)
  python research_small.py --group A1 --csv-dir DIR    # offline, writes to /tmp/small_offline
  python research_small.py --selftest
  python research_small.py --prefetch            # download every ticker's minute bars into the cache
"""
from __future__ import annotations

import argparse
import math
import sys
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
import strategy as S
from research_batch2 import cl_win
from research_batch2 import load as load_min
from research_pairs import PER_SHARE
from research_zoo3 import lq

ROOT = Path(__file__).parent
SPREAD_BP = {"QQQ": 0.16, "SPY": 0.13, "XLK": 0.51, "SMH": 1.17, "TSLA": 0.94, "TQQQ": 0.78, "SQQQ": 1.11}
HARSH_BP = {"TSLA": 3.0}
SEATS = ["QQQ", "SPY", "XLK", "SMH", "TSLA"]
THREE = ["QQQ", "SPY", "TSLA"]
SIGNAL_ONLY = ["NVDA", "AAPL", "MSFT"]
ALL = SEATS + ["TQQQ", "SQQQ"] + SIGNAL_ONLY
FLATI, LASTD, NB = 384, 359, 390          # bar that closes at 15:55, bar that closes at 15:30, bars in a day
NAN = float("nan")


# ---------------------------------------------------------------- one day of one ticker, and the account

class Acct:
    """Profit per one share of a full-size position, marked from fill to fill."""
    __slots__ = ("pos", "pnl", "last", "n", "comm")

    def __init__(self, comm):
        self.pos, self.pnl, self.last, self.n, self.comm = 0.0, 0.0, 0.0, 0, comm

    def fill(self, dq, px, cost):
        if self.pos != 0.0:
            self.pnl += self.pos * (px - self.last)
        self.pnl -= abs(dq) * (self.comm + px * cost)
        self.pos += dq
        if abs(self.pos) < 1e-9:
            self.pos = 0.0
        self.last = px
        self.n += 1


class Cx:
    __slots__ = ("O", "H", "L", "C", "VW", "sig", "s1", "tick", "thr", "mk", "comm", "scale", "d")


def mats(X):
    if "np" not in X._extra:
        M = {k: getattr(X, a).values.astype(float) for k, a in (("O", "Om"), ("H", "H"), ("L", "L"), ("C", "C"), ("VW", "VW"))}
        for k, v in M.items():
            if np.isnan(v).any():
                M[k] = pd.DataFrame(v).ffill(axis=1).bfill(axis=1).values
        M["row"] = {d: i for i, d in enumerate(X.C.index)}
        X._extra["np"] = M
    return X._extra["np"]


def nprow(X, k, d):
    M = mats(X)
    return M[k][M["row"][d]]


def ctx(X, d, harsh: bool) -> Cx:
    M = mats(X)
    i = M["row"][d]
    cx = Cx()
    cx.O, cx.H, cx.L, cx.C, cx.VW = (M[k][i].tolist() for k in ("O", "H", "L", "C", "VW"))
    f = float(X.factor.get(d, 1.0)) if X.factor is not None else 1.0
    hb = HARSH_BP.get(X.sym, 1.0) / 1e4
    px = float(X.daily.at[d, "open"])
    cx.sig = float(X.s30[d])
    cx.s1 = cx.sig / math.sqrt(30)
    cx.tick = 0.01 * f
    cx.thr = max(cx.tick, px * hb) if harsh else cx.tick
    cx.mk = SPREAD_BP.get(X.sym, 1.0) / 1e4 + (hb if harsh else 0.0)
    cx.comm = PER_SHARE * f
    cx.scale = X.mult[d] / px
    cx.d = d
    return cx


def mkcx(O, H, L, C, VW=None, sig=0.003, tick=0.01, comm=0.0, mk=0.0, thr=None):
    """A day for the self-tests: lists padded to a full day with the last price."""
    cx = Cx()
    pad = lambda v: list(map(float, v)) + [float(v[-1])] * (NB - len(v))
    cx.O, cx.H, cx.L, cx.C = pad(O), pad(H), pad(L), pad(C)
    cx.VW = pad(VW if VW is not None else C)
    cx.sig, cx.s1, cx.tick, cx.comm, cx.mk, cx.scale, cx.d = sig, sig / math.sqrt(30), tick, comm, mk, 1.0, None
    cx.thr = tick if thr is None else thr
    return cx


def finish(a, cx):
    if a.pos:
        a.fill(-a.pos, cx.O[FLATI + 1], cx.mk)
    return a


def sgn(x):
    return (x > 0) - (x < 0)


def half_day(d) -> bool:
    """NYSE 1 PM closes: July 3, December 24 and the day after Thanksgiving, whenever they are trading days."""
    if (d.month, d.day) in ((7, 3), (12, 24)):
        return True
    if d.month == 11 and d.weekday() == 4:
        thu4 = 1 + (3 - date(d.year, 11, 1).weekday()) % 7 + 21
        return d.day == thu4 + 1
    return False


# ---------------------------------------------------------------- A: the live rule with resting orders

def sim_pos(cx, p):
    """Reference: the rule's own positions with market orders 27 seconds late."""
    a, O, C, mk, prev = Acct(cx.comm), cx.O, cx.C, cx.mk, 0.0
    for j in range(29, FLATI):
        t = p[j]
        if t != prev:
            a.fill(t - prev, 0.55 * O[j + 1] + 0.45 * C[j + 1], mk)
            prev = t
    return finish(a, cx)


def sim_pentry(cx, p, k, n, fallback):
    a, O, H, L, C = Acct(cx.comm), cx.O, cx.H, cx.L, cx.C
    mk, thr, s1 = cx.mk, cx.thr, cx.s1
    cur = ps = prev = 0
    pP, pa, pb = 0.0, 0, 0
    for j in range(29, FLATI):
        if ps and j >= pa and ((L[j] <= pP - thr) if ps > 0 else (H[j] >= pP + thr)):
            a.fill(ps, pP, 0.0)
            cur, ps = ps, 0
        b = sgn(p[j])
        if b != prev:
            if cur:
                a.fill(-cur, 0.55 * O[j + 1] + 0.45 * C[j + 1], mk)
                cur = 0
            ps = 0
            if b:
                ps, pP, pa, pb = b, C[j] * (1 - b * k * s1), j + 2, j + 1 + n
            prev = b
        elif ps and j >= pb:
            if fallback:
                a.fill(ps, 0.55 * O[j + 1] + 0.45 * C[j + 1], mk)
                cur = ps
            ps = 0
    return finish(a, cx)


def sim_pexit(cx, p, ref, n):
    a, O, H, L, C, VW = Acct(cx.comm), cx.O, cx.H, cx.L, cx.C, cx.VW
    mk, thr = cx.mk, cx.thr
    legs, prev = [], 0
    for j in range(29, FLATI):
        if legs:
            keep = []
            for lg in legs:
                dq, P, fa, fb = lg
                if j >= fa and ((H[j] >= P + thr) if dq < 0 else (L[j] <= P - thr)):
                    a.fill(dq, P, 0.0)
                elif j >= fb:
                    a.fill(dq, 0.55 * O[j + 1] + 0.45 * C[j + 1], mk)
                else:
                    keep.append(lg)
            legs = keep
        b = sgn(p[j])
        if b != prev:
            mf = 0.55 * O[j + 1] + 0.45 * C[j + 1]
            if prev:
                P = C[j] if ref == "close" else VW[j]
                if (P <= C[j]) if prev > 0 else (P >= C[j]):
                    if ref == "close":
                        legs.append((-prev, P, j + 2, j + 1 + n))
                    else:
                        a.fill(-prev, mf, mk)          # VWAP is already through the market: a market order
                else:
                    legs.append((-prev, P, j + 2, j + 1 + n))
            if b:
                a.fill(b, mf, mk)
            prev = b
    return finish(a, cx)


# ---------------------------------------------------------------- B: resting orders that catch the wick

def sim_wick(cx, k, ex, w0, w1, allow=None):
    a, O, H, L, C = Acct(cx.comm), cx.O, cx.H, cx.L, cx.C
    mk, thr, tick = cx.mk, cx.thr, cx.tick
    d1 = k * cx.s1
    side = resume = f = 0
    stop = tgt = h1 = h2 = 0.0
    for j in range(max(w0, 2), FLATI):
        if side == 0:
            if j > w1:
                break
            if j < resume:
                continue
            r = C[j - 2]
            Pb, Ps = r * (1 - d1), r * (1 + d1)
            hb = L[j] <= Pb - thr and (allow is None or allow[0][j - 2])
            hs = H[j] >= Ps + thr and (allow is None or allow[1][j - 2])
            if hb and hs:
                if (Pb - C[j]) >= (C[j] - Ps):
                    hs = False
                else:
                    hb = False
            if hb or hs:
                side = 1 if hb else -1
                E = Pb if hb else Ps
                a.fill(side, E, 0.0)
                f, stop, tgt, h1, h2 = j, E * (1 - side * d1), E * (1 + side * d1 / 2), E, E
                if (L[j] <= stop) if side > 0 else (H[j] >= stop):
                    a.fill(-side, stop - side * tick, mk)
                    side, resume = 0, j + 2
            continue
        st = stop
        if ex == "run":
            lv = h2 * (1 - side * 2 * d1)
            st = max(stop, lv) if side > 0 else min(stop, lv)
        if (L[j] <= st) if side > 0 else (H[j] >= st):
            a.fill(-side, (min(st, O[j]) - tick) if side > 0 else (max(st, O[j]) + tick), mk)
            side, resume = 0, j + 2
            continue
        if ex == "half":
            if (H[j] >= tgt + thr) if side > 0 else (L[j] <= tgt - thr):
                a.fill(-side, tgt, 0.0)
                side, resume = 0, j + 2
                continue
            if j >= f + 10:
                a.fill(-side, 0.55 * O[j + 1] + 0.45 * C[j + 1], mk)
                side, resume = 0, j + 2
                continue
        elif ex == "time5" and j >= f + 5:
            a.fill(-side, 0.55 * O[j + 1] + 0.45 * C[j + 1], mk)
            side, resume = 0, j + 2
            continue
        h2 = h1
        h1 = max(h1, H[j]) if side > 0 else min(h1, L[j])
    return finish(a, cx)


# ---------------------------------------------------------------- C: a core position with small trades around it

def sim_trim(cx, p, x, mode):
    a, O, H, L, C = Acct(cx.comm), cx.O, cx.H, cx.L, cx.C
    mk, thr, sig = cx.mk, cx.thr, cx.sig
    s = prev = st = live = 0
    P = 0.0
    for j in range(29, FLATI):
        if s and P > 0.0 and j >= live:
            if st == 0:
                if (H[j] >= P + thr) if s > 0 else (L[j] <= P - thr):
                    a.fill(-0.5 * s, P, 0.0)
                    st = 1
                    if mode == "pull":
                        P, live = P * (1 - s * x * sig / 2), j + 2
                    else:
                        P = 0.0
            elif (L[j] <= P - thr) if s > 0 else (H[j] >= P + thr):
                a.fill(0.5 * s, P, 0.0)
                st, P, live = 0, P * (1 + s * x * sig), j + 2
        b = sgn(p[j])
        if b != prev:
            mf = 0.55 * O[j + 1] + 0.45 * C[j + 1]
            if a.pos:
                a.fill(-a.pos, mf, mk)
            s, prev, st, P = b, b, 0, 0.0
            if b:
                a.fill(b, mf, mk)
                P, live = mf * (1 + b * x * sig), j + 2
    return finish(a, cx)


def sim_dip(cx, p, bb, mode):
    a, O, H, L, C, VW = Acct(cx.comm), cx.O, cx.H, cx.L, cx.C, cx.VW
    mk, thr, sig = cx.mk, cx.thr, cx.sig
    s = prev = st = live = tl = 0
    T = hi = 0.0
    for j in range(29, FLATI):
        if s:
            if st == 0:
                if j >= live:
                    Pd = VW[j - 2] * (1 + s * bb * sig)
                    if (C[j - 2] > Pd and L[j] <= Pd - thr) if s > 0 else (C[j - 2] < Pd and H[j] >= Pd + thr):
                        a.fill(0.5 * s, Pd, 0.0)
                        st = 1
                        if mode == "high":
                            T = hi if ((hi > Pd) if s > 0 else (hi < Pd)) else Pd * (1 + s * bb * sig)
                            tl = j + 1
            elif mode == "high" and j >= tl and ((H[j] >= T + thr) if s > 0 else (L[j] <= T - thr)):
                a.fill(-0.5 * s, T, 0.0)
                st, live = 0, j + 2
            hi = max(hi, H[j]) if s > 0 else min(hi, L[j])
        b = sgn(p[j])
        if b != prev:
            mf = 0.55 * O[j + 1] + 0.45 * C[j + 1]
            if a.pos:
                a.fill(-a.pos, mf, mk)
            s, prev, st = b, b, 0
            if b:
                a.fill(b, mf, mk)
                hi, live = mf, j + 2
    return finish(a, cx)


# ---------------------------------------------------------------- D, F, G: stop orders on a breakout, trailed

def sim_brk(cx, U, D, init, trail, max_tr=1, long_only=False):
    """U[j], D[j]: buy stop / sell stop resting in bar j (nan = none). init: ("other",) or ("sig", a).
    trail: ("chand", a) or ("vwap",)."""
    a, O, H, L, C, VW = Acct(cx.comm), cx.O, cx.H, cx.L, cx.C, cx.VW
    mk, tick, sig = cx.mk, cx.tick, cx.sig
    ta = trail[1] if trail[0] == "chand" else 0.0
    side = ntr = resume = 0
    stop = h1 = h2 = 0.0
    for j in range(1, FLATI):
        if side == 0:
            if ntr >= max_tr or j < resume or j > LASTD + 1:
                continue
            u, dn = U[j], D[j]
            hu = u == u and H[j] >= u
            hd = (not long_only) and dn == dn and L[j] <= dn
            if not (hu or hd):
                continue
            if hu and hd:
                if (max(u, O[j]) - C[j]) >= (C[j] - min(dn, O[j])):
                    hd = False
                else:
                    hu = False
            side = 1 if hu else -1
            E = (max(u, O[j]) + tick) if hu else (min(dn, O[j]) - tick)
            a.fill(side, E, mk)
            ntr += 1
            if init[0] == "other":
                o = dn if hu else u
                stop = o if o == o else E * (1 - side * sig)
            else:
                stop = E * (1 - side * init[1] * sig)
            if (stop >= E) if side > 0 else (stop <= E):
                stop = E * (1 - side * 0.25 * sig)
            h1 = h2 = E
            if (L[j] <= stop) if side > 0 else (H[j] >= stop):
                a.fill(-side, stop - side * tick, mk)
                side, resume = 0, j + 2
            continue
        st = stop
        if ta:
            lv = h2 * (1 - side * ta * sig)
            st = max(stop, lv) if side > 0 else min(stop, lv)
        if (L[j] <= st) if side > 0 else (H[j] >= st):
            a.fill(-side, (min(st, O[j]) - tick) if side > 0 else (max(st, O[j]) + tick), mk)
            side, resume = 0, j + 2
            continue
        if not ta and ((C[j] < VW[j]) if side > 0 else (C[j] > VW[j])):
            a.fill(-side, 0.55 * O[j + 1] + 0.45 * C[j + 1], mk)
            side, resume = 0, j + 2
            continue
        h2 = h1
        h1 = max(h1, H[j]) if side > 0 else min(h1, L[j])
    return finish(a, cx)


def sim_pull(cx, s, P, stop_px, stop_sig, ex):
    """One limit entry on side s at P[j] (nan = no order in bar j), a stop-loss, then ("eod",) or ("chand", a)."""
    a, O, H, L = Acct(cx.comm), cx.O, cx.H, cx.L
    mk, thr, tick, sig = cx.mk, cx.thr, cx.tick, cx.sig
    ta = ex[1] if ex[0] == "chand" else 0.0
    side, done = 0, False
    stop = h1 = h2 = 0.0
    for j in range(1, FLATI):
        if side == 0:
            if done or j > LASTD + 1:
                break
            p = P[j]
            if p != p or not ((L[j] <= p - thr) if s > 0 else (H[j] >= p + thr)):
                continue
            stop = stop_px if stop_px is not None else p * (1 - s * stop_sig * sig)
            if (stop >= p) if s > 0 else (stop <= p):
                continue
            a.fill(s, p, 0.0)
            side, done, h1, h2 = s, True, p, p
            if (L[j] <= stop) if s > 0 else (H[j] >= stop):
                a.fill(-s, stop - s * tick, mk)
                side = 0
            continue
        st = stop
        if ta:
            lv = h2 * (1 - side * ta * sig)
            st = max(stop, lv) if side > 0 else min(stop, lv)
        if (L[j] <= st) if side > 0 else (H[j] >= st):
            a.fill(-side, (min(st, O[j]) - tick) if side > 0 else (max(st, O[j]) + tick), mk)
            side = 0
            continue
        h2 = h1
        h1 = max(h1, H[j]) if side > 0 else min(h1, L[j])
    return finish(a, cx)


# ---------------------------------------------------------------- E: market entries on a signal

def sim_sig(cx, sg, ex, cool):
    """sg[j]: +1 / -1 / 0 at the close of bar j. ex: ("time", h) or ("chand", a)."""
    a, O, H, L, C = Acct(cx.comm), cx.O, cx.H, cx.L, cx.C
    mk, tick, sig = cx.mk, cx.tick, cx.sig
    tm = ex[1] if ex[0] == "time" else 0
    ta = ex[1] if ex[0] == "chand" else 0.0
    side, nxt, f = 0, 29, -9
    stop = h1 = h2 = 0.0
    for j in range(29, FLATI):
        if side:
            if tm:
                if j >= f + tm:
                    a.fill(-side, 0.55 * O[j + 1] + 0.45 * C[j + 1], mk)
                    side, nxt = 0, j + max(cool, 1)
            elif j >= f + 2:
                lv = h2 * (1 - side * ta * sig)
                st = max(stop, lv) if side > 0 else min(stop, lv)
                if (L[j] <= st) if side > 0 else (H[j] >= st):
                    a.fill(-side, (min(st, O[j]) - tick) if side > 0 else (max(st, O[j]) + tick), mk)
                    side, nxt = 0, j + max(cool, 1)
                else:
                    h2 = h1
                    h1 = max(h1, H[j]) if side > 0 else min(h1, L[j])
        if side == 0 and nxt <= j <= LASTD:
            g = sg[j]
            if g:
                E = 0.55 * O[j + 1] + 0.45 * C[j + 1]
                a.fill(g, E, mk)
                side, f, stop, h1, h2 = g, j, E * (1 - g * ta * sig), E, E
    return finish(a, cx)


# ---------------------------------------------------------------- running a trial over every day

class Env:
    def __init__(self, csv):
        self.csv, self.syms, self.base = csv, {}, {}

    def get(self, s):
        if s not in self.syms:
            X = load_min(s, self.csv)
            half = {d for d in X.days if half_day(d)}
            X.days = [d for d in X.days if d not in half]
            X.sd1 = {d: float(X.s30[d]) / math.sqrt(30) for d in X.days}
            print(f"{s}: {len(half)} half days left out", flush=True)
            self.syms[s] = X
            print(f"{s}: {len(X.days)} days, {X.days[0]} to {X.days[-1]}", flush=True)
        return self.syms[s]

    def live(self, s):
        """The seat's live rule, minute by minute (QQQ with its pressure filter)."""
        if s not in self.base:
            X = self.get(s)
            self.base[s] = {d: (lq(X, d) if s == "QQQ" else lq(X, d, filts=())).tolist() for d in X.days}
        return self.base[s]


def run_var(X, fn, days=None):
    """fn(cx) -> Acct. Returns (realistic daily returns, harsh daily returns, round trips a day)."""
    days = X.days if days is None else days
    out, nf = [], 0
    for harsh in (False, True):
        r = {}
        for d in days:
            cx = ctx(X, d, harsh)
            a = fn(cx)
            r[d] = a.pnl * cx.scale
            if not harsh:
                nf += a.n
        out.append(pd.Series(r))
    return out[0], out[1], nf / 2 / max(len(days), 1)


def raw_signal(X, d):
    """The live rule's last half-hour reading as of each bar (0 before 10:00)."""
    C, VW = nprow(X, "C", d), nprow(X, "VW", d)
    ub, lb, _ = X.bands[d]
    rs = np.zeros(NB)
    for m in range(30, 361, 30):
        rs[m - 1:] = S.decide(C[m - 1], ub[m - 1], lb[m - 1], VW[m - 1])
    return rs


def rmax(v, n, lag):
    return pd.Series(v).rolling(n).max().shift(lag).values


def rmin(v, n, lag):
    return pd.Series(v).rolling(n).min().shift(lag).values


def window(v, a, b):
    out = np.full(NB, np.nan)
    out[a:b + 1] = v[a:b + 1] if isinstance(v, np.ndarray) else v
    return out


# ---------------------------------------------------------------- the studies

def st_pentry(env, num, s):
    X, base, res = env.get(s), env.live(s), {}
    for k, n, fb in ((0, 5, True), (0, 15, False), (0.5, 10, True), (0.5, 10, False), (1, 5, True), (1, 15, False)):
        name = f"{num} {s} limit {k:g} s1 better, {n} min, then {'market' if fb else 'skip'}"
        res[name] = run_var(X, lambda cx: sim_pentry(cx, base[cx.d], k, n, fb))
    ref = {f"LIVE {s} at market, 27 s late (reference)": run_var(X, lambda cx: sim_pos(cx, base[cx.d]))}
    return res, ref


def st_pexit(env, num, s):
    X, base, res = env.get(s), env.live(s), {}
    for ref_ in ("close", "VWAP"):
        for n in (1, 3, 5):
            res[f"{num} {s} exit by limit at the {ref_}, {n} min"] = run_var(X, lambda cx: sim_pexit(cx, base[cx.d], ref_.lower() if ref_ == "close" else "vwap", n))
    return res, {}


EXN = {"half": "half back", "time5": "5 min", "run": "run"}


def st_wick(env, num, syms, ks, exs, w0=31, w1=360, regime=None):
    res = {}
    for s in syms:
        X = env.get(s)
        allow = None
        if regime:
            allow = {}
            for d in X.days:
                rs = raw_signal(X, d)
                late = np.arange(NB) >= 29
                if regime == "range":
                    ok = ((rs == 0) & late).tolist()
                    allow[d] = (ok, ok)
                else:
                    allow[d] = ((rs > 0).tolist(), (rs < 0).tolist())
        for k in ks:
            for ex in exs:
                name = f"{num} {s} wick {k:g} s1, exit {EXN[ex]}"
                res[name] = run_var(X, lambda cx: sim_wick(cx, k, ex, w0, w1, allow[cx.d] if allow else None))
    return res, {}


def st_trim(env, num, s):
    X, base, res = env.get(s), env.live(s), {}
    for x in (1, 2, 3):
        for mode in ("pull", "none"):
            name = f"{num} {s} trim half at {x} sig, " + ("reload half a step lower" if mode == "pull" else "once")
            res[name] = run_var(X, lambda cx: sim_trim(cx, base[cx.d], x, mode))
    return res, {}


def st_dip(env, num, s):
    X, base, res = env.get(s), env.live(s), {}
    for bb in (0.25, 0.5):
        for mode in ("high", "core"):
            name = f"{num} {s} add half {bb:g} sig above VWAP, " + ("sold at the high" if mode == "high" else "held with the core")
            res[name] = run_var(X, lambda cx: sim_dip(cx, base[cx.d], bb, mode))
    return res, {}


TRN = {("chand", 1.0): "chand 1.0", ("chand", 0.5): "chand 0.5", ("vwap",): "VWAP exit", ("eod",): "to 15:55"}


def lv_orb(X, d, n, tick):
    H, L = nprow(X, "H", d), nprow(X, "L", d)
    return window(H[:n].max() + tick, n + 1, 59), window(L[:n].min() - tick, n + 1, 59)


def st_orb(env, num, s):
    X, res = env.get(s), {}
    for n in (1, 3, 5):
        for tr in (("chand", 1.0), ("vwap",)):
            def fn(cx, n=n, tr=tr):
                U, D = lv_orb(X, cx.d, n, cx.tick)
                return sim_brk(cx, U.tolist(), D.tolist(), ("other",), tr)
            res[f"{num} {s} opening range {n} min, stop orders, {TRN[tr]}"] = run_var(X, fn)
    return res, {}


def st_firstpull(env, num, s):
    X, res = env.get(s), {}
    for q in (0.382, 0.5, 0.618):
        for ex in (("chand", 1.0), ("eod",)):
            def fn(cx, q=q, ex=ex):
                o, c5 = float(X.daily.at[cx.d, "open"]), cx.C[4]
                mv = c5 / o - 1
                if abs(mv) < 0.5 * cx.sig:
                    return Acct(cx.comm)
                sd = sgn(mv)
                stop = (min(cx.L[:5]) - cx.tick) if sd > 0 else (max(cx.H[:5]) + cx.tick)
                return sim_pull(cx, sd, window(c5 - q * (c5 - o), 6, 29).tolist(), stop, None, ex)
            res[f"{num} {s} first pullback {q:g}, {TRN[ex]}"] = run_var(X, fn)
    return res, {}


def st_gappull(env, num, syms):
    res = {}
    for s in syms:
        X = env.get(s)
        for q in (0.25, 0.5):
            for ex in (("chand", 1.0), ("eod",)):
                def fn(cx, X=X, q=q, ex=ex):
                    o, pc, sd_ = float(X.daily.at[cx.d, "open"]), float(X.daily.at[cx.d, "prev_close"]), float(X.sd[cx.d])
                    g = o / pc - 1
                    if not (abs(g) >= 0.5 * sd_):
                        return Acct(cx.comm)
                    sd = sgn(g)
                    return sim_pull(cx, sd, window(o - q * (o - pc), 1, 59).tolist(), pc - sd * cx.tick, None, ex)
                res[f"{num} {s} gap pullback {q:g}, {TRN[ex]}"] = run_var(X, fn)
    return res, {}


def lv_channel(X, d, n, tick):
    H, L = nprow(X, "H", d), nprow(X, "L", d)
    return window(rmax(H, n, 2) + tick, 31, 360), window(rmin(L, n, 2) - tick, 31, 360)


def st_channel(env, num, syms, ns, als, long_only=False, gate=None, level="channel", max_tr=4):
    res = {}
    for s in syms:
        X = env.get(s)
        cl = cl_win(X, 30) if gate == "pressure" else None
        for n in ns:
            for al in als:
                def fn(cx, X=X, n=n, al=al):
                    d = cx.d
                    if level == "channel":
                        U, D = lv_channel(X, d, n, cx.tick)
                    elif level == "day":
                        H, L = nprow(X, "H", d), nprow(X, "L", d)
                        U = window(pd.Series(H).cummax().shift(2).values + cx.tick, 31, 360)
                        D = window(pd.Series(L).cummin().shift(2).values - cx.tick, 31, 360)
                    else:                                   # the first half hour's range
                        H, L = nprow(X, "H", d), nprow(X, "L", d)
                        U, D = window(H[:30].max() + cx.tick, 31, 360), window(L[:30].min() - cx.tick, 31, 360)
                    if gate == "pressure":
                        c = np.r_[0.5, 0.5, cl.loc[d].values[:-2]]              # the reading two bars back
                        U, D = np.where(c > 0.5, U, np.nan), np.where(c < 0.5, D, np.nan)
                    elif gate == "squeeze":
                        C = np.r_[np.nan, np.nan, nprow(X, "C", d)[:-2]]
                        tight = (U - D) / C < 1.0 * cx.sig
                        U, D = np.where(tight, U, np.nan), np.where(tight, D, np.nan)
                    return sim_brk(cx, U.tolist(), D.tolist(), ("sig", al), ("chand", al), max_tr, long_only)
                tag = {"channel": f"{n}-min channel", "day": "day's high/low", "ib": "first half hour's range"}[level]
                extra = {"pressure": " + pressure", "squeeze": " in a squeeze", None: ""}[gate]
                res[f"{num} {s} {tag}{extra}, stop orders, chand {al:g}" + (", long only" if long_only else "")] = run_var(X, fn)
    return res, {}


def st_straddle(env, num, t0, label):
    res = {}
    for s in THREE:
        X = env.get(s)
        for al in (0.5, 1.0):
            def fn(cx, al=al):
                r = cx.C[t0 - 2]
                return sim_brk(cx, window(r * (1 + 0.25 * cx.sig), t0, t0 + 9).tolist(), window(r * (1 - 0.25 * cx.sig), t0, t0 + 9).tolist(), ("other",), ("chand", al))
            res[f"{num} {s} straddle {label}, chand {al:g}"] = run_var(X, fn)
    return res, {}


def st_marks(env, num):
    res = {}
    for s in THREE:
        X = env.get(s)
        for al in (0.5, 1.0):
            def fn(cx, al=al):
                U, D = np.full(NB, np.nan), np.full(NB, np.nan)
                for M in range(30, 331, 30):
                    U[M + 2:M + 12], D[M + 2:M + 12] = cx.H[M] + cx.tick, cx.L[M] - cx.tick
                return sim_brk(cx, U.tolist(), D.tolist(), ("other",), ("chand", al), 12)
            res[f"{num} {s} half-hour marks, chand {al:g}"] = run_var(X, fn)
    return res, {}


def st_lunchrange(env, num):
    res = {}
    for s in THREE:
        X = env.get(s)
        for al in (0.5, 1.0):
            def fn(cx, al=al):
                return sim_brk(cx, window(max(cx.H[150:240]) + cx.tick, 241, 360).tolist(), window(min(cx.L[150:240]) - cx.tick, 241, 360).tolist(), ("sig", al), ("chand", al))
            res[f"{num} {s} lunch range breakout, chand {al:g}"] = run_var(X, fn)
    return res, {}


def st_vwaptouch(env, num, jr, j1, label):
    res = {}
    for s in THREE:
        X = env.get(s)
        for al in (0.5, 1.0):
            def fn(cx, X=X, al=al):
                o, c, vw = float(X.daily.at[cx.d, "open"]), cx.C[jr], cx.VW[jr]
                mv = c / o - 1
                sd = sgn(mv)
                if abs(mv) < cx.sig or (c - vw) * sd <= 0:
                    return Acct(cx.comm)
                VW, C = np.array(cx.VW), np.array(cx.C)
                P = np.r_[np.nan, np.nan, VW[:-2] * (1 + sd * 0.1 * cx.sig)]
                ok = np.r_[False, False, (C[:-2] - VW[:-2] * (1 + sd * 0.1 * cx.sig)) * sd > 0]
                P = window(np.where(ok, P, np.nan), jr + 2, j1)
                return sim_pull(cx, sd, P.tolist(), None, al, ("eod",))
            res[f"{num} {s} first VWAP touch {label}, stop {al:g} sig"] = run_var(X, fn)
    return res, {}


EXS = {"5 min": ("time", 5), "15 min": ("time", 15), "30 min": ("time", 30), "chand": ("chand", 1.0)}


def ret_w(c, w):
    r = np.zeros(len(c))
    r[w:] = c[w:] / c[:-w] - 1
    return r


def common_days(own, others):
    rows = [mats(o)["row"] for o in others]
    return [d for d in own.days if all(d in r and d in o.sd1 for r, o in zip(rows, others))]


def st_catchup(env, num, own_s, lead_s, ks, w=3):
    """lead_s: one ticker, or a list averaged as z-scores."""
    own = env.get(own_s)
    leads = [env.get(x) for x in ([lead_s] if isinstance(lead_s, str) else lead_s)]
    days, res, sgs = common_days(own, leads), {}, {}
    for d in days:
        ro = ret_w(nprow(own, "C", d), w) / (own.sd1[d] * math.sqrt(w))
        if isinstance(lead_s, str):
            L0 = leads[0]
            z = ret_w(nprow(L0, "C", d), w) * (float(own.sd[d]) / float(L0.sd[d])) / (own.sd1[d] * math.sqrt(w)) - ro
        else:
            z = np.mean([ret_w(nprow(Lx, "C", d), w) / (Lx.sd1[d] * math.sqrt(w)) for Lx in leads], axis=0) - ro
        sgs[d] = z
    who = lead_s if isinstance(lead_s, str) else "megacaps"
    for k in ks:
        for en in ("5 min", "chand"):
            def fn(cx, k=k, en=en):
                z = sgs[cx.d]
                return sim_sig(cx, np.where(z > k, 1, np.where(z < -k, -1, 0)).tolist(), EXS[en], 5)
            res[f"{num} {own_s} catches up with {who}, z {k:g}, exit {en}"] = run_var(own, fn, days)
    return res, {}


def st_breadth(env, num):
    Xs = [env.get(s) for s in SEATS]
    res = {}
    for own_s, combos in (("QQQ", [(4, "30 min"), (4, "chand"), (5, "30 min"), (5, "chand")]), ("SPY", [(4, "chand"), (5, "chand")])):
        own = env.get(own_s)
        days, cnt = common_days(own, Xs), {}
        for d in days:
            up = dn = 0
            for Y in Xs:
                c = nprow(Y, "C", d)
                up = up + (c > rmax(c, 30, 1))
                dn = dn + (c < rmin(c, 30, 1))
            cnt[d] = (up, dn)
        for c_, en in combos:
            def fn(cx, c_=c_, en=en):
                up, dn = cnt[cx.d]
                return sim_sig(cx, np.where(up >= c_, 1, np.where(dn >= c_, -1, 0)).tolist(), EXS[en], 30)
            res[f"{num} {own_s} breadth thrust {c_} of 5, exit {en}"] = run_var(own, fn, days)
    return res, {}


def st_noconfirm(env, num):
    own, A, B = env.get("QQQ"), env.get("SMH"), env.get("XLK")
    days, res = common_days(own, [A, B]), {}
    for n in (30, 60):
        sg = {}
        for d in days:
            c, a_, b_ = nprow(own, "C", d), nprow(A, "C", d), nprow(B, "C", d)
            hi = (c > rmax(c, n, 1)) & ~(a_ > rmax(a_, n, 1)) & ~(b_ > rmax(b_, n, 1))
            lo = (c < rmin(c, n, 1)) & ~(a_ < rmin(a_, n, 1)) & ~(b_ < rmin(b_, n, 1))
            sg[d] = np.where(hi, -1, np.where(lo, 1, 0)).tolist()
        for en in ("15 min", "chand"):
            res[f"{num} QQQ fade a {n}-min extreme SMH and XLK do not confirm, exit {en}"] = run_var(own, lambda cx, sg=sg, en=en: sim_sig(cx, sg[cx.d], EXS[en], 30), days)
    return res, {}


def st_reader(env, num, own_s, peers, h):
    own = env.get(own_s)
    Ps = [env.get(p) for p in peers]
    days = common_days(own, Ps)
    feats, ys = {}, {}
    lo, hi = 29, LASTD - 0
    for d in days:
        cols = []
        for Y in [own] + Ps:
            c = nprow(Y, "C", d)
            r = np.zeros(NB)
            r[1:] = np.log(c[1:] / c[:-1])
            cols.append(r / Y.sd1[d])
        F = np.column_stack([np.ones(NB)] + cols)
        o, c = nprow(own, "O", d), nprow(own, "C", d)
        mf = np.full(NB, np.nan)
        mf[:-1] = 0.55 * o[1:] + 0.45 * c[1:]
        y = np.full(NB, np.nan)
        y[:NB - h] = mf[h:] / mf[:NB - h] - 1
        y[FLATI - h:] = np.nan                       # the trade must end before 15:55
        feats[d], ys[d] = F, y
    pred = {}
    for b0 in range(60, len(days), 20):
        tr = days[b0 - 60:b0]
        A = np.vstack([feats[d][lo:hi + 1] for d in tr])
        yv = np.concatenate([ys[d][lo:hi + 1] for d in tr])
        ok = np.isfinite(yv) & np.isfinite(A).all(axis=1)
        coef = np.linalg.lstsq(A[ok], yv[ok], rcond=None)[0] if ok.sum() > 500 else np.zeros(A.shape[1])
        for d in days[b0:b0 + 20]:
            pred[d] = np.nan_to_num(feats[d] @ coef)
    use = [d for d in days if d in pred]
    res = {}
    rt = {d: 2 * (SPREAD_BP[own_s] / 1e4 + PER_SHARE * (float(own.factor.get(d, 1.0)) if own.factor is not None else 1.0) / float(own.daily.at[d, "open"])) for d in use}
    for c_ in (1, 2, 3):
        for en, ex in ((f"{h} min", ("time", h)), ("chand", ("chand", 1.0))):
            def fn(cx, c_=c_, ex=ex):
                p, t = pred[cx.d], c_ * rt[cx.d]
                return sim_sig(cx, np.where(p > t, 1, np.where(p < -t, -1, 0)).tolist(), ex, h)
            res[f"{num} {own_s} fitted reader over {h} min, forecast above {c_} x cost, exit {en}"] = run_var(own, fn, use)
    return res, {}


def L(f, *a, **k):
    return lambda env, num: f(env, num, *a, **k)


STUDIES = {}
for i, s in enumerate(SEATS):
    STUDIES[249 + i] = L(st_pentry, s)
    STUDIES[254 + i] = L(st_pexit, s)
    STUDIES[269 + i] = L(st_trim, s)
    STUDIES[274 + i] = L(st_dip, s)
    STUDIES[279 + i] = L(st_orb, s)
    STUDIES[299 + i] = L(st_channel, [s], (15, 30, 60), (0.5, 1.0))
for i, s in enumerate(SEATS + ["TQQQ", "SQQQ"]):
    STUDIES[259 + i] = L(st_wick, [s], (3, 5), ("half", "time5", "run"))
STUDIES[266] = L(st_wick, THREE, (3,), ("half", "run"), regime="range")
STUDIES[267] = L(st_wick, THREE, (2, 3), ("run",), regime="trend")
STUDIES[268] = L(st_wick, THREE, (5, 8), ("half",), w0=6, w1=29)
for i, s in enumerate(THREE):
    STUDIES[284 + i] = L(st_firstpull, s)
STUDIES[287] = L(st_gappull, ["QQQ", "SPY"])
STUDIES[288] = L(st_gappull, ["TSLA", "SMH"])
STUDIES[289] = L(st_catchup, "QQQ", "SPY", (1.5, 2, 2.5))
STUDIES[290] = L(st_catchup, "QQQ", SIGNAL_ONLY, (1.5, 2, 2.5))
STUDIES[291] = L(st_catchup, "QQQ", "SMH", (1.5, 2, 2.5))


def st_followers(env, num):
    res = {}
    for s in ("TSLA", "SMH", "XLK"):
        res.update(st_catchup(env, num, s, "QQQ", (2,))[0])
    return res, {}


STUDIES[292] = st_followers
STUDIES[293] = st_breadth
STUDIES[294] = st_noconfirm
STUDIES[295] = L(st_reader, "QQQ", ["SPY", "SMH", "XLK", "NVDA", "AAPL", "MSFT"], 5)
STUDIES[296] = L(st_reader, "SPY", ["QQQ", "SMH", "XLK", "NVDA", "AAPL", "MSFT"], 5)
STUDIES[297] = L(st_reader, "TSLA", ["QQQ", "SPY", "SMH", "NVDA"], 5)
STUDIES[298] = L(st_reader, "QQQ", ["SPY", "SMH", "XLK", "NVDA", "AAPL", "MSFT"], 15)
STUDIES[304] = L(st_channel, ["TQQQ", "SQQQ"], (15, 30, 60), (1.0,), long_only=True)
STUDIES[305] = L(st_channel, THREE, (30,), (0.5, 1.0), gate="pressure")
STUDIES[306] = L(st_channel, THREE, (30,), (0.5, 1.0), gate="squeeze")
STUDIES[307] = L(st_channel, THREE, (0,), (0.5, 1.0), level="day", max_tr=2)
STUDIES[308] = L(st_channel, THREE, (0,), (0.5, 1.0), level="ib", max_tr=2)
STUDIES[309] = L(st_straddle, 30, "10:00")
STUDIES[310] = L(st_straddle, 120, "11:30")
STUDIES[311] = L(st_straddle, 270, "14:00")
STUDIES[312] = L(st_straddle, 330, "15:00")
STUDIES[313] = L(st_wick, THREE, (3,), ("half", "run"), w0=152, w1=240)
STUDIES[314] = L(st_wick, THREE, (3,), ("half", "time5"), w0=332, w1=360)
STUDIES[315] = st_marks
STUDIES[316] = st_lunchrange
STUDIES[317] = L(st_vwaptouch, 59, 209, "after 10:30")
STUDIES[318] = L(st_vwaptouch, 269, 360, "after 14:00")

EXPECT = {**{n: 6 for n in range(249, 319)}, **{n: 4 for n in range(274, 279)}, 287: 8, 288: 8, 294: 4}
GROUPS = {"A1": range(249, 254), "A2": range(254, 259), "B1": range(259, 264), "B2": range(264, 269), "C1": range(269, 274),
          "C2": range(274, 279), "D1": range(279, 284), "D2": range(284, 289), "E1": range(289, 295), "E2": range(295, 299),
          "F1": range(299, 304), "F2": range(304, 309), "G1": range(309, 314), "G2": range(314, 319)}
assert sorted(STUDIES) == list(range(249, 319)) and sum(EXPECT.values()) == 412


# ---------------------------------------------------------------- report

def sharpe(r):
    r = r.dropna()
    return float(r.mean() / r.std() * np.sqrt(252)) if len(r) > 20 and r.std() > 1e-12 else float("nan")


def halves(r):
    r = r.copy()
    r.index = pd.Index(r.index)
    return R.split(r.dropna())


def write(group, res, refs, out):
    cols = {}
    Lr = [f"# Small moves, group {group}: {len(res)} tests", "",
          f"Rules fixed before the run (top of research_small.py). Split at {R.UNSEEN_FROM}. Fills: market orders 27 seconds late and "
          "paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than "
          "the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only "
          "when traded through by that much.", "",
          "| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |", "|---|---|---|---|---|"]
    for name, (real, harsh, turn) in list(refs.items()) + list(res.items()):
        a, u = halves(real)
        h = halves(harsh)[1]
        Lr.append(f"| {name} | {turn:.2f} | {sharpe(a):.2f} | {sharpe(u):.2f} | {sharpe(h):.2f} |")
        if name in res:
            cols[f"{name} (real)"], cols[f"{name} (harsh)"] = real, harsh
        else:
            cols[f"{name} [ref]"], cols[f"{name} [ref harsh]"] = real, harsh
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(cols).sort_index().to_csv(out / f"small_{group}_daily_returns.csv")
    (out / f"small_{group}_summary.md").write_text("\n".join(Lr) + "\n")


# ---------------------------------------------------------------- self-test on made-up prices

def selftest():
    ok = []

    def check(name, cond):
        ok.append(bool(cond))
        print(("ok   " if cond else "FAIL ") + name)

    near = lambda x, y, t=1e-9: abs(x - y) < t
    flat = [100.0] * 60
    # Acct
    a = Acct(0.01)
    a.fill(1, 100, 0.0)
    a.fill(-1, 101, 0.001)
    check("account: a 1.00 gain less two commissions and one 10 bp cost", near(a.pnl, 1.0 - 0.02 - 0.101))
    # wick: price falls through the buy limit and recovers; exit by the half-back limit
    C = flat[:]
    L_ = flat[:]
    H_ = flat[:]
    sig = 0.003
    s1 = sig / math.sqrt(30)
    Pb = 100 * (1 - 3 * s1)
    L_[40] = Pb - 0.05
    C[40] = Pb + 0.01
    H_[42] = 100.5
    cx = mkcx(flat, H_, L_, C, sig=sig)
    a = sim_wick(cx, 3, "half", 31, 360)
    check("wick: filled at the limit and sold half way back", a.n == 2 and near(a.pnl, Pb * (1 + 1.5 * s1) - Pb))
    L2 = flat[:]
    L2[40] = Pb - 0.005                                  # touches but does not trade through by a cent
    check("wick: a touch without a trade-through is no fill", sim_wick(mkcx(flat, flat, L2, flat, sig=sig), 3, "half", 31, 360).n == 0)
    L3 = flat[:]
    L3[40] = Pb * (1 - 3 * s1) - 0.02                    # falls through the stop in the entry bar
    a = sim_wick(mkcx(flat, flat, L3, flat, sig=sig), 3, "half", 31, 360)
    check("wick: the stop in the entry bar is taken", a.n == 2 and near(a.pnl, -(Pb * 3 * s1) - 0.01))
    a = sim_wick(mkcx(flat, flat, L_, C, sig=sig), 3, "time5", 31, 360)
    check("wick: the 5-minute exit pays the market 27 s into minute 46", a.n == 2 and near(a.pnl, 100.0 - Pb))
    # resting entry for the live rule
    p = [0.0] * NB
    for j in range(59, 200):
        p[j] = 1.0
    C = flat + [100.0] * 200
    Lw = C[:]
    Lw[62] = 99.9
    cx = mkcx(C, C, Lw, C, sig=sig)
    a = sim_pentry(cx, p, 0, 5, True)
    check("resting entry: bought at the decision price when it trades through", a.n == 2 and near(a.pnl, 0.0))
    a = sim_pentry(mkcx(C, C, C, C, sig=sig), p, 0, 5, False)
    check("resting entry: no trade-through and 'skip' means no trade", a.n == 0)
    a = sim_pentry(mkcx(C, C, C, C, sig=sig, mk=0.001), p, 0, 5, True)
    check("resting entry: unfilled, pays the market after 5 minutes", a.n == 2 and near(a.pnl, -0.2))
    Lx = C[:]
    Lx[60] = 99.0                                        # trades through one bar after the decision: not resting yet
    check("resting entry: an order is not live in the bar after the decision", sim_pentry(mkcx(C, C, Lx, C, sig=sig), p, 0, 5, False).n == 0)
    # resting exit
    Hh = C[:]
    Hh[202] = 100.2
    a = sim_pexit(mkcx(C, Hh, C, C, sig=sig, mk=0.001), p, "close", 3)
    check("resting exit: sold by limit, one market cost only", a.n == 2 and near(a.pnl, -0.1))
    a = sim_pexit(mkcx(C, C, C, C, sig=sig, mk=0.001), p, "close", 3)
    check("resting exit: unfilled limit ends as a market order", a.n == 2 and near(a.pnl, -0.2))
    # trim and reload
    up = [100.0] * 60 + [100.0 + 0.02 * i for i in range(140)] + [102.8] * 190
    cx = mkcx(up, [x + 0.01 for x in up], [x - 0.01 for x in up], up, sig=sig)
    a = sim_trim(cx, p, 1, "none")
    E = 0.55 * up[60] + 0.45 * up[60]
    T = E * (1 + sig)
    ex = 0.55 * up[200] + 0.45 * up[200]
    check("trim: half sold one sig up, the rest with the rule", a.n == 3 and near(a.pnl, 0.5 * (T - E) + 0.5 * (ex - E), 1e-6))
    # add on a dip to VWAP, sold back at the high
    Cd = [100.0] * 60 + [101.0] * 330
    Ld, Hd = Cd[:], Cd[:]
    Ld[80], Hd[90] = 100.10, 101.05
    for mode, nfill in (("high", 4), ("core", 3)):
        a = sim_dip(mkcx(Cd, Hd, Ld, Cd, VW=[100.0] * NB, sig=sig), p, 0.5, mode)
        check(f"dip: half added just above VWAP, {'sold at the high' if mode == 'high' else 'held with the core'}", a.n == nfill and near(a.pnl, 0.5 * (101.0 - 100.15), 1e-9))
    # a straddle whose two stops both trigger in one bar takes the side that is losing more at the close
    Os, Hs, Ls, Cs2 = [100.0] * 60, [100.0] * 60, [100.0] * 60, [100.0] * 60
    Hs[40], Ls[40], Cs2[40] = 100.5, 99.5, 99.8
    a = sim_brk(mkcx(Os, Hs, Ls, Cs2, sig=sig), window(100.3, 40, 49).tolist(), window(99.7, 40, 49).tolist(), ("other",), ("chand", 1.0))
    check("straddle: both stops hit in one bar, the losing side is taken and stopped", a.n == 2 and near(a.pnl, -(100.31 - 99.69)))
    # breakout by stop order, trailed
    C = [100.0] * 40 + [100.0 + 0.05 * i for i in range(60)] + [103.0 - 0.1 * i for i in range(40)] + [99.0] * 250
    H_ = [x + 0.02 for x in C]
    L_ = [x - 0.02 for x in C]
    O_ = [C[0]] + C[:-1]
    cx = mkcx(O_, H_, L_, C, sig=sig)
    U, D = lv_channel_test(H_, L_, 15, 0.01)
    a = sim_brk(cx, U, D, ("sig", 1.0), ("chand", 1.0), 1)
    check("breakout: bought on the stop, sold by the trailing stop, a gain", a.n == 2 and a.pnl > 1.5)
    a2 = sim_brk(mkcx(O_, H_, L_, C, sig=sig, mk=0.001), U, D, ("sig", 1.0), ("chand", 1.0), 1)
    check("breakout: costs lower the result", a2.pnl < a.pnl)
    # limit entry on a pullback with a stop
    P = window(99.5, 10, 50).tolist()
    Lp = [100.0] * 20 + [99.4] + [100.0] * 30
    a = sim_pull(mkcx(flat, flat, Lp, flat, sig=sig), 1, P, 99.0, None, ("eod",))
    check("pullback: bought at the limit, held to 15:55", a.n == 2 and near(a.pnl, 0.5))
    Lp2 = [100.0] * 20 + [98.9] + [100.0] * 30
    a = sim_pull(mkcx(flat, flat, Lp2, flat, sig=sig), 1, P, 99.0, None, ("eod",))
    check("pullback: the stop in the entry bar is taken", a.n == 2 and near(a.pnl, -0.5 - 0.01))
    # signal entries
    sg = [0] * NB
    sg[100] = 1
    Cs = [100.0] * 101 + [101.0] * 289
    a = sim_sig(mkcx([100.0] * 102 + [101.0] * 288, Cs, Cs, Cs, sig=sig), sg, ("time", 5), 5)
    check("signal: in 27 s after the signal bar, out 5 minutes later", a.n == 2 and near(a.pnl, 101.0 - (0.55 * 100 + 0.45 * 101)))
    D_ = date
    check("half days: July 3, Dec 24 and the day after Thanksgiving, nothing else",
          all(half_day(x) for x in (D_(2024, 7, 3), D_(2024, 12, 24), D_(2025, 11, 28), D_(2026, 11, 27), D_(2018, 11, 23), D_(2022, 11, 25)))
          and not any(half_day(x) for x in (D_(2024, 11, 28), D_(2025, 12, 26), D_(2024, 7, 5), D_(2025, 11, 21), D_(2026, 12, 8))))
    check("every study has its number and its trial count", sorted(STUDIES) == list(range(249, 319)) and sum(EXPECT.values()) == 412)
    print(f"{sum(ok)} of {len(ok)} checks passed")
    return all(ok)


def lv_channel_test(H, L, n, tick):
    H, L = np.array(H + [H[-1]] * (NB - len(H))), np.array(L + [L[-1]] * (NB - len(L)))
    return window(rmax(H, n, 2) + tick, 31, 360).tolist(), window(rmin(L, n, 2) - tick, 31, 360).tolist()


def made_up(dirname, days=140):
    """Minute bars for every ticker, for the offline run."""
    from research_options20 import made_up_bars
    out = Path(dirname)
    out.mkdir(parents=True, exist_ok=True)
    for i, s in enumerate(ALL):
        b = made_up_bars(days=days, seed=11 + i)
        b.index.name = "timestamp"
        b.to_csv(out / f"{s}.csv")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--group", choices=list(GROUPS))
    ap.add_argument("--csv-dir")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--prefetch", action="store_true")
    ap.add_argument("--made-up", help="write made-up minute bars for the offline run into this folder")
    args = ap.parse_args()
    if args.selftest:
        sys.exit(0 if selftest() else 1)
    if args.made_up:
        print(made_up(args.made_up))
        return
    env = Env(args.csv_dir)
    if args.prefetch:
        from research_pairs import bars
        for s in ALL:
            b = bars(s, None)
            print(f"{s}: {len(b):,} minute bars, {b.index[0].date()} to {b.index[-1].date()}", flush=True)
        return
    out = Path("/tmp/small_offline") if args.csv_dir else ROOT / "results"
    res, refs = {}, {}
    for num in GROUPS[args.group]:
        r, f = STUDIES[num](env, num)
        if len(r) != EXPECT[num]:
            raise SystemExit(f"Study {num}: {len(r)} trials, {EXPECT[num]} registered")
        res.update(r)
        refs.update(f)
        print(f"study {num}: {len(r)} trials done", flush=True)
    write(args.group, res, refs, out)
    print(f"{len(res)} tests written", flush=True)


if __name__ == "__main__":
    main()
