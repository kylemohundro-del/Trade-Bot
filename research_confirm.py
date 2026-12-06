"""
Study 30: does a second opinion help the QQQ strategy? Trade QQQ's signal only when SPY's own signal
(same rule, same minute) points the same way. Broad-market agreement may filter out QQQ-only noise.

Rules (written 2026-12-05, before the first run). Live QQQ rule otherwise unchanged (size 1x, exit
15:55, $0.0045 a share; harsh = 1 bp extra slippage per side).
  A  QQQ trades only when SPY's target at that decision is the same (otherwise QQQ goes flat)
  B  QQQ trades only when SPY's target is NOT the opposite (SPY flat is allowed)          (2 trials)

  python research_confirm.py                     # on GitHub; writes results/confirm_*
  python research_confirm.py --csv-dir DIR       # offline: DIR/QQQ.csv and SPY.csv; writes to /tmp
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/confirm_offline") if args.csv_dir else ROOT / "results"
    q = bars("QQQ", args.csv_dir)
    factor = q.attrs.get("split_factors")
    sq, _, _ = signals.simulate(q, 1.0, S.FLAT_MINUTE)
    ss, _, _ = signals.simulate(bars("SPY", args.csv_dir), 1.0, S.FLAT_MINUTE)
    spy = ss.set_index(["date", "m"])["target"]
    t_spy = pd.Series([spy.get((d, m), np.nan) for d, m in zip(sq["date"], sq["m"])], index=sq.index)
    variants = {"baseline (live rule)": sq}
    for name, keep in (("A: only when SPY agrees", t_spy == sq["target"]), ("B: unless SPY points the other way", t_spy != -sq["target"])):
        s = sq.copy()
        s.loc[~keep.fillna(False) & (s["target"] != 0), "target"] = 0
        s["pos_before"] = s.groupby("date")["target"].shift(1).fillna(0).astype(int)
        variants[name] = s
    cols = {}
    for name, s in variants.items():
        for tag, bp in ((" (real)", 0.0), (" (harsh)", 1.0)):
            r = run_shares(s, share_factor=factor, slip_bps=bp)["ret"]
            r.index = pd.Index(r.index)
            cols[name + tag] = r
    df = pd.DataFrame(cols).sort_index()
    L = ["# Study 30: QQQ strategy with SPY confirmation", "",
         f"Live QQQ rule at size 1x, exit 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at {R.UNSEEN_FROM}. "
         "Rules fixed before the run (top of research_confirm.py).", "",
         "| Version | Sharpe before May 2024 | Sharpe since | Since, harsh |", "|---|---|---|---|"]
    for name in variants:
        a, u = R.split(df[name + " (real)"].dropna())
        h = R.split(df[name + " (harsh)"].dropna())[1]
        L.append(f"| {name} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | {R.stats(h).get('sharpe', np.nan):.2f} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "confirm_summary.md").write_text("\n".join(L) + "\n")
    df.drop(columns=[c for c in df.columns if c.startswith("baseline")]).to_csv(out / "confirm_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
