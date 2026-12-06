"""
Studies 21 and 22: can the one strategy that passed (QQQ intraday momentum) be made better?
Any change to the live seat must clear the same luck bar as a new strategy, so every version counts.

Rules (written 2026-12-05, before the first run). Baseline: the live QQQ rule, size 1x, exit 15:55,
costs $0.0045 a share (as Study 1).

Study 21, filters (4 trials). A filter only removes trades; it never adds any.
  A  trade only on days when QQQ's 14-day volatility (up to yesterday) is ABOVE its median of the past
     252 days (momentum is said to be stronger in turbulent markets)
  B  the opposite: only when it is BELOW
  C  with the trend: long signals only when yesterday's close is above its 20-day average, short
     signals only when below
  D  against the trend: the opposite of C
Study 22, overnight hold (2 trials). If the bot is still in a trade at 15:30, keep that position past
  15:55 instead of closing it, and close at
  E  the next day's open (first minute)
  F  the next day's 10:00 decision price
  Extra cost: 1 bp per side plus $0.0045 a share for the overnight leg. (A real account needs enough
  margin to hold overnight: 2x instead of 4x.)
Gate: research_score.py, harsh = 1 bp extra slippage per side on everything.

  python research_qqq_ext.py                     # on GitHub; writes results/qqq_ext_*
  python research_qqq_ext.py --csv-dir DIR       # offline: DIR/QQQ.csv minute bars; writes to /tmp
  then: python research_score.py study21-qqq-filters results/qqq_ext_daily_returns.csv --only "21" ...
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
import signals
import strategy as S
from backtest import run_shares
from research_pairs import PER_SHARE, bars

ROOT = Path(__file__).parent
HARSH_BP = 1.0


def filtered(sig: pd.DataFrame, keep_day: pd.Series | None = None, allow_dir=None) -> pd.DataFrame:
    s = sig.copy()
    if keep_day is not None:
        ok = s["date"].map(keep_day).fillna(False).astype(bool)
        s.loc[~ok & (s["m"] != s["m"].max()), "target"] = 0
    if allow_dir is not None:
        d = s["date"].map(allow_dir).fillna(0)
        bad = (s["target"] != 0) & (np.sign(s["target"]) != d)
        s.loc[bad, "target"] = 0
    # recompute position-before so the backtest sees consistent trades
    s["pos_before"] = s.groupby("date")["target"].shift(1).fillna(0).astype(int)
    return s


def overnight(sig: pd.DataFrame, wide: pd.DataFrame, exit_m: int, slip_bp: float) -> pd.Series:
    """Extra P&L from holding the 15:30 position overnight (booked on the next day)."""
    days = list(wide.index)
    nxt = dict(zip(days[:-1], days[1:]))
    out = {}
    last = sig[sig["m"] == 360]
    flat = sig[sig["m"] == sig["m"].max()].set_index("date")["price"]
    for r in last.itertuples():
        if r.target == 0 or r.date not in nxt or r.date not in flat.index:
            continue
        d2 = nxt[r.date]
        p0, p1 = flat[r.date], wide.at[d2, exit_m]
        size = min(S.MAX_LEV, r.mult)
        cost = 2 * size * (slip_bp / 1e4 + PER_SHARE / p0 + 1e-4)
        out[d2] = out.get(d2, 0.0) + r.target * size * (p1 / p0 - 1) - cost
    return pd.Series(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/qqq_ext_offline") if args.csv_dir else ROOT / "results"
    b = bars("QQQ", args.csv_dir)
    factor = b.attrs.get("split_factors")
    sig, wide, daily = signals.simulate(b, 1.0, S.FLAT_MINUTE)
    close = wide[390]
    vol = np.log(close).diff().rolling(14).std().shift(1)
    high_vol = vol > vol.rolling(252, min_periods=120).median()
    trend = np.sign(close.shift(1) - close.rolling(20).mean().shift(1))
    variants = {
        "baseline": sig,
        "21 A: high-volatility days only": filtered(sig, keep_day=high_vol),
        "21 B: low-volatility days only": filtered(sig, keep_day=~high_vol & vol.notna()),
        "21 C: with the 20-day trend only": filtered(sig, allow_dir=trend),
        "21 D: against the 20-day trend only": filtered(sig, allow_dir=-trend),
    }
    cols = {}
    for name, s in variants.items():
        for tag, bp in (("", 0.0), (" (harsh)", HARSH_BP)):
            r = run_shares(s, share_factor=factor, slip_bps=bp)["ret"]
            r.index = pd.Index(r.index)
            cols[name + tag] = r
    for name, m in (("22 E: hold overnight to the open", 1), ("22 F: hold overnight to 10:00", 30)):
        for tag, bp in (("", 0.0), (" (harsh)", HARSH_BP)):
            cols[name + tag] = cols["baseline" + tag].add(overnight(sig, wide, m, bp), fill_value=0.0)
    df = pd.DataFrame(cols).sort_index()
    L = ["# Studies 21 and 22: filters and an overnight hold for the QQQ strategy", "",
         "Baseline: the live QQQ rule at size 1x, exit 15:55, $0.0045 a share. Harsh: 1 bp extra slippage per side. "
         f"Split at {R.UNSEEN_FROM}. Rules fixed before the run (top of research_qqq_ext.py).", "",
         "| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Days traded |", "|---|---|---|---|---|"]
    order = list(variants) + ["22 E: hold overnight to the open", "22 F: hold overnight to 10:00"]
    for name in order:
        r = df[name].dropna()
        a, u = R.split(r)
        h = R.split(df[name + " (harsh)"].dropna())[1]
        L.append(f"| {name} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {(r != 0).mean():.0%} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "qqq_ext_summary.md").write_text("\n".join(L) + "\n")
    df.to_csv(out / "qqq_ext_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
