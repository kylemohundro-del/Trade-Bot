"""Replays the signal over history, one row per half-hour decision. Used by both backtests."""
from __future__ import annotations

import numpy as np
import pandas as pd

import strategy as S

COLUMNS = ["date", "m", "price", "ub", "lb", "vwap", "pos_before", "target", "open", "mult"]


def simulate(bars: pd.DataFrame, vm: float = 1.0, flat_m: int | None = None, step: int = 30):
    """flat_m: minute of the forced exit (default strategy.FLAT_MINUTE = 15:55, as the live bot does).
    Pass strategy.SESSION_MINUTES to exit at the 16:00 close, as the paper does.
    step: minutes between decisions, from 10:00 to 15:30 (30 = the live bot; research only otherwise)."""
    flat_m = S.FLAT_MINUTE if flat_m is None else flat_m
    wide = S.day_matrix(bars)
    daily = S.daily_table(bars).loc[wide.index]

    b = bars.copy()
    b["date"] = (b.index + pd.Timedelta(minutes=1)).date
    b["tp_v"] = (b["high"] + b["low"] + b["close"]) / 3 * b["volume"]
    by_day = dict(tuple(b.groupby("date")))

    rows = []
    for date in wide.index:
        bands = S.bands_for_day(wide, daily, date, vm)
        mult = S.size_multiplier(daily, date) if bands else None
        if bands is None or mult is None:
            continue
        ub, lb, o = bands
        day = by_day[date]
        cv, cpv = day["volume"].cumsum().values, day["tp_v"].cumsum().values
        vw_by_m = pd.Series({S.minute_index(ts): (cpv[k] / cv[k] if cv[k] > 0 else np.nan)
                             for k, ts in enumerate(day.index + pd.Timedelta(minutes=1))})
        vwap = vw_by_m.reindex(range(1, S.SESSION_MINUTES + 1)).ffill().bfill().values  # no gaps
        closes = wide.loc[date].values
        pos = 0
        for m in list(range(30, 361, step)) + [flat_m]:
            px = closes[m - 1]
            vw = vwap[m - 1]
            if m == flat_m:
                target = 0
            else:
                target = S.decide(px, ub[m - 1], lb[m - 1], vw)
            rows.append((date, m, px, ub[m - 1], lb[m - 1], vw, pos, target, o, mult))
            pos = target
    return pd.DataFrame(rows, columns=COLUMNS), wide, daily


def day_targets(g: pd.DataFrame, rule: str, sigma30: float, entry_step: int = 30, pressure: bool = False) -> np.ndarray:
    """One day of step-1 signals (no flat-minute row) -> positions with minute-watched exits (Study 51).
    Entries only at decisions; rule "B" (the live exit_watch="vwap") goes flat when price crosses VWAP.
    pressure: a new entry also needs strategy.pressure_ok on the row's "press" column (Study 71); when it
    fails the seat stays or goes flat."""
    pos, entry, out = 0, np.nan, []
    press = g["press"].values if pressure else np.full(len(g), 0.5)
    for m, raw, p, v, cl in zip(g["m"].values, g["target"].values, g["price"].values, g["vwap"].values, press):
        if m % entry_step == (0 if entry_step == 30 else 30):      # decision times: every 30 min, or hourly from 10:00
            if pressure and raw != pos and raw != 0 and not S.pressure_ok(cl, int(raw)):
                raw = 0
            if raw != pos:
                pos, entry = int(raw), p
        elif pos != 0:
            hit = False
            if rule == "A":
                hit = raw != pos
            elif rule == "B":
                hit = (pos > 0 and p < v) or (pos < 0 and p > v)
            elif rule in ("C", "D") and np.isfinite(sigma30):
                k = 1.0 if rule == "C" else 2.0
                hit = pos * (p / entry - 1) <= -k * sigma30
            if hit:
                pos = 0
        out.append(pos)
    return np.array(out)


def add_pressure(sig: pd.DataFrame, bars: pd.DataFrame, window: int = 30) -> pd.DataFrame:
    """Adds "press" (strategy.close_location at each row's minute), computed for all rows at once."""
    b = bars.copy()
    end = b.index + pd.Timedelta(minutes=1)
    b["date"], b["m"] = end.date, (end.hour * 60 + end.minute) - (9 * 60 + 30)
    b = b[(b["m"] >= 1) & (b["m"] <= S.SESSION_MINUTES)]
    rng = b["high"] - b["low"]
    b["clv"] = ((b["close"] - b["low"]) / rng.where(rng > 0)).fillna(0.5) * b["volume"]
    cols = range(1, S.SESSION_MINUTES + 1)
    num = b.pivot_table(index="date", columns="m", values="clv", aggfunc="sum").reindex(columns=cols).fillna(0.0)
    den = b.pivot_table(index="date", columns="m", values="volume", aggfunc="sum").reindex(columns=cols).fillna(0.0)
    num, den = num.T.rolling(window, min_periods=1).sum().T, den.T.rolling(window, min_periods=1).sum().T
    pm = (num / den.where(den > 0)).fillna(0.5)
    s = sig.copy()
    s["press"] = [pm.at[d, m] if d in pm.index else 0.5 for d, m in zip(s["date"], s["m"])]
    return s


def add_bot_pressure(sig: pd.DataFrame, sip: pd.DataFrame, iex: pd.DataFrame, window: int = 30) -> pd.DataFrame:
    """Replace "press" at each half-hour decision with the reading the live bot has at that moment: full-market
    bars up to 16 minutes before the decision, IEX bars after that (strategy.stitch, the bot's own view).
    Study 83 tested the filter on exactly this view. The Dec 6 rehearsal on 10 real days found the bot's
    reading on the other side of 0.5 from the full-market reading at 4 of 17 QQQ entries, so a replay that
    used full-market bars alone would show trades the bot was right not to take. Days with no IEX bars keep
    the full-market reading."""
    def end_m(df):
        e = df.index + pd.Timedelta(minutes=1)
        return (e.hour * 60 + e.minute) - (9 * 60 + 30)

    sip_by = dict(tuple(sip.groupby((sip.index + pd.Timedelta(minutes=1)).date)))
    iex_by = dict(tuple(iex.groupby((iex.index + pd.Timedelta(minutes=1)).date))) if len(iex) else {}
    s = sig.copy()
    vals = s["press"].astype(float).values.copy()
    for k, (d, m) in enumerate(zip(s["date"], s["m"])):
        if m % 30 or m > 360 or d not in iex_by or d not in sip_by:
            continue
        a, b = sip_by[d], iex_by[d]
        view = S.stitch(a[end_m(a) <= m - 15], b[end_m(b) <= m])
        vals[k] = S.close_location(view, int(m), window)
    s["press"] = vals
    return s


def watched_exits(sig1: pd.DataFrame, rule: str = "B", entry_step: int = 30, sigma30=None, pressure: bool = False) -> pd.DataFrame:
    """Apply day_targets to every day of simulate(..., step=1) output; the flat-minute row stays 0."""
    s = sig1.copy()
    parts = []
    for d, g in s.groupby("date", sort=False):
        body = g[g["m"] < g["m"].max()]
        sg = np.nan if sigma30 is None else sigma30.get(d, np.nan)
        parts.append(np.r_[day_targets(body, rule, sg, entry_step, pressure), 0])
    s["target"] = np.concatenate(parts).astype(int)
    s["pos_before"] = s.groupby("date")["target"].shift(1).fillna(0).astype(int)
    return s
