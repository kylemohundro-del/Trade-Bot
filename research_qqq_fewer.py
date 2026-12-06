"""
Study 49: fewer trades for the QQQ strategy. Costs are its weak point (Studies 23 and 45), so two ways
to trade less, each a new trial against the luck bar.

Rules (written 2026-12-05, before the first run). Live QQQ rule otherwise unchanged (size 1x, exit
15:55, $0.0045 a share; harsh = 1 bp extra slippage per side).
  A  long only: short signals mean flat (also the simplest version for a cash account)
  B  one trade a day: take the first signal of the day, hold it until the rule says flat or the
     opposite (then flat), and take no new position that day                              (2 trials)

  python research_qqq_fewer.py                   # on GitHub; writes results/qqq_fewer_*
  python research_qqq_fewer.py --csv-dir DIR     # offline: DIR/QQQ.csv; writes to /tmp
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


def one_trade(sig: pd.DataFrame) -> pd.DataFrame:
    s = sig.copy()
    out = []
    for _, g in s.groupby("date", sort=False):
        side, done, t = 0, False, []
        for x in g["target"]:
            if done:
                t.append(0)
            elif side == 0:
                side = int(x)
                t.append(side)
            elif int(x) != side:
                done, side = True, 0
                t.append(0)
            else:
                t.append(side)
        out.extend(t)
    s["target"] = out
    s.loc[s["m"] == s["m"].max(), "target"] = 0
    s["pos_before"] = s.groupby("date")["target"].shift(1).fillna(0).astype(int)
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/qqq_fewer_offline") if args.csv_dir else ROOT / "results"
    b = bars("QQQ", args.csv_dir)
    factor = b.attrs.get("split_factors")
    sig, _, _ = signals.simulate(b, 1.0, S.FLAT_MINUTE)
    long_only = sig.copy()
    long_only["target"] = long_only["target"].clip(lower=0)
    long_only["pos_before"] = long_only.groupby("date")["target"].shift(1).fillna(0).astype(int)
    variants = {"baseline (live rule)": sig, "A: long only": long_only, "B: one trade a day": one_trade(sig)}
    cols, trades = {}, {}
    for name, s in variants.items():
        for tag, bp in ((" (real)", 0.0), (" (harsh)", 1.0)):
            r = run_shares(s, share_factor=factor, slip_bps=bp)["ret"]
            r.index = pd.Index(r.index)
            cols[name + tag] = r
        trades[name] = int((s["target"] != s["pos_before"]).sum()) / s["date"].nunique()
    df = pd.DataFrame(cols).sort_index()
    L = ["# Study 49: fewer trades for the QQQ strategy", "",
         f"Live QQQ rule at size 1x, exit 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at {R.UNSEEN_FROM}. "
         "Rules fixed before the run (top of research_qqq_fewer.py).", "",
         "| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |", "|---|---|---|---|---|"]
    for name in variants:
        a, u = R.split(df[name + " (real)"].dropna())
        h = R.split(df[name + " (harsh)"].dropna())[1]
        L.append(f"| {name} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {trades[name]:.2f} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "qqq_fewer_summary.md").write_text("\n".join(L) + "\n")
    df.drop(columns=[c for c in df.columns if c.startswith("baseline")]).to_csv(out / "qqq_fewer_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
