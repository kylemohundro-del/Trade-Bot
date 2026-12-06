"""
Studies 138 to 186, "zoo 2": 200 new strategies Kyle asked for on Dec 6, 2026 ("200 new strategies tested").
Every rule below was written on 2026-12-06 before any of them ran. Each variant is one trial (200 in all).
Winners wait for the February review and fresh data; nothing here changes the bot.

Common rules
  Pick half before 2024-05-01. Daily strategies decide at the close and trade at that close (daily bars
  adjusted for splits and dividends); intraday strategies follow research_batch.py (minute bars, flat at
  15:55, $0.0045 a share, live volatility sizing at 1x). Costs per buy or sell: daily ETFs 2 bp realistic /
  5 bp harsh; daily stocks 5 / 10 bp (SPY hedges 1 / 2 bp); intraday ETFs +0 / +1 bp, intraday stocks
  +0 / +3 bp on top of the per-share fee. sigma30 = a normal 30-minute move (14-day daily std scaled).
  PORT = 30 liquid ETFs: SPY QQQ IWM DIA XLK XLF XLE XLV XLY XLP XLI XLB XLU SMH IBB XBI KRE GLD SLV TLT
  IEF HYG LQD EEM EFA FXI EWJ USO UNG VNQ. TEN = IWM DIA XLK XLF XLE SMH EFA EEM TLT GLD.
  Stock universe = research_earnings: each year's 100 most traded of its 170-stock pool (leans to survivors).

DAILY, ETFs (group daily_etf)
138 Time-series momentum (Moskowitz, Ooi, Pedersen 2012) on PORT: month-end, each ETF long if its return
    over the lookback is positive, short if negative, inverse-volatility weights. Lookback 1, 3, 6, 12 months (4)
139 200-day moving average: hold when the close is above it, cash below. SPY QQQ IWM EFA EEM TLT GLD (7)
140 Golden cross: hold while the 50-day average is above the 200-day. SPY QQQ (2)
141 Donchian channel on PORT, equal weight: long above the 20-day high, out below the 10-day low (short
    mirror); and 55-day / 20-day (2)
142 Dual momentum (Antonacci): month-end, hold SPY or EFA, whichever rose more over 12 months, or IEF if
    that one fell (1)
143 Risk parity: SPY, TLT, GLD at inverse 60-day volatility, month-end (1)
144 Volatility-managed exposure (Moreira and Muir 2017): weight = average past variance / last 21 days'
    variance, capped at 2. SPY QQQ (2)
145 IBS: hold to the next close after a close in the bottom 20% of the day's range. TEN (10)
146 RSI(2) below 10 above the 200-day average, out when RSI(2) above 70 or after 5 days. TEN (10)
147 Bollinger reversion: buy a close below the 20-day mean minus 2 std, sell above the mean. TEN (10)
148 Overnight hold: buy the close, sell the next open. TEN (10)
149 Turn of the month: last trading day to the third of the next month. TEN (10)
150 ETF pairs: 60-day z-score of the log price ratio, enter beyond 2, exit at 0. SPY/QQQ XLE/USO GLD/SLV EWA/EWC (4)
151 Halloween effect (Bouman and Jacobsen 2002): hold November to April, cash May to October. SPY QQQ IWM EFA (4)
152 PORT portfolios of 145, 146, 147, 148, 149 (each signal at 1/30 weight) (5)
153 50-day moving average trend on TLT GLD USO UNG FXE FXY UUP (7)
154 Volatility products: SVXY while above its 10-day average; VXX with the sign of its 5-day return (2)
155 Short TQQQ and SQQQ together (leveraged-ETF decay), half each, month-end rebalance, 5% a year borrow (1)
156 Sector 1-month reversal: month-end, long the 3 weakest of the 9 SPDR sectors, short the 3 strongest (1)
157 Calendar: IWM in January; the Santa rally (last 5 trading days of December and first 2 of January) on SPY, QQQ (3)
158 TQQQ while QQQ is above its 200-day average (1)

DAILY, stocks (group daily_stock), month-end rebalance unless stated, hedges in SPY
159 Low volatility: the 20 lowest 60-day volatility, hedged (1)
160 Betting against beta (Frazzini and Pedersen 2014): long 20 lowest 252-day beta, short 20 highest (1)
161 MAX effect (Bali, Cakici, Whitelaw 2011): long 10 lowest max daily return of the month, short 10 highest (1)
162 Idiosyncratic volatility (Ang et al. 2006): long 10 lowest 60-day residual volatility vs SPY, short 10 highest (1)
163 Momentum 12-1 (Jegadeesh and Titman): long top 10, short bottom 10; and long top 10 hedged (2)
164 Daily stock portfolios, hedged: IBS below 0.2; RSI(2) below 10 above the 200-day; every member overnight (3)
165 Tax-loss reversal: at the last close on or before Dec 20, long the 10 worst year-to-date, to Jan 31, hedged (1)

INTRADAY on QQQ SPY XLK SMH TSLA (group intraday); entries 10:00 to 15:30 unless stated
166 EMA 9/21 on minute closes with VWAP agreement: long while EMA9 > EMA21 and price > VWAP, short mirror (5)
167 Minute RSI(14): long below 20 when under VWAP, short above 80 when over VWAP, out at RSI 50 (5)
168 5-minute Bollinger(20, 2) breakout, out when price crosses back through the 20-bar mean (5)
169 Opening range (15 minutes) breakout, VWAP exit, one trade a day. SPY XLK SMH TSLA (4)
170 Lunch fade: at 12:00, if price is more than one sigma30 from VWAP, take the side back; out at VWAP or 13:30 (5)
171 Power hour: at 15:00 take the side of the move since the open; flat 15:55 (5)
172 VWAP reversion all day: beyond 2 sigma30 from VWAP, fade; out at VWAP. QQQ XLK SMH TSLA (4)
173 First-hour range breakout (9:30 to 10:30 range), VWAP exit, one trade a day (5)
174 Gap and go: gap over half a daily std and the first 5 minutes move the same way: ride it, VWAP exit (5)
175 Semis lead QQQ: at half-hour decisions, long QQQ if SMH rose over the last 30 minutes and beat QQQ, short mirror (1)
176 Volatility breakout (Williams, Study 122) on XLK SMH TSLA (3)
177 Prior-day high/low breakout (Study 123) on XLK SMH TSLA (3)
178 VWAP band trend: enter beyond VWAP by one sigma30, out at VWAP; re-entries allowed (5)
179 Keltner breakout on 5-minute bars (EMA20 +/- 2 ATR20), out at the EMA (5)
180 MACD(12, 26, 9) on 5-minute bars: long above signal and zero, short below both (5)
181 Inside 30-minute bar breakout, VWAP exit (5)
182 Unconditional times: long QQQ 15:00 to 15:55; long QQQ 10:00 to 10:30; long SPY 15:00 to 15:55 (3)
183 Opening drive: first 15 minutes beyond 0.7 sigma30 from the open, go with it 9:45 to 10:30 (5)

INTRADAY, more symbols (group intraday_more)
184 LIVE-Q (the QQQ seat's rule: half-hour decisions, minute VWAP exit, buying-pressure filter) on AAPL MSFT
    NVDA AMZN META GOOGL AVGO NFLX AMD COST (10)
185 LIVE-Q on IWM DIA XLF XLE XLV (5)

  python research_zoo2.py --group daily_etf      # daily_etf | daily_stock | intraday | intraday_more
  python research_zoo2.py --group daily_etf --csv-dir DIR    # offline, writes to /tmp
"""
from __future__ import annotations

import argparse
import time
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
from research_batch import FLAT, LAST_DEC, orders, run
from research_batch2 import cl_win, live2, prior_hl, williams
from research_batch2 import load as load_min

ROOT = Path(__file__).parent
PORT = "SPY QQQ IWM DIA XLK XLF XLE XLV XLY XLP XLI XLB XLU SMH IBB XBI KRE GLD SLV TLT IEF HYG LQD EEM EFA FXI EWJ USO UNG VNQ".split()
TEN = "IWM DIA XLK XLF XLE SMH EFA EEM TLT GLD".split()
SECTORS = "XLK XLF XLE XLV XLY XLP XLI XLB XLU".split()
EXTRA = "EWA EWC FXE FXY UUP SVXY VXX TQQQ SQQQ".split()
ETF_COST, STK_COST, HEDGE_COST = (2.0, 5.0), (5.0, 10.0), (1.0, 2.0)


# ---------------------------------------------------------------- daily data

def daily_ohlc(sym, csv_dir):
    if csv_dir:
        d = pd.read_csv(Path(csv_dir) / f"{sym}.csv", index_col=0, parse_dates=True)
        d.index = pd.Index(d.index.date)
        return d
    from alpaca.data.enums import Adjustment, DataFeed
    from alpaca.data.requests import StockBarsRequest
    from alpaca.data.timeframe import TimeFrame
    from datetime import datetime, timedelta, timezone
    import data as D
    end = datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(minutes=20)
    for k in range(8):
        try:
            req = StockBarsRequest(symbol_or_symbols=sym, timeframe=TimeFrame.Day, start=datetime(2015, 1, 1), end=end,
                                   adjustment=Adjustment.ALL, feed=DataFeed.SIP)
            df = D._client().get_stock_bars(req).df
            break
        except Exception as e:
            if "too many requests" not in str(e).lower() or k == 7:
                raise
            time.sleep(15 + 10 * k)
    if df.empty:
        return pd.DataFrame()
    d = df.xs(sym, level="symbol")[["open", "high", "low", "close", "volume"]]
    d.index = pd.Index(d.index.tz_convert("America/New_York").date)
    return d


def panel(symbols, csv_dir):
    out = {}
    for s in symbols:
        try:
            d = daily_ohlc(s, csv_dir)
            if len(d):
                out[s] = d
        except Exception as e:
            print(f"{s}: no daily data ({type(e).__name__}: {str(e)[:80]})", flush=True)
    f = lambda col: pd.DataFrame({s: d[col] for s, d in out.items()}).sort_index()
    return {c: f(c) for c in ("open", "high", "low", "close", "volume")}


# ---------------------------------------------------------------- daily engines

def run_w(w: pd.DataFrame, close: pd.DataFrame, bps: float, borrow: float = 0.0) -> pd.Series:
    """w[t]: weights held from the close of t to the close of t+1. Return booked on t+1; costs on changes."""
    w = w.reindex(columns=close.columns).fillna(0.0)
    r = close.pct_change(fill_method=None).shift(-1).fillna(0.0)
    gross = (w * r).sum(axis=1)
    turn = w.diff().abs().sum(axis=1)
    turn.iloc[0] = w.iloc[0].abs().sum()
    short_cost = w.clip(upper=0).abs().sum(axis=1) * borrow / 252
    out = (gross - turn * bps / 1e4 - short_cost).shift(1).fillna(0.0)
    return out


def run_on(w: pd.DataFrame, close: pd.DataFrame, opn: pd.DataFrame, bps: float) -> pd.Series:
    """Overnight: bought at the close of t, sold at the open of t+1."""
    w = w.reindex(columns=close.columns).fillna(0.0)
    r = (opn.shift(-1) / close - 1).fillna(0.0)
    out = (w * r).sum(axis=1) - 2 * w.abs().sum(axis=1) * bps / 1e4
    return out.shift(1).fillna(0.0)


def month_end(idx) -> pd.Series:
    s = pd.Series([pd.Timestamp(d).to_period("M") for d in idx], index=idx)
    return s != s.shift(-1)


def hold_monthly(sig: pd.DataFrame) -> pd.DataFrame:
    """Signals set on month-end rows, held until the next month-end."""
    me = month_end(sig.index)
    return sig.where(me, np.nan).ffill().fillna(0.0)


def rsi2(c):
    d = c.diff()
    au = d.clip(lower=0).ewm(alpha=0.5, adjust=False).mean()
    ad = (-d).clip(lower=0).ewm(alpha=0.5, adjust=False).mean()
    return 100 - 100 / (1 + au / ad.replace(0, np.nan))


def stateful(entry: pd.Series, exit_: pd.Series, max_days: int | None = None) -> pd.Series:
    pos, held, out = 0, 0, []
    for e, x in zip(entry.values, exit_.values):
        if pos:
            held += 1
            if x or (max_days and held >= max_days):
                pos, held = 0, 0
        elif e:
            pos, held = 1, 0
        out.append(pos)
    return pd.Series(out, index=entry.index, dtype=float)


def sig_ibs(P, s):
    return ((P["close"][s] - P["low"][s]) / (P["high"][s] - P["low"][s]).replace(0, np.nan) < 0.2).astype(float)


def sig_rsi2(P, s):
    c = P["close"][s]
    r, sma = rsi2(c), c.rolling(200).mean()
    return stateful((r < 10) & (c > sma), r > 70, 5)


def sig_boll(P, s):
    c = P["close"][s]
    m, sd = c.rolling(20).mean(), c.rolling(20).std()
    return stateful(c < m - 2 * sd, c > m)


def sig_tom(P, s):
    idx = P["close"].index
    me = month_end(idx).values
    pos = np.zeros(len(idx))
    for i in np.nonzero(me)[0]:
        pos[i:i + 3] = 1
    return pd.Series(pos, index=idx) * P["close"][s].notna()


def one(s, x):
    return pd.DataFrame({s: x})


def daily_etf(csv):
    P = panel(sorted(set(PORT + TEN + EXTRA + ["AGG"])), csv)
    C, O = P["close"], P["open"]
    C = C[C.index >= pd.Timestamp("2016-01-01").date()]
    O = O.reindex(C.index)
    P = {k: v.reindex(C.index) for k, v in P.items()}
    port = [s for s in PORT if s in C]
    res = {}

    def add(name, w, kind="close", cost=ETF_COST, borrow=0.0):
        f = (lambda b: run_on(w, C, O, b)) if kind == "overnight" else (lambda b: run_w(w, C, b, borrow))
        res[name] = (f(cost[0]), f(cost[1]), float(w.diff().abs().sum(axis=1).mean()))

    vol = C[port].pct_change(fill_method=None).rolling(60).std()
    for L, nm in ((21, 1), (63, 3), (126, 6), (252, 12)):
        sig = np.sign(C[port] / C[port].shift(L) - 1)
        iv = (1 / vol).where(sig.notna())
        add(f"138 TSMOM PORT {nm}-month", hold_monthly(sig * iv.div(iv.sum(axis=1), axis=0)))
    for s in "SPY QQQ IWM EFA EEM TLT GLD".split():
        add(f"139 200-day average {s}", one(s, (C[s] > C[s].rolling(200).mean()).astype(float)))
    for s in ("SPY", "QQQ"):
        add(f"140 golden cross {s}", one(s, (C[s].rolling(50).mean() > C[s].rolling(200).mean()).astype(float)))
    for a, b in ((20, 10), (55, 20)):
        W = {}
        for s in port:
            hi, lo = P["high"][s].rolling(a).max().shift(1), P["low"][s].rolling(a).min().shift(1)
            xl, xs = P["low"][s].rolling(b).min().shift(1), P["high"][s].rolling(b).max().shift(1)
            lg = stateful(C[s] > hi, C[s] < xl)
            sh = stateful(C[s] < lo, C[s] > xs)
            W[s] = (lg - sh) / len(port)
        add(f"141 Donchian {a}/{b} PORT", pd.DataFrame(W))
    r12 = C / C.shift(252) - 1
    pick = pd.DataFrame(0.0, index=C.index, columns=["SPY", "EFA", "IEF"])
    best = np.where(r12["SPY"] >= r12["EFA"], "SPY", "EFA")
    for i, d in enumerate(C.index):
        b = best[i]
        if np.isfinite(r12.at[d, b]):
            pick.at[d, b if r12.at[d, b] > 0 else "IEF"] = 1.0
    add("142 dual momentum SPY/EFA/IEF", hold_monthly(pick))
    rp = 1 / C[["SPY", "TLT", "GLD"]].pct_change(fill_method=None).rolling(60).std()
    add("143 risk parity SPY/TLT/GLD", hold_monthly(rp.div(rp.sum(axis=1), axis=0)))
    for s in ("SPY", "QQQ"):
        v = C[s].pct_change(fill_method=None).rolling(21).var()
        add(f"144 volatility-managed {s}", one(s, (v.expanding(252).mean() / v).clip(upper=2.0)))
    for s in TEN:
        add(f"145 IBS {s}", one(s, sig_ibs(P, s)))
    for s in TEN:
        add(f"146 RSI(2) {s}", one(s, sig_rsi2(P, s)))
    for s in TEN:
        add(f"147 Bollinger reversion {s}", one(s, sig_boll(P, s)))
    for s in TEN:
        add(f"148 overnight {s}", one(s, C[s].notna().astype(float)), "overnight")
    for s in TEN:
        add(f"149 turn of the month {s}", one(s, sig_tom(P, s)))
    for a, b in (("SPY", "QQQ"), ("XLE", "USO"), ("GLD", "SLV"), ("EWA", "EWC")):
        if a not in C or b not in C:
            continue
        x = np.log(C[a] / C[b])
        z = (x - x.rolling(60).mean()) / x.rolling(60).std()
        pos, out = 0, []
        for v in z.values:
            if pos == 0 and np.isfinite(v):
                pos = -1 if v > 2 else 1 if v < -2 else 0
            elif pos and np.isfinite(v) and ((pos < 0 and v <= 0) or (pos > 0 and v >= 0)):
                pos = 0
            out.append(pos)
        p = pd.Series(out, index=C.index, dtype=float)
        add(f"150 pair {a}/{b}", pd.DataFrame({a: 0.5 * p, b: -0.5 * p}))
    months = pd.Series([pd.Timestamp(d).month for d in C.index], index=C.index)
    for s in "SPY QQQ IWM EFA".split():
        add(f"151 Halloween {s}", one(s, months.isin([11, 12, 1, 2, 3, 4]).astype(float).shift(-1).fillna(0)))
    for nm, fn, kind in (("IBS", sig_ibs, "close"), ("RSI(2)", sig_rsi2, "close"), ("Bollinger", sig_boll, "close"),
                         ("overnight", lambda P_, s: C[s].notna().astype(float), "overnight"), ("turn of the month", sig_tom, "close")):
        add(f"152 PORT {nm}", pd.DataFrame({s: fn(P, s) / len(port) for s in port}), kind)
    for s in "TLT GLD USO UNG FXE FXY UUP".split():
        if s in C:
            add(f"153 50-day average {s}", one(s, (C[s] > C[s].rolling(50).mean()).astype(float)))
    if "SVXY" in C:
        add("154 SVXY above 10-day average", one("SVXY", (C["SVXY"] > C["SVXY"].rolling(10).mean()).astype(float)))
    if "VXX" in C:
        add("154 VXX 5-day momentum", one("VXX", np.sign(C["VXX"] / C["VXX"].shift(5) - 1).fillna(0)))
    if "TQQQ" in C and "SQQQ" in C:
        # Month-end rebalance means the two shorts DRIFT in between (that drift is where the decay is earned);
        # run_w would rebalance daily, so this one gets its own arithmetic.
        def decay(bps):
            px = C[["TQQQ", "SQQQ"]].dropna()
            me = month_end(px.index).values
            out, base, held, val = {}, None, False, np.zeros(2)
            for i, d in enumerate(px.index):
                p = px.loc[d].values
                if held:
                    new = -0.5 * p / base
                    out[d] = (new - val).sum() - np.abs(val).sum() * 0.05 / 252
                    val = new
                else:
                    out[d] = 0.0
                if me[i]:
                    turn = np.abs(-0.5 - val).sum() if held else 1.0
                    out[d] -= turn * bps / 1e4
                    base, val, held = p, np.array([-0.5, -0.5]), True
            return pd.Series(out).reindex(C.index).fillna(0.0)
        res["155 short TQQQ and SQQQ"] = (decay(ETF_COST[0]), decay(ETF_COST[1]), 0.05)
    r1 = C[SECTORS] / C[SECTORS].shift(21) - 1
    rk = r1.rank(axis=1)
    add("156 sector 1-month reversal", hold_monthly(((rk <= 3).astype(float) - (rk >= 7).astype(float)).where(r1.notna(), 0) / 3))
    add("157 IWM in January", one("IWM", months.shift(-1).eq(1).astype(float)))
    idx = list(C.index)
    santa = pd.Series(0.0, index=C.index)
    for i, d in enumerate(idx[:-1]):
        if pd.Timestamp(d).month == 12 and pd.Timestamp(idx[i + 1]).year != pd.Timestamp(d).year:
            santa.iloc[max(0, i - 5):i + 2] = 1.0       # held from the close 6 days before year-end to the 2nd January close
    for s in ("SPY", "QQQ"):
        add(f"157 Santa rally {s}", one(s, santa))
    if "TQQQ" in C:
        add("158 TQQQ above QQQ's 200-day average", one("TQQQ", (C["QQQ"] > C["QQQ"].rolling(200).mean()).astype(float)))
    return res


def daily_stock(csv):
    from research_earnings import POOL, members
    pool = POOL if not csv else sorted(p.stem for p in Path(csv).glob("*.csv") if p.stem.startswith("S") and p.stem != "SPY")
    P = panel(list(pool) + ["SPY"], csv)
    C = P["close"]
    C = C[C.index >= pd.Timestamp("2015-06-01").date()]
    P = {k: v.reindex(C.index) for k, v in P.items()}
    mem = members(P["close"] * P["volume"])
    stocks = [s for s in C.columns if s != "SPY"]
    inmem = pd.DataFrame({s: [s in mem.get(pd.Timestamp(d).year, set()) for d in C.index] for s in stocks}, index=C.index)
    ret = C.pct_change(fill_method=None)
    res = {}

    def add(name, w, hedge=True, kind="close"):
        w = w.fillna(0.0)
        spy = pd.DataFrame({"SPY": -w.sum(axis=1)})

        def total(sb, hb):
            if kind == "overnight":
                r = run_on(w, C[stocks], P["open"][stocks], sb)
                return r + run_on(spy, C[["SPY"]], P["open"][["SPY"]], hb) if hedge else r
            r = run_w(w, C[stocks], sb)
            return r + run_w(spy, C[["SPY"]], hb) if hedge else r
        res[name] = (total(STK_COST[0], HEDGE_COST[0]), total(STK_COST[1], HEDGE_COST[1]), float(w.diff().abs().sum(axis=1).mean()))

    def ranked(score, n, low=True):
        sc = score.where(inmem)
        rk = sc.rank(axis=1, ascending=low)
        return (rk <= n).astype(float).where(sc.notna(), 0.0)

    vol60 = ret[stocks].rolling(60).std()
    w = ranked(vol60, 20)
    add("159 low volatility, hedged", hold_monthly(w / 20))
    m = ret["SPY"]
    beta = ret[stocks].rolling(252).cov(m).div(m.rolling(252).var(), axis=0)
    add("160 betting against beta", hold_monthly(ranked(beta, 20) / 20 - ranked(beta, 20, low=False) / 20), hedge=False)
    mx = ret[stocks].rolling(21).max()
    add("161 MAX effect", hold_monthly(ranked(mx, 10) / 10 - ranked(mx, 10, low=False) / 10), hedge=False)
    resid = ret[stocks].sub(beta.mul(m, axis=0))
    iv = resid.rolling(60).std()
    add("162 idiosyncratic volatility", hold_monthly(ranked(iv, 10) / 10 - ranked(iv, 10, low=False) / 10), hedge=False)
    mom = C[stocks].shift(21) / C[stocks].shift(252) - 1
    add("163 momentum 12-1 long-short", hold_monthly(ranked(mom, 10, low=False) / 10 - ranked(mom, 10) / 10), hedge=False)
    add("163 momentum 12-1 long top 10, hedged", hold_monthly(ranked(mom, 10, low=False) / 10))
    ibs = ((C[stocks] - P["low"][stocks]) / (P["high"][stocks] - P["low"][stocks]).replace(0, np.nan) < 0.2) & inmem
    add("164 stock IBS portfolio, hedged", ibs.astype(float).div(ibs.sum(axis=1).clip(lower=1), axis=0))
    rs = pd.DataFrame({s: sig_rsi2({"close": C}, s) for s in stocks}).where(inmem, 0.0)
    add("164 stock RSI(2) portfolio, hedged", rs.div(rs.sum(axis=1).clip(lower=1), axis=0))
    allm = inmem.astype(float)
    add("164 every member overnight, hedged", allm.div(allm.sum(axis=1).clip(lower=1), axis=0), kind="overnight")
    tl = pd.DataFrame(0.0, index=C.index, columns=stocks)
    idx = list(C.index)
    for y in sorted({pd.Timestamp(d).year for d in idx}):
        dec = [i for i, d in enumerate(idx) if pd.Timestamp(d).year == y and pd.Timestamp(d).month == 12 and pd.Timestamp(d).day <= 20]
        jan = [i for i, d in enumerate(idx) if pd.Timestamp(d).year == y + 1 and pd.Timestamp(d).month == 1]
        if not dec or not jan:
            continue
        i0 = dec[-1]
        first = [i for i, d in enumerate(idx) if pd.Timestamp(d).year == y][0]
        ytd = (C[stocks].iloc[i0] / C[stocks].iloc[first] - 1).where(inmem.iloc[i0])
        worst = ytd.dropna().sort_values().index[:10]
        tl.loc[idx[i0]:idx[jan[-1] - 1], worst] = 0.1
    add("165 tax-loss reversal, hedged", tl)
    return res


# ---------------------------------------------------------------- intraday strategies, one day each (minute arrays)

def _row(X, M, d):
    return M.loc[d].values


def bars5(X, d):
    """5-minute bars ending at minutes 5, 10, ..., 390: close, high, low."""
    c, h, l = _row(X, X.C, d), _row(X, X.H, d), _row(X, X.L, d)
    ends = np.arange(5, 391, 5)
    return ends, c[ends - 1], np.array([h[e - 5:e].max() for e in ends]), np.array([l[e - 5:e].min() for e in ends])


def i_ema(X, d):
    c, vw = _row(X, X.C, d), _row(X, X.VW, d)
    e9 = pd.Series(c).ewm(span=9, adjust=False).mean().values
    e21 = pd.Series(c).ewm(span=21, adjust=False).mean().values
    out, pos = np.zeros(390), 0
    for m in range(30, FLAT):
        want = 1 if (e9[m - 1] > e21[m - 1] and c[m - 1] > vw[m - 1]) else -1 if (e9[m - 1] < e21[m - 1] and c[m - 1] < vw[m - 1]) else 0
        if want != pos and (want == 0 or m <= LAST_DEC):
            pos = want
        out[m - 1] = pos
    return out


def i_rsi(X, d):
    c, vw = _row(X, X.C, d), _row(X, X.VW, d)
    dlt = np.diff(np.r_[c[0], c])
    au = pd.Series(np.clip(dlt, 0, None)).ewm(alpha=1 / 14, adjust=False).mean().values
    ad = pd.Series(np.clip(-dlt, 0, None)).ewm(alpha=1 / 14, adjust=False).mean().values
    rsi = 100 - 100 / (1 + au / np.where(ad == 0, np.nan, ad))
    out, pos = np.zeros(390), 0
    for m in range(30, FLAT):
        r = rsi[m - 1]
        if pos and ((pos > 0 and r >= 50) or (pos < 0 and r <= 50)):
            pos = 0
        elif not pos and m <= LAST_DEC and np.isfinite(r):
            pos = 1 if (r < 20 and c[m - 1] < vw[m - 1]) else -1 if (r > 80 and c[m - 1] > vw[m - 1]) else 0
        out[m - 1] = pos
    return out


def i_boll5(X, d):
    ends, c5, _, _ = bars5(X, d)
    s = pd.Series(c5)
    mid, sd = s.rolling(20).mean().values, s.rolling(20).std().values
    out, pos = np.zeros(390), 0
    for k, e in enumerate(ends):
        if e < 30 or e >= FLAT:
            continue
        if pos and ((pos > 0 and c5[k] < mid[k]) or (pos < 0 and c5[k] > mid[k])):
            pos = 0
        elif not pos and e <= LAST_DEC and np.isfinite(sd[k]):
            pos = 1 if c5[k] > mid[k] + 2 * sd[k] else -1 if c5[k] < mid[k] - 2 * sd[k] else 0
        out[e - 1:min(e + 4, FLAT - 1)] = pos
    return out


def range_break(X, d, n, start):
    c, h, l, vw = _row(X, X.C, d), _row(X, X.H, d), _row(X, X.L, d), _row(X, X.VW, d)
    hi, lo = h[:n].max(), l[:n].min()
    out, pos, done = np.zeros(390), 0, False
    for m in range(max(start, n + 1), FLAT):
        px = c[m - 1]
        if pos and m <= LAST_DEC and ((pos > 0 and px < vw[m - 1]) or (pos < 0 and px > vw[m - 1])):
            pos, done = 0, True
        elif not pos and not done and m <= LAST_DEC:
            pos = 1 if px > hi else -1 if px < lo else 0
        out[m - 1] = pos
    return out


def i_lunch(X, d):
    c, vw, s30 = _row(X, X.C, d), _row(X, X.VW, d), float(X.s30[d])
    out = np.zeros(390)
    dev = c[149] / vw[149] - 1
    if abs(dev) <= s30:
        return out
    side = -int(np.sign(dev))
    for m in range(150, 240):
        if m > 150 and side * (c[m - 1] - vw[m - 1]) >= 0:
            break
        out[m - 1] = side
    return out


def i_power(X, d):
    c, o = _row(X, X.C, d), X.daily.at[d, "open"]
    out = np.zeros(390)
    out[329:FLAT - 1] = np.sign(c[329] / o - 1)
    return out


def i_vwrev(X, d):
    c, vw, s30 = _row(X, X.C, d), _row(X, X.VW, d), float(X.s30[d])
    out, side = np.zeros(390), 0
    for m in range(30, FLAT):
        px = c[m - 1]
        if side and side * (px - vw[m - 1]) >= 0:
            side = 0
        elif not side and m <= LAST_DEC and abs(px / vw[m - 1] - 1) > 2 * s30:
            side = -int(np.sign(px - vw[m - 1]))
        out[m - 1] = side
    return out


def i_gapgo(X, d):
    c, vw = _row(X, X.C, d), _row(X, X.VW, d)
    o, pc, sd = X.daily.at[d, "open"], X.daily.at[d, "prev_close"], X.sd.get(d, np.nan)
    out = np.zeros(390)
    g = o / pc - 1
    if not (np.isfinite(sd) and abs(g) > 0.5 * sd) or np.sign(c[4] - o) != np.sign(g):
        return out
    side = int(np.sign(g))
    for m in range(5, FLAT):
        if m > 5 and m <= LAST_DEC and side * (c[m - 1] - vw[m - 1]) < 0:
            break
        out[m - 1] = side
    return out


def i_vwband(X, d):
    c, vw, s30 = _row(X, X.C, d), _row(X, X.VW, d), float(X.s30[d])
    out, side = np.zeros(390), 0
    for m in range(30, FLAT):
        px, v = c[m - 1], vw[m - 1]
        if side and m <= LAST_DEC and side * (px - v) < 0:
            side = 0
        elif not side and m <= LAST_DEC:
            side = 1 if px > v * (1 + s30) else -1 if px < v * (1 - s30) else 0
        out[m - 1] = side
    return out


def i_keltner(X, d):
    ends, c5, h5, l5 = bars5(X, d)
    s = pd.Series(c5)
    ema = s.ewm(span=20, adjust=False).mean().values
    tr = np.maximum(h5 - l5, np.maximum(abs(h5 - np.r_[c5[0], c5[:-1]]), abs(l5 - np.r_[c5[0], c5[:-1]])))
    atr = pd.Series(tr).rolling(20, min_periods=5).mean().values
    out, pos = np.zeros(390), 0
    for k, e in enumerate(ends):
        if e < 30 or e >= FLAT:
            continue
        if pos and ((pos > 0 and c5[k] < ema[k]) or (pos < 0 and c5[k] > ema[k])):
            pos = 0
        elif not pos and e <= LAST_DEC and np.isfinite(atr[k]):
            pos = 1 if c5[k] > ema[k] + 2 * atr[k] else -1 if c5[k] < ema[k] - 2 * atr[k] else 0
        out[e - 1:min(e + 4, FLAT - 1)] = pos
    return out


def i_macd(X, d):
    ends, c5, _, _ = bars5(X, d)
    s = pd.Series(c5)
    macd = s.ewm(span=12, adjust=False).mean() - s.ewm(span=26, adjust=False).mean()
    sig = macd.ewm(span=9, adjust=False).mean()
    out, pos = np.zeros(390), 0
    for k, e in enumerate(ends):
        if e < 30 or e >= FLAT:
            continue
        want = 1 if (macd[k] > sig[k] and macd[k] > 0) else -1 if (macd[k] < sig[k] and macd[k] < 0) else 0
        if want != pos and (want == 0 or e <= LAST_DEC):
            pos = want
        out[e - 1:min(e + 4, FLAT - 1)] = pos
    return out


def i_inside(X, d):
    c, h, l, vw = _row(X, X.C, d), _row(X, X.H, d), _row(X, X.L, d), _row(X, X.VW, d)
    out, pos, armed = np.zeros(390), 0, None
    for m in range(30, FLAT):
        if m % 30 == 0 and m >= 60 and not pos and m <= LAST_DEC:
            ph, pl = h[m - 60:m - 30].max(), l[m - 60:m - 30].min()
            ch, cl_ = h[m - 30:m].max(), l[m - 30:m].min()
            armed = (ch, cl_, m + 30) if (ch <= ph and cl_ >= pl) else None
        px = c[m - 1]
        if pos and m <= LAST_DEC and pos * (px - vw[m - 1]) < 0:
            pos = 0
        elif not pos and armed and m <= min(armed[2], LAST_DEC):
            pos = 1 if px > armed[0] else -1 if px < armed[1] else 0
            if pos:
                armed = None
        out[m - 1] = pos
    return out


def i_window(a, b):
    def f(X, d):
        out = np.zeros(390)
        out[a - 1:b - 1] = 1.0
        return out
    return f


def i_drive(X, d):
    c, o, s30 = _row(X, X.C, d), X.daily.at[d, "open"], float(X.s30[d])
    out = np.zeros(390)
    mv = c[14] / o - 1
    if abs(mv) > 0.7 * s30:
        out[14:59] = np.sign(mv)
    return out


def intraday(csv):
    syms = ["QQQ", "SPY", "XLK", "SMH", "TSLA"]
    X = {s: load_min(s, csv) for s in syms}
    res = {}

    def add(name, s, fn):
        x = X[s]
        pos = {d: fn(x, d) for d in x.days}
        res[name] = (run(x, pos, 0.0), run(x, pos, x.harsh), orders(pos))
        print(f"{name} done", flush=True)

    for s in syms:
        add(f"166 EMA 9/21 + VWAP {s}", s, i_ema)
    for s in syms:
        add(f"167 minute RSI(14) {s}", s, i_rsi)
    for s in syms:
        add(f"168 5-min Bollinger breakout {s}", s, i_boll5)
    for s in ("SPY", "XLK", "SMH", "TSLA"):
        add(f"169 15-min opening range {s}", s, lambda x, d: range_break(x, d, 15, 16))
    for s in syms:
        add(f"170 lunch fade {s}", s, i_lunch)
    for s in syms:
        add(f"171 power hour {s}", s, i_power)
    for s in ("QQQ", "XLK", "SMH", "TSLA"):
        add(f"172 VWAP reversion all day {s}", s, i_vwrev)
    for s in syms:
        add(f"173 first-hour range breakout {s}", s, lambda x, d: range_break(x, d, 60, 61))
    for s in syms:
        add(f"174 gap and go {s}", s, i_gapgo)
    q, m = X["QQQ"], X["SMH"]

    def lead(x, d):
        out, pos = np.zeros(390), 0
        if d not in m.C.index:
            return out
        cq, cm = _row(x, x.C, d), _row(m, m.C, d)
        for k in range(30, FLAT):
            if k % 30 == 0 and k <= LAST_DEC:
                rq, rm = cq[k - 1] / cq[k - 31 if k > 30 else 0] - 1, cm[k - 1] / cm[k - 31 if k > 30 else 0] - 1
                pos = 1 if (rm > 0 and rm > rq) else -1 if (rm < 0 and rm < rq) else 0
            out[k - 1] = pos
        return out
    add("175 semis lead QQQ", "QQQ", lead)
    for s in ("XLK", "SMH", "TSLA"):
        add(f"176 Williams breakout {s}", s, williams)
    for s in ("XLK", "SMH", "TSLA"):
        add(f"177 prior-day high/low breakout {s}", s, prior_hl)
    for s in syms:
        add(f"178 VWAP band trend {s}", s, i_vwband)
    for s in syms:
        add(f"179 5-min Keltner breakout {s}", s, i_keltner)
    for s in syms:
        add(f"180 5-min MACD {s}", s, i_macd)
    for s in syms:
        add(f"181 inside 30-min bar breakout {s}", s, i_inside)
    add("182 long QQQ 15:00 to 15:55", "QQQ", i_window(330, FLAT))
    add("182 long QQQ 10:00 to 10:30", "QQQ", i_window(30, 60))
    add("182 long SPY 15:00 to 15:55", "SPY", i_window(330, FLAT))
    for s in syms:
        add(f"183 opening drive {s}", s, i_drive)
    _ = q, cl_win
    return res


def intraday_more(csv):
    res = {}
    for group, syms in (("184", "AAPL MSFT NVDA AMZN META GOOGL AVGO NFLX AMD COST".split()), ("185", "IWM DIA XLF XLE XLV".split())):
        for s in syms:
            try:
                x = load_min(s, csv)
            except Exception as e:
                print(f"{s}: no minute data ({type(e).__name__})", flush=True)
                continue
            x.harsh = 3.0 if group == "184" else 1.0
            pos = {d: live2(x, d) for d in x.days}
            res[f"{group} LIVE-Q {s}"] = (run(x, pos, 0.0), run(x, pos, x.harsh), orders(pos))
            print(f"{group} {s} done", flush=True)
    return res


GROUPS = {"daily_etf": daily_etf, "daily_stock": daily_stock, "intraday": intraday, "intraday_more": intraday_more}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--group", required=True, choices=list(GROUPS))
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/zoo2_offline") if args.csv_dir else ROOT / "results"
    res = GROUPS[args.group](args.csv_dir)
    cols, L = {}, [f"# Zoo 2, {args.group}: {len(res)} strategies", "",
                   f"Rules fixed before the run (top of research_zoo2.py). Split at {R.UNSEEN_FROM}. "
                   "Turnover = average daily change in position (daily) or orders a day (intraday).", "",
                   "| Strategy | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |", "|---|---|---|---|---|"]
    for name, (real, harsh, turn) in res.items():
        real, harsh = real.copy(), harsh.copy()
        real.index = harsh.index = pd.Index(real.index)
        cols[f"{name} (real)"], cols[f"{name} (harsh)"] = real, harsh
        a, u = R.split(real.dropna())
        h = R.split(harsh.dropna())[1]
        L.append(f"| {name} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {turn:.2f} |")
    out.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(cols).sort_index()
    df.to_csv(out / f"zoo2_{args.group}_daily_returns.csv")
    (out / f"zoo2_{args.group}_summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
