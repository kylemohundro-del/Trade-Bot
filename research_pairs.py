"""
Study 15: intraday pairs. Two ETFs that usually move together (QQQ and XLK hold the same giant tech
stocks) sometimes drift apart during the day. Bet on the gap closing: short the one that ran ahead,
buy the one that lagged, same dollars each side. A relative-value edge, so it should not move with the
bot's momentum trades.

Rules (written 2026-12-05, before the first run):
  Gap       g(m) = log(A_m / A_open) - log(B_m / B_open), minute m of the day, split-adjusted prices.
  Normal    s(m) = standard deviation of g at that same minute over the previous 14 days (today never used).
  Decide    every half hour 10:00 to 15:30, as the bot does: z = g / s.
            z > 2: short A, long B.  z < -2: long A, short B.  |z| < 0.5: flat.  In between: keep.
            Everything flat at 15:55.
  Pairs     A: QQQ / XLK   B: QQQ / SMH   C: SPY / QQQ   D: XLK / SMH        (4 trials)
  Costs     $0.0045 a share plus slippage on every buy and sell of every leg: 1 bp (0.01%) realistic,
            3 bp harsh.
  Gate      research_score.py at 1 bp: luck-adjusted score above 0.95 before 2024-05-01, Sharpe >= 1.0
            since, above 0 since at 3 bp.

  python research_pairs.py                       # on GitHub (Alpaca keys); writes results/pairs_*
  python research_pairs.py --csv-dir DIR --pairs AAA/BBB   # offline: DIR/<SYMBOL>.csv minute bars; writes to /tmp
  then: python research_score.py study15-pairs results/pairs_daily_returns.csv --only "(1 bp)" --harsh "(3 bp)"
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
import strategy as S

PAIRS = {"A": ("QQQ", "XLK"), "B": ("QQQ", "SMH"), "C": ("SPY", "QQQ"), "D": ("XLK", "SMH")}
ENTER, EXIT, LOOKBACK = 2.0, 0.5, 14
DECIDE = list(range(30, 361, 30))
FLAT = S.FLAT_MINUTE
PER_SHARE = 0.0045
COSTS = {"1 bp": 1.0, "3 bp": 3.0}
ROOT = Path(__file__).parent


def bars(sym: str, csv_dir: str | None) -> pd.DataFrame:
    if csv_dir:
        b = pd.read_csv(Path(csv_dir) / f"{sym}.csv", index_col="timestamp")
        b.index = pd.to_datetime(b.index, utc=True).tz_convert("America/New_York")
        return b
    from data import load_history
    return load_history(sym, 2016)


def pair_returns(wa: pd.DataFrame, wb: pd.DataFrame, bps: float) -> pd.Series:
    days = wa.index.intersection(wb.index)
    a, b = wa.loc[days], wb.loc[days]
    g = np.log(a.div(a[1], axis=0)) - np.log(b.div(b[1], axis=0))
    s = g.rolling(LOOKBACK, min_periods=LOOKBACK).std().shift(1)      # previous days only
    pts = DECIDE + [FLAT]
    out = {}
    for d in days[LOOKBACK + 1:]:
        pos, ret = 0, 0.0
        for i, m in enumerate(pts):
            pa, pb = a.at[d, m], b.at[d, m]
            if i:
                pm = pts[i - 1]
                ret += pos * (pa / a.at[d, pm] - 1 - (pb / b.at[d, pm] - 1)) / 2      # $0.50 each leg per $1
            if m == FLAT:
                new = 0
            else:
                sd = s.at[d, m]
                z = g.at[d, m] / sd if sd and np.isfinite(sd) and sd > 0 else 0.0
                new = -1 if z > ENTER else 1 if z < -ENTER else 0 if abs(z) < EXIT else pos
            if new != pos:
                legs = abs(new - pos)          # each unit change trades both legs
                ret -= legs * (bps / 1e4 + PER_SHARE / pa / 2 + PER_SHARE / pb / 2)
                pos = new
        out[d] = ret
    return pd.Series(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    ap.add_argument("--pairs", help="offline only, e.g. AAA/BBB,CCC/DDD")
    args = ap.parse_args()
    pairs = PAIRS
    if args.pairs:
        pairs = {chr(65 + i): tuple(p.split("/")) for i, p in enumerate(args.pairs.split(","))}
    out = Path("/tmp/pairs_offline") if args.csv_dir else ROOT / "results"
    wide = {}
    for sym in sorted({s for p in pairs.values() for s in p}):
        wide[sym] = S.day_matrix(bars(sym, args.csv_dir))
        print(f"{sym}: {len(wide[sym])} days", flush=True)
    cols = {}
    for k, (x, y) in pairs.items():
        for c, b in COSTS.items():
            cols[f"{k}: {x} vs {y} ({c})"] = pair_returns(wide[x], wide[y], b)
        print(f"{k}: {x}/{y} done", flush=True)
    df = pd.DataFrame(cols)
    df.index = pd.Index(df.index)
    L = ["# Study 15: intraday pairs", "",
         f"Short the ETF that ran ahead of its partner since the open, buy the laggard, when the gap is more than {ENTER:g} times "
         f"its normal size for that minute (last {LOOKBACK} days); flat when it shrinks below {EXIT:g}, and at 15:55. Decisions every "
         f"half hour from 10:00, like the bot. Costs: ${PER_SHARE}/share plus 1 bp (realistic) or 3 bp (harsh) per leg per trade. "
         f"Unseen period starts {R.UNSEEN_FROM}. Rules fixed before the run (top of research_pairs.py).", "",
         "| Pair | Sharpe before May 2024 (1 bp) | Sharpe since (1 bp) | Since at 3 bp | Days with a trade | Correlation with QQQ momentum (before) |",
         "|---|---|---|---|---|---|"]
    mom = None
    if (ROOT / "results" / "basket_daily_returns.csv").exists():
        mom = pd.read_csv(ROOT / "results" / "basket_daily_returns.csv", index_col=0, parse_dates=True)["QQQ momentum"]
        mom.index = pd.Index(mom.index.date)
    for k, (x, y) in pairs.items():
        r = df[f"{k}: {x} vs {y} (1 bp)"].dropna()
        a, u = R.split(r)
        h = R.split(df[f"{k}: {x} vs {y} (3 bp)"].dropna())[1]
        corr = a.corr(mom.reindex(a.index)) if mom is not None else np.nan
        L.append(f"| {k}: {x} vs {y} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {(r != 0).mean():.0%} | {corr:.2f} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "pairs_summary.md").write_text("\n".join(L) + "\n")
    df.to_csv(out / "pairs_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
