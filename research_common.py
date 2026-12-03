"""
Shared scorecard for every research study.

The goal metric is weekly: share of weeks at +7% or better. Whether a strategy can ever reach that
depends on its Sharpe ratio: at the growth-optimal (Kelly) leverage, a strategy's best possible
long-run growth is Sharpe^2 / 2 per year. +7% a week compounded = 33.7x a year = Sharpe of about 2.65,
run at full Kelly leverage. Every study reports that ceiling so we know what is and isn't possible.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

UNSEEN_FROM = pd.Timestamp("2024-05-01").date()   # after the momentum paper's sample
TARGET_WEEKLY = 0.07
TARGET_LABEL = f"+{TARGET_WEEKLY:.0%}"   # "+7%", used in every scorecard header


def weekly(r: pd.Series) -> pd.Series:
    idx = pd.to_datetime(pd.Index(r.index))
    return (1 + pd.Series(r.values, index=idx)).resample("W-FRI").prod().sub(1).loc[lambda w: w != 0]


def kelly_leverage(r: pd.Series) -> float:
    """Growth-optimal leverage for a daily return stream (continuous approximation): mean / variance."""
    v = r.var()
    return float(r.mean() / v) if v > 0 else 0.0


def stats(r: pd.Series) -> dict:
    r = pd.Series(r).dropna()
    if len(r) < 20 or r.std() == 0:
        return {}
    years = len(r) / 252
    total = (1 + r).prod() - 1
    curve = (1 + r).cumprod()
    w = weekly(r)
    sharpe = r.mean() / r.std() * np.sqrt(252)
    g_star = max(sharpe, 0) ** 2 / 2            # best possible log growth per year at Kelly leverage
    return {
        "days": len(r), "total": total, "cagr": (1 + total) ** (1 / years) - 1 if total > -1 else -1.0,
        "sharpe": sharpe, "vol": r.std() * np.sqrt(252), "mdd": (curve / curve.cummax() - 1).min(),
        "weeks": len(w), "median_week": w.median(), "weeks_up": (w > 0).mean(),
        "weeks_target": (w >= TARGET_WEEKLY).mean(), "worst_week": w.min(), "best_week": w.max(),
        "kelly_lev": kelly_leverage(r), "ceiling_week": np.exp(g_star / 52) - 1,
    }


def fmt(d: dict) -> str:
    if not d:
        return "n/a"
    return (f"CAGR {d['cagr']:.1%} | Sharpe {d['sharpe']:.2f} | maxDD {d['mdd']:.0%} | "
            f"median week {d['median_week']:+.2%} | weeks >= {TARGET_LABEL}: {d['weeks_target']:.0%} | "
            f"Kelly leverage {d['kelly_lev']:.1f}x | best-case weekly at Kelly {d['ceiling_week']:+.2%}")


def split(r: pd.Series):
    idx = pd.Index(r.index)
    return r[idx < UNSEEN_FROM], r[idx >= UNSEEN_FROM]


def levered(r: pd.Series, lev: float) -> pd.Series:
    return (r * lev).clip(lower=-1.0)


def table_row(name: str, r: pd.Series) -> str:
    a, b = split(r)
    sa, sb = stats(a), stats(b)
    if not sa or not sb:
        return f"| {name} | n/a | n/a | n/a | n/a | n/a |"
    return (f"| {name} | {sa['sharpe']:.2f} | {sb['sharpe']:.2f} | {sb['cagr']:.1%} | {sb['mdd']:.0%} | "
            f"{sb['ceiling_week']:+.2%} |")


TABLE_HEAD = ["| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |",
              "|---|---|---|---|---|---|"]
