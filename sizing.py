"""
Bet sizing math. r = return on the money at risk for one trade
(long option: premium paid, credit spread: max loss). r >= -1.

kelly()       growth-optimal fraction of bankroll to risk per trade
compound()    what a fraction would have done on the actual trade sequence
monte_carlo() reshuffled trading days: odds of busting, of +100% days, etc.

Above the Kelly fraction growth falls. Near 2x Kelly it reaches zero, and past
that the bankroll shrinks toward zero even if every trade has positive expectancy.
"""
from __future__ import annotations

import numpy as np

FRACTIONS = [0.02, 0.05, 0.10, 0.20, 0.35, 0.50, 0.75, 1.00]
BUST = 0.10  # bankroll below 10% of start = busted


def kelly(r: np.ndarray, grid_step: float = 0.0025) -> tuple[float, float]:
    """(f*, expected log growth per trade at f*). f* = 0 means no edge: do not trade."""
    r = np.asarray(r, float)
    if len(r) < 10 or r.mean() <= 0:
        return 0.0, 0.0
    best_f, best_g = 0.0, 0.0
    for f in np.arange(grid_step, 1.0, grid_step):
        x = 1 + f * r
        if (x <= 0).any():
            break
        g = np.log(x).mean()
        if g > best_g:
            best_f, best_g = f, g
    return float(best_f), float(best_g)


def compound(daily: list[list[float]], f: float) -> dict:
    """daily = list of days, each a list of trade returns in order (empty list = no trade)."""
    bank, peak, mdd = 1.0, 1.0, 0.0
    up100 = down50 = 0
    busted_day = None
    for i, day in enumerate(daily):
        start = bank
        for r in day:
            bank *= max(1 + f * r, 0.0)
        if day:
            up100 += bank >= 2 * start
            down50 += bank <= 0.5 * start
        peak = max(peak, bank)
        mdd = min(mdd, bank / peak - 1)
        if bank < BUST and busted_day is None:
            busted_day = i
    return {"final": bank, "mdd": mdd, "up100": up100, "down50": down50, "busted_day": busted_day}


def monte_carlo(daily: list[list[float]], f: float, days: int = 252, paths: int = 2000, seed: int = 7,
                target_x: float = 1000.0) -> dict:
    """Bootstrap whole trading days (keeps the real trade frequency, including no-trade days)."""
    rng = np.random.default_rng(seed)
    day_mult = np.array([np.prod([max(1 + f * r, 0.0) for r in d]) if d else 1.0 for d in daily])
    traded = np.array([bool(d) for d in daily])
    picks = rng.integers(0, len(daily), (paths, days))
    mult = day_mult[picks]
    curve = np.cumprod(mult, axis=1)
    peak = np.maximum.accumulate(np.maximum(curve, 1.0), axis=1)
    mdd = (curve / peak - 1).min(axis=1)
    finals = curve[:, -1]
    up100 = ((mult >= 2) & traded[picks]).sum(axis=1)
    return {
        "median_x": float(np.median(finals)), "p10_x": float(np.percentile(finals, 10)),
        "p90_x": float(np.percentile(finals, 90)), "bust_pct": float((curve.min(axis=1) < BUST).mean()),
        "dd50_pct": float((mdd <= -0.5).mean()), "up100_days_per_yr": float(up100.mean()),
        "hit_target_pct": float((curve.max(axis=1) >= target_x).mean()),  # reached target_x at any point
    }


def fx(x: float) -> str:
    return f"{x:.2f}x" if x < 100 else (f"{x:,.0f}x" if x < 1e6 else f"{x:.1e}x")


def table(daily: list[list[float]], f_kelly: float, paths: int = 2000) -> list[str]:
    rows = ["| Risk per trade | Median after 1 yr | Bad year (10th pct) | Great year (90th pct) | Bust odds | 50% drawdown odds | +100% days / yr | $1k to $1M within 2 yrs | Bust within 2 yrs |",
            "|---|---|---|---|---|---|---|---|---|"]
    special = [round(f_kelly, 4), round(f_kelly / 2, 4)] if f_kelly > 0 else []
    fr = sorted(set([f for f in FRACTIONS if all(abs(f - k) > 0.01 for k in special)] + special))
    for f in fr:
        mc = monte_carlo(daily, f, paths=paths)
        mc2 = monte_carlo(daily, f, days=504, paths=paths, target_x=1000.0)
        tag = " (Kelly)" if abs(f - f_kelly) < 1e-9 else (" (half Kelly)" if abs(f - f_kelly / 2) < 1e-9 else "")
        rows.append(f"| {f:.1%}{tag} | {fx(mc['median_x'])} | {fx(mc['p10_x'])} | {fx(mc['p90_x'])} | "
                    f"{mc['bust_pct']:.0%} | {mc['dd50_pct']:.0%} | {mc['up100_days_per_yr']:.1f} | "
                    f"{mc2['hit_target_pct']:.1%} | {mc2['bust_pct']:.0%} |")
    return rows
