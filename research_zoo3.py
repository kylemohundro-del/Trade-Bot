"""
Studies 186 to 201, "zoo 3": 225 tests Kyle asked for on Dec 6, 2026 ("225 more tests of your choosing"),
chosen to answer the questions that decide something: do the leads survive small changes to their settings
(a real edge does, a fluke usually does not), when does the QQQ seat work and when not, more ways to read
minute data, the same rules on more symbols, and how to split money across the seats. Every rule below was
written on 2026-12-06 before any of them ran; each variant is one trial (225). Nothing changes the bot
before the February review.

Common rules as research_batch.py / research_zoo2.py. LIVE-Q = the QQQ seat from Dec 7 (half-hour
decisions, minute VWAP exit to 15:30, buying-pressure filter). LIVE = the same without the filter (the
SPY, XLK, SMH, TSLA seats). sigma30 = a normal 30-minute move. "Shock" = yesterday's high-low range over
twice its 14-day average (Study 129).

LEADS, does the edge survive nudges?  (group leads_daily, leads_intraday)
186 IBS (daily): threshold 0.1 and 0.3 on QQQ, SMH, XLK; 0.1, 0.2, 0.3 on SOXX and TQQQ; exit at the next
    open in place of the next close (QQQ, SMH); hold until a close above the prior day's high (QQQ, SMH);
    only above the 200-day average (QQQ, SMH); equal-weight portfolio of QQQ, SMH, XLK, SOXX at 0.2; and a
    5-day hold on QQQ (20)
187 VWAP band trend on TSLA (Study 178): band 0.5, 0.75, 1.25, 1.5 sigma30; entries only to 12:00;
    exit halfway back to VWAP in place of at VWAP (6)
188 Skip after a shock on LIVE-Q: range over 1.5x, 2.5x, 3x normal; skip two days; skip only after a down
    shock; only after an up shock; and the 2x rule on the SPY, XLK, SMH, TSLA seats (10)
189 Volatility breakout on QQQ (Study 122): k = 0.3, 0.4, 0.6, 0.7 of yesterday's range; k 0.5 with a VWAP
    exit; k 0.5 with entries only to 12:00 (6)
190 Overnight hold: QQQ Monday to Thursday nights only; QQQ only after down days; QQQ sold at 10:00 in
    place of 9:31; TQQQ every night (4)

ALLOCATION across the live seats' backtests (computed from results files; group allocation, local)
191 QQQ only; equal risk across the 5 shares seats; live dollars plus options at twice the weight; drop SPY
    and SMH; QQQ 60k + TSLA 20k; monthly inverse-volatility weights; whole book scaled to 10% a year
    volatility; QQQ + options only (8)

MARKET CONDITIONS for LIVE-Q (group regimes)
192 LIVE-Q skipping or keeping only certain days: skip Mondays; skip Fridays; skip monthly option expiry
    (3rd Friday); skip quarterly expiry (3rd Friday of Mar/Jun/Sep/Dec); skip the last trading day of the
    month; skip the first; skip early-close days; only when 14-day volatility is above its 1-year median;
    only below; only when QQQ is above its 200-day average; only below; skip the day after a 2% up day;
    after a 2% down day; only small gaps (under half a daily std); only large gaps; skip December; skip
    July-August; only when SPY's and QQQ's 20-day trends agree; skip after QQQ fell over 3% in 3 days; only
    days when the 10:00 decision gave a side; skip the day after the seat lost more than one sigma30;
    Tuesday to Thursday only; skip Thanksgiving and Christmas weeks; only when yesterday's range was below
    average; only above (25)

MORE SYMBOLS (group megacaps)
193 VWAP band trend (Study 178) on AAPL MSFT NVDA AMZN META GOOGL AVGO NFLX AMD COST (10)
194 First-hour range breakout (Study 173) on the same 10 (10)
195 Prior-day high/low breakout (Study 123) on the same 10 (10)
196 IBS (daily) on the same 10 (10)
197 Overnight hold (daily) on the same 10 (10)
198 On SOXX IWM DIA XLF XLE: VWAP band trend, first-hour range breakout, volatility breakout (15)

OPTIONS SEAT (research_optexits.py --batch3, contracts already downloaded)
199 no entries the day after a shock; entries only when QQQ's 14-day volatility is below its 1-year median;
    entries only at 10:00 and 11:00; entries only on the side the 10:00 decision took; sell at 15:00 (5)

MINUTE DATA, LIVE-Q exits (group minute_exits): in addition to the VWAP exit unless "in place of"
200 trailing stop 1, 1.5, 2 sigma30 from the best price since entry; time stop: out if not in profit after
    60 or 90 minutes; profit target 2 or 3 sigma30; break-even stop after +1 sigma30; out when price comes
    back halfway from the band edge to VWAP; VWAP exit only on above-normal minute volume (in place of);
    out after 3 lower 5-minute highs (longs; mirror for shorts); out when the last 15 minutes moved against
    by more than sigma30 x 0.7; flat at 15:00; flat at 14:00; no entries after 14:30; out when SPY crosses
    its VWAP against; out when the last 5 minutes' close location is below 0.2 (long) / above 0.8; a
    20-minute EMA cross in place of VWAP; a 30-minute low/high break in place of VWAP; the 1.5 sigma30
    trailing stop in place of VWAP; a 0.05 sigma30 VWAP buffer; a 3 x ATR(14 minutes) chandelier stop;
    out when minute RSI(14) crosses 50 against; out when the 5-minute MACD crosses against; out when SMH
    crosses its VWAP against; out when price falls back inside the band edge (26)

MINUTE DATA, LIVE-Q entries (group minute_entries): extra conditions on new entries
201 skip the 10:00 decision; skip 15:30; skip 15:00 and 15:30; longs above the first 30 minutes' high
    (shorts below the low); SPY past its own band on the same side; SPY on the same side of its VWAP; last
    10 minutes moved the trade's way; last 5-minute bar closed in its top third (bottom for shorts); the
    decision minute's volume above its 14-day norm; the day's range so far under 1.5x normal; price within
    one sigma30 of the band edge; price past the band edge for each of the last 3 minutes; pressure above
    0.6 (below 0.4); pressure over 45 minutes; pressure with equal weights in place of volume weights;
    pressure from SMH's bars; longs only; shorts only; later entries only on the side the 10:00 decision
    took; re-entry after a VWAP exit needs pressure above 0.6; last 30 minutes' range above its 14-day norm;
    up-volume share above 0.55 as well; 5-minute EMA 9 above EMA 21 (longs); no VWAP cross in the last 15
    minutes; longs only above the prior close (shorts below); QQQ beating SPY since the open (longs) (26)

SIZING AND THE OTHER SEATS (group sizing_seats)
202 LIVE-Q sized at entry: by pressure strength (1 + 2|cl - 0.5|, 0.5 to 2); 1.5x when barely past the band
    (within 0.5 sigma30), 0.75x beyond; 1.5x for 10:00-11:00 entries, 0.75x after 14:00; 0.5x on days whose
    minute noise so far is above its 14-day norm; 0.5x when 14-day volatility is above its 1-year median;
    1.25x after a winning day for the seat; 1.5x Tuesday to Thursday; 0.5x Mondays and Fridays; 1.25x with
    the 200-day trend; 1.25x with the gap (10)
203 the SPY, XLK, SMH, TSLA seats (LIVE) plus: pressure and the shock skip; 60-minute pressure; pressure
    since the open (12)
204 TQQQ / SQQQ (Study 20 vehicle): hourly + pressure + shock skip; LIVE-Q + shock skip (2)

  python research_zoo3.py --group leads_daily     # leads_daily leads_intraday regimes megacaps minute_exits
                                                  # minute_entries sizing_seats allocation
  python research_zoo3.py --group leads_daily --csv-dir DIR
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
import strategy as S
from research_batch import FLAT, LAST_DEC, bars, f_press, orders, run
from research_batch2 import cl_win, day_hl, prevc, prior_hl, williams
from research_batch2 import load as load_min
from research_zoo2 import ETF_COST, STK_COST, i_vwband, panel, range_break, run_on, run_w, sig_ibs, stateful

ROOT = Path(__file__).parent
DECS30 = set(range(30, LAST_DEC + 1, 30))
MEGA = "AAPL MSFT NVDA AMZN META GOOGL AVGO NFLX AMD COST".split()


def F(X, key, build):
    if key not in X._extra:
        X._extra[key] = build()
    return X._extra[key]


# ---------------------------------------------------------------- the engine: LIVE-Q with switches

def lq(X, d, filts=(f_press,), exits=(), size=None, vwap_exit=True, step=30, skip=None, last_entry=LAST_DEC,
       flat_at=FLAT, vwap_ok=None, buffer=0.0, filt_gone=None):
    out = np.zeros(S.SESSION_MINUTES)
    if skip is not None and skip(X, d):
        return out
    C, VW = X.C.loc[d].values, X.VW.loc[d].values
    ub, lb, _ = X.bands[d]
    s30 = float(X.s30[d])
    decs = set(range(30, LAST_DEC + 1, step))
    st = {"side": 0, "pos": 0.0, "entry": 0.0, "em": 0, "best": 0.0, "gone": 0}
    for m in range(30, flat_at):
        px = C[m - 1]
        side = st["side"]
        if m in decs:
            r = S.decide(px, ub[m - 1], lb[m - 1], VW[m - 1])
            if r != side:
                st["m"], st["r"] = m, r
                use = filt_gone if (filt_gone and st["gone"] == r) else filts
                if r and (m > last_entry or not all(f(X, d, m, r) for f in use)):
                    r = 0
                if r != side:
                    if side:
                        st["side"], st["pos"] = 0, 0.0
                    if r:
                        k = size(X, d, m, r) if size else 1.0
                        st.update(side=r, pos=r * k, entry=px, em=m, best=px, gone=0)
        elif side and m <= LAST_DEC:
            st["best"] = max(st["best"], px) if side > 0 else min(st["best"], px)
            against = (side > 0 and px < VW[m - 1] * (1 - buffer * s30)) or (side < 0 and px > VW[m - 1] * (1 + buffer * s30))
            hit = vwap_exit and against and (vwap_ok is None or vwap_ok(X, d, m))
            if not hit:
                for e in exits:
                    if e(X, d, m, st, C, VW, ub, lb, s30):
                        hit = True
                        break
            if hit:
                st["side"], st["pos"], st["gone"] = 0, 0.0, side
        out[m - 1] = st["pos"]
    return out


def mat(X, key, build):
    return F(X, key, build)


# ---------------------------------------------------------------- day skips (192, 188)

def dts(d):
    return pd.Timestamp(d)


def third_friday(d):
    t = dts(d)
    return t.weekday() == 4 and 15 <= t.day <= 21


def daily_feats(X):
    def b():
        dl = X.daily.copy()
        hi, lo = day_hl(X)
        dl["range"] = (hi - lo) / dl["open"]
        dl["avg_range"] = dl["range"].rolling(14).mean()
        dl["vol14"] = dl["ret"].rolling(14).std()
        dl["vol_med"] = dl["vol14"].rolling(252, min_periods=120).median()
        dl["sma200"] = dl["close"].rolling(200).mean()
        dl["sma20"] = dl["close"].rolling(20).mean()
        dl["ret3"] = dl["close"].pct_change(3)
        dl["minutes"] = (X.V > 0).sum(axis=1)          # early-close days stop trading at 13:00
        return dl
    return F(X, "dfeat", b)


def prev(X, col, d):
    s = daily_feats(X)[col].shift(1)
    return s.get(d, np.nan)


def shock(k=2.0, days=1, direction=0):
    def f(X, d):
        dl = daily_feats(X)
        i = dl.index.get_loc(d)
        for j in range(1, days + 1):
            if i - j < 0:
                continue
            row = dl.iloc[i - j]
            ok = row["range"] > k * dl["avg_range"].iloc[i - j - 1] if i - j - 1 >= 0 else False
            if ok and (direction == 0 or np.sign(row["ret"]) == direction):
                return True
        return False
    return f


def seat_lost(X, d):
    base = F(X, "lq_daily", lambda: run(X, {dd: lq(X, dd) for dd in X.days}, 0.0))
    r = base.shift(1).get(d, np.nan)
    return bool(np.isfinite(r) and r < -float(X.s30[d]))


def spy_agree(X, d):
    o = X.other["SPY"]
    if d not in o.daily.index:
        return True
    q, s = daily_feats(X), daily_feats(o)
    return np.sign(q["close"].shift(1).get(d) - q["sma20"].shift(1).get(d)) != np.sign(s["close"].shift(1).get(d) - s["sma20"].shift(1).get(d))


def first_dec_side(X, d):
    ub, lb, _ = X.bands[d]
    return S.decide(X.C.at[d, 30], ub[29], lb[29], X.VW.at[d, 30])


def holiday_week(d):
    t = dts(d)
    return (t.month == 11 and 22 <= t.day <= 30) or (t.month == 12 and 20 <= t.day <= 31)


SKIPS = {
    "skip Mondays": lambda X, d: dts(d).weekday() == 0,
    "skip Fridays": lambda X, d: dts(d).weekday() == 4,
    "skip monthly option expiry": lambda X, d: third_friday(d),
    "skip quarterly expiry": lambda X, d: third_friday(d) and dts(d).month in (3, 6, 9, 12),
    "skip last trading day of month": lambda X, d: (lambda i: i + 1 < len(X.C.index) and dts(X.C.index[i + 1]).month != dts(d).month)(X.C.index.get_loc(d)),
    "skip first trading day of month": lambda X, d: (lambda i: i > 0 and dts(X.C.index[i - 1]).month != dts(d).month)(X.C.index.get_loc(d)),
    "skip early-close days": lambda X, d: daily_feats(X).at[d, "minutes"] < 300,
    "only high volatility": lambda X, d: not (prev(X, "vol14", d) > prev(X, "vol_med", d)),
    "only low volatility": lambda X, d: not (prev(X, "vol14", d) <= prev(X, "vol_med", d)),
    "only above 200-day": lambda X, d: not (prev(X, "close", d) > prev(X, "sma200", d)),
    "only below 200-day": lambda X, d: not (prev(X, "close", d) <= prev(X, "sma200", d)),
    "skip after a 2% up day": lambda X, d: prev(X, "ret", d) > 0.02,
    "skip after a 2% down day": lambda X, d: prev(X, "ret", d) < -0.02,
    "only small gaps": lambda X, d: not (abs(X.daily.at[d, "open"] / X.daily.at[d, "prev_close"] - 1) < 0.5 * X.sd.get(d, np.nan)),
    "only large gaps": lambda X, d: not (abs(X.daily.at[d, "open"] / X.daily.at[d, "prev_close"] - 1) >= 0.5 * X.sd.get(d, np.nan)),
    "skip December": lambda X, d: dts(d).month == 12,
    "skip July and August": lambda X, d: dts(d).month in (7, 8),
    "only when SPY and QQQ trends agree": spy_agree,
    "skip after a 3% fall in 3 days": lambda X, d: prev(X, "ret3", d) < -0.03,
    "only days the 10:00 decision gave a side": lambda X, d: first_dec_side(X, d) == 0,
    "skip after the seat lost a sigma30": seat_lost,
    "Tuesday to Thursday only": lambda X, d: dts(d).weekday() in (0, 4),
    "skip Thanksgiving and Christmas weeks": lambda X, d: holiday_week(d),
    "only after a below-average range": lambda X, d: not (prev(X, "range", d) < daily_feats(X)["avg_range"].shift(2).get(d, np.nan)),
    "only after an above-average range": lambda X, d: not (prev(X, "range", d) >= daily_feats(X)["avg_range"].shift(2).get(d, np.nan)),
}


# ---------------------------------------------------------------- minute features for exits / entries

def ema_mat(X, span, src="C"):
    return mat(X, f"ema{span}{src}", lambda: getattr(X, src).T.ewm(span=span, adjust=False).mean().T)


def ret_mat(X, k):
    return mat(X, f"ret{k}", lambda: X.C / X.C.shift(k, axis=1) - 1)


def roll_hi(X, k):
    return mat(X, f"hi{k}", lambda: X.H.T.rolling(k, min_periods=1).max().T.shift(1, axis=1))


def roll_lo(X, k):
    return mat(X, f"lo{k}", lambda: X.L.T.rolling(k, min_periods=1).min().T.shift(1, axis=1))


def atr_min(X):
    def b():
        pc = X.C.shift(1, axis=1).fillna(X.C)
        tr = np.maximum(X.H - X.L, np.maximum((X.H - pc).abs(), (X.L - pc).abs()))
        return tr.T.rolling(14, min_periods=1).mean().T
    return mat(X, "atr14", b)


def rsi_min(X):
    def b():
        dlt = X.C.diff(axis=1).fillna(0)
        au = dlt.clip(lower=0).T.ewm(alpha=1 / 14, adjust=False).mean().T
        ad = (-dlt).clip(lower=0).T.ewm(alpha=1 / 14, adjust=False).mean().T
        return 100 - 100 / (1 + au / ad.replace(0, np.nan))
    return mat(X, "rsi14", b)


def five(X):
    """5-minute bar values at every minute (the bar ending at the last multiple of 5)."""
    def b():
        H5 = X.H.T.rolling(5, min_periods=1).max().T
        L5 = X.L.T.rolling(5, min_periods=1).min().T
        V5 = X.V.T.rolling(5, min_periods=1).sum().T
        keep = [c for c in X.C.columns if c % 5 == 0]
        f = lambda M: M[keep].reindex(columns=X.C.columns).ffill(axis=1)
        c5 = X.C[keep]
        macd = c5.T.ewm(span=12, adjust=False).mean().T - c5.T.ewm(span=26, adjust=False).mean().T
        sig = macd.T.ewm(span=9, adjust=False).mean().T
        e9, e21 = c5.T.ewm(span=9, adjust=False).mean().T, c5.T.ewm(span=21, adjust=False).mean().T
        hi5 = H5[keep]
        lower3 = (hi5 < hi5.shift(1, axis=1)) & (hi5.shift(1, axis=1) < hi5.shift(2, axis=1)) & (hi5.shift(2, axis=1) < hi5.shift(3, axis=1))
        lo5 = L5[keep]
        higher3 = (lo5 > lo5.shift(1, axis=1)) & (lo5.shift(1, axis=1) > lo5.shift(2, axis=1)) & (lo5.shift(2, axis=1) > lo5.shift(3, axis=1))
        cl5 = ((X.C - L5) / (H5 - L5).replace(0, np.nan)).fillna(0.5)
        return {"macd": f(macd), "sig": f(sig), "e9": f(e9), "e21": f(e21), "lower3": f(lower3.astype(float)),
                "higher3": f(higher3.astype(float)), "cl5": cl5, "V5": V5}
    return mat(X, "five", b)


def avgv(X):
    return X.feat("avgv")


def other_vw_side(X, key, d, m):
    o = X.other[key]
    if d not in o.C.index:
        return 0
    return int(np.sign(o.C.at[d, m] - o.VW.at[d, m]))


def E_trail(k):
    return lambda X, d, m, st, C, VW, ub, lb, s30: st["side"] * (C[m - 1] / st["best"] - 1) <= -k * s30


def E_time(mins):
    return lambda X, d, m, st, C, VW, ub, lb, s30: m - st["em"] >= mins and st["side"] * (C[m - 1] - st["entry"]) <= 0


def E_target(k):
    return lambda X, d, m, st, C, VW, ub, lb, s30: st["side"] * (C[m - 1] / st["entry"] - 1) >= k * s30


def E_breakeven(X, d, m, st, C, VW, ub, lb, s30):
    return st["side"] * (st["best"] / st["entry"] - 1) >= s30 and st["side"] * (C[m - 1] - st["entry"]) <= 0


def E_halfway(X, d, m, st, C, VW, ub, lb, s30):
    edge = ub[m - 1] if st["side"] > 0 else lb[m - 1]
    mid = (edge + VW[m - 1]) / 2
    return (st["side"] > 0 and C[m - 1] < mid) or (st["side"] < 0 and C[m - 1] > mid)


def E_lower3(X, d, m, st, *a):
    f = five(X)
    return bool(f["lower3" if st["side"] > 0 else "higher3"].at[d, m] > 0)


def E_mom15(X, d, m, st, C, VW, ub, lb, s30):
    r = ret_mat(X, 15).at[d, m]
    return np.isfinite(r) and st["side"] * r < -0.7 * s30


def E_spy_vwap(X, d, m, st, *a):
    s = other_vw_side(X, "SPY", d, m)
    return s != 0 and s == -st["side"]


def E_smh_vwap(X, d, m, st, *a):
    s = other_vw_side(X, "SMH", d, m)
    return s != 0 and s == -st["side"]


def E_cl5(X, d, m, st, *a):
    c = five(X)["cl5"].at[d, m]
    return (st["side"] > 0 and c < 0.2) or (st["side"] < 0 and c > 0.8)


def E_ema20(X, d, m, st, C, *a):
    e = ema_mat(X, 20).at[d, m]
    return (st["side"] > 0 and C[m - 1] < e) or (st["side"] < 0 and C[m - 1] > e)


def E_donch30(X, d, m, st, C, *a):
    return (st["side"] > 0 and C[m - 1] < roll_lo(X, 30).at[d, m]) or (st["side"] < 0 and C[m - 1] > roll_hi(X, 30).at[d, m])


def E_chandelier(X, d, m, st, C, *a):
    a3 = 3 * atr_min(X).at[d, m]
    return (st["side"] > 0 and C[m - 1] < st["best"] - a3) or (st["side"] < 0 and C[m - 1] > st["best"] + a3)


def E_rsi50(X, d, m, st, *a):
    r = rsi_min(X).at[d, m]
    return (st["side"] > 0 and r < 50) or (st["side"] < 0 and r > 50)


def E_macd5(X, d, m, st, *a):
    f = five(X)
    df = f["macd"].at[d, m] - f["sig"].at[d, m]
    return np.isfinite(df) and st["side"] * df < 0


def E_inband(X, d, m, st, C, VW, ub, lb, s30):
    return (st["side"] > 0 and C[m - 1] < ub[m - 1]) or (st["side"] < 0 and C[m - 1] > lb[m - 1])


def vwap_volume_ok(X, d, m):
    a = avgv(X).at[d, m]
    return bool(np.isfinite(a) and X.V.at[d, m] > a)


# entry filters (on top of f_press unless replaced)
def F_firstrange(X, d, m, r):
    h, lo = mat(X, "or30", lambda: (X.H.loc[:, 1:30].max(axis=1), X.L.loc[:, 1:30].min(axis=1)))
    px = X.C.at[d, m]
    return px > h[d] if r > 0 else px < lo[d]


def F_spy_band(X, d, m, r):
    o = X.other["SPY"]
    if d not in o.bands:
        return False
    return S.decide(o.C.at[d, m], o.bands[d][0][m - 1], o.bands[d][1][m - 1], o.VW.at[d, m]) == r


def F_spy_vwap(X, d, m, r):
    return other_vw_side(X, "SPY", d, m) == r


def F_last10(X, d, m, r):
    v = ret_mat(X, 10).at[d, m]
    return np.isfinite(v) and r * v > 0


def F_bar5(X, d, m, r):
    c = five(X)["cl5"].at[d, m]
    return c > 2 / 3 if r > 0 else c < 1 / 3


def F_minvol(X, d, m, r):
    return vwap_volume_ok(X, d, m)


def F_notexhausted(X, d, m, r):
    rg, avg = mat(X, "rangeso", lambda: ((X.H.cummax(axis=1) - X.L.cummin(axis=1)).div(X.daily["open"], axis=0),
                                         ((X.H.cummax(axis=1) - X.L.cummin(axis=1)).div(X.daily["open"], axis=0)).rolling(14).mean().shift(1)))
    a = avg.at[d, m]
    return bool(np.isfinite(a) and rg.at[d, m] < 1.5 * a)


def F_near_edge(X, d, m, r):
    ub, lb, _ = X.bands[d]
    px, s = X.C.at[d, m], float(X.s30[d])
    return (px / ub[m - 1] - 1 <= s) if r > 0 else (1 - px / lb[m - 1] <= s)


def F_past3(X, d, m, r):
    ub, lb, _ = X.bands[d]
    c = X.C.loc[d].values
    return all((c[k - 1] > ub[k - 1]) if r > 0 else (c[k - 1] < lb[k - 1]) for k in (m - 2, m - 1, m))


def F_cl(w, hi=0.5, eq=False, src=None):
    def f(X, d, m, r):
        Y = X.other[src] if src else X
        if d not in Y.C.index:
            return False
        if eq:
            v = mat(Y, f"cleq{w}", lambda: ((Y.C - Y.L) / (Y.H - Y.L).replace(0, np.nan)).fillna(0.5).T.rolling(w, min_periods=1).mean().T).at[d, m]
        else:
            v = cl_win(Y, w).at[d, m]
        return v > hi if r > 0 else v < 1 - hi
    return f


def F_side(s):
    return lambda X, d, m, r: r == s


def F_day_side(X, d, m, r):
    return m == 30 or first_dec_side(X, d) == r


def F_atrexp(X, d, m, r):
    rg, avg = mat(X, "rng30", lambda: ((X.H.T.rolling(30, min_periods=1).max().T - X.L.T.rolling(30, min_periods=1).min().T),
                                       (X.H.T.rolling(30, min_periods=1).max().T - X.L.T.rolling(30, min_periods=1).min().T).rolling(14).mean().shift(1)))
    a = avg.at[d, m]
    return bool(np.isfinite(a) and rg.at[d, m] > a)


def F_upvol(th):
    def f(X, d, m, r):
        def b():
            up = X.V.where(X.C > prevc(X), 0.0)
            return (up.T.rolling(30, min_periods=1).sum().T / X.V.T.rolling(30, min_periods=1).sum().T.replace(0, np.nan)).fillna(0.5)
        v = mat(X, "upvol30", b).at[d, m]
        return v > th if r > 0 else v < 1 - th
    return f


def F_ema5(X, d, m, r):
    f = five(X)
    return f["e9"].at[d, m] > f["e21"].at[d, m] if r > 0 else f["e9"].at[d, m] < f["e21"].at[d, m]


def F_novwapcross(X, d, m, r):
    def b():
        sgn = np.sign(X.C - X.VW)
        ch = (sgn != sgn.shift(1, axis=1)).astype(float)
        ch[1] = 0
        return ch.T.rolling(15, min_periods=1).sum().T
    return mat(X, "vwx15", b).at[d, m] == 0


def F_prevclose(X, d, m, r):
    pc = X.daily.at[d, "prev_close"]
    return X.C.at[d, m] > pc if r > 0 else X.C.at[d, m] < pc


def F_beat_spy(X, d, m, r):
    o = X.other["SPY"]
    if d not in o.C.index:
        return False
    rq = X.C.at[d, m] / X.daily.at[d, "open"] - 1
    rs = o.C.at[d, m] / o.daily.at[d, "open"] - 1
    return rq > rs if r > 0 else rq < rs


# sizing (202)
def Z_press(X, d, m, r):
    return float(np.clip(1 + 2 * abs(cl_win(X, 30).at[d, m] - 0.5), 0.5, 2.0))


def Z_edge(X, d, m, r):
    ub, lb, _ = X.bands[d]
    px, s = X.C.at[d, m], float(X.s30[d])
    dist = (px / ub[m - 1] - 1) if r > 0 else (1 - px / lb[m - 1])
    return 1.5 if dist <= 0.5 * s else 0.75


def Z_time(X, d, m, r):
    return 1.5 if m <= 90 else 0.75 if m >= 270 else 1.0


def Z_noise(X, d, m, r):
    n = X.feat("noise")
    t, ref = n["today"].at[d, m], n["ref"].get(d, np.nan)
    return 0.5 if (np.isfinite(ref) and t > ref) else 1.0


def Z_vol(X, d, m, r):
    return 0.5 if prev(X, "vol14", d) > prev(X, "vol_med", d) else 1.0


def Z_afterwin(X, d, m, r):
    base = F(X, "lq_daily", lambda: run(X, {dd: lq(X, dd) for dd in X.days}, 0.0))
    v = base.shift(1).get(d, np.nan)
    return 1.25 if (np.isfinite(v) and v > 0) else 1.0


def Z_midweek(X, d, m, r):
    return 1.5 if dts(d).weekday() in (1, 2, 3) else 1.0


def Z_edges(X, d, m, r):
    return 0.5 if dts(d).weekday() in (0, 4) else 1.0


def Z_trend(X, d, m, r):
    up = prev(X, "close", d) > prev(X, "sma200", d)
    return 1.25 if (up and r > 0) or ((not up) and r < 0) else 1.0


def Z_gap(X, d, m, r):
    g = X.daily.at[d, "open"] / X.daily.at[d, "prev_close"] - 1
    return 1.25 if np.sign(g) == r else 1.0


# ---------------------------------------------------------------- groups

def intraday_res(X, variants, base_kw=None, base_name="LIVE-Q (baseline)"):
    res = {}
    base = {d: lq(X, d, **(base_kw or {})) for d in X.days}
    ref = (run(X, base, 0.0), run(X, base, X.harsh), orders(base))
    for name, kw in variants.items():
        pos = {d: (kw(X, d) if callable(kw) else lq(X, d, **kw)) for d in X.days}
        res[name] = (run(X, pos, 0.0), run(X, pos, X.harsh), orders(pos))
        print(f"{name} done", flush=True)
    return res, {base_name: ref}


def g_leads_daily(csv):
    P = panel(["QQQ", "SMH", "XLK", "SOXX", "TQQQ"], csv)
    C = P["close"]
    C = C[C.index >= pd.Timestamp("2016-01-01").date()]
    P = {k: v.reindex(C.index) for k, v in P.items()}
    O = P["open"]
    res = {}

    def add(name, w, kind="close"):
        f = (lambda b: run_on(w, C, O, b)) if kind == "overnight" else (lambda b: run_w(w, C, b))
        res[name] = (f(ETF_COST[0]), f(ETF_COST[1]), float(w.diff().abs().sum(axis=1).mean()))

    ibs = lambda s: (C[s] - P["low"][s]) / (P["high"][s] - P["low"][s]).replace(0, np.nan)
    for s in ("QQQ", "SMH", "XLK"):
        for t in (0.1, 0.3):
            add(f"186 IBS {s} below {t}", pd.DataFrame({s: (ibs(s) < t).astype(float)}))
    for s in ("SOXX", "TQQQ"):
        if s in C:
            for t in (0.1, 0.2, 0.3):
                add(f"186 IBS {s} below {t}", pd.DataFrame({s: (ibs(s) < t).astype(float)}))
    for s in ("QQQ", "SMH"):
        add(f"186 IBS {s}, sold at the next open", pd.DataFrame({s: (ibs(s) < 0.2).astype(float)}), "overnight")
    for s in ("QQQ", "SMH"):
        hi_prev = P["high"][s].shift(1)
        add(f"186 IBS {s}, held until a close above the prior high", pd.DataFrame({s: stateful(ibs(s) < 0.2, C[s] > hi_prev, 10)}))
    for s in ("QQQ", "SMH"):
        add(f"186 IBS {s}, only above the 200-day", pd.DataFrame({s: ((ibs(s) < 0.2) & (C[s] > C[s].rolling(200).mean())).astype(float)}))
    four = [s for s in ("QQQ", "SMH", "XLK", "SOXX") if s in C]
    add("186 IBS portfolio QQQ SMH XLK SOXX", pd.DataFrame({s: (ibs(s) < 0.2).astype(float) / len(four) for s in four}))
    add("186 IBS QQQ, 5-day hold", pd.DataFrame({"QQQ": stateful(ibs("QQQ") < 0.2, pd.Series(False, index=C.index), 5)}))
    wd = pd.Series([dts(d).weekday() for d in C.index], index=C.index)
    add("190 overnight QQQ, Monday to Thursday nights", pd.DataFrame({"QQQ": (wd <= 3).astype(float)}), "overnight")
    add("190 overnight QQQ, after down days", pd.DataFrame({"QQQ": (C["QQQ"] < C["QQQ"].shift(1)).astype(float)}), "overnight")
    if "TQQQ" in C:
        add("190 overnight TQQQ", pd.DataFrame({"TQQQ": C["TQQQ"].notna().astype(float)}), "overnight")
    return res, {}


def g_leads_intraday(csv):
    res, refs = {}, {}
    T = load_min("TSLA", csv)

    def band(k, until=LAST_DEC, half=False):
        def f(X, d):
            c, vw, s30 = X.C.loc[d].values, X.VW.loc[d].values, float(X.s30[d])
            out, side = np.zeros(390), 0
            for m in range(30, FLAT):
                px, v = c[m - 1], vw[m - 1]
                lvl = v * (1 + side * k * s30 / 2) if half else v
                if side and m <= LAST_DEC and side * (px - lvl) < 0:
                    side = 0
                elif not side and m <= until:
                    side = 1 if px > v * (1 + k * s30) else -1 if px < v * (1 - k * s30) else 0
                out[m - 1] = side
            return out
        return f
    v = {f"187 VWAP band TSLA {k} sigma30": band(k) for k in (0.5, 0.75, 1.25, 1.5)}
    v["187 VWAP band TSLA, entries to 12:00"] = band(1.0, until=150)
    v["187 VWAP band TSLA, exit halfway to VWAP"] = band(1.0, half=True)
    r, _ = intraday_res(T, v)
    res.update(r)
    Q = load_min("QQQ", csv)
    v = {"188 shock 1.5x": dict(skip=shock(1.5)), "188 shock 2.5x": dict(skip=shock(2.5)), "188 shock 3x": dict(skip=shock(3.0)),
         "188 shock 2x, skip two days": dict(skip=shock(2.0, 2)), "188 shock 2x, down shocks only": dict(skip=shock(2.0, 1, -1)),
         "188 shock 2x, up shocks only": dict(skip=shock(2.0, 1, 1))}

    def wb(k, vwap=False, until=LAST_DEC):
        def f(X, d):
            hi, lo = day_hl(X)
            i = X.C.index.get_loc(d)
            out = np.zeros(390)
            if i == 0:
                return out
            rng = hi[X.C.index[i - 1]] - lo[X.C.index[i - 1]]
            o, c, vw = X.daily.at[d, "open"], X.C.loc[d].values, X.VW.loc[d].values
            side = 0
            for m in range(1, FLAT):
                if not side and m <= until:
                    side = 1 if c[m - 1] > o + k * rng else -1 if c[m - 1] < o - k * rng else 0
                elif side and vwap and m <= LAST_DEC and side * (c[m - 1] - vw[m - 1]) < 0:
                    out[m - 1:] = 0
                    break
                out[m - 1] = side
            return out
        return f
    for k in (0.3, 0.4, 0.6, 0.7):
        v[f"189 volatility breakout QQQ k={k}"] = wb(k)
    v["189 volatility breakout QQQ, VWAP exit"] = wb(0.5, vwap=True)
    v["189 volatility breakout QQQ, entries to 12:00"] = wb(0.5, until=150)

    r, ref = intraday_res(Q, v)
    res.update(r)
    refs.update(ref)
    for s in ("SPY", "XLK", "SMH", "TSLA"):
        X = T if s == "TSLA" else load_min(s, csv)
        r, ref = intraday_res(X, {f"188 shock 2x on the {s} seat": dict(filts=(), skip=shock(2.0))}, base_kw=dict(filts=()), base_name=f"LIVE {s} (baseline)")
        res.update(r)
        refs.update(ref)
    # 190: QQQ bought at 15:55, sold at 10:00 the next day (minute data)
    days = Q.days
    out_r, out_h = {}, {}
    for i in range(1, len(days)):
        t, n = days[i - 1], days[i]
        k = Q.mult[t]
        px0, px1 = Q.C.at[t, FLAT], Q.C.at[n, 30]
        cost = 2 * k * 0.0045 / px0
        out_r[n] = k * (px1 / px0 - 1) - cost
        out_h[n] = out_r[n] - 2 * k * 1e-4
    res["190 overnight QQQ, sold at 10:00"] = (pd.Series(out_r), pd.Series(out_h), 2.0)
    return res, refs


def g_regimes(csv):
    Q = load_min("QQQ", csv)
    Q.other = {"SPY": load_min("SPY", csv)}
    return intraday_res(Q, {f"192 {k}": dict(skip=f) for k, f in SKIPS.items()})


def g_megacaps(csv):
    res = {}
    for s in MEGA:
        try:
            X = load_min(s, csv)
        except Exception as e:
            print(f"{s}: no minute data ({type(e).__name__})", flush=True)
            continue
        X.harsh = 3.0
        for name, fn in ((f"193 VWAP band {s}", i_vwband), (f"194 first-hour range {s}", lambda x, d: range_break(x, d, 60, 61)),
                         (f"195 prior-day high/low {s}", prior_hl)):
            pos = {d: fn(X, d) for d in X.days}
            res[name] = (run(X, pos, 0.0), run(X, pos, X.harsh), orders(pos))
        print(f"{s} intraday done", flush=True)
    for s in "SOXX IWM DIA XLF XLE".split():
        try:
            X = load_min(s, csv)
        except Exception as e:
            print(f"{s}: no minute data ({type(e).__name__})", flush=True)
            continue
        for name, fn in ((f"198 VWAP band {s}", i_vwband), (f"198 first-hour range {s}", lambda x, d: range_break(x, d, 60, 61)),
                         (f"198 volatility breakout {s}", williams)):
            pos = {d: fn(X, d) for d in X.days}
            res[name] = (run(X, pos, 0.0), run(X, pos, X.harsh), orders(pos))
        print(f"{s} done", flush=True)
    P = panel(MEGA, csv if not csv else csv.replace("_min", "_csv"))
    C = P["close"]
    C = C[C.index >= pd.Timestamp("2016-01-01").date()]
    P = {k: v.reindex(C.index) for k, v in P.items()}
    for s in MEGA:
        if s not in C:
            continue
        w = pd.DataFrame({s: sig_ibs(P, s)})
        res[f"196 IBS {s}"] = (run_w(w, C, STK_COST[0]), run_w(w, C, STK_COST[1]), float(w.diff().abs().sum(axis=1).mean()))
        w = pd.DataFrame({s: C[s].notna().astype(float)})
        res[f"197 overnight {s}"] = (run_on(w, C, P["open"], STK_COST[0]), run_on(w, C, P["open"], STK_COST[1]), 2.0)
    return res, {}


def g_minute_exits(csv):
    Q = load_min("QQQ", csv)
    Q.other = {"SPY": load_min("SPY", csv), "SMH": load_min("SMH", csv)}
    v = {
        "200 trailing 1 sigma30": dict(exits=(E_trail(1.0),)), "200 trailing 1.5 sigma30": dict(exits=(E_trail(1.5),)),
        "200 trailing 2 sigma30": dict(exits=(E_trail(2.0),)), "200 time stop 60 min": dict(exits=(E_time(60),)),
        "200 time stop 90 min": dict(exits=(E_time(90),)), "200 target 2 sigma30": dict(exits=(E_target(2.0),)),
        "200 target 3 sigma30": dict(exits=(E_target(3.0),)), "200 break-even after +1 sigma30": dict(exits=(E_breakeven,)),
        "200 out halfway from band to VWAP": dict(exits=(E_halfway,)), "200 VWAP exit only on heavy volume": dict(vwap_ok=vwap_volume_ok),
        "200 out after 3 lower 5-min highs": dict(exits=(E_lower3,)), "200 out on a 15-min move against": dict(exits=(E_mom15,)),
        "200 flat at 15:00": dict(flat_at=330), "200 flat at 14:00": dict(flat_at=270), "200 no entries after 14:30": dict(last_entry=300),
        "200 out when SPY crosses its VWAP": dict(exits=(E_spy_vwap,)), "200 out on a weak 5-min close location": dict(exits=(E_cl5,)),
        "200 EMA20 in place of VWAP": dict(vwap_exit=False, exits=(E_ema20,)), "200 30-min low/high in place of VWAP": dict(vwap_exit=False, exits=(E_donch30,)),
        "200 trailing 1.5 sigma30 in place of VWAP": dict(vwap_exit=False, exits=(E_trail(1.5),)), "200 VWAP buffer 0.05 sigma30": dict(buffer=0.05),
        "200 chandelier 3 ATR": dict(exits=(E_chandelier,)), "200 out on minute RSI 50": dict(exits=(E_rsi50,)),
        "200 out on 5-min MACD cross": dict(exits=(E_macd5,)), "200 out when SMH crosses its VWAP": dict(exits=(E_smh_vwap,)),
        "200 out back inside the band edge": dict(exits=(E_inband,)),
    }
    return intraday_res(Q, v)


def g_minute_entries(csv):
    Q = load_min("QQQ", csv)
    Q.other = {"SPY": load_min("SPY", csv), "SMH": load_min("SMH", csv)}
    P = (f_press,)
    v = {
        "201 skip the 10:00 decision": dict(filts=P + (lambda X, d, m, r: m != 30,)),
        "201 skip 15:30": dict(last_entry=330), "201 skip 15:00 and 15:30": dict(last_entry=300),
        "201 beyond the first 30 minutes' range": dict(filts=P + (F_firstrange,)), "201 SPY past its band too": dict(filts=P + (F_spy_band,)),
        "201 SPY on the same side of VWAP": dict(filts=P + (F_spy_vwap,)), "201 last 10 minutes agree": dict(filts=P + (F_last10,)),
        "201 strong last 5-min bar": dict(filts=P + (F_bar5,)), "201 decision-minute volume above normal": dict(filts=P + (F_minvol,)),
        "201 day not exhausted": dict(filts=P + (F_notexhausted,)), "201 within a sigma30 of the band": dict(filts=P + (F_near_edge,)),
        "201 past the band 3 minutes": dict(filts=P + (F_past3,)), "201 pressure 0.6": dict(filts=(F_cl(30, 0.6),)),
        "201 pressure 45 minutes": dict(filts=(F_cl(45),)), "201 pressure equal-weighted": dict(filts=(F_cl(30, eq=True),)),
        "201 pressure from SMH": dict(filts=(F_cl(30, src="SMH"),)), "201 longs only": dict(filts=P + (F_side(1),)),
        "201 shorts only": dict(filts=P + (F_side(-1),)), "201 with the 10:00 side": dict(filts=P + (F_day_side,)),
        "201 30-min range above normal": dict(filts=P + (F_atrexp,)), "201 up-volume 0.55 too": dict(filts=P + (F_upvol(0.55),)),
        "201 5-min EMA 9/21 agrees": dict(filts=P + (F_ema5,)), "201 no VWAP cross in 15 minutes": dict(filts=P + (F_novwapcross,)),
        "201 beyond the prior close": dict(filts=P + (F_prevclose,)), "201 QQQ beating SPY": dict(filts=P + (F_beat_spy,)),
    }

    v["201 re-entry needs pressure 0.6"] = dict(filt_gone=(F_cl(30, 0.6),))
    return intraday_res(Q, v)


def g_sizing_seats(csv):
    Q = load_min("QQQ", csv)
    res, refs = intraday_res(Q, {
        "202 size by pressure strength": dict(size=Z_press), "202 size by distance past the band": dict(size=Z_edge),
        "202 size by time of day": dict(size=Z_time), "202 half size on noisy days": dict(size=Z_noise),
        "202 half size in high volatility": dict(size=Z_vol), "202 1.25x after a winning day": dict(size=Z_afterwin),
        "202 1.5x midweek": dict(size=Z_midweek), "202 half size Mondays and Fridays": dict(size=Z_edges),
        "202 1.25x with the 200-day trend": dict(size=Z_trend), "202 1.25x with the gap": dict(size=Z_gap)})
    for s in ("SPY", "XLK", "SMH", "TSLA"):
        X = load_min(s, csv)
        r, ref = intraday_res(X, {f"203 {s} + pressure + shock skip": dict(filts=(f_press,), skip=shock(2.0)),
                                  f"203 {s} + 60-min pressure": dict(filts=(F_cl(60),)),
                                  f"203 {s} + pressure since the open": dict(filts=(lambda X_, d, m, r: (lambda v: v > 0.5 if r > 0 else v < 0.5)(
                                      mat(X_, "clday", lambda: (((X_.C - X_.L) / (X_.H - X_.L).replace(0, np.nan)).fillna(0.5) * X_.V).cumsum(axis=1)
                                          / X_.V.cumsum(axis=1).replace(0, np.nan)).at[d, m]),))},
                              base_kw=dict(filts=()), base_name=f"LIVE {s} (baseline)")
        res.update(r)
        refs.update(ref)
    import research_tqqq as T
    wide = {s: S.day_matrix(bars(s, csv)) for s in ("TQQQ", "SQQQ")}
    for name, kw in (("204 TQQQ hourly + pressure + shock skip", dict(step=60, vwap_exit=False, skip=shock(2.0))),
                     ("204 TQQQ LIVE-Q + shock skip", dict(skip=shock(2.0)))):
        rows = []
        for d in Q.days:
            p = lq(Q, d, **kw)
            ch = np.nonzero(p != np.r_[0.0, p[:-1]])[0]
            rows += [(d, i + 1, Q.C.at[d, i + 1], int(np.sign(p[i])), Q.mult[d]) for i in ch] or [(d, FLAT, Q.C.at[d, FLAT], 0, Q.mult[d])]
        sig = pd.DataFrame(rows, columns=["date", "m", "price", "target", "mult"])
        res[name] = (T.run(sig, wide, 1.0, "lev", 1.0), T.run(sig, wide, 1.0, "lev", 3.0), sig.groupby("date").size().mean())
    return res, refs


def g_allocation(csv):
    def rd(f, c):
        x = pd.read_csv(ROOT / "results" / f, index_col=0, parse_dates=True)[c]
        x.index = pd.Index(x.index.date)
        return x
    q = rd("batch_s71_daily_returns.csv", "close location agrees (real)")
    seats = {"QQQ": q}
    for s in ("spy", "xlk", "smh", "tsla"):
        seats[s.upper()] = rd(f"exits_{s}_daily_returns.csv", "B: exit on a VWAP cross (real)").reindex(q.index).fillna(0)
    t = pd.read_csv(ROOT / "results" / "optexits_vwap_trades.csv")
    t = t[(t["cost"] == "alpaca") & t["key"].str.startswith("G")]
    opt = t.groupby(pd.to_datetime(t["date"]).dt.date)["r"].sum() * 0.0875
    opt = opt[opt.index >= min(opt.index)].reindex([d for d in q.index if d >= min(opt.index)]).fillna(0).reindex(q.index)
    D = pd.DataFrame(seats)
    live = {"QQQ": 60, "SPY": 5, "XLK": 5, "SMH": 5, "TSLA": 5}
    dollars = lambda w: sum(D[k] * v for k, v in w.items()) / sum(w.values())
    vol = D.rolling(60).std().shift(1)
    res = {}

    def add(name, r):
        res[name] = (r, r, 0.0)
    add("191 QQQ only", D["QQQ"])
    iv = (1 / vol).div((1 / vol).sum(axis=1), axis=0)
    add("191 equal risk across the 5 shares seats", (D * iv).sum(axis=1))
    add("191 live dollars + options at twice the weight", (dollars(live) * 80 + opt * 20) / 100)
    add("191 drop SPY and SMH", dollars({"QQQ": 60, "XLK": 5, "TSLA": 5}))
    add("191 QQQ 60k + TSLA 20k", dollars({"QQQ": 60, "TSLA": 20}))
    me = pd.Series([pd.Timestamp(d).to_period("M") for d in D.index], index=D.index)
    ivm = iv.where(me != me.shift(-1)).ffill().shift(1)
    add("191 monthly inverse-volatility weights", (D * ivm).sum(axis=1))
    book = dollars(live)
    add("191 book scaled to 10% a year", book * (0.10 / np.sqrt(252) / book.rolling(60).std().shift(1)).clip(upper=3))
    add("191 QQQ + options only", (D["QQQ"] * 60 + opt * 10) / 70)
    return res, {"live dollars (reference)": (dollars(live), dollars(live), 0.0)}


GROUPS = {"leads_daily": g_leads_daily, "leads_intraday": g_leads_intraday, "regimes": g_regimes, "megacaps": g_megacaps,
          "minute_exits": g_minute_exits, "minute_entries": g_minute_entries, "sizing_seats": g_sizing_seats, "allocation": g_allocation}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--group", required=True, choices=list(GROUPS))
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/zoo3_offline") if args.csv_dir else ROOT / "results"
    res, refs = GROUPS[args.group](args.csv_dir)
    cols = {}
    L = [f"# Zoo 3, {args.group}: {len(res)} tests", "", f"Rules fixed before the run (top of research_zoo3.py). Split at {R.UNSEEN_FROM}.", "",
         "| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |", "|---|---|---|---|---|"]
    for name, (real, harsh, turn) in list(refs.items()) + list(res.items()):
        real, harsh = real.copy(), harsh.copy()
        real.index, harsh.index = pd.Index(real.index), pd.Index(harsh.index)
        a, u = R.split(real.dropna())
        h = R.split(harsh.dropna())[1]
        L.append(f"| {name} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {turn:.2f} |")
        if name in res:
            cols[f"{name} (real)"], cols[f"{name} (harsh)"] = real, harsh
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(cols).sort_index().to_csv(out / f"zoo3_{args.group}_daily_returns.csv")
    (out / f"zoo3_{args.group}_summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
