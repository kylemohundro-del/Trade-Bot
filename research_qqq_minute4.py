"""
Study 60: two more minute-native entry designs for QQQ (Kyle's standing rule). After Studies 52 to 54 and
58, the open question is whether ANY every-minute reading of the noise band beats the half-hour entries.

Rules (written 2026-12-06, before the first run). Size 1x, flat at 15:55, $0.0045 a share; harsh adds
1 bp per side. Decisions every minute from 10:00 to 15:30; fills at that minute's price.
  A  volatility hysteresis: enter at the band (live rule); once in, exit only when price falls back
     past the band edge OR VWAP by more than one normal 30-minute move (14-day daily volatility scaled
     to 30 minutes, up to yesterday)
  B  persistence 20 of 30: take a side when the live rule has said that side in at least 20 of the last
     30 minutes; go flat when it has said something else in at least 20 of the last 30
  C  persistence 25 of 30: the same with 25                                               (3 trials)

  python research_qqq_minute4.py                 # on GitHub; writes results/qqq_minute4_*
  python research_qqq_minute4.py --csv-dir DIR   # offline: DIR/QQQ.csv; writes to /tmp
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


def hysteresis(p, ub, lb, v, s30):
    pos, out = 0, []
    for pi, u, l, vw in zip(p, ub, lb, v):
        if pos == 1 and (pi < u * (1 - s30) or pi < vw * (1 - s30)):
            pos = 0
        elif pos == -1 and (pi > l * (1 + s30) or pi > vw * (1 + s30)):
            pos = 0
        if pos == 0:
            pos = 1 if (pi > u and pi > vw) else -1 if (pi < l and pi < vw) else 0
        out.append(pos)
    return np.array(out)


def persistence(raw, k, window=30):
    pos, out, hist = 0, [], []
    for x in raw:
        hist.append(int(x))
        last = hist[-window:]
        if pos != 0 and sum(1 for y in last if y != pos) >= k:
            pos = 0
        if pos == 0:
            for side in (1, -1):
                if sum(1 for y in last if y == side) >= k:
                    pos = side
        out.append(pos)
    return np.array(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/qqq_minute4_offline") if args.csv_dir else ROOT / "results"
    b = bars("QQQ", args.csv_dir)
    factor = b.attrs.get("split_factors")
    base, _, _ = signals.simulate(b, 1.0, S.FLAT_MINUTE, 30)
    sig1, wide, _ = signals.simulate(b, 1.0, S.FLAT_MINUTE, 1)
    s30 = np.log(wide[390]).diff().rolling(14).std().shift(1) * np.sqrt(30 / 390)
    names = {"A": "A: every minute, exit only past band or VWAP by a normal 30-minute move",
             "B": "B: every minute, side held 20 of the last 30 minutes", "C": "C: every minute, side held 25 of the last 30 minutes"}
    variants = {"baseline (live rule, every 30 minutes)": base}
    for key, name in names.items():
        s = sig1.copy()
        parts = []
        for d, g in s.groupby("date", sort=False):
            body = g[g["m"] < g["m"].max()]
            if key == "A":
                sv = s30.get(d, np.nan)
                t = hysteresis(body["price"].values, body["ub"].values, body["lb"].values, body["vwap"].values, sv if np.isfinite(sv) else 0.0)
            else:
                t = persistence(body["target"].values, 20 if key == "B" else 25)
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
    L = ["# Study 60: more minute-native entry rules for QQQ", "",
         f"Size 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at {R.UNSEEN_FROM}. Rules fixed before the run "
         "(top of research_qqq_minute4.py).", "",
         "| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |", "|---|---|---|---|---|"]
    for name in variants:
        a_, u_ = R.split(df[name + " (real)"].dropna())
        h = R.split(df[name + " (harsh)"].dropna())[1]
        L.append(f"| {name} | {R.stats(a_).get('sharpe', np.nan):.2f} | {R.stats(u_).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {orders[name]:.2f} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "qqq_minute4_summary.md").write_text("\n".join(L) + "\n")
    df.drop(columns=[c for c in df.columns if c.startswith("baseline")]).to_csv(out / "qqq_minute4_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
