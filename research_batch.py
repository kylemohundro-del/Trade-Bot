"""
Studies 62 to 80: a batch Kyle asked for on Dec 6, 2026 ("run 20 studies"), with Study 61 (options sizing,
research_optexits.py --sizing). Priority, per Kyle's standing rule: better ways to READ minute data.

Every rule below was written on 2026-12-06 before any of these studies ran. Each variant is one trial.

Common to all, unless a study says otherwise
  QQQ. Size: the live volatility sizing at 1x (strategy.size_multiplier). Flat at 15:55. Costs $0.0045 a
  share; harsh adds 1 bp per side for an ETF, 3 bp for TSLA. Pick half before 2024-05-01.
  sigma30 = "a normal 30-minute move": 14-day std of daily close-to-close log returns up to yesterday,
  times sqrt(30/390). LIVE = what the bot runs from Dec 7: decisions every 30 minutes 10:00 to 15:30
  (strategy.decide), plus the minute VWAP-cross exit (Study 51 rule B) between decisions up to 15:30.
  A "new entry" is a decision that moves the seat from flat or from the other side into a side.

 62  LIVE, but the minute VWAP exit keeps acting from 15:31 to 15:54. QQQ, SPY, XLK, SMH, TSLA. (5 trials)
 63  LIVE, but the VWAP exit needs price beyond VWAP by more than k x sigma30: A k=0.10, B k=0.25. (2)
 64  LIVE, but the VWAP exit needs N minutes in a row on the wrong side: A N=3, B N=5. (2)
 65  LIVE, but no VWAP exit in the first 10 minutes after an entry. (1)
 66  LIVE, plus minute re-entry: after a VWAP exit, buy back the same side the first minute the live rule
     says that side again (band and VWAP), before the next decision. The other side only at decisions. (1)
 67  LIVE, plus add to winners (Kyle's question): once per trade, the first minute price is k x sigma30 in
     the trade's favor from the entry, add 50% more shares; everything leaves together. A k=1, B k=2. (2)
 68  LIVE, plus a choppiness filter: count VWAP crosses since the open (minutes whose close is on the other
     side of VWAP from the previous minute's). Skip a new entry (stay or go flat) when crosses per hour so
     far exceed A 4, B 8. (2)
 69  LIVE, plus an efficiency filter: ER = |price - open| / sum of absolute minute moves since the open.
     A new entry only if ER is above its median at the same minute over the previous 20 days. (1)
 70  LIVE, plus relative volume: a new entry only if volume over the last 30 minutes beats its average
     for the same 30 minutes over the previous 14 days. (1)
 71  LIVE, plus buying pressure: volume-weighted close location ((close-low)/(high-low)) over the last
     30 minutes; a new long only above 0.5, a new short only below 0.5. (1)
 72  LIVE, sized each trade by today's minute noise: size x clip(ref / today, 0.5, 2), where today = std of
     1-minute log returns from the open to the entry minute, ref = mean of each day's full-session std
     over the previous 14 days. (1)
 73  LIVE, plus a volume-spike exit: also exit when one minute's volume is over 5x its average for that
     minute over the previous 14 days and that minute moved against the position. (1)
 74  Market intraday momentum (Gao, Han, Li, Zhou 2018, JFE): at 15:30 take the side of the return from the
     prior close to 10:00 (A), or only when that and the 15:00-15:30 return agree (B); flat 15:55.
     SPY and QQQ. (4)
 75  Opening range breakout (Zarattini and Aziz 2023): first N minutes up (close above open) = long at the
     minute-N close, stop at the range low; down = short, stop at the range high; equal = no trade.
     Target 10x the risk, else flat 15:55. Stop and target checked on minute closes. N = 5, 15, 30. (3)
 76  Late-day VWAP reversion, SPY: 13:00 to 15:30, when price is more than k x sigma30 from VWAP, take the
     side back toward VWAP; exit the minute price reaches VWAP, or 15:55. A k=2, B k=3. (2)
 77  Gap fade: open more than one 14-day daily std from the prior close = at the 9:31 close take the side
     toward the prior close; exit when price reaches it, or 15:55. QQQ and SPY. (2)
 78  Intraday seasonality (Heston, Korajczyk, Sadka 2010, JF): each half hour from 10:00 to 15:55 hold the
     side of that same half hour's average return over the previous 20 days. SPY and QQQ. (2)
 79  QQQ hourly signal (Study 47) plus the minute VWAP exit, traded through TQQQ / SQQQ as Study 20 (a third
     of the QQQ exposure, capped at the account), $0.0045 + 1 bp, harsh 3 bp. (1)
 80  Minute-native noise band: band = max/min(open, prior close) x (1 +/- 0.8 x s x sqrt(m)), where s is the
     std of today's 1-minute log returns up to minute m (today's own noise, re-read every minute), in place
     of the 14-day average move. Same VWAP condition, decisions and VWAP exit as LIVE. (1)

 81  (written 2026-12-06 after Studies 61-80, before its run) Study 71's buying-pressure filter on the other
     live shares seats, SPY, XLK, SMH, TSLA, to see whether the QQQ result is general. (4)

 82  (written 2026-12-06 before its run) The version of Study 71's filter the live bot can compute from exact
     data: the free feed has full-market minute bars only once they are 15 minutes old, so the 30-minute
     window ends 16 minutes before the decision (minutes m-45 to m-16; at 10:00, 9:31 to 9:44). Same 0.5
     test. QQQ, SPY, XLK, SMH, TSLA. (5)

 83  (written 2026-12-06 before its run, after Study 82 showed the value sits in the last 15 minutes) Study 71's
     filter exactly as the live bot would see it: the 15 older minutes of the window from full-market (SIP)
     bars, the newest 15 from IEX bars (one exchange, real time on the free plan) with IEX volume scaled by
     the day's SIP/IEX volume ratio so far, as bot.intraday_bars does. Days with IEX history only; the LIVE
     baseline is rerun on the same days. QQQ, SPY, XLK, SMH, TSLA. (5)

  python research_batch.py --study 62            # on GitHub; writes results/batch_s62_*
  python research_batch.py --study 62 --csv-dir DIR   # offline: DIR/<SYM>.csv; writes to /tmp
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
import strategy as S
from research_pairs import PER_SHARE, bars

ROOT = Path(__file__).parent
FLAT = S.FLAT_MINUTE            # 385
LAST_DEC = 360                  # 15:30
SLOTS = [(a, a + 30) for a in range(30, 360, 30)] + [(360, FLAT)]


# ---------------------------------------------------------------- data, one matrix per field (day x minute)

class Sym:
    def __init__(self, sym: str, csv_dir):
        b = bars(sym, csv_dir)
        self.sym, self.factor = sym, b.attrs.get("split_factors")
        self.harsh = 3.0 if sym == "TSLA" else 1.0
        C = S.day_matrix(b)
        daily = S.daily_table(b).loc[C.index]
        x = b.copy()
        end = x.index + pd.Timedelta(minutes=1)
        x["date"] = end.date
        x["m"] = (end.hour * 60 + end.minute) - (9 * 60 + 30)
        x = x[(x["m"] >= 1) & (x["m"] <= S.SESSION_MINUTES)]
        x["tpv"] = (x["high"] + x["low"] + x["close"]) / 3 * x["volume"]
        cols = range(1, S.SESSION_MINUTES + 1)
        piv = lambda f, agg: x.pivot_table(index="date", columns="m", values=f, aggfunc=agg).reindex(index=C.index, columns=cols)
        self.C = C
        self.H = piv("high", "max").fillna(C)
        self.L = piv("low", "min").fillna(C)
        self.V = piv("volume", "sum").fillna(0.0)
        self.Om = piv("open", "first").fillna(C.shift(1, axis=1)).fillna(C)
        tpv = piv("tpv", "sum").fillna(0.0)
        vw = tpv.cumsum(axis=1) / self.V.cumsum(axis=1).replace(0, np.nan)
        self.VW = vw.ffill(axis=1).bfill(axis=1)
        self.daily = daily
        lr = np.log(daily["close"]).diff()
        self.s30 = lr.rolling(14).std().shift(1) * np.sqrt(30 / 390)
        self.sd = daily["ret"].rolling(14).std().shift(1)
        self.days, self.bands, self.mult = [], {}, {}
        for d in C.index:
            bd = S.bands_for_day(C, daily, d, 1.0)
            mu = S.size_multiplier(daily, d) if bd else None
            if bd is None or mu is None or not np.isfinite(self.s30.get(d, np.nan)):
                continue
            self.days.append(d)
            self.bands[d] = bd
            self.mult[d] = mu
        self._extra = {}

    def load_iex(self, csv_dir):
        """IEX minute bars (one exchange, what the free plan streams live), split-adjusted like the SIP bars."""
        if csv_dir:
            b = bars(self.sym, csv_dir)
            b = b.assign(volume=b["volume"] * 0.03)
        else:
            from datetime import datetime, timedelta, timezone
            import data as D
            frames, now = [], datetime.now(timezone.utc).replace(tzinfo=None)
            for year in range(2016, now.year + 1):
                path = D.CACHE / f"{self.sym}_{year}_iex.parquet"
                if path.exists() and year < now.year:
                    frames.append(pd.read_parquet(path))
                    continue
                print(f"downloading {self.sym} {year} (Alpaca IEX) ...", flush=True)
                df = D.fetch_minutes(self.sym, datetime(year, 1, 1), min(datetime(year + 1, 1, 1), now - timedelta(minutes=20)), feed="iex")
                D.CACHE.mkdir(exist_ok=True)
                df.to_parquet(path)
                frames.append(df)
            b = pd.concat([f for f in frames if len(f)]).sort_index()
            if self.factor is not None:
                b = D.apply_split_factors(b, self.factor)
        x = b.copy()
        end = x.index + pd.Timedelta(minutes=1)
        x["date"], x["m"] = end.date, (end.hour * 60 + end.minute) - (9 * 60 + 30)
        x = x[(x["m"] >= 1) & (x["m"] <= S.SESSION_MINUTES)]
        piv = lambda f, agg: x.pivot_table(index="date", columns="m", values=f, aggfunc=agg).reindex(index=self.C.index, columns=self.C.columns)
        Ci = piv("close", "last")
        has = Ci.notna().sum(axis=1) > 100          # a day counts as covered with 100+ IEX minutes
        self.iex = {"C": Ci.fillna(self.C), "H": piv("high", "max").fillna(Ci).fillna(self.C),
                    "L": piv("low", "min").fillna(Ci).fillna(self.C), "V": piv("volume", "sum").fillna(0.0)}
        covered = set(has[has].index)
        self.days = [d for d in self.days if d in covered]
        print(f"{self.sym}: IEX covers {len(self.days)} days, {self.days[0] if self.days else None} to {self.days[-1] if self.days else None}", flush=True)

    def row(self, M, d):
        return M.loc[d].values

    # features built on first use
    def feat(self, name):
        if name in self._extra:
            return self._extra[name]
        C, V, O = self.C, self.V, self.daily["open"]
        if name == "crosses":
            side = np.sign(C.values - self.VW.values)
            side = pd.DataFrame(side, index=C.index).replace(0, np.nan).ffill(axis=1).values
            ch = np.zeros_like(side)
            ch[:, 1:] = (side[:, 1:] != side[:, :-1]) & np.isfinite(side[:, :-1])
            out = pd.DataFrame(np.cumsum(ch, axis=1), index=C.index, columns=C.columns)
        elif name == "er":
            prev = C.shift(1, axis=1)
            prev[1] = O
            path = (C - prev).abs().cumsum(axis=1)
            er = (C.sub(O, axis=0)).abs() / path.replace(0, np.nan)
            out = {"er": er, "med": er.rolling(20).median().shift(1)}
        elif name == "relvol":
            v30 = V.T.rolling(30, min_periods=1).sum().T
            out = {"v30": v30, "avg": v30.rolling(14).mean().shift(1)}
        elif name.startswith("closeloc") and name != "closeloc_bot":
            lag = int(name[8:] or 0)       # "closeloc16": the window ends 16 minutes before the decision
            rng = (self.H - self.L)
            cl = ((C - self.L) / rng.replace(0, np.nan)).fillna(0.5)
            num = (cl * V).T.rolling(30, min_periods=1).sum().T.shift(lag, axis=1)
            den = V.T.rolling(30, min_periods=1).sum().T.shift(lag, axis=1)
            out = (num / den.replace(0, np.nan)).fillna(0.5)
        elif name == "noise":
            prev = C.shift(1, axis=1)
            prev[1] = O
            r = np.log(C / prev)
            n = np.arange(1, C.shape[1] + 1)
            m1 = r.cumsum(axis=1) / n
            m2 = (r ** 2).cumsum(axis=1) / n
            today = np.sqrt((m2 - m1 ** 2).clip(lower=0) * n / np.maximum(n - 1, 1))
            ref = r.std(axis=1).rolling(14).mean().shift(1)
            out = {"today": today, "ref": ref}
        elif name == "closeloc_bot":
            I = self.iex
            def clv(H, L, Cc, Vv):
                rng = H - L
                return ((Cc - L) / rng.replace(0, np.nan)).fillna(0.5) * Vv
            r15 = lambda M: M.T.rolling(15, min_periods=1).sum().T
            num_s, den_s = r15(clv(self.H, self.L, C, V)).shift(15, axis=1), r15(V).shift(15, axis=1)
            num_i, den_i = r15(clv(I["H"], I["L"], I["C"], I["V"])), r15(I["V"])
            cs, ci = V.cumsum(axis=1).shift(15, axis=1), I["V"].cumsum(axis=1).shift(15, axis=1)
            ratio = (cs / ci.replace(0, np.nan)).fillna(1.0)
            num = num_s.fillna(0) + num_i * ratio
            den = den_s.fillna(0) + den_i * ratio
            out = (num / den.replace(0, np.nan)).fillna(0.5)
        elif name == "avgv":
            out = V.rolling(14).mean().shift(1)
        self._extra[name] = out
        return out


# ---------------------------------------------------------------- the live rule and its variants, one day

def live_day(X: Sym, d, step=30, watch_to=LAST_DEC, buffer=0.0, confirm=1, min_hold=0, reentry=False,
             add_k=None, filt=None, size_fn=None, spike=False, band=None) -> np.ndarray:
    C, VW = X.row(X.C, d), X.row(X.VW, d)
    ub, lb, _ = X.bands[d] if band is None else band(X, d)
    s30 = float(X.s30[d])
    decs = set(range(30, LAST_DEC + 1, step))
    if spike:
        V, avgv = X.row(X.V, d), X.feat("avgv").loc[d].values
    raw = lambda m: S.decide(C[m - 1], ub[m - 1], lb[m - 1], VW[m - 1])
    out = np.zeros(S.SESSION_MINUTES)
    side, pos, entry, entry_m, added, wrong, gone = 0, 0.0, 0.0, 0, False, 0, 0

    def enter(r, m):
        nonlocal side, pos, entry, entry_m, added, wrong, gone
        side, entry, entry_m, added, wrong, gone = r, C[m - 1], m, False, 0, 0
        pos = r * (size_fn(X, d, m) if (size_fn and r) else 1.0)

    for m in range(30, FLAT):
        px = C[m - 1]
        if m in decs:
            gone = 0                      # a decision always takes over from a pending re-entry
            r = raw(m)
            if r != side:
                if r and filt is not None and not filt(X, d, m, r):
                    r = 0
                if r:
                    enter(r, m)
                else:
                    side, pos = 0, 0.0
        elif side and m <= watch_to:
            against = (side > 0 and px < VW[m - 1] * (1 - buffer * s30)) or (side < 0 and px > VW[m - 1] * (1 + buffer * s30))
            wrong = wrong + 1 if against else 0
            hit = wrong >= confirm and (m - entry_m) > min_hold
            if spike and not hit and avgv[m - 1] > 0 and V[m - 1] > 5 * avgv[m - 1] and side * (px - C[m - 2]) < 0:
                hit = True
            if hit:
                gone, side, pos = side, 0, 0.0
            elif add_k is not None and not added and side * (px / entry - 1) >= add_k * s30:
                pos, added = pos * 1.5, True
        elif not side and reentry and gone and m < LAST_DEC and raw(m) == gone:
            enter(gone, m)
        out[m - 1] = pos
    return out


# ---------------------------------------------------------------- other strategies, one day

def gao_day(X: Sym, d, both: bool) -> np.ndarray:
    C, pc = X.row(X.C, d), X.daily.at[d, "prev_close"]
    side = int(np.sign(C[29] / pc - 1))
    if both and np.sign(C[359] / C[329] - 1) != side:
        side = 0
    out = np.zeros(S.SESSION_MINUTES)
    out[359:FLAT - 1] = side
    return out


def orb_day(X: Sym, d, n: int) -> np.ndarray:
    C, H, L = X.row(X.C, d), X.row(X.H, d), X.row(X.L, d)
    o = X.daily.at[d, "open"]
    out = np.zeros(S.SESSION_MINUTES)
    side = int(np.sign(C[n - 1] - o))
    if side == 0:
        return out
    entry = C[n - 1]
    stop = L[:n].min() if side > 0 else H[:n].max()
    risk = side * (entry - stop)
    if not risk > 0:
        return out
    target = entry + side * 10 * risk
    for m in range(n, FLAT):
        if m > n and (side * (C[m - 1] - stop) <= 0 or side * (C[m - 1] - target) >= 0):
            break
        out[m - 1] = side
    return out


def vwrev_day(X: Sym, d, k: float) -> np.ndarray:
    C, VW, s30 = X.row(X.C, d), X.row(X.VW, d), float(X.s30[d])
    out = np.zeros(S.SESSION_MINUTES)
    side = 0
    for m in range(210, FLAT):
        px, vw = C[m - 1], VW[m - 1]
        if side and side * (px - vw) >= 0:
            side = 0
        elif not side and m <= LAST_DEC and abs(px / vw - 1) > k * s30:
            side = -int(np.sign(px - vw))
        out[m - 1] = side
    return out


def gap_day(X: Sym, d) -> np.ndarray:
    C, pc, o, sd = X.row(X.C, d), X.daily.at[d, "prev_close"], X.daily.at[d, "open"], X.sd.get(d, np.nan)
    out = np.zeros(S.SESSION_MINUTES)
    g = o / pc - 1
    if not (np.isfinite(sd) and abs(g) > sd):
        return out
    side = -int(np.sign(g))
    for m in range(1, FLAT):
        if m > 1 and side * (C[m - 1] - pc) >= 0:
            break
        out[m - 1] = side
    return out


def seasonal_signs(X: Sym) -> pd.DataFrame:
    C = X.C
    sl = pd.DataFrame({j: C[b] / C[a] - 1 for j, (a, b) in enumerate(SLOTS)}, index=C.index)
    return np.sign(sl.rolling(20).mean().shift(1))


def seasonal_day(X: Sym, d, signs: pd.DataFrame) -> np.ndarray:
    out = np.zeros(S.SESSION_MINUTES)
    row = signs.loc[d]
    for j, (a, b) in enumerate(SLOTS):
        s = row[j]
        if np.isfinite(s):
            out[a - 1:b - 1] = s
    return out


# ---------------------------------------------------------------- filters and sizing

def f_chop(limit):
    def f(X, d, m, r):
        return X.feat("crosses").at[d, m] / (m / 60) <= limit
    return f


def f_er(X, d, m, r):
    e = X.feat("er")
    med = e["med"].at[d, m]
    return bool(np.isfinite(med) and e["er"].at[d, m] > med)


def f_relvol(X, d, m, r):
    v = X.feat("relvol")
    a = v["avg"].at[d, m]
    return bool(np.isfinite(a) and v["v30"].at[d, m] > a)


def f_press(X, d, m, r):
    c = X.feat("closeloc").at[d, m]
    return c > 0.5 if r > 0 else c < 0.5


def f_press16(X, d, m, r):
    c = X.feat("closeloc16").at[d, m]
    return c > 0.5 if r > 0 else c < 0.5


def f_press_bot(X, d, m, r):
    c = X.feat("closeloc_bot").at[d, m]
    return c > 0.5 if r > 0 else c < 0.5


def size_noise(X, d, m):
    n = X.feat("noise")
    t, ref = n["today"].at[d, m], n["ref"].get(d, np.nan)
    if not (np.isfinite(t) and t > 0 and np.isfinite(ref)):
        return 1.0
    return float(np.clip(ref / t, 0.5, 2.0))


def band_noise(X, d):
    n = X.feat("noise")["today"].loc[d].values
    o, pc = X.daily.at[d, "open"], X.daily.at[d, "prev_close"]
    w = 0.8 * n * np.sqrt(np.arange(1, S.SESSION_MINUTES + 1))
    return max(o, pc) * (1 + w), min(o, pc) * (1 - w), o


# ---------------------------------------------------------------- backtest (same arithmetic as backtest.run_shares)

def run(X: Sym, positions: dict, slip_bps: float) -> pd.Series:
    equity, out = 100_000.0, {}
    for d in X.days:
        p = positions.get(d)
        if p is None:
            continue
        C = X.row(X.C, d)
        shares = int(equity * X.mult[d] / X.daily.at[d, "open"])
        unit = shares * PER_SHARE * (float(X.factor.get(d, 1.0)) if X.factor is not None else 1.0)
        prev = np.r_[0.0, p[:-1]]
        ch = np.nonzero(p != prev)[0]
        pnl, pos, last = 0.0, 0.0, 0.0
        for i in ch:
            px = C[i]
            pnl += pos * shares * (px - last)
            dq = abs(p[i] - pos)
            pnl -= dq * (unit + shares * px * slip_bps / 1e4)
            pos, last = p[i], px
        pnl = max(pnl, -equity)            # an account can lose everything once, not more (Study 78 hit this)
        out[d] = pnl / equity
        equity += pnl
        if equity <= 0:
            break
    return pd.Series(out)


def orders(positions: dict) -> float:
    n = [int((p != np.r_[0.0, p[:-1]]).sum()) for p in positions.values()]
    return float(np.mean(n)) if n else 0.0


# ---------------------------------------------------------------- studies

STUDIES = {
    62: ("Minute VWAP exit kept on from 15:31 to 15:54", ["QQQ", "SPY", "XLK", "SMH", "TSLA"],
         {"extended to 15:54": dict(watch_to=FLAT - 1)}),
    63: ("VWAP exit with a buffer", ["QQQ"], {"A: buffer 0.10 x 30-min move": dict(buffer=0.10),
                                             "B: buffer 0.25 x 30-min move": dict(buffer=0.25)}),
    64: ("VWAP exit confirmed for N minutes", ["QQQ"], {"A: 3 minutes": dict(confirm=3), "B: 5 minutes": dict(confirm=5)}),
    65: ("No VWAP exit in the first 10 minutes", ["QQQ"], {"10-minute minimum hold": dict(min_hold=10)}),
    66: ("Minute re-entry after a VWAP exit", ["QQQ"], {"re-enter same side on the minute": dict(reentry=True)}),
    67: ("Add 50% to winners", ["QQQ"], {"A: add at +1 x 30-min move": dict(add_k=1.0), "B: add at +2 x 30-min move": dict(add_k=2.0)}),
    68: ("Choppiness filter (VWAP crosses per hour)", ["QQQ"], {"A: skip entries above 4 an hour": dict(filt=f_chop(4)),
                                                             "B: skip entries above 8 an hour": dict(filt=f_chop(8))}),
    69: ("Efficiency-ratio filter", ["QQQ"], {"ER above its 20-day median": dict(filt=f_er)}),
    70: ("Relative-volume filter", ["QQQ"], {"30-min volume above normal": dict(filt=f_relvol)}),
    71: ("Buying-pressure filter", ["QQQ"], {"close location agrees": dict(filt=f_press)}),
    72: ("Size by today's minute noise", ["QQQ"], {"size x ref/today, 0.5 to 2": dict(size_fn=size_noise)}),
    73: ("Volume-spike exit", ["QQQ"], {"also exit on a 5x volume minute against": dict(spike=True)}),
    81: ("Buying-pressure filter on the other shares seats", ["SPY", "XLK", "SMH", "TSLA"], {"close location agrees": dict(filt=f_press)}),
    82: ("Buying-pressure filter on data the bot can see (window ends 16 minutes before)", ["QQQ", "SPY", "XLK", "SMH", "TSLA"],
         {"close location, 16-minute lag": dict(filt=f_press16)}),
    83: ("Buying-pressure filter as the live bot sees it (newest 15 minutes from IEX)", ["QQQ", "SPY", "XLK", "SMH", "TSLA"],
         {"close location, bot's data": dict(filt=f_press_bot)}),
    80: ("Minute-native noise band", ["QQQ"], {"band from today's minute noise": dict(band=band_noise)}),
}
OTHER = {
    74: ("Market intraday momentum (Gao et al. 2018)", ["SPY", "QQQ"],
          {"A: first half hour": lambda X, d: gao_day(X, d, False), "B: first and 12th half hour agree": lambda X, d: gao_day(X, d, True)}),
    75: ("Opening range breakout (Zarattini and Aziz 2023)", ["QQQ"],
          {f"{n}-minute range": (lambda n: lambda X, d: orb_day(X, d, n))(n) for n in (5, 15, 30)}),
    76: ("Late-day VWAP reversion", ["SPY"],
          {"A: beyond 2 x 30-min move": lambda X, d: vwrev_day(X, d, 2.0), "B: beyond 3 x 30-min move": lambda X, d: vwrev_day(X, d, 3.0)}),
    77: ("Gap fade", ["QQQ", "SPY"], {"fade gaps over 1 daily std": lambda X, d: gap_day(X, d)}),
    78: ("Intraday seasonality (Heston et al. 2010)", ["SPY", "QQQ"], {"same half hour, previous 20 days": "seasonal"}),
}


def summarize(n, title, rows, out, df, extra=""):
    L = [f"# Study {n}: {title}", "",
         f"Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; "
         f"harsh adds 1 bp per side (3 bp for TSLA). Split at {R.UNSEEN_FROM}. LIVE = half-hour decisions plus the minute "
         "VWAP exit up to 15:30, what the bot runs from Dec 7." + extra, "",
         "| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |", "|---|---|---|---|---|"]
    for name, real, harsh, o in rows:
        a, u = R.split(real.dropna())
        h = R.split(harsh.dropna())[1]
        L.append(f"| {name} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {o:.2f} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / f"batch_s{n}_summary.md").write_text("\n".join(L) + "\n")
    df.index = pd.Index(df.index)
    df.sort_index().to_csv(out / f"batch_s{n}_daily_returns.csv")
    print("\n".join(L), flush=True)


def study_tqqq(csv_dir, out):
    import research_tqqq as T
    q = Sym("QQQ", csv_dir)
    wide = {s: S.day_matrix(bars(s, csv_dir)) for s in ("TQQQ", "SQQQ")}

    def frame(**kw):
        rows = []
        for d in q.days:
            p = live_day(q, d, **kw)
            prev = np.r_[0.0, p[:-1]]
            C = q.row(q.C, d)
            for i in np.nonzero(p != prev)[0]:
                rows.append((d, i + 1, C[i], int(p[i]), q.mult[d]))
            if not len(np.nonzero(p != prev)[0]):
                rows.append((d, FLAT, C[FLAT - 1], 0, q.mult[d]))
        return pd.DataFrame(rows, columns=["date", "m", "price", "target", "mult"])

    base, new = frame(step=60, watch_to=0), frame(step=60, watch_to=LAST_DEC)
    cols, rows = {}, []
    for name, sig in (("baseline: hourly, no minute exit (Study 47)", base), ("hourly + minute VWAP exit", new)):
        real, harsh = T.run(sig, wide, 1.0, "lev", 1.0), T.run(sig, wide, 1.0, "lev", 3.0)
        o = sig.groupby("date").size().mean()
        rows.append((name, real, harsh, o))
        if not name.startswith("baseline"):
            cols[f"{name} (real)"], cols[f"{name} (harsh)"] = real, harsh
    summarize(79, "QQQ hourly + minute VWAP exit through TQQQ / SQQQ", rows, out, pd.DataFrame(cols),
              " Here: TQQQ / SQQQ, a third of the QQQ exposure capped at the account, $0.0045 + 1 bp; harsh 3 bp.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--study", type=int, required=True)
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    n = args.study
    out = Path(f"/tmp/batch_s{n}_offline") if args.csv_dir else ROOT / "results"
    if n == 79:
        return study_tqqq(args.csv_dir, out)
    title, syms, variants = (STUDIES.get(n) or OTHER[n])
    cols, rows = {}, []
    for sym in syms:
        X = Sym(sym, args.csv_dir)
        if n == 83:
            X.load_iex(args.csv_dir)
        pre = f"{sym}: " if len(syms) > 1 else ""
        base = {d: live_day(X, d) for d in X.days}
        rows.append((f"{pre}LIVE (baseline)", run(X, base, 0.0), run(X, base, X.harsh), orders(base)))
        signs = seasonal_signs(X) if n == 78 else None
        for name, v in variants.items():
            if n in STUDIES:
                pos = {d: live_day(X, d, **v) for d in X.days}
            elif v == "seasonal":
                pos = {d: seasonal_day(X, d, signs) for d in X.days}
            else:
                pos = {d: v(X, d) for d in X.days}
            real, harsh = run(X, pos, 0.0), run(X, pos, X.harsh)
            rows.append((pre + name, real, harsh, orders(pos)))
            cols[f"{pre}{name} (real)"], cols[f"{pre}{name} (harsh)"] = real, harsh
            print(f"{pre}{name} done", flush=True)
    summarize(n, title, rows, out, pd.DataFrame(cols))


if __name__ == "__main__":
    main()
