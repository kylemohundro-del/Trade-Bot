"""
Studies 84 to 133: Kyle's second batch ("run 50 more tests", Dec 6, 2026). Study 101 to 104 (options) are
research_optexits.py --batch2; everything else is here.

Every rule below was written on 2026-12-06 before any of these studies ran. Each variant is one trial,
except the realism checks marked (0), which change nothing about the strategy and add no trials.
Anything that passes waits for the February review: the 40-day paper test starts Dec 7.

Common to all, unless a study says otherwise: as research_batch.py (live volatility sizing at 1x, flat
15:55, $0.0045 a share, harsh +1 bp per side for an ETF and +3 bp for TSLA, pick half before 2024-05-01,
sigma30 = a normal 30-minute move). LIVE-Q = what the QQQ seat runs from Dec 7: half-hour decisions
10:00 to 15:30, minute VWAP-cross exit up to 15:30, and the buying-pressure entry filter (close location
of the last 30 minute bars above 0.5 for a new long, below for a new short; Study 71). Filters below are
added ON TOP of LIVE-Q, apply to new entries only, and a blocked entry leaves the seat flat.

QQQ seat refinements (baseline LIVE-Q)
 84  pressure window 15 and 60 minutes in place of 30 (2)
 85  pressure threshold 0.55 / 0.45 in place of 0.5 (1)
 86  pressure exit: also exit between decisions when the last 15 minutes' close location is below 0.3
     (long) or above 0.7 (short) (1)
 87  up-volume share in place of close location: share of the last 30 minutes' volume traded in minutes
     that closed up, above 0.5 for a long, below for a short (1)
 88  VWAP slope: a long needs VWAP above its level 30 minutes ago, a short below (1)
 89  breakout strength: price beyond the band edge by at least 0.1 sigma30 (1)
 90  band persistence: price beyond the band edge in at least 10 of the last 30 minutes (1)
 91  range expansion: today's high-low range so far at least its 14-day average at the same minute (1)
 92  gap agreement: longs only on days that opened above the prior close, shorts only below (1)
 93  prior-day agreement: longs only after an up day, shorts only after a down day (1)
 94  one entry per side per day (1)
 95  after a losing trade, skip the next entry signal that day (1)
 96  daily stop: no new entries once the day's closed trades are down one sigma30 in total (1)
 97  hourly decisions (10:00 to 15:00) with the VWAP exit and pressure filter (1)
 98  hourly decisions with the pressure filter, no minute exit (1)
 99  realism: LIVE-Q with every fill 1, 2 and 5 minutes late (0)
100  realism: LIVE-Q at +1, +2, +3 bp per side (0)
113  minute autocorrelation: entries only when the last 30 one-minute returns are positively autocorrelated (1)
114  variance ratio: entries only when 5-minute returns since the open vary more than 5x the 1-minute ones (1)
115  minute trend: a long needs the average of the last 15 minute closes above the 15 before (short below) (1)
116  volume trend: entries only when the last 30 minutes' volume beats the 30 minutes before (1)
117  rejection wicks: no long if a bar in the last 5 minutes had an upper wick over twice its body and over
     0.05% of price (short: lower wick) (1)
118  pressure from 5-minute bars (the last six) in place of 1-minute bars (1)
119  pressure from all bars since the open in place of the last 30 minutes (1)
120  pressure exit at decisions: while holding, exit at a decision when the last 30 minutes' close location
     is below 0.3 (long) or above 0.7 (short) (1)
125  skip the whole day after LIVE-Q lost three days in a row (1)
127  band from realized volatility: band = max/min(open, prior close) x (1 +/- 0.8 x s x sqrt(m)), s = mean
     over the previous 14 days of each day's std of 1-minute log returns (1)
129  skip the day after a shock: yesterday's range over twice its 14-day average (1)
130  sector confirmation: QQQ entries only when SMH or XLK's own band rule says the same side then (1)
131  market pressure: the close location of SPY's bars in place of QQQ's (1)
132  pressure exit (86) in place of the VWAP exit (1)
133  size 1.5x when the previous decision's band rule said the same side (1)

New intraday strategies
121  first breakout: the first minute (10:00 to 15:30) the band rule says a side, enter; VWAP exit; one
     trade a day. QQQ (1)
122  volatility breakout (Larry Williams): long the first minute price is above the open by half of
     yesterday's range, short below by half; flat 15:55; one trade a day. QQQ, SPY (2)
123  prior-day high/low breakout: at half-hour decisions, long above yesterday's high and VWAP, short below
     yesterday's low and VWAP, else flat; minute VWAP exit. QQQ, SPY (2)
124  NR7: after a day with the narrowest range of the last 7, trade the first break of that day's high or
     low; flat 15:55. QQQ (1)
126  morning reversal: at 10:00, if price is more than 2 sigma30 from the open, take the side back toward
     VWAP; exit at VWAP or 11:00. QQQ (1)
128  late-day strength: at 15:30, long if the day's close location so far is above 0.8, short below 0.2;
     flat 15:55. QQQ (1)

Overnight and multi-day strategies (a new seat type: positions held past the close). Prices at 15:55 and
9:31; size and costs as above, charged on every buy and sell.
105  overnight hold: buy 15:55, sell 9:31. SPY, QQQ (2)
106  IBS: buy 15:55 when (price - day low) / (day high - day low) < 0.2, sell next day 15:55. SPY, QQQ (2)
107  RSI(2) below 10 and price above its 200-day average: buy 15:55; sell at a 15:55 with RSI(2) above 70
     or after 5 days. SPY, QQQ (2)
108  turn of the month: hold from 15:55 on the last trading day of the month to 15:55 on the third
     trading day of the next. SPY, QQQ (2)
109  daily reversal: after a day down more than one 14-day daily std, buy 15:55, sell next day 15:55.
     SPY, QQQ (2)
110  overnight after up days: buy 15:55 only when the day rose from its open, sell 9:31. SPY, QQQ (2)

Real-money vehicle checks (0)
111  TQQQ / SQQQ with LIVE-Q's signal (half-hourly, VWAP exit, pressure), as Study 20
112  TQQQ / SQQQ with hourly decisions and the pressure filter

  python research_batch2.py --study 84            # on GitHub; writes results/batch_s84_*
  python research_batch2.py --study 84 --csv-dir DIR
"""
from __future__ import annotations

import argparse
import random
import time
from pathlib import Path

import numpy as np
import pandas as pd

import strategy as S
from research_batch import FLAT, LAST_DEC, PER_SHARE, Sym, bars, f_press, orders, run, summarize

ROOT = Path(__file__).parent
NO_TRIALS = {99, 100, 111, 112}


def load(sym, csv_dir):
    """Twenty-odd parallel runs hit Alpaca's rate limit; wait and retry (yearly files resume from cache)."""
    for k in range(10):
        try:
            return Sym(sym, csv_dir)
        except Exception as e:
            if "too many requests" not in str(e).lower() or k == 9:
                raise
            w = random.uniform(20, 60)
            print(f"rate limited loading {sym}; retry in {w:.0f}s", flush=True)
            time.sleep(w)


# ---------------------------------------------------------------- features (day x minute matrices, cached)

def F(X, key, build):
    if key not in X._extra:
        X._extra[key] = build()
    return X._extra[key]


def prevc(X):
    p = X.C.shift(1, axis=1)
    p[1] = X.daily["open"]
    return p


def cl_win(X, w, lag=0):
    def b():
        rng = X.H - X.L
        clv = ((X.C - X.L) / rng.replace(0, np.nan)).fillna(0.5) * X.V
        num = clv.T.rolling(w, min_periods=1).sum().T.shift(lag, axis=1)
        den = X.V.T.rolling(w, min_periods=1).sum().T.shift(lag, axis=1)
        return (num / den.replace(0, np.nan)).fillna(0.5)
    return F(X, f"cl{w}_{lag}", b)


def cl_day(X):
    def b():
        rng = X.H - X.L
        clv = ((X.C - X.L) / rng.replace(0, np.nan)).fillna(0.5) * X.V
        return (clv.cumsum(axis=1) / X.V.cumsum(axis=1).replace(0, np.nan)).fillna(0.5)
    return F(X, "clday", b)


def cl_5min(X):
    def b():
        H5 = X.H.T.rolling(5, min_periods=1).max().T
        L5 = X.L.T.rolling(5, min_periods=1).min().T
        V5 = X.V.T.rolling(5, min_periods=1).sum().T
        clv = ((X.C - L5) / (H5 - L5).replace(0, np.nan)).fillna(0.5) * V5
        num = sum(clv.shift(k, axis=1).fillna(0) for k in range(0, 30, 5))
        den = sum(V5.shift(k, axis=1).fillna(0) for k in range(0, 30, 5))
        return (num / den.replace(0, np.nan)).fillna(0.5)
    return F(X, "cl5m", b)


def band_mats(X):
    def b():
        ub = pd.DataFrame({d: X.bands[d][0] for d in X.days}).T
        lb = pd.DataFrame({d: X.bands[d][1] for d in X.days}).T
        ub.columns = lb.columns = X.C.columns
        return ub, lb
    return F(X, "bandmats", b)


def side_ok(val, r, hi=0.5, lo=0.5):
    return val > hi if r > 0 else val < lo


def mk_cl(w):
    return lambda X, d, m, r: side_ok(cl_win(X, w).at[d, m], r)


def f_thr(X, d, m, r):
    return side_ok(cl_win(X, 30).at[d, m], r, 0.55, 0.45)


def f_upvol(X, d, m, r):
    def b():
        up = X.V.where(X.C > prevc(X), 0.0)
        num = up.T.rolling(30, min_periods=1).sum().T
        den = X.V.T.rolling(30, min_periods=1).sum().T
        return (num / den.replace(0, np.nan)).fillna(0.5)
    return side_ok(F(X, "upvol", b).at[d, m], r)


def f_vwslope(X, d, m, r):
    vw = X.VW.loc[d]
    p = vw[max(m - 30, 1)]
    return (vw[m] > p) if r > 0 else (vw[m] < p)


def f_strength(X, d, m, r):
    ub, lb, _ = X.bands[d]
    px, s = X.C.at[d, m], float(X.s30[d])
    return px > ub[m - 1] * (1 + 0.1 * s) if r > 0 else px < lb[m - 1] * (1 - 0.1 * s)


def f_persist(X, d, m, r):
    def b():
        ub, lb = band_mats(X)
        C = X.C.loc[ub.index]
        a = (C > ub).astype(float).T.rolling(30, min_periods=1).sum().T
        z = (C < lb).astype(float).T.rolling(30, min_periods=1).sum().T
        return a, z
    a, z = F(X, "persist", b)
    return (a if r > 0 else z).at[d, m] >= 10


def f_range(X, d, m, r):
    def b():
        rg = (X.H.cummax(axis=1) - X.L.cummin(axis=1)).div(X.daily["open"], axis=0)
        return rg, rg.rolling(14).mean().shift(1)
    rg, avg = F(X, "range", b)
    a = avg.at[d, m]
    return bool(np.isfinite(a) and rg.at[d, m] >= a)


def f_gap(X, d, m, r):
    g = X.daily.at[d, "open"] / X.daily.at[d, "prev_close"] - 1
    return g > 0 if r > 0 else g < 0


def f_prevday(X, d, m, r):
    pr = X.daily["ret"].shift(1).get(d, np.nan)
    return pr > 0 if r > 0 else pr < 0


def f_autocorr(X, d, m, r):
    def b():
        x = np.log(X.C / prevc(X))
        y = x.shift(1, axis=1)
        roll = lambda M: M.T.rolling(30, min_periods=10).mean().T
        cov = roll(x * y) - roll(x) * roll(y)
        vx, vy = roll(x * x) - roll(x) ** 2, roll(y * y) - roll(y) ** 2
        return cov / np.sqrt((vx * vy).clip(lower=1e-30))
    v = F(X, "autocorr", b).at[d, m]
    return bool(np.isfinite(v) and v > 0)


def f_varratio(X, d, m, r):
    def b():
        r1 = np.log(X.C / prevc(X))
        r5 = np.log(X.C / X.C.shift(5, axis=1))
        n1 = r1.notna().cumsum(axis=1)
        v1 = (r1 ** 2).cumsum(axis=1) / n1 - (r1.cumsum(axis=1) / n1) ** 2
        n5 = r5.notna().cumsum(axis=1).replace(0, np.nan)
        r5f = r5.fillna(0)
        v5 = (r5f ** 2).cumsum(axis=1) / n5 - (r5f.cumsum(axis=1) / n5) ** 2
        return v5 / (5 * v1.replace(0, np.nan))
    v = F(X, "vr", b).at[d, m]
    return bool(np.isfinite(v) and v > 1)


def f_slope(X, d, m, r):
    def b():
        a = X.C.T.rolling(15, min_periods=1).mean().T
        return a, a.shift(15, axis=1)
    a, z = F(X, "slope", b)
    return a.at[d, m] > z.at[d, m] if r > 0 else a.at[d, m] < z.at[d, m]


def f_voltrend(X, d, m, r):
    def b():
        v = X.V.T.rolling(30, min_periods=1).sum().T
        return v, v.shift(30, axis=1)
    v, p = F(X, "voltrend", b)
    return bool(v.at[d, m] > p.at[d, m])


def f_wick(X, d, m, r):
    def b():
        top, bot = np.maximum(X.Om, X.C), np.minimum(X.Om, X.C)
        body = (X.C - X.Om).abs()
        up = ((X.H - top) > 2 * body) & ((X.H - top) / X.C > 0.0005)
        dn = ((bot - X.L) > 2 * body) & ((bot - X.L) / X.C > 0.0005)
        roll = lambda M: M.astype(float).T.rolling(5, min_periods=1).max().T
        return roll(up), roll(dn)
    up, dn = F(X, "wick", b)
    return (up if r > 0 else dn).at[d, m] == 0


def f_cl5(X, d, m, r):
    return side_ok(cl_5min(X).at[d, m], r)


def f_clday(X, d, m, r):
    return side_ok(cl_day(X).at[d, m], r)


def f_spy(X, d, m, r):
    o = X.other["SPY"]
    if d not in o.C.index:
        return False
    return side_ok(cl_win(o, 30).at[d, m], r)


def f_sector(X, d, m, r):
    for k in ("SMH", "XLK"):
        o = X.other[k]
        if d in o.bands and S.decide(o.C.at[d, m], o.bands[d][0][m - 1], o.bands[d][1][m - 1], o.VW.at[d, m]) == r:
            return True
    return False


def band_rv(X, d):
    n = X.feat("noise")["ref"].get(d, np.nan)
    if not np.isfinite(n):
        return X.bands[d]
    o, pc = X.daily.at[d, "open"], X.daily.at[d, "prev_close"]
    w = 0.8 * n * np.sqrt(np.arange(1, S.SESSION_MINUTES + 1))
    return max(o, pc) * (1 + w), min(o, pc) * (1 - w), o


# ---------------------------------------------------------------- the QQQ seat's rule with more switches

def live2(X, d, step=30, vwap_exit=True, filts=(f_press,), band=None, press_exit=False, press_exit_dec=False,
          one_per_side=False, skip_after_loss=False, daily_stop=False, size_agree=False, press_exit_only=False):
    C, VW = X.row(X.C, d), X.row(X.VW, d)
    ub, lb, _ = X.bands[d] if band is None else band(X, d)
    s30 = float(X.s30[d])
    decs = set(range(30, LAST_DEC + 1, step))
    raw = lambda m: S.decide(C[m - 1], ub[m - 1], lb[m - 1], VW[m - 1])
    cl15 = cl_win(X, 15).loc[d].values if (press_exit or press_exit_only) else None
    cl30 = cl_win(X, 30).loc[d].values if press_exit_dec else None
    out = np.zeros(S.SESSION_MINUTES)
    st = {"side": 0, "pos": 0.0, "entry": 0.0, "daypnl": 0.0, "block": False, "n": {1: 0, -1: 0}}

    def close(m):
        res = st["side"] * (C[m - 1] / st["entry"] - 1)
        st["daypnl"] += res
        if skip_after_loss and res < 0:
            st["block"] = True
        st["side"], st["pos"] = 0, 0.0

    def allowed(m, r):
        if skip_after_loss and st["block"]:
            st["block"] = False                     # this signal is the one skipped
            return False
        if one_per_side and st["n"][r] >= 1:
            return False
        if daily_stop and st["daypnl"] <= -s30:
            return False
        return all(f(X, d, m, r) for f in filts)

    for m in range(30, FLAT):
        px = C[m - 1]
        side = st["side"]
        if m in decs:
            r = raw(m)
            if r != side:
                if r and not allowed(m, r):
                    r = 0
                if r != side:
                    if side:
                        close(m)
                    if r:
                        st["side"], st["entry"] = r, px
                        st["n"][r] += 1
                        k = 1.5 if (size_agree and m - step in decs and raw(m - step) == r) else 1.0
                        st["pos"] = r * k
            elif side and press_exit_dec and ((side > 0 and cl30[m - 1] < 0.3) or (side < 0 and cl30[m - 1] > 0.7)):
                close(m)
        elif side and m <= LAST_DEC:
            hit = vwap_exit and not press_exit_only and ((side > 0 and px < VW[m - 1]) or (side < 0 and px > VW[m - 1]))
            if not hit and (press_exit or press_exit_only):
                hit = (side > 0 and cl15[m - 1] < 0.3) or (side < 0 and cl15[m - 1] > 0.7)
            if hit:
                close(m)
        out[m - 1] = st["pos"]
    return out


def delayed(p, k):
    q = np.r_[np.zeros(k), p[:-k]]
    q[FLAT - 1:] = 0.0
    return q


# ---------------------------------------------------------------- new intraday strategies, one day

def first_breakout(X, d):
    C, VW = X.row(X.C, d), X.row(X.VW, d)
    ub, lb, _ = X.bands[d]
    out, side = np.zeros(S.SESSION_MINUTES), 0
    for m in range(30, FLAT):
        if not side and m <= LAST_DEC:
            r = S.decide(C[m - 1], ub[m - 1], lb[m - 1], VW[m - 1])
            if r:
                side = r
                out[m - 1] = side
                continue
        elif side and m <= LAST_DEC and ((side > 0 and C[m - 1] < VW[m - 1]) or (side < 0 and C[m - 1] > VW[m - 1])):
            break
        out[m - 1] = side
    return out


def day_hl(X):
    def b():
        return X.H.max(axis=1), X.L.min(axis=1)
    return F(X, "dayhl", b)


def williams(X, d):
    hi, lo = day_hl(X)
    i = X.C.index.get_loc(d)
    out = np.zeros(S.SESSION_MINUTES)
    if i == 0:
        return out
    pd_ = X.C.index[i - 1]
    rng = hi[pd_] - lo[pd_]
    o, C = X.daily.at[d, "open"], X.row(X.C, d)
    side = 0
    for m in range(1, FLAT):
        if not side and m <= LAST_DEC:
            if C[m - 1] > o + 0.5 * rng:
                side = 1
            elif C[m - 1] < o - 0.5 * rng:
                side = -1
        out[m - 1] = side
    return out


def prior_hl(X, d):
    hi, lo = day_hl(X)
    i = X.C.index.get_loc(d)
    out = np.zeros(S.SESSION_MINUTES)
    if i == 0:
        return out
    pd_ = X.C.index[i - 1]
    H, L = hi[pd_], lo[pd_]
    C, VW = X.row(X.C, d), X.row(X.VW, d)
    side = 0
    for m in range(30, FLAT):
        px = C[m - 1]
        if m % 30 == 0 and m <= LAST_DEC:
            side = 1 if (px > H and px > VW[m - 1]) else -1 if (px < L and px < VW[m - 1]) else 0
        elif side and m <= LAST_DEC and ((side > 0 and px < VW[m - 1]) or (side < 0 and px > VW[m - 1])):
            side = 0
        out[m - 1] = side
    return out


def nr7(X, d):
    hi, lo = day_hl(X)
    rg = hi - lo
    i = X.C.index.get_loc(d)
    out = np.zeros(S.SESSION_MINUTES)
    if i < 7:
        return out
    prev = X.C.index[i - 7:i]
    if rg[prev[-1]] > rg[prev].min():
        return out
    H, L, C, side = hi[prev[-1]], lo[prev[-1]], X.row(X.C, d), 0
    for m in range(1, FLAT):
        if not side and m <= LAST_DEC:
            side = 1 if C[m - 1] > H else -1 if C[m - 1] < L else 0
        out[m - 1] = side
    return out


def morning_rev(X, d):
    C, VW, s30 = X.row(X.C, d), X.row(X.VW, d), float(X.s30[d])
    o = X.daily.at[d, "open"]
    out = np.zeros(S.SESSION_MINUTES)
    mv = C[29] / o - 1
    if abs(mv) <= 2 * s30:
        return out
    side = -int(np.sign(mv))
    for m in range(30, 91):
        if m > 30 and side * (C[m - 1] - VW[m - 1]) >= 0:
            break
        if m == 90:
            break
        out[m - 1] = side
    return out


def late_strength(X, d):
    c = cl_day(X).at[d, 360]
    out = np.zeros(S.SESSION_MINUTES)
    side = 1 if c > 0.8 else -1 if c < 0.2 else 0
    out[359:FLAT - 1] = side
    return out


# ---------------------------------------------------------------- overnight / multi-day engine

def daily_series(X):
    def b():
        days = [d for d in X.days]
        c = X.C.loc[days, FLAT]
        o1 = X.C.loc[days, 1]
        hi = X.H.loc[days].iloc[:, :FLAT].max(axis=1)
        lo = X.L.loc[days].iloc[:, :FLAT].min(axis=1)
        op = X.daily.loc[days, "open"]
        return pd.DataFrame({"c": c, "o1": o1, "hi": hi, "lo": lo, "open": op})
    return F(X, "dailyser", b)


def cost_frac(X, d, px, bps):
    f = float(X.factor.get(d, 1.0)) if X.factor is not None else 1.0
    return PER_SHARE * f / px + bps / 1e4


def run_overnight(X, hold: pd.Series, bps: float) -> pd.Series:
    """hold[t] = 1: buy at 15:55 on t, sell at 9:31 on the next day. Return booked on the next day."""
    ds = daily_series(X)
    days, out = list(ds.index), {}
    for i in range(1, len(days)):
        t, n = days[i - 1], days[i]
        if hold.get(t, 0):
            k = X.mult[t]
            out[n] = k * (ds.at[n, "o1"] / ds.at[t, "c"] - 1) - k * (cost_frac(X, t, ds.at[t, "c"], bps) + cost_frac(X, n, ds.at[n, "o1"], bps))
        else:
            out[n] = 0.0
    return pd.Series(out)


def run_close(X, pos: pd.Series, bps: float) -> pd.Series:
    """pos[t]: position held from 15:55 on t to 15:55 on the next day; costs on every change."""
    ds = daily_series(X)
    days, out, prev = list(ds.index), {}, 0
    for i in range(1, len(days)):
        t, n = days[i - 1], days[i]
        p = pos.get(t, 0)
        k = X.mult[t]
        r = p * k * (ds.at[n, "c"] / ds.at[t, "c"] - 1)
        r -= abs(p - prev) * k * cost_frac(X, t, ds.at[t, "c"], bps)
        out[n] = out.get(n, 0.0) + r
        prev = p
    return pd.Series(out)


def sig_overnight(X):
    return pd.Series(1, index=daily_series(X).index)


def sig_up_overnight(X):
    ds = daily_series(X)
    return (ds["c"] > ds["open"]).astype(int)


def sig_ibs(X):
    ds = daily_series(X)
    ibs = (ds["c"] - ds["lo"]) / (ds["hi"] - ds["lo"]).replace(0, np.nan)
    return (ibs < 0.2).astype(int)


def rsi2(c):
    d = c.diff()
    up, dn = d.clip(lower=0), (-d).clip(lower=0)
    au, ad = up.ewm(alpha=0.5, adjust=False).mean(), dn.ewm(alpha=0.5, adjust=False).mean()
    return 100 - 100 / (1 + au / ad.replace(0, np.nan))


def sig_rsi2(X):
    ds = daily_series(X)
    r, sma = rsi2(ds["c"]), ds["c"].rolling(200).mean()
    pos, held, days_in = {}, 0, 0
    for t in ds.index:
        if held:
            days_in += 1
            if r[t] > 70 or days_in >= 5:
                held, days_in = 0, 0
        elif np.isfinite(sma[t]) and r[t] < 10 and ds.at[t, "c"] > sma[t]:
            held, days_in = 1, 0
        pos[t] = held
    return pd.Series(pos)


def sig_tom(X):
    idx = list(daily_series(X).index)
    pos = {t: 0 for t in idx}
    months = pd.Series([pd.Timestamp(t).to_period("M") for t in idx], index=idx)
    for i, t in enumerate(idx[:-1]):
        if months[t] != months[idx[i + 1]]:            # t = last trading day of its month
            for j in range(i, min(i + 3, len(idx))):     # hold t -> 3rd trading day of the next month
                pos[idx[j]] = 1
    return pd.Series(pos)


def sig_reversal(X):
    ds = daily_series(X)
    r = ds["c"].pct_change()
    sd = r.rolling(14).std().shift(1)
    return (r < -sd).astype(int)


DAILY = {
    105: ("Overnight hold", "overnight", sig_overnight),
    106: ("IBS mean reversion", "close", sig_ibs),
    107: ("RSI(2) with 200-day trend", "close", sig_rsi2),
    108: ("Turn of the month", "close", sig_tom),
    109: ("Daily reversal after a big down day", "close", sig_reversal),
    110: ("Overnight hold after up days", "overnight", sig_up_overnight),
}

STUDIES = {
    84: ("Pressure window 15 and 60 minutes", {"15-minute window": dict(filts=(mk_cl(15),)), "60-minute window": dict(filts=(mk_cl(60),))}),
    85: ("Pressure threshold 0.55 / 0.45", {"threshold 0.55 / 0.45": dict(filts=(f_thr,))}),
    86: ("Pressure exit between decisions", {"exit when 15-min close location turns": dict(press_exit=True)}),
    87: ("Up-volume share in place of close location", {"up-volume share": dict(filts=(f_upvol,))}),
    88: ("VWAP slope", {"VWAP rising for longs": dict(filts=(f_press, f_vwslope))}),
    89: ("Breakout strength", {"0.1 x 30-min move past the band": dict(filts=(f_press, f_strength))}),
    90: ("Band persistence", {"beyond the band 10 of 30 minutes": dict(filts=(f_press, f_persist))}),
    91: ("Range expansion", {"range at least normal": dict(filts=(f_press, f_range))}),
    92: ("Gap agreement", {"trade with the gap": dict(filts=(f_press, f_gap))}),
    93: ("Prior-day agreement", {"trade with yesterday": dict(filts=(f_press, f_prevday))}),
    94: ("One entry per side per day", {"one per side": dict(one_per_side=True)}),
    95: ("Skip the next entry after a loss", {"skip after a loss": dict(skip_after_loss=True)}),
    96: ("Daily stop", {"stop at -1 x 30-min move": dict(daily_stop=True)}),
    97: ("Hourly decisions, VWAP exit, pressure", {"hourly + exit + pressure": dict(step=60)}),
    98: ("Hourly decisions with pressure, no minute exit", {"hourly + pressure": dict(step=60, vwap_exit=False)}),
    113: ("Minute autocorrelation", {"positive autocorrelation": dict(filts=(f_press, f_autocorr))}),
    114: ("Variance ratio", {"variance ratio above 1": dict(filts=(f_press, f_varratio))}),
    115: ("Minute trend", {"last 15 closes above the 15 before": dict(filts=(f_press, f_slope))}),
    116: ("Volume trend", {"volume rising": dict(filts=(f_press, f_voltrend))}),
    117: ("Rejection wicks", {"no rejection wick in 5 minutes": dict(filts=(f_press, f_wick))}),
    118: ("Pressure from 5-minute bars", {"5-minute bars": dict(filts=(f_cl5,))}),
    119: ("Pressure since the open", {"all bars since the open": dict(filts=(f_clday,))}),
    120: ("Pressure exit at decisions", {"exit at a decision when pressure turns": dict(press_exit_dec=True)}),
    127: ("Band from realized volatility", {"realized-vol band": dict(band=band_rv)}),
    130: ("Sector confirmation", {"SMH or XLK agrees": dict(filts=(f_press, f_sector))}),
    131: ("SPY's pressure for QQQ", {"SPY close location": dict(filts=(f_spy,))}),
    132: ("Pressure exit in place of the VWAP exit", {"pressure exit only": dict(press_exit_only=True)}),
    133: ("Size up when the last decision agreed", {"1.5x when the last decision agreed": dict(size_agree=True)}),
}
OTHER = {
    121: ("First breakout of the day", ["QQQ"], {"first breakout, VWAP exit": first_breakout}),
    122: ("Volatility breakout (Williams)", ["QQQ", "SPY"], {"open +/- half of yesterday's range": williams}),
    123: ("Prior-day high/low breakout", ["QQQ", "SPY"], {"yesterday's high/low + VWAP": prior_hl}),
    124: ("NR7 breakout", ["QQQ"], {"break of an NR7 day's range": nr7}),
    126: ("Morning reversal", ["QQQ"], {"fade 2 x 30-min move at 10:00": morning_rev}),
    128: ("Late-day strength", ["QQQ"], {"close location of the day at 15:30": late_strength}),
}


def study_tqqq2(n, csv_dir, out):
    import research_tqqq as T
    q = load("QQQ", csv_dir)
    wide = {s: S.day_matrix(bars(s, csv_dir)) for s in ("TQQQ", "SQQQ")}

    def frame(**kw):
        rows = []
        for d in q.days:
            p = live2(q, d, **kw)
            C = q.row(q.C, d)
            ch = np.nonzero(p != np.r_[0.0, p[:-1]])[0]
            rows += [(d, i + 1, C[i], int(np.sign(p[i])), q.mult[d]) for i in ch] or [(d, FLAT, C[FLAT - 1], 0, q.mult[d])]
        return pd.DataFrame(rows, columns=["date", "m", "price", "target", "mult"])

    if n == 111:
        variants = {"baseline: LIVE without pressure": dict(filts=()), "LIVE-Q signal": dict()}
        title = "TQQQ / SQQQ with LIVE-Q's signal"
    else:
        variants = {"baseline: hourly, no minute exit (Study 47)": dict(step=60, vwap_exit=False, filts=()),
                    "hourly + pressure": dict(step=60, vwap_exit=False)}
        title = "TQQQ / SQQQ hourly with the pressure filter"
    rows, cols = [], {}
    for name, kw in variants.items():
        sig = frame(**kw)
        real, harsh = T.run(sig, wide, 1.0, "lev", 1.0), T.run(sig, wide, 1.0, "lev", 3.0)
        rows.append((name, real, harsh, sig.groupby("date").size().mean()))
        cols[f"{name} (real)"], cols[f"{name} (harsh)"] = real, harsh
    summarize(n, title, rows, out, pd.DataFrame(cols), " Here: TQQQ / SQQQ, a third of the QQQ exposure, $0.0045 + 1 bp; harsh 3 bp.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--study", type=int, required=True)
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    n, csv = args.study, args.csv_dir
    out = Path(f"/tmp/batch_s{n}_offline") if csv else ROOT / "results"
    if n in (111, 112):
        return study_tqqq2(n, csv, out)
    rows, cols = [], {}
    if n in DAILY:
        title, kind, fn = DAILY[n]
        for sym in ("SPY", "QQQ"):
            X = load(sym, csv)
            pre = f"{sym}: "
            ds = daily_series(X)
            bh = pd.Series(1, index=ds.index)
            rows.append((pre + "buy and hold (reference)", run_close(X, bh, 0.0), run_close(X, bh, X.harsh), 0.0))
            sig = fn(X)
            runner = run_overnight if kind == "overnight" else run_close
            real, harsh = runner(X, sig, 0.0), runner(X, sig, X.harsh)
            rows.append((pre + title, real, harsh, float(sig.diff().abs().mean() if kind == "close" else sig.mean() * 2)))
            cols[f"{pre}{title} (real)"], cols[f"{pre}{title} (harsh)"] = real, harsh
        return summarize(n, title, rows, out, pd.DataFrame(cols), " Here: positions held past the close; orders per day = buys and sells per day.")
    if n in OTHER:
        title, syms, variants = OTHER[n]
    else:
        title, variants = STUDIES.get(n, (None, {}))
        syms = ["QQQ"]
    for sym in syms:
        X = load(sym, csv)
        if n == 131:
            X.other = {"SPY": load("SPY", csv)}
        if n == 130:
            X.other = {"SMH": load("SMH", csv), "XLK": load("XLK", csv)}
        pre = f"{sym}: " if len(syms) > 1 else ""
        base = {d: live2(X, d) for d in X.days}
        rows.append((f"{pre}LIVE-Q (baseline)", run(X, base, 0.0), run(X, base, X.harsh), orders(base)))
        if n == 87 or n in OTHER:
            plain = {d: live2(X, d, filts=()) for d in X.days}
            rows.append((f"{pre}LIVE without pressure (reference)", run(X, plain, 0.0), run(X, plain, X.harsh), orders(plain)))
        if n == 99:
            title = "Fill delay, LIVE-Q (realism, no trials)"
            for k in (1, 2, 5):
                p = {d: delayed(v, k) for d, v in base.items()}
                real, harsh = run(X, p, 0.0), run(X, p, X.harsh)
                rows.append((f"fills {k} minute{'s' if k > 1 else ''} late", real, harsh, orders(p)))
                cols[f"fills {k} min late (real)"], cols[f"fills {k} min late (harsh)"] = real, harsh
            continue
        if n == 100:
            title = "Cost stress, LIVE-Q (realism, no trials)"
            for bp in (1.0, 2.0, 3.0):
                real = run(X, base, bp)
                rows.append((f"+{bp:g} bp per side", real, real, orders(base)))
                cols[f"+{bp:g} bp (real)"] = real
            continue
        if n in (125, 129):
            if n == 125:
                title, name = "Skip a day after three losing days", "skip after 3 losing days"
                r = run(X, base, 0.0)
                bad = (r < 0).astype(int)
                skip = set(r.index[(bad.shift(1) + bad.shift(2) + bad.shift(3)) == 3])
            else:
                title, name = "Skip the day after a shock", "skip after a 2x-range day"
                hi, lo = day_hl(X)
                rg = (hi - lo) / X.daily["open"]
                shock = rg > 2 * rg.rolling(14).mean().shift(1)
                skip = set(shock.index[shock.shift(1, fill_value=False).astype(bool)])
            zero = np.zeros(S.SESSION_MINUTES)
            variants = {name: None}
            pos = {d: (zero if d in skip else v) for d, v in base.items()}
            real, harsh = run(X, pos, 0.0), run(X, pos, X.harsh)
            rows.append((name, real, harsh, orders(pos)))
            cols[f"{name} (real)"], cols[f"{name} (harsh)"] = real, harsh
            continue
        for name, v in variants.items():
            pos = {d: (v(X, d) if callable(v) else live2(X, d, **v)) for d in X.days}
            real, harsh = run(X, pos, 0.0), run(X, pos, X.harsh)
            rows.append((pre + name, real, harsh, orders(pos)))
            cols[f"{pre}{name} (real)"], cols[f"{pre}{name} (harsh)"] = real, harsh
            print(f"{pre}{name} done", flush=True)
    summarize(n, title, rows, out, pd.DataFrame(cols))


if __name__ == "__main__":
    main()
