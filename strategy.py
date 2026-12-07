"""
SPY intraday momentum ("noise area" breakout) strategy.

Source: Zarattini, Aziz, Barbon (2024), "Beat the Market: An Effective
Intraday Momentum Strategy for S&P500 ETF (SPY)", Swiss Finance Institute
Research Paper 24-97.

Rules (paper's best version: "current band + VWAP" stop, vol-targeted):
  sigma(m)  = mean over prior 14 days of |close(m) / open - 1|, m = minute of day
  UB(m)     = max(open, prev_close) * (1 + VM * sigma(m))
  LB(m)     = min(open, prev_close) * (1 - VM * sigma(m))
  At 10:00, 10:30 ... 15:30 only:
    long  if price > UB and price > VWAP
    short if price < LB and price < VWAP
    flat  otherwise
  (Equivalent to entering outside the band with a trailing stop at max(UB, VWAP) / min(LB, VWAP).)
  Flat at 15:55 (FLAT_MINUTE), when the live bot closes everything; the paper exits at the 16:00 close.
  Shares = equity * min(MAX_LEV, TARGET_VOL / daily_vol_14d) / open

v1.0 bug fixed here: v1.0 re-entered on the band alone, so the VWAP stop never bound.

This module holds only pure functions so the backtest and the live bot
make decisions with identical code.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

LOOKBACK = 14
TARGET_VOL = 0.02
MAX_LEV = 4.0
SESSION_MINUTES = 390  # 9:30 to 16:00
FLAT_MINUTE = 385      # 15:55: the live bot closes everything 5 minutes before the bell, so backtests exit here too


def minute_index(ts: pd.Timestamp) -> int:
    """Minutes since 9:30 ET for a bar END time (9:31 -> 1, 16:00 -> 390)."""
    return (ts.hour - 9) * 60 + ts.minute - 30


def is_decision_minute(m: int) -> bool:
    """HH:00 or HH:30, from 10:00 (m=30) through 15:30 (m=360)."""
    return 30 <= m <= 360 and m % 30 == 0


def day_matrix(bars: pd.DataFrame) -> pd.DataFrame:
    """
    bars: 1-minute bars, tz-aware ET index of bar START times, regular session,
    columns open/high/low/close/volume.
    Returns wide frame: rows = date, columns = minute index 1..390 of closes
    (by bar END time), forward-filled inside each day.
    """
    b = bars.copy()
    end = b.index + pd.Timedelta(minutes=1)
    b["date"] = end.date
    b["m"] = [minute_index(t) for t in end]
    b = b[(b["m"] >= 1) & (b["m"] <= SESSION_MINUTES)]
    wide = b.pivot_table(index="date", columns="m", values="close", aggfunc="last")
    wide = wide.reindex(columns=range(1, SESSION_MINUTES + 1)).ffill(axis=1)
    return wide


def daily_table(bars: pd.DataFrame) -> pd.DataFrame:
    """One row per date: open (first bar open), close (last close)."""
    b = bars.copy()
    b["date"] = (b.index + pd.Timedelta(minutes=1)).date
    g = b.groupby("date")
    d = pd.DataFrame({"open": g["open"].first(), "close": g["close"].last()})
    d["prev_close"] = d["close"].shift(1)
    d["ret"] = d["close"].pct_change()
    return d


def bands_for_day(
    closes_wide: pd.DataFrame,
    daily: pd.DataFrame,
    date,
    vm: float = 1.0,
) -> tuple[np.ndarray, np.ndarray, float] | None:
    """UB and LB arrays (index 0 = minute 1) for `date`, plus the day's open."""
    dates = list(closes_wide.index)
    if date not in dates:
        return None
    i = dates.index(date)
    if i < LOOKBACK:
        return None
    prior = dates[i - LOOKBACK : i]
    moves = (closes_wide.loc[prior].values / daily.loc[prior, "open"].values[:, None] - 1.0)
    sigma = np.nanmean(np.abs(moves), axis=0)
    o = daily.at[date, "open"]
    pc = daily.at[date, "prev_close"]
    if np.isnan(pc):
        return None
    ub = max(o, pc) * (1 + vm * sigma)
    lb = min(o, pc) * (1 - vm * sigma)
    return ub, lb, o


def size_multiplier(daily: pd.DataFrame, date, target_vol: float | None = None) -> float | None:
    """min(MAX_LEV, target_vol / 14-day realized daily vol), using days before `date`.
    target_vol defaults to the paper's TARGET_VOL; the live bot passes TARGET_VOL * config.SIZE_MULT."""
    dates = list(daily.index)
    i = dates.index(date)
    if i < LOOKBACK + 1:
        return None
    rets = daily["ret"].iloc[i - LOOKBACK : i]
    vol = rets.std(ddof=1)
    if not np.isfinite(vol) or vol <= 0:
        return None
    return min(MAX_LEV, (TARGET_VOL if target_vol is None else target_vol) / vol)


def decide(price: float, ub: float, lb: float, vwap: float) -> int:
    """Target position (-1, 0, +1) at a decision time. Stateless by design."""
    if price > ub and price > vwap:
        return 1
    if price < lb and price < vwap:
        return -1
    return 0


def stitch(sip: pd.DataFrame, iex: pd.DataFrame) -> pd.DataFrame:
    """Today's bars as the live bot has them on the free data plan: full-market (SIP) bars for everything at
    least 16 minutes old, one-exchange (IEX) bars after that, with IEX volume scaled up by the day's
    full-market / IEX volume ratio so VWAP and the pressure reading stay full-market weighted.
    One function for the bot (bot.intraday_bars) and for tracking's replay of what the bot saw."""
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


def close_location(day: pd.DataFrame, m: int, window: int = 30) -> float:
    """Studies 71/81/83, the "buying pressure" entry filter. Today's minute bars (ET index of bar START) whose
    minute index (by bar END) is in m-window+1 .. m: volume-weighted average of (close - low) / (high - low),
    0.5 for a bar with no range, 0.5 when there is no volume. Above 0.5: bars have been closing near their highs."""
    if day is None or not len(day):
        return 0.5
    end = day.index + pd.Timedelta(minutes=1)
    mi = (end.hour * 60 + end.minute) - (9 * 60 + 30)
    x = day[(mi > m - window) & (mi <= m) & (mi >= 1)]
    v = float(x["volume"].sum()) if len(x) else 0.0
    if v <= 0:
        return 0.5
    rng = x["high"] - x["low"]
    cl = ((x["close"] - x["low"]) / rng.where(rng > 0)).fillna(0.5)
    return float((cl * x["volume"]).sum() / v)


def pressure_ok(cl: float, side: int) -> bool:
    """A new long needs bars closing in the upper half (cl > 0.5), a new short in the lower half."""
    return cl > 0.5 if side > 0 else cl < 0.5
