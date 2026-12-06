"""
Study 20: the QQQ signal traded through TQQQ (3x long) and SQQQ (3x short), for a small real-money
account. A cash account cannot short or borrow; these funds give the same exposure with no margin.
This tests the VEHICLE, not a new edge: the signal is the live QQQ seat's, unchanged. So it adds no
trials to the luck count; the question is only how much of QQQ's result survives the switch.

Rules (written 2026-12-05, before the first run):
  Signal    QQQ's live rule, unchanged (signals.simulate on QQQ, decisions 10:00 to 15:30, flat 15:55),
            same volatility sizing at the paper's size (SIZE_MULT 1) and at the live size (SIZE_MULT 3).
  Trade     long signal: buy TQQQ; short signal: buy SQQQ; dollars = QQQ exposure / 3, capped at 100% of
            the account (no margin), at TQQQ/SQQQ's price at the same decision minute.
  Costs     $0.0045 a share plus 1 bp per side realistic (these funds trade a few cents wide), 3 bp harsh.
  Compare   QQQ shares at the same size (results/basket_daily_returns.csv scale differs, so QQQ is rerun here).
Study 47 (written 2026-12-05, before its run; a vehicle check, no new trials): the same comparison with
  decisions every 60 minutes (Study 23's winner), since a real account would likely run that version.

  python research_tqqq.py                        # on GitHub; writes results/tqqq_*
  python research_tqqq.py --csv-dir DIR          # offline: DIR/QQQ.csv, TQQQ.csv, SQQQ.csv; writes to /tmp
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
import signals
import strategy as S
from research_pairs import PER_SHARE, bars

ROOT = Path(__file__).parent
COSTS = {"1 bp": 1.0, "3 bp": 3.0}


def run(sig: pd.DataFrame, wide: dict, k: float, vehicle: str, bps: float) -> pd.Series:
    out = {}
    for d, g in sig.groupby("date"):
        if vehicle == "lev" and not all(d in wide[s].index for s in ("TQQQ", "SQQQ")):
            continue
        pos, inst, size, ret = 0, None, 0.0, 0.0
        last_px = None
        for r in g.itertuples():
            m = int(r.m)
            px_of = (lambda s: wide[s].at[d, m]) if vehicle == "lev" else (lambda s: r.price)
            if pos:
                p = px_of(inst)
                ret += size * (p / last_px - 1) * (1 if vehicle == "lev" else pos)
            want = int(r.target)
            if want != pos:
                if pos:
                    ret -= size * (bps / 1e4 + PER_SHARE / px_of(inst))
                pos = want
                if want:
                    mult = min(S.MAX_LEV, r.mult * k)
                    if vehicle == "lev":
                        inst, size = ("TQQQ" if want > 0 else "SQQQ"), min(1.0, mult / 3)
                    else:
                        inst, size = "QQQ", mult
                    ret -= size * (bps / 1e4 + PER_SHARE / px_of(inst))
            if pos:
                last_px = px_of(inst)
        out[d] = ret
    return pd.Series(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/tqqq_offline") if args.csv_dir else ROOT / "results"
    q = bars("QQQ", args.csv_dir)
    sigs = {step: signals.simulate(q, 1.0, S.FLAT_MINUTE, step)[0] for step in (30, 60)}
    wide = {s: S.day_matrix(bars(s, args.csv_dir)) for s in ("TQQQ", "SQQQ")}
    cols = {}
    for step, sig in sigs.items():
        lab = "" if step == 30 else ", hourly"
        for k in (1.0, 3.0):
            for c, b in COSTS.items():
                cols[f"QQQ shares{lab}, size {k:g}x ({c})"] = run(sig, wide, k, "qqq", b)
                cols[f"TQQQ/SQQQ{lab}, size {k:g}x ({c})"] = run(sig, wide, k, "lev", b)
    df = pd.DataFrame(cols).dropna()
    df.index = pd.Index(df.index)
    L = ["# Study 20: the QQQ signal through TQQQ / SQQQ (no margin)", "",
         "Same signal and timing as the live QQQ seat. Long signal buys TQQQ, short signal buys SQQQ, one third of the QQQ "
         "exposure (capped at the whole account). Days where both funds have data only. "
         f"Costs: $0.0045/share plus 1 bp (realistic) or 3 bp (harsh) per side. Split at {R.UNSEEN_FROM}.", "",
         "| Vehicle and size | Sharpe before May 2024 | Sharpe since | CAGR since | Worst drop since | Sharpe since at 3 bp |",
         "|---|---|---|---|---|---|"]
    for k in (1.0, 3.0):
        for v in ("QQQ shares", "TQQQ/SQQQ", "QQQ shares, hourly", "TQQQ/SQQQ, hourly"):
            a, u = R.split(df[f"{v}, size {k:g}x (1 bp)"])
            h = R.split(df[f"{v}, size {k:g}x (3 bp)"])[1]
            sa, su = R.stats(a), R.stats(u)
            L.append(f"| {v}, size {k:g}x | {sa.get('sharpe', np.nan):.2f} | {su.get('sharpe', np.nan):.2f} | {su.get('cagr', np.nan):.1%} | "
                     f"{su.get('mdd', np.nan):.0%} | {R.stats(h).get('sharpe', np.nan):.2f} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "tqqq_summary.md").write_text("\n".join(L) + "\n")
    df.to_csv(out / "tqqq_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
