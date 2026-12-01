"""Replays the signal over history, one row per half-hour decision. Used by both backtests."""
from __future__ import annotations

import numpy as np
import pandas as pd

import strategy as S

COLUMNS = ["date", "m", "price", "ub", "lb", "vwap", "pos_before", "target", "open", "mult"]


def simulate(bars: pd.DataFrame, vm: float = 1.0):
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
        for m in range(30, S.SESSION_MINUTES + 1, 30):
            px = closes[m - 1]
            vw = vwap[m - 1]
            if m == S.SESSION_MINUTES:
                target = 0
            else:
                target = S.decide(px, ub[m - 1], lb[m - 1], vw)
            rows.append((date, m, px, ub[m - 1], lb[m - 1], vw, pos, target, o, mult))
            pos = target
    return pd.DataFrame(rows, columns=COLUMNS), wide, daily
