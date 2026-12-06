"""
Study 54: more ways to use every minute of QQQ data without trading on noise (Kyle: the half-hour check
throws data away; a better rule should use all of it). Study 53's deadbands lost to the live rule; these
use the minute data differently: average it, or force a minimum hold, or exit on a narrower band.
Every version counts against the luck bar.

Rules (written 2026-12-06, before the first run). Size 1x, flat at 15:55, $0.0045 a share; harsh adds
1 bp per side. "avg30" = the average of the last 30 one-minute closes (all the data in the window, not
one snapshot). Fills are always at the actual price of the minute the decision is made.
  A  decide every 30 minutes as now, but compare avg30 (not the last price) with the band and VWAP
  B  decide every minute on avg30, and once a position changes, hold it at least 30 minutes
  C  enter every minute on the live rule; once in, exit only when price falls back inside HALF the band
     (between the open and the band edge, halfway) or crosses VWAP
  D  decide every minute on the live rule, and once a position changes, hold it at least 30 minutes
                                                                                          (4 trials)

  python research_qqq_minute2.py                 # on GitHub; writes results/qqq_minute2_*
  python research_qqq_minute2.py --csv-dir DIR   # offline: DIR/QQQ.csv; writes to /tmp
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
from research_pairs import bars

ROOT = Path(__file__).parent


def decide_vec(p, ub, lb, vw):
    return np.where((p > ub) & (p > vw), 1, np.where((p < lb) & (p < vw), -1, 0))


def min_hold(raw: np.ndarray, hold: int) -> np.ndarray:
    pos, since, out = 0, hold, []
    for x in raw:
        since += 1
        if x != pos and since >= hold:
            pos, since = int(x), 0
        out.append(pos)
    return np.array(out)


def half_band_exit(p, ub, lb, vw, o) -> np.ndarray:
    pos, out = 0, []
    for pi, u, l, v, oi in zip(p, ub, lb, vw, o):
        if pos == 1 and (pi < oi + 0.5 * (u - oi) or pi < v):
            pos = 0
        elif pos == -1 and (pi > oi - 0.5 * (oi - l) or pi > v):
            pos = 0
        if pos == 0:
            pos = 1 if (pi > u and pi > v) else -1 if (pi < l and pi < v) else 0
        out.append(pos)
    return np.array(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/qqq_minute2_offline") if args.csv_dir else ROOT / "results"
    b = bars("QQQ", args.csv_dir)
    factor = b.attrs.get("split_factors")
    base, _, _ = signals.simulate(b, 1.0, S.FLAT_MINUTE, 30)
    sig1, wide, _ = signals.simulate(b, 1.0, S.FLAT_MINUTE, 1)
    avg30 = wide.T.rolling(30, min_periods=30).mean().T          # per day, average of the last 30 closes up to each minute
    variants = {"baseline (live rule)": base}
    builders = {"A: every 30 minutes, on the 30-minute average": "A", "B: every minute on the 30-minute average, hold 30 minutes": "B",
                "C: every minute, exit inside half the band or across VWAP": "C", "D: every minute, hold at least 30 minutes": "D"}
    for name, key in builders.items():
        s = sig1.copy()
        parts = []
        for d, g in s.groupby("date", sort=False):
            body = g[g["m"] < g["m"].max()]
            m = body["m"].values
            p, ub, lb, vw, o = body["price"].values, body["ub"].values, body["lb"].values, body["vwap"].values, body["open"].values
            a = avg30.loc[d, m].values
            if key == "A":
                raw = decide_vec(a, ub, lb, vw)
                t, cur = [], 0
                for mi, x in zip(m, raw):
                    if mi % 30 == 0:
                        cur = int(x)
                    t.append(cur)
                t = np.array(t)
            elif key == "B":
                t = min_hold(decide_vec(a, ub, lb, vw), 30)
            elif key == "C":
                t = half_band_exit(p, ub, lb, vw, o)
            else:
                t = min_hold(body["target"].values, 30)
            parts.append(np.r_[t, 0])
        s["target"] = np.concatenate(parts).astype(int)
        s["pos_before"] = s.groupby("date")["target"].shift(1).fillna(0).astype(int)
        variants[name] = s
        print(f"{name} built", flush=True)
    cols, orders = {}, {}
    for name, s in variants.items():
        for tag, bp in ((" (real)", 0.0), (" (harsh)", 1.0)):
            r = run_shares(s, share_factor=factor, slip_bps=bp)["ret"]
            r.index = pd.Index(r.index)
            cols[name + tag] = r
        orders[name] = int((s["target"] != s["pos_before"]).sum()) / s["date"].nunique()
    df = pd.DataFrame(cols).sort_index()
    L = ["# Study 54: using every minute of QQQ data, smoothed", "",
         f"Size 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at {R.UNSEEN_FROM}. Rules fixed before the run "
         "(top of research_qqq_minute2.py).", "",
         "| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |", "|---|---|---|---|---|"]
    for name in variants:
        a_, u_ = R.split(df[name + " (real)"].dropna())
        h = R.split(df[name + " (harsh)"].dropna())[1]
        L.append(f"| {name} | {R.stats(a_).get('sharpe', np.nan):.2f} | {R.stats(u_).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {orders[name]:.2f} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "qqq_minute2_summary.md").write_text("\n".join(L) + "\n")
    df.drop(columns=[c for c in df.columns if c.startswith("baseline")]).to_csv(out / "qqq_minute2_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
