"""
Studies 319 to 348, "who is buying and selling inside the minute": the last 30 of the 100 studies on catching small
moves that Kyle asked for on Dec 8, 2026. Every rule below was written on Dec 9, 2026, while the tape was still
downloading and before any of them ran. Each variant is one trial (176).

WHY THESE. The first 70 (Studies 249 to 318) read minute bars and lost. A minute bar shows where the price went.
It does not show who pushed it. The one reading of minute data that has worked here, the pressure filter, is a
bar-based guess at that. These 30 read it directly from QQQ's trade-by-trade tape (research_tape.py: 5-second
buckets of shares signed by the tick rule, in total and for large prints, odd lots, sweeps, retail-marked
off-exchange prints, and IEX alone).

FLOW. For a source and a window ending at a minute's close: (buy shares - sell shares) / (buy + sell), from -1
(all selling) to +1 (all buying). Sources: lit = every on-exchange print; big = prints of 1,000 shares and more;
sweep = intermarket sweeps; odd = prints under 100 shares; retail = off-exchange prints with a sub-penny price;
iex = prints on IEX alone, the one exchange the bot sees in real time on the free plan.
WHAT A WINNER WOULD COST. The bot gets the full tape only 15 minutes late. A rule that wins on lit, big, sweep,
odd or retail flow needs the $99 a month real-time plan to run; a rule that wins on iex flow does not.

FILLS AND COSTS, the same for every study:
  * A market order decided at a minute's close fills at the last on-exchange print before 30 seconds after it,
    read from the tape itself. The 15:55 close-out fills at the last print before 15:55:05.
  * Cost: $0.0045 a share plus half the measured bid-ask spread (0.16 bp). Harsh: 1 bp more.
  * Studies 346 to 348 act inside the minute and name their own delay: 25 seconds (the bot as built) or
    5 seconds (a bot rebuilt to listen to a live feed), each its own trial.
  * QQQ only. Size, sig, s1, the 10:00 to 15:30 entry window and the 15:55 close-out as in Studies 249 to 318.
    Half days are left out by the calendar. Days = every day the tape was read (newest first, back to July 2020
    if the night allowed) that the minute bars also have.
  * "The live rule" = QQQ's rule today: band and VWAP at half-hour decisions, the pressure filter, the minute
    VWAP exit. A variant of it is judged against it at the same fills, on the older half first.

A. FLOW AS THE LIVE RULE'S ENTRY FILTER (an entry is taken only if the flow is on its side)
319  Lit flow over the last 15, 30 or 60 minutes, in place of the pressure filter or together with it. (6)
320  Big-print flow, the same. (6)
321  Sweep flow, the same. (6)
322  Odd-lot flow over 15, 30, 60 minutes in place of the pressure filter: with the flow, or against it. (6)
323  Retail flow, the same as 322. (6)
324  IEX flow, the same as 319. (6)
325  Agreement over 30 minutes: lit, big and sweep all on the entry's side, or at least two of them; in place of
     the pressure filter or with it. (4)
326  Lit flow over 30 minutes beyond 0.02, 0.05 or 0.10 on the entry's side; in place or with. (6)
331  The day's first half hour of flow (9:30 to 10:00) must be on the entry's side by more than 0 or 0.02:
     lit, big, sweep; with the pressure filter. (6)
332  The flow since the open must be on the entry's side: lit, big, sweep; in place or with. (6)

B. FLOW AS THE LIVE RULE'S EXIT OR SIZE
327  Also sell when the lit flow over the last 5 or 15 minutes is against the position by more than 0.1, 0.2, 0.3. (6)
328  Also sell when big-print flow over 15 minutes, sweep flow over 5 minutes, or either, is against by more
     than 0.2 or 0.4. (6)
329  Do not sell early: a VWAP cross sells only if the lit flow over 15 or 30 minutes is no longer on the
     position's side by more than 0, 0.05 or 0.10. (6)
330  Size by flow: full size when lit or big flow over 15, 30 or 60 minutes is on the entry's side, half when not. (6)

C. FLOW ON ITS OWN (market entries from 10:00 to 15:30 unless said; one position at a time; after an exit the next
   entry waits 15 minutes, 5 after a burst, and the length of the hold in 338, 343 and 344)
333  Flow momentum: lit flow over 5 minutes beyond x (0.1, 0.2, 0.3) with the 30-minute flow on the same side.
     Exit when the 15-minute flow turns against, or on a minute close through VWAP. Next entry 15 minutes on. (6)
334  Sweep burst: a minute whose sweep shares are k times (3, 5) the day's average minute so far and more than
     0.5 one-sided: go with it for 5 minutes, 30 minutes, or until a close through VWAP. (6)
335  Big-print burst: the same with prints of 1,000 shares and more. (6)
336  Absorption: lit flow over 15 minutes beyond x (0.05, 0.1, 0.2) one way while price has not gone that way in
     those 15 minutes: trade against the flow. Out after 15 minutes or on a close through VWAP. (6)
337  Exhaustion: a close at a new 30-minute high while the 5-minute lit flow is under -x (0, 0.1, 0.2): short it
     (mirror for lows). Out after 15 or 30 minutes. (6)
338  Retail flow over 30 minutes beyond x (0.1, 0.2, 0.3): with it, or against it, for 30 minutes. (6)
339  Opening flow: at 9:45, lit flow since the open beyond x (0, 0.02, 0.05): go with it to 15:55, or until a
     close through VWAP. (6)
340  Lunch flow: at 13:00, lit flow since 12:00, the same. (6)
341  Late flow: at 15:00, lit or big flow since 14:30 beyond x (0, 0.02, 0.05): go with it to 15:55. (6)
342  Flow at VWAP: price within 0.1 x sig of VWAP and the 15-minute lit flow beyond x (0.05, 0.1, 0.2): go with
     the flow for 30 minutes, or until the 15-minute flow turns. (6)
343  One-minute flow: a minute with lit flow beyond x (0.3, 0.5) and twice the day's average minute's shares:
     go with it for 1, 3 or 5 minutes. (6)
344  A fitted reader: least squares on the six flows over 1, 5, 15 and 30 minutes and the last 1- and 5-minute
     returns, predicting the tradable return over the next h minutes (5, 15). Refit every 20 days on the 120
     days before; never sees its own day. Trade when the forecast beats c x the round-trip cost (1, 2, 3). (6)
345  The fitted reader over 30 minutes as the live rule's entry filter: forecast on the entry's side, or beyond
     the round-trip cost; in place of the pressure filter or with it. (4)

D. INSIDE THE MINUTE (5-second steps; delay 5 or 25 seconds from the trigger to the fill)
346  The live rule's entries on a small pullback: after the decision wait up to 30, 60 or 120 seconds for the
     first 5-second step that closes against the entry, then send; else send at the end of the wait. (6)
347  A 15-second burst: lit flow over 15 seconds beyond 0.6 on three times the day's average 15 seconds of shares:
     go with it for 30, 60 or 180 seconds. (6)
348  The live rule's exits on a small bounce: after an exit signal wait up to 30, 60 or 120 seconds for the first
     5-second step in the position's favor, then send; else at the end of the wait. (6)

  python research_flow.py --all                    # on GitHub, after the tape is read
  python research_flow.py --offline DIR            # made-up bars and tape, writes to /tmp/flow_offline
  python research_flow.py --selftest
"""
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
import research_small as RS
import research_tape as TP
from research_batch import f_press
from research_pairs import PER_SHARE
from research_zoo3 import lq

ROOT = Path(__file__).parent
SYM = "QQQ"
FLATI, LASTD, NB = RS.FLATI, RS.LASTD, RS.NB
NBK, PER = TP.NBUCK, 12                       # 5-second buckets in a day, and in a minute
MK, HB = RS.SPREAD_BP[SYM] / 1e4, 1.0 / 1e4
SRC = {"lit": ("buy", "sell"), "big": ("bigbuy", "bigsell"), "sweep": ("swpbuy", "swpsell"), "odd": ("oddbuy", "oddsell"),
       "retail": ("rbuy", "rsell"), "iex": ("iexbuy", "iexsell")}
E_BAR = np.arange(1, NB + 1) * PER            # the bucket where each minute bar ends


# ---------------------------------------------------------------- one day: minute bars plus the tape

class Dy:
    __slots__ = ("d", "C", "VW", "sig", "s1", "comm", "scale", "px5", "F", "close_px", "PB", "PS", "PV", "cache", "shares")


def make_day(d, C, VW, sig, comm, scale, A) -> Dy:
    """A: the day's tape buckets (4,680 x 20)."""
    dy = Dy()
    dy.d, dy.C, dy.VW, dy.sig, dy.s1, dy.comm, dy.scale = d, list(map(float, C)), list(map(float, VW)), float(sig), float(sig) / math.sqrt(30), comm, scale
    last = pd.Series(A[:, TP.K["last"]]).ffill().bfill().values
    dy.px5 = last.tolist()
    dy.F = [dy.px5[PER * (j + 1) + 5] for j in range(NB - 1)]
    dy.close_px = dy.px5[PER * (FLATI + 1)]
    dy.PB, dy.PS = {}, {}
    for s, (b, a) in SRC.items():
        dy.PB[s] = np.r_[0.0, np.cumsum(A[:, TP.K[b]])]
        dy.PS[s] = np.r_[0.0, np.cumsum(A[:, TP.K[a]])]
    dy.PV = np.r_[0.0, np.cumsum(A[:, TP.K["vol"]])]
    dy.shares = float(A[:, TP.K["vol"]].sum() + A[:, TP.K["trfvol"]].sum())
    dy.cache = {}
    return dy


def imb_at(dy: Dy, src: str, j: int, w: int) -> float:
    """Flow of `src` over the w minutes that end with bar j."""
    e = PER * (j + 1)
    s = max(0, e - PER * w)
    b, a = dy.PB[src][e] - dy.PB[src][s], dy.PS[src][e] - dy.PS[src][s]
    return float((b - a) / (b + a)) if b + a > 0 else 0.0


def imb_arr(dy: Dy, src: str, w: int) -> np.ndarray:
    """The same for every bar of the day. w = 0 means since the open."""
    key = (src, w)
    if key not in dy.cache:
        s = np.maximum(E_BAR - PER * w, 0) if w else np.zeros(NB, int)
        b, a = dy.PB[src][E_BAR] - dy.PB[src][s], dy.PS[src][E_BAR] - dy.PS[src][s]
        t = b + a
        dy.cache[key] = np.where(t > 0, (b - a) / np.where(t > 0, t, 1.0), 0.0)
    return dy.cache[key]


def bar_shares(dy: Dy, src: str | None) -> np.ndarray:
    """Shares a minute: every on-exchange print (src None), or a source's signed shares."""
    key = ("shares", src)
    if key not in dy.cache:
        P = dy.PV if src is None else dy.PB[src] + dy.PS[src]
        dy.cache[key] = P[E_BAR] - P[E_BAR - PER]
    return dy.cache[key]


def avg_so_far(v: np.ndarray) -> np.ndarray:
    """The average of the minutes before each minute (nan for the first)."""
    c = np.r_[0.0, np.cumsum(v)[:-1]]
    n = np.arange(len(v))
    return np.where(n > 0, c / np.maximum(n, 1), np.nan)


def score(dy: Dy, fills: list) -> tuple:
    """Day return at realistic and at harsh costs from a list of (shares in units of the full size, price)."""
    if not fills:
        return 0.0, 0.0
    cash = cost = costh = pos = 0.0
    for dq, px in fills:
        cash -= dq * px
        pos += dq
        c = abs(dq) * (dy.comm + px * MK)
        cost += c
        costh += c + abs(dq) * px * HB
    if abs(pos) > 1e-9:
        raise ValueError(f"{dy.d}: position {pos} left open")
    return (cash - cost) * dy.scale, (cash - costh) * dy.scale


# ---------------------------------------------------------------- fills

def fills_pos(dy: Dy, p: list) -> list:
    """Minute-by-minute positions into market orders."""
    out, prev, F = [], 0.0, dy.F
    for j in range(29, FLATI):
        t = p[j]
        if t != prev:
            out.append((t - prev, F[j]))
            prev = t
    if prev:
        out.append((-prev, dy.close_px))
    return out


def fills_sig(dy: Dy, sg, ex, cool=1, xl=None, xs=None, first=29, last=LASTD) -> list:
    """sg[j]: +1 / -1 / 0 at the close of bar j. ex: ("time", h), ("vwap",), ("flip",) with xl / xs = the bars where a long /
    short must leave, or ("eod",)."""
    out, side, f, nxt, F, C, VW = [], 0, -9, first, dy.F, dy.C, dy.VW
    kind = ex[0]
    h = ex[1] if kind == "time" else 0
    for j in range(first, FLATI):
        if side:
            if kind == "time":
                leave = j >= f + h
            elif kind == "vwap":
                leave = j > f and ((C[j] < VW[j]) if side > 0 else (C[j] > VW[j]))
            elif kind == "flip":
                leave = j > f and bool(xl[j] if side > 0 else xs[j])
            else:
                leave = False
            if leave:
                out.append((-side, F[j]))
                side, nxt = 0, j + max(cool, 1)
        if side == 0 and nxt <= j <= last:
            g = sg[j]
            if g:
                out.append((g, F[j]))
                side, f = g, j
    if side:
        out.append((-side, dy.close_px))
    return out


def legs(p: list) -> list:
    """The live rule's orders: (bar, shares) for every change of position before 15:55, then the close-out as (FLATI, shares)."""
    out, prev = [], 0.0
    for j in range(29, FLATI):
        t = p[j]
        if t != prev:
            if prev:
                out.append((j, -prev, "close"))
            if t:
                out.append((j, t, "open"))
            prev = t
    if prev:
        out.append((FLATI, -prev, "flat"))
    return out


def fills_timed(dy: Dy, p: list, which: str, wait: int, lag: int) -> list:
    """Studies 346 and 348. which = "open": the entries wait for a 5-second step against them (a small pullback);
    which = "close": the exits wait for a step in the position's favor (a small bounce). wait in seconds; lag = 5-second
    steps from the trigger to the fill. The other orders fill as always. An entry the rule has already left before it
    could fill is dropped together with its exit."""
    px, out, L = dy.px5, [], legs(p)
    steps, drop_next_close = wait // 5, False
    for i, (j, dq, kind) in enumerate(L):
        if kind != "open" and drop_next_close:
            drop_next_close = False
            continue
        if kind == "flat":
            out.append((dq, dy.close_px))
            continue
        b0 = PER * (j + 1)                                  # the first 5-second step after the bar's close
        if kind != which:
            out.append((dq, px[b0 + 5]))
            continue
        want = (-1 if dq > 0 else 1) if which == "open" else (1 if dq < 0 else -1)
        trig = b0 + steps - 1
        for b in range(b0, b0 + steps):
            if (px[b] - px[b - 1]) * want > 0:
                trig = b
                break
        fb = min(trig + lag, NBK - 1)
        if which == "open":
            nxt = L[i + 1]                                  # this entry's own exit
            if fb >= (PER * (FLATI + 1) if nxt[2] == "flat" else PER * (nxt[0] + 1) + 5):
                drop_next_close = True
                continue
        out.append((dq, px[fb]))
    return out


def fills_burst(dy: Dy, hold: int, lag: int, x: float = 0.6, k: float = 3.0) -> list:
    """Study 347. A 15-second window of lit flow beyond x on k times the day's average 15 seconds of shares so far."""
    key = "burst"
    if key not in dy.cache:
        e = np.arange(3, NBK + 1)                            # window = buckets [e-3, e)
        b = dy.PB["lit"][e] - dy.PB["lit"][e - 3]
        a = dy.PS["lit"][e] - dy.PS["lit"][e - 3]
        v = dy.PV[e] - dy.PV[e - 3]
        avg = np.where(e > 3, 3.0 * dy.PV[e - 3] / np.maximum(e - 3, 1), np.nan)
        t = b + a
        f = np.where(t > 0, (b - a) / np.where(t > 0, t, 1.0), 0.0)
        lastb = e - 1                                        # the trigger is known at the end of this bucket
        ok = (np.abs(f) > x) & (v >= k * avg) & (lastb >= PER * 30 - 1) & (lastb <= PER * (LASTD + 1) - 1)
        dy.cache[key] = (lastb[ok].tolist(), np.sign(f[ok]).tolist())
    bs, sg = dy.cache[key]
    px, out, free, hs = dy.px5, [], 0, hold // 5
    for b, s in zip(bs, sg):
        if b < free:
            continue
        fb = b + lag
        xb = min(fb + hs, PER * (FLATI + 1))
        out.append((s, px[fb]))
        out.append((-s, px[xb]))
        free = xb + 1
    return out


# ---------------------------------------------------------------- running a trial

class Ctx:
    def __init__(self, X, DY, days, lineup=""):
        self.X, self.DY, self.days, self.lineup = X, DY, days, lineup
        self.base = {}
        self.reader = {}

    def live(self, d) -> list:
        if d not in self.base:
            self.base[d] = lq(self.X, d).tolist()
        return self.base[d]

    def run(self, fn, days=None):
        days = self.days if days is None else days
        rr, rh, n = {}, {}, 0
        for d in days:
            f = fn(self.DY[d])
            rr[d], rh[d] = score(self.DY[d], f)
            n += len(f)
        return pd.Series(rr), pd.Series(rh), n / 2 / max(len(days), 1)

    def rule(self, **kw):
        """A version of the live rule (keyword arguments of research_zoo3.lq)."""
        X = self.X
        return self.run(lambda dy: fills_pos(dy, lq(X, dy.d, **kw).tolist()))


def flow_filter(cx: Ctx, src: str, w: int, thr: float = 0.0, against: bool = False, open_half_hour: bool = False):
    """An entry filter for the live rule: the flow must be on the entry's side by more than thr. w = 0: since the open."""
    DY = cx.DY

    def f(X, d, m, r):
        dy, j = DY[d], m - 1
        v = imb_at(dy, src, 29, 30) if open_half_hour else imb_at(dy, src, j, w if w else j + 1)
        return (-v if against else v) * r > thr
    return f


def with_or_in_place(cx: Ctx, f, mode: str):
    return (f,) if mode == "in place of pressure" else (f_press, f)


WIN = (15, 30, 60)
MODES = ("in place of pressure", "with pressure")


def st_filter(cx, num, src):
    res = {}
    for w in WIN:
        for mode in MODES:
            res[f"{num} live rule, {src} flow over {w} min, {mode}"] = cx.rule(filts=with_or_in_place(cx, flow_filter(cx, src, w), mode))
    return res


def st_filter_dir(cx, num, src):
    res = {}
    for w in WIN:
        for against in (False, True):
            res[f"{num} live rule, {'against' if against else 'with'} the {src} flow over {w} min, in place of pressure"] = \
                cx.rule(filts=(flow_filter(cx, src, w, against=against),))
    return res


def st_agree(cx, num):
    DY, res = cx.DY, {}
    for need, label in ((3, "lit, big and sweep all agree"), (2, "two of lit, big, sweep agree")):
        def f(X, d, m, r, need=need):
            dy = DY[d]
            return sum(imb_at(dy, s, m - 1, 30) * r > 0 for s in ("lit", "big", "sweep")) >= need
        for mode in MODES:
            res[f"{num} live rule, {label} over 30 min, {mode}"] = cx.rule(filts=with_or_in_place(cx, f, mode))
    return res


def st_strength(cx, num):
    res = {}
    for x in (0.02, 0.05, 0.10):
        for mode in MODES:
            res[f"{num} live rule, lit flow over 30 min beyond {x:g}, {mode}"] = cx.rule(filts=with_or_in_place(cx, flow_filter(cx, "lit", 30, thr=x), mode))
    return res


def st_openflow_filter(cx, num):
    res = {}
    for src in ("lit", "big", "sweep"):
        for x in (0.0, 0.02):
            res[f"{num} live rule, first half hour's {src} flow beyond {x:g}, with pressure"] = \
                cx.rule(filts=(f_press, flow_filter(cx, src, 30, thr=x, open_half_hour=True)))
    return res


def st_sinceopen(cx, num):
    res = {}
    for src in ("lit", "big", "sweep"):
        for mode in MODES:
            res[f"{num} live rule, {src} flow since the open, {mode}"] = cx.rule(filts=with_or_in_place(cx, flow_filter(cx, src, 0), mode))
    return res


def st_flow_exit(cx, num):
    DY, res = cx.DY, {}
    for w in (5, 15):
        for x in (0.1, 0.2, 0.3):
            def e(X, d, m, st, C, VW, ub, lb, s30, w=w, x=x):
                return imb_at(DY[d], "lit", m - 1, w) * st["side"] < -x
            res[f"{num} live rule, also sell when lit flow over {w} min is against by {x:g}"] = cx.rule(exits=(e,))
    return res


def st_print_exit(cx, num):
    DY, res = cx.DY, {}
    for which in ("big", "sweep", "either"):
        for x in (0.2, 0.4):
            def e(X, d, m, st, C, VW, ub, lb, s30, which=which, x=x):
                dy, sd = DY[d], st["side"]
                big = imb_at(dy, "big", m - 1, 15) * sd < -x
                swp = imb_at(dy, "sweep", m - 1, 5) * sd < -x
                return big if which == "big" else swp if which == "sweep" else (big or swp)
            label = {"big": "big-print flow over 15 min", "sweep": "sweep flow over 5 min", "either": "big-print or sweep flow"}[which]
            res[f"{num} live rule, also sell when {label} is against by {x:g}"] = cx.rule(exits=(e,))
    return res


def st_hold(cx, num):
    DY, res = cx.DY, {}
    for w in (15, 30):
        for x in (0.0, 0.05, 0.10):
            def e(X, d, m, st, C, VW, ub, lb, s30, w=w, x=x):
                sd, px = st["side"], C[m - 1]
                crossed = (px < VW[m - 1]) if sd > 0 else (px > VW[m - 1])
                return crossed and not (imb_at(DY[d], "lit", m - 1, w) * sd > x)
            res[f"{num} live rule, a VWAP cross sells only if lit flow over {w} min is not with the position by {x:g}"] = cx.rule(vwap_exit=False, exits=(e,))
    return res


def st_size(cx, num):
    DY, res = cx.DY, {}
    for src in ("lit", "big"):
        for w in WIN:
            def k(X, d, m, r, src=src, w=w):
                return 1.0 if imb_at(DY[d], src, m - 1, w) * r > 0 else 0.5
            res[f"{num} live rule, half size when {src} flow over {w} min is not on the entry's side"] = cx.rule(size=k)
    return res


def sig_of(v, x):
    return np.where(v > x, 1, np.where(v < -x, -1, 0))


def window_only(sg, a=29, b=LASTD):
    out = np.zeros(NB, int)
    out[a:b + 1] = sg[a:b + 1]
    return out.tolist()


def st_momentum(cx, num):
    res = {}
    for x in (0.1, 0.2, 0.3):
        for ex in (("flip",), ("vwap",)):
            def fn(dy, x=x, ex=ex):
                f5, f15, f30 = imb_arr(dy, "lit", 5), imb_arr(dy, "lit", 15), imb_arr(dy, "lit", 30)
                sg = np.where((f5 > x) & (f30 > 0), 1, np.where((f5 < -x) & (f30 < 0), -1, 0))
                return fills_sig(dy, window_only(sg), ex, 15, (f15 < 0).tolist(), (f15 > 0).tolist())
            res[f"{num} flow momentum, 5-min lit flow beyond {x:g}, exit " + ("when the 15-min flow turns" if ex[0] == "flip" else "on a close through VWAP")] = cx.run(fn)
    return res


def st_burst(cx, num, src, label):
    res = {}
    for k in (3, 5):
        for ex, en in ((("time", 5), "5 min"), (("time", 30), "30 min"), (("vwap",), "to a close through VWAP")):
            def fn(dy, k=k, ex=ex):
                v = bar_shares(dy, src)
                f1 = imb_arr(dy, src, 1)
                ok = (v >= k * avg_so_far(v)) & (np.abs(f1) > 0.5) & (v > 0)
                return fills_sig(dy, window_only(np.where(ok, np.sign(f1), 0).astype(int)), ex, 5)
            res[f"{num} {label} burst, {k} times the average minute, hold {en}"] = cx.run(fn)
    return res


def st_absorb(cx, num):
    res = {}
    for x in (0.05, 0.1, 0.2):
        for ex, en in ((("time", 15), "15 min"), (("vwap",), "to a close through VWAP")):
            def fn(dy, x=x, ex=ex):
                f15, C = imb_arr(dy, "lit", 15), np.array(dy.C)
                ch = np.zeros(NB)
                ch[15:] = C[15:] - C[:-15]
                sg = np.where((f15 < -x) & (ch >= 0), 1, np.where((f15 > x) & (ch <= 0), -1, 0))
                return fills_sig(dy, window_only(sg), ex, 15)
            res[f"{num} absorption, 15-min lit flow beyond {x:g} with no move, hold {en}"] = cx.run(fn)
    return res


def st_exhaust(cx, num):
    res = {}
    for x in (0.0, 0.1, 0.2):
        for h in (15, 30):
            def fn(dy, x=x, h=h):
                f5, C = imb_arr(dy, "lit", 5), np.array(dy.C)
                hi, lo = RS.rmax(C, 30, 1), RS.rmin(C, 30, 1)
                sg = np.where((C > hi) & (f5 < -x), -1, np.where((C < lo) & (f5 > x), 1, 0))
                return fills_sig(dy, window_only(sg), ("time", h), 15)
            res[f"{num} exhaustion, new 30-min extreme with 5-min lit flow {x:g} the other way, hold {h} min"] = cx.run(fn)
    return res


def st_retail(cx, num):
    res = {}
    for x in (0.1, 0.2, 0.3):
        for against in (False, True):
            def fn(dy, x=x, against=against):
                sg = sig_of(imb_arr(dy, "retail", 30), x)
                return fills_sig(dy, window_only(-sg if against else sg), ("time", 30), 30)
            res[f"{num} {'against' if against else 'with'} retail flow over 30 min beyond {x:g}, hold 30 min"] = cx.run(fn)
    return res


def st_clockflow(cx, num, j, w, label, srcs=("lit",), exits=(("eod",), ("vwap",))):
    res = {}
    for src in srcs:
        for x in (0.0, 0.02, 0.05):
            for ex in exits:
                def fn(dy, src=src, x=x, ex=ex):
                    v = imb_at(dy, src, j, w)
                    sg = [0] * NB
                    sg[j] = 1 if v > x else -1 if v < -x else 0
                    return fills_sig(dy, sg, ex, 1, first=j, last=j)
                tag = f"{num} {label} {src} flow beyond {x:g}, " + ("to 15:55" if ex[0] == "eod" else "to a close through VWAP")
                res[tag] = cx.run(fn)
    return res


def st_atvwap(cx, num):
    res = {}
    for x in (0.05, 0.1, 0.2):
        for ex, en in ((("time", 30), "30 min"), (("flip",), "until the 15-min flow turns")):
            def fn(dy, x=x, ex=ex):
                f15, C, VW = imb_arr(dy, "lit", 15), np.array(dy.C), np.array(dy.VW)
                near = np.abs(C / VW - 1) < 0.1 * dy.sig
                sg = np.where(near & (f15 > x), 1, np.where(near & (f15 < -x), -1, 0))
                return fills_sig(dy, window_only(sg), ex, 15, (f15 < 0).tolist(), (f15 > 0).tolist())
            res[f"{num} at VWAP, 15-min lit flow beyond {x:g}, hold {en}"] = cx.run(fn)
    return res


def st_oneminute(cx, num):
    res = {}
    for x in (0.3, 0.5):
        for h in (1, 3, 5):
            def fn(dy, x=x, h=h):
                v, f1 = bar_shares(dy, None), imb_arr(dy, "lit", 1)
                ok = (v >= 2 * avg_so_far(v)) & (np.abs(f1) > x)
                return fills_sig(dy, window_only(np.where(ok, np.sign(f1), 0).astype(int)), ("time", h), h)
            res[f"{num} one-minute lit flow beyond {x:g} on twice the shares, hold {h} min"] = cx.run(fn)
    return res


READ_W = (1, 5, 15, 30)


def reader(cx: Ctx, h: int) -> dict:
    """Walk-forward least-squares forecasts of the tradable return over the next h minutes, by day."""
    if h in cx.reader:
        return cx.reader[h]
    feats, ys = {}, {}
    for d in cx.days:
        dy = cx.DY[d]
        C = np.array(dy.C)
        cols = [np.ones(NB)] + [imb_arr(dy, s, w) for s in SRC for w in READ_W]
        for w in (1, 5):
            r = np.zeros(NB)
            r[w:] = np.log(C[w:] / C[:-w])
            cols.append(r / (dy.s1 * math.sqrt(w)))
        F = np.array(dy.F + [np.nan])
        y = np.full(NB, np.nan)
        y[:NB - h] = F[h:] / F[:NB - h] - 1
        y[FLATI - h:] = np.nan
        feats[d], ys[d] = np.column_stack(cols), y
    pred, days = {}, cx.days
    for b0 in range(120, len(days), 20):
        tr = days[b0 - 120:b0]
        A = np.vstack([feats[d][29:LASTD + 1] for d in tr])
        yv = np.concatenate([ys[d][29:LASTD + 1] for d in tr])
        ok = np.isfinite(yv) & np.isfinite(A).all(axis=1)
        coef = np.linalg.lstsq(A[ok], yv[ok], rcond=None)[0] if ok.sum() > 2000 else np.zeros(A.shape[1])
        for d in days[b0:b0 + 20]:
            pred[d] = np.nan_to_num(feats[d] @ coef)
    cx.reader[h] = pred
    return pred


def round_trip(dy: Dy) -> float:
    return 2 * (MK + dy.comm / dy.F[29])


def st_reader(cx, num):
    res = {}
    for h in (5, 15):
        pred = reader(cx, h)
        use = [d for d in cx.days if d in pred]
        for c in (1, 2, 3):
            def fn(dy, h=h, c=c):
                return fills_sig(dy, window_only(sig_of(pred[dy.d], c * round_trip(dy))), ("time", h), h)
            res[f"{num} fitted flow reader over {h} min, forecast above {c} x cost"] = cx.run(fn, use)
    return res


def st_reader_filter(cx, num):
    pred = reader(cx, 30)
    DY, res = cx.DY, {}
    use = [d for d in cx.days if d in pred]
    for how in ("on the entry's side", "beyond the round-trip cost"):
        def f(X, d, m, r, how=how):
            v = pred[d][m - 1] * r
            return v > (round_trip(DY[d]) if how.startswith("beyond") else 0.0)
        for mode in MODES:
            X = cx.X
            res[f"{num} live rule, fitted 30-min forecast {how}, {mode}"] = cx.run(
                lambda dy, f=f, mode=mode: fills_pos(dy, lq(X, dy.d, filts=with_or_in_place(cx, f, mode)).tolist()), use)
    return res


def st_timed(cx, num, which, label):
    res = {}
    for wait in (30, 60, 120):
        for lag, who in ((1, "5 s delay"), (5, "25 s delay")):
            res[f"{num} live rule, {label}, wait up to {wait} s, {who}"] = cx.run(lambda dy, wait=wait, lag=lag: fills_timed(dy, cx.live(dy.d), which, wait, lag))
    return res


def st_burst15(cx, num):
    res = {}
    for hold in (30, 60, 180):
        for lag, who in ((1, "5 s delay"), (5, "25 s delay")):
            res[f"{num} 15-second lit flow burst, hold {hold} s, {who}"] = cx.run(lambda dy, hold=hold, lag=lag: fills_burst(dy, hold, lag))
    return res


STUDIES = {
    319: lambda cx, n: st_filter(cx, n, "lit"), 320: lambda cx, n: st_filter(cx, n, "big"), 321: lambda cx, n: st_filter(cx, n, "sweep"),
    322: lambda cx, n: st_filter_dir(cx, n, "odd"), 323: lambda cx, n: st_filter_dir(cx, n, "retail"), 324: lambda cx, n: st_filter(cx, n, "iex"),
    325: st_agree, 326: st_strength, 327: st_flow_exit, 328: st_print_exit, 329: st_hold, 330: st_size, 331: st_openflow_filter, 332: st_sinceopen,
    333: st_momentum, 334: lambda cx, n: st_burst(cx, n, "sweep", "sweep"), 335: lambda cx, n: st_burst(cx, n, "big", "big-print"),
    336: st_absorb, 337: st_exhaust, 338: st_retail,
    339: lambda cx, n: st_clockflow(cx, n, 14, 15, "at 9:45, the open's"),
    340: lambda cx, n: st_clockflow(cx, n, 209, 60, "at 13:00, lunch's"),
    341: lambda cx, n: st_clockflow(cx, n, 329, 30, "at 15:00, the last half hour's", srcs=("lit", "big"), exits=(("eod",),)),
    342: st_atvwap, 343: st_oneminute, 344: st_reader, 345: st_reader_filter,
    346: lambda cx, n: st_timed(cx, n, "open", "entries on a small pullback"), 347: st_burst15,
    348: lambda cx, n: st_timed(cx, n, "close", "exits on a small bounce"),
}
EXPECT = {**{n: 6 for n in range(319, 349)}, 325: 4, 345: 4}
assert sorted(STUDIES) == list(range(319, 349)) and sum(EXPECT.values()) == 176


# ---------------------------------------------------------------- loading and the report

def load(csv_dir=None, log=print) -> Ctx:
    env = RS.Env(csv_dir)
    X = env.get(SYM)
    have = set(TP.stored_days(SYM))
    DY, days = {}, []
    for d in X.days:
        if d not in have:
            continue
        A = TP.load_day(SYM, d)
        if A is None or np.isnan(A[:, TP.K["last"]]).all():
            continue
        fac = float(X.factor.get(d, 1.0)) if X.factor is not None else 1.0
        DY[d] = make_day(d, RS.nprow(X, "C", d), RS.nprow(X, "VW", d), X.s30[d], PER_SHARE * fac, X.mult[d] / float(X.daily.at[d, "open"]), A)
        days.append(d)
    cut = R.UNSEEN_FROM
    older = [d for d in days if pd.Timestamp(d) < pd.Timestamp(cut)]
    log(f"tape: {len(have):,} days stored; used: {len(days):,} days the minute bars also have" + (f", {days[0]} to {days[-1]}" if days else "")
        + f"; {len(older):,} before {cut}, {len(days) - len(older):,} since")
    # a check that says nothing about any rule: does the tape sit on the same clock and prices as the minute bars?
    agree, ratio = [], []
    V = X.V
    for d in days:
        dy = DY[d]
        c, p = np.array(dy.C), np.array(dy.px5)[E_BAR - 1]
        agree.append(float((np.abs(p / c - 1) < 3e-4).mean()))
        v = float(np.nansum(V.loc[d].values))
        ratio.append(dy.shares / v if v > 0 else float("nan"))
    lineup = ""
    if days:
        worst = int(np.argmin(agree))
        lineup = (f"The tape's last print before each minute's close is within 3 bp of the minute bar's close at {np.mean(agree):.1%} of minutes "
                  f"(worst day {days[worst]}: {agree[worst]:.1%}); its shares are {np.nanmedian(ratio):.2f} times the minute bars' on the middle day.")
        log(lineup)
    return Ctx(X, DY, days, lineup)


def bar_model(cx: Ctx):
    """The live rule at Studies 249-318's bar-based fills, over the same days: a check on the tape's fills."""
    X, out = cx.X, []
    for harsh in (False, True):
        r = {}
        for d in cx.days:
            c = RS.ctx(X, d, harsh)
            r[d] = RS.sim_pos(c, cx.live(d)).pnl * c.scale
        out.append(pd.Series(r))
    return out[0], out[1], float("nan")


def write(res: dict, refs: dict, cx: Ctx, out: Path, log=print):
    cols, rows = {}, []
    for name, (real, harsh, turn) in list(refs.items()) + list(res.items()):
        a, u = RS.halves(real)
        h = RS.halves(harsh)[1]
        rows.append(f"| {name} | {turn:.2f} | {RS.sharpe(a):.2f} | {RS.sharpe(u):.2f} | {RS.sharpe(h):.2f} |")
        if name in res:
            cols[f"{name} (real)"], cols[f"{name} (harsh)"] = real, harsh
        else:
            cols[f"{name} [ref]"], cols[f"{name} [ref harsh]"] = real, harsh
    days = cx.days
    older = sum(pd.Timestamp(d) < pd.Timestamp(R.UNSEEN_FROM) for d in days)
    head = [f"# Order flow from the tape: {len(res)} tests (Studies 319 to 348)", "",
            f"QQQ, {len(days):,} days from {days[0]} to {days[-1]} ({older:,} before {R.UNSEEN_FROM}, {len(days) - older:,} since). Rules fixed before the run "
            "(top of research_flow.py). Fills from the tape: the last on-exchange print before 30 seconds after the decision; $0.0045 a share and half the "
            "measured spread (0.16 bp); harsh adds 1 bp. A rule that reads lit, big, sweep, odd or retail flow needs the $99 a month real-time plan to trade; "
            "one that reads iex flow does not. " + cx.lineup, "",
            "| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |", "|---|---|---|---|---|"]
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(cols).sort_index().to_csv(out / "flow_daily_returns.csv")
    (out / "flow_summary.md").write_text("\n".join(head + rows) + "\n")
    log(f"{len(res)} tests written")


def run_all(csv_dir=None, out=None, log=print):
    cx = load(csv_dir, log)
    if len(cx.days) < 200:
        raise SystemExit(f"only {len(cx.days)} days of tape: not enough to test anything")
    refs = {"LIVE QQQ at tape fills (reference)": cx.run(lambda dy: fills_pos(dy, cx.live(dy.d))),
            "LIVE QQQ at Studies 249-318's bar fills, same days (reference)": bar_model(cx)}
    res = {}
    for num in sorted(STUDIES):
        r = STUDIES[num](cx, num)
        if len(r) != EXPECT[num]:
            raise SystemExit(f"Study {num}: {len(r)} trials, {EXPECT[num]} registered")
        res.update(r)
        log(f"study {num}: {len(r)} trials done")
    write(res, refs, cx, out or ROOT / "results", log)


# ---------------------------------------------------------------- self-test on made-up prices

def flat_day(px=100.0, sig=0.003):
    A = np.zeros((NBK, len(TP.COLS)))
    A[:, TP.K["last"]] = px
    A[:, TP.K["buy"]] = 60.0
    A[:, TP.K["sell"]] = 40.0
    A[:, TP.K["vol"]] = 100.0
    return A


def selftest() -> bool:
    ok = []

    def check(name, cond):
        ok.append(bool(cond))
        print(("ok   " if cond else "FAIL ") + name)

    near = lambda x, y, t=1e-9: abs(x - y) < t
    A = flat_day()
    A[PER * 60:PER * 90, TP.K["buy"]], A[PER * 60:PER * 90, TP.K["sell"]] = 10.0, 90.0       # sellers from 10:30 to 11:00
    A[PER * 100 + 5, TP.K["last"]] = 101.0                                                   # the print 25-30 s after the 11:10 close
    A[PER * 100 + 6:, TP.K["last"]] = 101.0
    dy = make_day("d", [100.0] * NB, [100.0] * NB, 0.003, 0.0, 1.0, A)
    check("flow: 0.2 when 60% of signed shares are buys, -0.8 when 10% are", near(imb_at(dy, "lit", 40, 15), 0.2) and near(imb_at(dy, "lit", 89, 30), -0.8))
    check("flow over a window that straddles the change", near(imb_at(dy, "lit", 74, 30), (0.5 * 20 - 0.5 * 80) / 100.0))
    check("the array form agrees with the single reading", near(imb_arr(dy, "lit", 30)[74], imb_at(dy, "lit", 74, 30)) and near(imb_arr(dy, "lit", 0)[10], 0.2))
    check("a market order fills at the last print before 30 s after the bar's close", dy.F[98] == 100.0 and dy.F[99] == 101.0 and dy.close_px == 101.0)
    p = [0.0] * NB
    for j in range(59, 99):
        p[j] = 1.0
    f = fills_pos(dy, p)
    check("positions into orders: in at 10:30, out at 11:10 at the tape's prices", f == [(1.0, 100.0), (-1.0, 101.0)] and near(score(dy, f)[0], 1.0 - 2 * 100.5 * MK, 1e-6))
    check("harsh costs are 1 bp more a side", near(score(dy, f)[0] - score(dy, f)[1], (100.0 + 101.0) * HB))
    sg = [0] * NB
    sg[50] = 1
    check("signal: held 5 minutes", fills_sig(dy, sg, ("time", 5)) == [(1, 100.0), (-1, 100.0)])
    check("signal: held to the close-out", fills_sig(dy, sg, ("eod",)) == [(1, 100.0), (-1, 101.0)])
    f15 = imb_arr(dy, "lit", 15)
    fl = fills_sig(dy, sg, ("flip",), 15, (f15 < 0).tolist(), (f15 > 0).tolist())
    check("signal: out when the 15-minute flow turns against, once sellers outweigh buyers", fl[1] == (-1, 100.0) and len(fl) == 2)
    dyv = make_day("d", [100.0] * 60 + [99.0] * 330, [100.0] * NB, 0.003, 0.0, 1.0, A)
    check("signal: out on a close through VWAP", fills_sig(dyv, sg, ("vwap",)) == [(1, 100.0), (-1, 100.0)])
    lg = legs(p)
    check("the live rule's orders as legs", lg == [(59, 1.0, "open"), (99, -1.0, "close")])
    B = flat_day()
    B[PER * 60 + 3, TP.K["last"]] = 99.9                      # a down step 15-20 s after the 10:30 close
    dyb = make_day("d", [100.0] * NB, [100.0] * NB, 0.003, 0.0, 1.0, B)
    check("timed entry: sends on the first down step, fills one step later", fills_timed(dyb, p, "open", 60, 1)[0] == (1.0, 100.0)
          and fills_timed(dyb, p, "open", 60, 0)[0] == (1.0, 99.9))
    check("timed entry: no step in the wait, sends at its end", fills_timed(dy, p, "open", 30, 1) == [(1.0, 100.0), (-1.0, 101.0)])
    check("timed exit: entries are untouched, the exit waits for an up step", fills_timed(dy, p, "close", 30, 1)[0] == (1.0, 100.0)
          and fills_timed(dy, p, "close", 30, 1)[1] == (-1.0, 101.0))
    q = [0.0] * NB
    q[59] = 1.0                                                # in at 10:30, out at 10:31: the entry cannot fill in time
    check("timed entry: a trade the rule has left before the fill is dropped whole", fills_timed(dy, q, "open", 120, 5) == []
          and fills_timed(dyb, q, "open", 120, 5) == [(1.0, 100.0), (-1.0, 100.0)])
    Cb = flat_day()
    b = PER * 120 + 4
    Cb[b - 2:b + 1, TP.K["buy"]], Cb[b - 2:b + 1, TP.K["sell"]], Cb[b - 2:b + 1, TP.K["vol"]] = 315.0, 35.0, 350.0
    Cb[b + 1:, TP.K["last"]] = 100.5
    dyc = make_day("d", [100.0] * NB, [100.0] * NB, 0.003, 0.0, 1.0, Cb)
    fb = fills_burst(dyc, 30, 1)
    check("15-second burst: bought one step after the burst, sold 30 s later", fb[:2] == [(1.0, 100.5), (-1.0, 100.5)] and len(fb) == 2)
    check("every study has its number and its trial count", sorted(STUDIES) == list(range(319, 349)) and sum(EXPECT.values()) == 176)
    print(f"{sum(ok)} of {len(ok)} checks passed")
    return all(ok)


def offline(dirname: str):
    """Made-up minute bars and a made-up tape for the same days; every study runs end to end."""
    from research_options20 import made_up_bars
    base = Path(dirname)
    (base / "csv").mkdir(parents=True, exist_ok=True)
    b = made_up_bars(days=280, seed=11)
    b.index = (b.index.tz_localize(None) + pd.Timedelta(days=364)).tz_localize("America/New_York")     # so both halves have days
    b.index.name = "timestamp"
    b.to_csv(base / "csv" / f"{SYM}.csv")
    TP.STORE = base / "tape"
    days = sorted(set(pd.DatetimeIndex(b.index).date))
    rng = np.random.default_rng(5)
    for i, d in enumerate(days):
        if TP.day_path(SYM, d).exists():
            continue
        A, st = TP.new_day()
        TP.reduce(TP.made_up_rows(d, 100 + i, per_sec=0.6), TP.TK.at(d, "09:30:00").tz_convert("UTC").value, A, st)
        TP.save_day(SYM, d, A, st["rows"])
    run_all(str(base / "csv"), Path("/tmp/flow_offline"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--offline")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        sys.exit(0 if selftest() else 1)
    if args.offline:
        offline(args.offline)
    elif args.all:
        run_all()


if __name__ == "__main__":
    main()
