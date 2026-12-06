"""
Study 8: the strategy zoo. About 100 pre-registered variants from 15 published strategy families, run
through one scorecard that adjusts for luck, so many ideas can be tested at once without fooling ourselves.

Families (rules fixed in this file before any result was seen; every variant counts as a trial):
  F1  trend timing: hold an ETF while it closes above its N-day average (leveraged ETFs use their index's
      average), else cash. N = 50, 100, 200.
  F2  time-series momentum: hold while the L-day return is positive, else cash. L = 21, 63, 126, 252.
  F3  sector momentum (Moskowitz & Grinblatt 1999): monthly, hold the top 1 or 3 sector ETFs by 3, 6 or
      12-1 month return; plus top 3 minus bottom 3.
  F4  short-term reversal (Lehmann 1990): weekly, hold the 3 sector ETFs that fell most over 5 or 10
      days; plus the long-short version.
  F5  IBS: hold an index ETF for a day after it closes in the bottom 10% or 20% of its daily range.
  F6  RSI(2) (Connors & Alvarez 2009): buy when RSI(2) < 5 or 10 above the 200-day average, sell on a
      close above the 5-day average.
  F7  turn of the month (Lakonishok & Smidt 1988): hold over the last trading day through the third.
  F8  overnight drift (Cliff, Cooper & Gulen 2008): buy at the close, sell at the next open.
  F9  opening gaps: after a gap of 0.5% or 1%, trade open to close with or against the gap.
  F10 volatility-managed (Moreira & Muir 2017): exposure = 15% / 21-day realized vol, capped at 2x.
  F11 VIX curve: hold while VIX < VIX3M, else cash.
  F12 dual momentum (Antonacci 2014): monthly, the stronger of US vs international stocks by 12-month
      return if it beat T-bills (SHY), else bonds (IEF).
  F13 Halloween (Bouman & Jacobsen 2002): hold November through April.
  F14 TQQQ only while QQQ is above its 200-day average and the VIX curve slopes up.
  F15 opening-range breakout (Zarattini & Aziz 2023): trade the direction of the first 5 or 15 minutes,
      stop at the range's far end, target 10x the risk, else exit at the close; 1% risk, 4x cap.

Execution: slow signals trade at the next open; same-day signals (F4-F7) at the close, with the signal
read from the close itself (live, from a price a few minutes earlier). Costs per side: realistic 2 bps
(ORB 1 bp, plus stops filled at the stop or worse), harsh 3x that.

Scorecard. Pick half: 2016 to Apr 2024. A variant survives only if its pick-half Sharpe beats what the
luckiest of N trials would show by chance (deflated Sharpe ratio > 0.95; Bailey & Lopez de Prado 2014).
Survivors are judged on the unseen half (May 2024 on): Sharpe >= 1.0 at realistic costs and > 0 at harsh.
Each variant's correlation with the live book is shown: a diversifier helps more than a copy.

  python research_zoo.py              # Alpaca keys + Cboe CSVs (GitHub Actions)
  python research_zoo.py --offline    # synthetic data: plumbing test only
Writes results/zoo_summary.md, results/zoo_variants.csv, results/zoo_daily_returns.csv
"""
from __future__ import annotations

import argparse
import math
from datetime import datetime, timedelta
from pathlib import Path
from statistics import NormalDist

import numpy as np
import pandas as pd

import config as C
import research_common as R

ROOT = Path(__file__).parent
OUT = ROOT / "results"
INDEX = ["SPY", "QQQ", "IWM", "DIA"]
SECTORS = ["XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY", "XLRE", "XLC"]
OTHER = ["EFA", "IEF", "SHY", "GLD", "TLT", "SMH"]
LEVERED = {"TQQQ": "QQQ", "UPRO": "SPY", "SOXL": "SMH"}
SYMBOLS = INDEX + SECTORS + OTHER + list(LEVERED)
ORB_SYMBOLS = ["QQQ", "SPY", "IWM"]
COST = {"realistic": 0.0002, "harsh": 0.0006}
ORB_COST = {"realistic": 0.0001, "harsh": 0.0003}
N01 = NormalDist()


# ------------------------------------------------------------------ data
def alpaca_daily(symbols):
    import os
    from alpaca.data.enums import Adjustment, DataFeed
    from alpaca.data.historical import StockHistoricalDataClient
    from alpaca.data.requests import StockBarsRequest
    from alpaca.data.timeframe import TimeFrame
    cl = StockHistoricalDataClient(os.environ["ALPACA_KEY"], os.environ["ALPACA_SECRET"])
    req = StockBarsRequest(symbol_or_symbols=symbols, timeframe=TimeFrame.Day, start=datetime(2015, 1, 1),
                           end=datetime.now() - timedelta(days=1), adjustment=Adjustment.ALL, feed=DataFeed.SIP)
    df = cl.get_stock_bars(req).df
    P = {}
    for f in ("open", "high", "low", "close"):
        w = df[f].unstack(0)
        w.index = pd.Index(w.index.tz_convert("America/New_York").date)
        P[f] = w.sort_index()
    return P


def synthetic():
    rng = np.random.default_rng(8)
    days = pd.Index([d.date() for d in pd.bdate_range("2015-06-01", "2026-12-04")])
    P = {f: pd.DataFrame(index=days, columns=SYMBOLS, dtype=float) for f in ("open", "high", "low", "close")}
    for s in SYMBOLS:
        c = 100 * np.exp(np.cumsum(rng.normal(0.0003, 0.012, len(days))))
        o = c * np.exp(rng.normal(0, 0.004, len(days)))
        P["open"][s], P["close"][s] = o, c
        P["high"][s] = np.maximum(o, c) * (1 + abs(rng.normal(0, 0.004, len(days))))
        P["low"][s] = np.minimum(o, c) * (1 - abs(rng.normal(0, 0.004, len(days))))
    vix = pd.Series(18 + np.cumsum(rng.normal(0, 0.8, len(days))).clip(-8, 40), index=days)
    return P, vix, vix + rng.normal(1.0, 1.5, len(days))


def synthetic_minutes(seed):
    rng = np.random.default_rng(seed)
    out = []
    for d in pd.bdate_range("2022-01-03", "2025-12-31"):
        idx = pd.date_range(d + pd.Timedelta(hours=9, minutes=30), periods=390, freq="min", tz="America/New_York")
        c = 400 * np.exp(np.cumsum(rng.normal(0, 0.0006, 390)))
        o = np.r_[c[0], c[:-1]]
        out.append(pd.DataFrame({"open": o, "high": np.maximum(o, c) * 1.0002, "low": np.minimum(o, c) * 0.9998,
                                 "close": c, "volume": 1e5}, index=idx))
    return pd.concat(out)


# ------------------------------------------------------------------ signal -> returns
def run_weights(W: pd.DataFrame, P: dict, mode: str, cost: float) -> pd.Series:
    """W: weights decided at each day's close (date x symbol). 'moc': traded at that close.
    'open': traded at the next open (the night belongs to the previous weights)."""
    idx = P["close"].index
    W = W.reindex(idx).fillna(0.0)
    c, o = P["close"][W.columns], P["open"][W.columns]
    cc = (c / c.shift(1) - 1).fillna(0.0)
    on = (o / c.shift(1) - 1).fillna(0.0)
    intra = (c / o - 1).fillna(0.0)
    turn = (W - W.shift(1)).abs().sum(axis=1).fillna(0.0)
    if mode == "moc":
        r = (W.shift(1) * cc).sum(axis=1) - cost * turn.shift(1).fillna(0.0)
    else:
        r = (W.shift(2) * on).sum(axis=1) + (W.shift(1) * intra).sum(axis=1) - cost * turn.shift(1).fillna(0.0)
    return r.fillna(0.0)


def month_ends(idx):
    return [d for i, d in enumerate(idx[:-1]) if idx[i + 1].month != d.month]


def week_ends(idx):
    return [d for i, d in enumerate(idx[:-1]) if pd.Timestamp(idx[i + 1]).isocalendar()[1] != pd.Timestamp(d).isocalendar()[1]]


def hold_until_next(rows: dict, idx, cols) -> pd.DataFrame:
    """Weights set on rebalance days, held until the next one."""
    W = pd.DataFrame(np.nan, index=idx, columns=cols)
    for d, w in rows.items():
        W.loc[d] = 0.0
        for s, v in w.items():
            W.loc[d, s] = v
    return W.ffill().fillna(0.0)


def rsi(c: pd.Series, n=2) -> pd.Series:
    d = c.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + up / dn.replace(0, np.nan))


def orb_returns(bars: pd.DataFrame, or_min: int, cost: float) -> pd.Series:
    """Daily returns (per $1 of equity) of the opening-range breakout on one symbol's minute bars."""
    m_all = (bars.index.hour - 9) * 60 + bars.index.minute - 30
    bars = bars[(m_all >= 0) & (m_all < 390)]
    out = {}
    for d, g in bars.groupby(bars.index.date):
        m = ((g.index.hour - 9) * 60 + g.index.minute - 30).values
        o, h, l, c = (g[x].values for x in ("open", "high", "low", "close"))
        rng_, after = m < or_min, np.nonzero(m >= or_min)[0]
        if rng_.sum() < 0.6 * or_min or len(after) < 60:
            continue
        o0, c0 = o[rng_][0], c[rng_][-1]
        if c0 == o0:
            out[d] = 0.0
            continue
        side = 1 if c0 > o0 else -1
        stop = l[rng_].min() if side > 0 else h[rng_].max()
        k = after[0]
        entry = o[k]
        risk = side * (entry - stop)
        if risk <= 0:
            out[d] = 0.0
            continue
        target = entry + side * 10 * risk
        shares = min(0.01 / risk, 4.0 / entry)          # per $1 of equity: 1% risk, 4x cap
        exitp = c[after[-1]]
        for j in after:
            if side > 0:
                if l[j] <= stop:
                    exitp = min(stop, o[j])
                    break
                if h[j] >= target:
                    exitp = o[j] if o[j] >= target else target
                    break
            else:
                if h[j] >= stop:
                    exitp = max(stop, o[j])
                    break
                if l[j] <= target:
                    exitp = o[j] if o[j] <= target else target
                    break
        out[d] = shares * side * (exitp - entry) - shares * cost * (entry + exitp)
    return pd.Series(out, dtype=float)


# ------------------------------------------------------------------ the families
def build(P, vix, vix3m, minutes):
    c, o, h, l = P["close"], P["open"], P["high"], P["low"]
    idx = c.index
    V = []           # (family, name, weights-or-None, mode, precomputed returns per tier or None)

    def add(fam, name, W=None, mode="open", fn=None):
        V.append((fam, name, W, mode, fn))

    for sym in ["SPY", "QQQ", "IWM"] + list(LEVERED):
        base = c[LEVERED.get(sym, sym)]
        for n in (50, 100, 200):
            add("F1 trend timing", f"{sym} above {n}-day average", pd.DataFrame({sym: (base > base.rolling(n).mean()).astype(float)}))
    for sym in ["SPY", "QQQ", "GLD", "TLT"]:
        for L in (21, 63, 126, 252):
            add("F2 time-series momentum", f"{sym} {L}-day return > 0", pd.DataFrame({sym: (c[sym] / c[sym].shift(L) - 1 > 0).astype(float)}))
    me = month_ends(idx)
    for L, label in ((63, "3m"), (126, "6m"), (252, "12-1m")):
        mom = (c[SECTORS].shift(21) / c[SECTORS].shift(252) - 1) if L == 252 else (c[SECTORS] / c[SECTORS].shift(L) - 1)
        for top in (1, 3):
            rows = {d: {s: 1 / top for s in mom.loc[d].dropna().nlargest(top).index} for d in me if mom.loc[d].notna().sum() >= 6}
            add("F3 sector momentum", f"top {top} by {label}", hold_until_next(rows, idx, SECTORS))
        rows = {}
        for d in me:
            r_ = mom.loc[d].dropna()
            if len(r_) >= 6:
                rows[d] = {**{s: 1 / 3 for s in r_.nlargest(3).index}, **{s: -1 / 3 for s in r_.nsmallest(3).index}}
        add("F3 sector momentum", f"top 3 minus bottom 3 by {label}", hold_until_next(rows, idx, SECTORS))
    we = week_ends(idx)
    for k in (5, 10):
        ret = c[SECTORS] / c[SECTORS].shift(k) - 1
        lo = {d: {s: 1 / 3 for s in ret.loc[d].dropna().nsmallest(3).index} for d in we if ret.loc[d].notna().sum() >= 6}
        add("F4 short-term reversal", f"worst 3 sectors over {k} days", hold_until_next(lo, idx, SECTORS), "moc")
        ls = {d: {**{s: 1 / 3 for s in ret.loc[d].dropna().nsmallest(3).index},
                  **{s: -1 / 3 for s in ret.loc[d].dropna().nlargest(3).index}} for d in we if ret.loc[d].notna().sum() >= 6}
        add("F4 short-term reversal", f"worst 3 minus best 3 over {k} days", hold_until_next(ls, idx, SECTORS), "moc")
    for sym in INDEX:
        ibs = (c[sym] - l[sym]) / (h[sym] - l[sym]).replace(0, np.nan)
        for th in (0.1, 0.2):
            add("F5 IBS", f"{sym} IBS < {th}", pd.DataFrame({sym: (ibs < th).astype(float)}), "moc")
    for sym in INDEX:
        r2, s200, s5 = rsi(c[sym]), c[sym].rolling(200).mean(), c[sym].rolling(5).mean()
        for th in (5, 10):
            pos, x = [], 0.0
            for d in idx:
                if x == 0 and r2[d] < th and c[sym][d] > s200[d]:
                    x = 1.0
                elif x == 1 and c[sym][d] > s5[d]:
                    x = 0.0
                pos.append(x)
            add("F6 RSI(2)", f"{sym} RSI2 < {th}", pd.DataFrame({sym: pos}, index=idx), "moc")
    months = pd.Series([(d.year, d.month) for d in idx], index=idx)
    rank_from_end = months.groupby(months).cumcount(ascending=False)       # 0 = last trading day
    rank_from_start = months.groupby(months).cumcount()                    # 0 = first trading day
    tom = ((rank_from_end <= 1) | (rank_from_start <= 1)).astype(float)    # held over day -1 through day +3
    for sym in ["SPY", "QQQ", "IWM"]:
        add("F7 turn of month", f"{sym}", pd.DataFrame({sym: tom}), "moc")
    for sym in ["SPY", "QQQ", "IWM", "DIA"]:
        def overnight(tier, sym=sym):
            return (o[sym] / c[sym].shift(1) - 1 - 2 * COST[tier]).fillna(0.0)
        add("F8 overnight drift", f"{sym}", fn=overnight)
    for sym in ["SPY", "QQQ", "IWM"]:
        for g in (0.005, 0.01):
            for mode_ in ("fade", "follow"):
                def gap(tier, sym=sym, g=g, mode_=mode_):
                    gp = o[sym] / c[sym].shift(1) - 1
                    side = np.sign(gp).where(gp.abs() >= g, 0.0) * (-1 if mode_ == "fade" else 1)
                    return (side * (c[sym] / o[sym] - 1) - 2 * COST[tier] * side.abs()).fillna(0.0)
                add("F9 opening gaps", f"{sym} {mode_} gaps >= {g:.1%}", fn=gap)
    for sym in ["SPY", "QQQ"]:
        vol = (c[sym] / c[sym].shift(1) - 1).rolling(21).std() * math.sqrt(252)
        add("F10 vol-managed", f"{sym} 15% vol target, 2x cap", pd.DataFrame({sym: (0.15 / vol).clip(upper=2.0).fillna(0.0)}))
    calm = pd.Series([1.0 if (d in vix.index and d in vix3m.index and vix[d] < vix3m[d]) else 0.0 for d in idx], index=idx)
    for sym in ["SPY", "QQQ", "TQQQ"]:
        add("F11 VIX curve", f"{sym} while VIX < VIX3M", pd.DataFrame({sym: calm}))
    r12 = c / c.shift(252) - 1
    for us in ("SPY", "QQQ"):
        rows = {}
        for d in me:
            if pd.isna(r12.loc[d, [us, "EFA", "SHY"]]).any():
                continue
            best = us if r12.loc[d, us] >= r12.loc[d, "EFA"] else "EFA"
            rows[d] = {best: 1.0} if r12.loc[d, best] > r12.loc[d, "SHY"] else {"IEF": 1.0}
        add("F12 dual momentum", f"{us} vs EFA, else IEF", hold_until_next(rows, idx, [us, "EFA", "IEF"]))
    for sym in ["SPY", "QQQ"]:
        add("F13 Halloween", f"{sym} Nov-Apr", pd.DataFrame({sym: [1.0 if d.month in (11, 12, 1, 2, 3, 4) else 0.0 for d in idx]}, index=idx))
    q200 = (c["QQQ"] > c["QQQ"].rolling(200).mean()).astype(float)
    add("F14 leveraged + filters", "TQQQ while QQQ > 200-day and VIX < VIX3M", pd.DataFrame({"TQQQ": q200 * calm}))
    for sym in ORB_SYMBOLS:
        if sym not in minutes:
            continue
        for om in (5, 15):
            def orb(tier, sym=sym, om=om):
                return orb_returns(minutes[sym], om, ORB_COST[tier])
            add("F15 opening-range breakout", f"{sym} {om}-minute range", fn=orb)
    return V


# ------------------------------------------------------------------ scorecard
def moments(r: pd.Series):
    x = r.values
    sd = x.std(ddof=1)
    sr = x.mean() / sd if sd > 0 else 0.0
    z = (x - x.mean()) / sd if sd > 0 else x * 0
    return sr, float((z ** 3).mean()), float((z ** 4).mean()), len(x)


def deflated(srs: list[float], stats: list[tuple]) -> tuple[list[float], float]:
    """Deflated Sharpe ratio of each trial (daily Sharpe units) given all N trials."""
    n = len(srs)
    v = float(np.var(srs, ddof=1))
    g = 0.5772156649
    sr0 = math.sqrt(v) * ((1 - g) * N01.inv_cdf(1 - 1 / n) + g * N01.inv_cdf(1 - 1 / (n * math.e)))
    out = []
    for sr, (_, skew, kurt, T) in zip(srs, stats):
        den = 1 - skew * sr + (kurt - 1) / 4 * sr ** 2
        out.append(N01.cdf((sr - sr0) * math.sqrt(T - 1) / math.sqrt(den)) if den > 0 and T > 1 else 0.0)
    return out, sr0


def live_book() -> pd.Series:
    """The live account's daily returns: four tech momentum seats at SIZE_MULT on $80k of $100k, plus the
    QQQ options seat (half Kelly, 8.75% per trade, $10k)."""
    tech = pd.read_csv(ROOT / "results" / "basket_daily_returns.csv", index_col=0, parse_dates=True)
    seats = [s for s in C.SEATS.values() if s.get("enabled") and s.get("kind", "shares") == "shares"]
    t = tech[[f"{s['symbol']} momentum" for s in seats]].dropna()
    t.index = pd.Index(t.index.date)
    book = sum(s["capital"] for s in seats) / 100_000 * C.SIZE_MULT * t.mean(axis=1)
    f = ROOT / "results" / "options_qqq_trades.csv"
    if f.exists():
        tr = pd.read_csv(f)
        tr = tr[(tr["cost"] == "alpaca") & (tr["key"] == "long vm1.0 strike_offset=0")]
        opt = tr.groupby("date")["r"].sum() * 0.0875 * 0.10
        opt.index = pd.Index(pd.to_datetime(opt.index).date)
        book = book.add(opt, fill_value=0.0)
    return book


def main():
    global OUT
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true")
    args = ap.parse_args()
    if args.offline:
        P, vix, vix3m = synthetic()
        minutes = {s: synthetic_minutes(i) for i, s in enumerate(ORB_SYMBOLS)}
        OUT = Path("/tmp/zoo_test_out")                       # never touch results/
    else:
        from data import load_history
        from research_beyond import cboe
        P = alpaca_daily(SYMBOLS)
        vix, vix3m = cboe("VIX"), cboe("VIX3M")
        minutes = {s: load_history(s, 2016) for s in ORB_SYMBOLS}
    print("daily panel:", {f: P[f].shape for f in P}, "| minutes:", {s: len(m) for s, m in minutes.items()}, flush=True)

    variants = build(P, vix, vix3m, minutes)
    print(f"{len(variants)} variants", flush=True)
    rets = {}
    for fam, name, W, mode, fn in variants:
        for tier in ("realistic", "harsh"):
            r = fn(tier) if fn else run_weights(W, P, mode, COST[tier])
            r.index = pd.Index(r.index)
            first = r[r != 0].index.min() if (r != 0).any() else None
            rets[(fam, name, tier)] = r[r.index >= first] if first is not None else r

    keys = [(f, n) for f, n, *_ in variants]
    picks = {k: R.split(rets[(*k, "realistic")])[0] for k in keys}
    ok = [k for k in keys if len(picks[k]) > 250 and picks[k].std() > 0]
    mom = [moments(picks[k]) for k in ok]
    dsr, sr0 = deflated([m[0] for m in mom], mom)
    dsr_of = dict(zip(ok, dsr))
    book = live_book()

    rows = []
    for k in keys:
        a, b = R.split(rets[(*k, "realistic")])
        bh = R.split(rets[(*k, "harsh")])[1]
        sa, sb, sh = R.stats(a), R.stats(b), R.stats(bh)
        both = pd.concat([book.rename("book"), b.rename("v")], axis=1).dropna()
        corr = both["book"].corr(both["v"]) if len(both) > 60 and both["v"].std() > 0 else float("nan")
        d = dsr_of.get(k, 0.0)
        survives = d > 0.95
        passed = survives and bool(sb) and bool(sh) and sb["sharpe"] >= 1.0 and sh["sharpe"] > 0
        rows.append({"family": k[0], "variant": k[1],
                     "pick_sharpe": sa.get("sharpe", np.nan) if sa else np.nan, "dsr": d,
                     "test_sharpe": sb.get("sharpe", np.nan) if sb else np.nan,
                     "test_sharpe_harsh": sh.get("sharpe", np.nan) if sh else np.nan,
                     "test_cagr": sb.get("cagr", np.nan) if sb else np.nan, "test_mdd": sb.get("mdd", np.nan) if sb else np.nan,
                     "test_worst_week": sb.get("worst_week", np.nan) if sb else np.nan,
                     "in_market": float((rets[(*k, "realistic")] != 0).mean()), "corr_live": corr,
                     "verdict": "PASS" if passed else ("survived pick, failed unseen" if survives else "luck-level on pick half")})
    df = pd.DataFrame(rows).sort_values(["dsr", "pick_sharpe"], ascending=False)

    n = len(ok)
    L = ["# Study 8: the strategy zoo", "",
         f"{len(keys)} variants from 15 families, rules fixed in advance (see research_zoo.py). Pick half: 2016 to "
         f"Apr 2024; unseen: {R.UNSEEN_FROM} on. Costs per side: 2 bps realistic, 6 bps harsh (ORB 1 and 3 bps plus stop slippage).", "",
         f"Luck bar: the best of {n} trials with no edge at all would show a pick-half Sharpe near "
         f"{sr0 * math.sqrt(252):.2f}. A variant survives only if its deflated Sharpe ratio is above 0.95.", "",
         f"Survived the luck bar: {int((df['dsr'] > 0.95).sum())}. Passed the unseen half too: {int((df['verdict'] == 'PASS').sum())}.", "",
         "## Leaderboard (top 30 by deflated Sharpe, then every PASS)", "",
         "| Family | Variant | Sharpe before May 2024 | Deflated Sharpe | Sharpe since (unseen) | Harsh costs | CAGR since | "
         "Max DD since | Worst week | Days in market | Corr. with live book | Verdict |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    show = pd.concat([df.head(30), df[df["verdict"] == "PASS"]]).drop_duplicates(subset=["family", "variant"])
    for r in show.itertuples():
        L.append(f"| {r.family} | {r.variant} | {r.pick_sharpe:.2f} | {r.dsr:.2f} | {r.test_sharpe:.2f} | {r.test_sharpe_harsh:.2f} | "
                 f"{r.test_cagr:.1%} | {r.test_mdd:.0%} | {r.test_worst_week:.1%} | {r.in_market:.0%} | {r.corr_live:.2f} | {r.verdict} |")
    L += ["", "## By family (best unseen Sharpe among its variants, realistic costs)", "",
          "| Family | Variants | Best pick-half Sharpe | Best deflated Sharpe | Best unseen Sharpe |", "|---|---|---|---|---|"]
    for fam, g in df.groupby("family"):
        L.append(f"| {fam} | {len(g)} | {g['pick_sharpe'].max():.2f} | {g['dsr'].max():.2f} | {g['test_sharpe'].max():.2f} |")

    OUT.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT / "zoo_variants.csv", index=False)
    top = [tuple(x) for x in show[["family", "variant"]].values]
    pd.DataFrame({f"{f} | {v}": rets[(f, v, "realistic")] for f, v in top}).to_csv(OUT / "zoo_daily_returns.csv")
    (OUT / "zoo_summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
