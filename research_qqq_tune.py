"""
Study 23: does the QQQ strategy's timing or band width matter? The live rule decides every 30 minutes
with a band multiplier of 1.0, as the paper's base case. The paper itself reported other settings;
these are tested here as new trials, so a better-looking setting must clear the luck bar on its own.

Rules (written 2026-12-05, before the first run). Live rule otherwise unchanged (size 1x, exit 15:55,
$0.0045 a share; harsh = 1 bp extra slippage per side).
  A  decide every 15 minutes      B  decide every 60 minutes
  C  band multiplier 0.8          D  band multiplier 1.2                                  (4 trials)

  python research_qqq_tune.py                    # on GitHub; writes results/qqq_tune_*
  python research_qqq_tune.py --csv-dir DIR      # offline; writes to /tmp
  then: python research_score.py study23-qqq-tune results/qqq_tune_daily_returns.csv --only "23" --harsh ...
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
VARIANTS = {"baseline (live rule)": (1.0, 30), "23 A: every 15 minutes": (1.0, 15), "23 B: every 60 minutes": (1.0, 60),
            "23 C: band 0.8": (0.8, 30), "23 D: band 1.2": (1.2, 30)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/qqq_tune_offline") if args.csv_dir else ROOT / "results"
    b = bars("QQQ", args.csv_dir)
    factor = b.attrs.get("split_factors")
    cols = {}
    for name, (vm, step) in VARIANTS.items():
        sig, _, _ = signals.simulate(b, vm, S.FLAT_MINUTE, step)
        for tag, bp in (("", 0.0), (" (harsh)", 1.0)):
            r = run_shares(sig, share_factor=factor, slip_bps=bp)["ret"]
            r.index = pd.Index(r.index)
            cols[name + tag] = r
        print(f"{name} done", flush=True)
    df = pd.DataFrame(cols).sort_index()
    L = ["# Study 23: QQQ strategy timing and band width", "",
         f"Live rule at size 1x, exit 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at {R.UNSEEN_FROM}. "
         "Rules fixed before the run (top of research_qqq_tune.py).", "",
         "| Version | Sharpe before May 2024 | Sharpe since | Since, harsh |", "|---|---|---|---|"]
    for name, (vm, step) in VARIANTS.items():
        a, u = R.split(df[name].dropna())
        h = R.split(df[name + " (harsh)"].dropna())[1]
        L.append(f"| {name} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get("sharpe", np.nan):.2f} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "qqq_tune_summary.md").write_text("\n".join(L) + "\n")
    df.to_csv(out / "qqq_tune_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
