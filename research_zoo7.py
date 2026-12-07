"""
Zoo 7: 5,000 execution checks Kyle asked for on Dec 6, 2026 ("run 5,000 more"). Not new strategies: the same
rules at worse fills, to see where each edge breaks before any real money. They add NO trials to the luck
bar (results/trials.csv is untouched). Written 2026-12-06 before any run.

  Funds     the first 50 of FUNDS60 (zoo 6), which include the five live seats' funds
  Rules     LIVE (half-hour decisions, minute VWAP exit); LIVE-Q (LIVE + pressure filter, the QQQ seat);
            hourly decisions + pressure, no minute exit (zoo 6's best mix); LIVE-Q + shock skip at 1.5x
  Fills     every order filled 0, 1, 2, 3 or 5 minutes late (the position change happens at that later
            minute's close; the 15:55 close-out stays at 15:55)
  Slippage  0, 0.5, 1, 2, 3 bp per buy or sell on top of $0.0045 a share
  = 50 funds x 4 rules x 25 fill cells = 5,000 checks

  Output per fund and rule: Sharpe before May 2024 and since at every cell, and the "break-even" slippage
  at which the since-May-2024 Sharpe falls below 0.5 for each delay.

  python research_zoo7.py --group part_0         # part_0 .. part_9 (5 funds each)
  python research_zoo7.py --group part_0 --csv-dir DIR
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
from research_batch import FLAT, run
from research_batch2 import load as load_min
from research_zoo3 import F_cl, lq, shock
from research_zoo6 import FUNDS60

ROOT = Path(__file__).parent
FUNDS50 = FUNDS60[:50]
DELAYS = [0, 1, 2, 3, 5]
SLIPS = [0.0, 0.5, 1.0, 2.0, 3.0]
RULES = {"LIVE": dict(filts=()), "LIVE-Q": dict(filts=(F_cl(30),)),
         "hourly + pressure, no minute exit": dict(filts=(F_cl(30),), step=60, vwap_exit=False),
         "LIVE-Q + shock skip": dict(filts=(F_cl(30),), skip=shock(1.5))}


def late(p, k):
    if k == 0:
        return p
    q = np.r_[np.zeros(k), p[:-k]]
    q[FLAT - 1:] = 0.0
    return q


def g_part(csv, part):
    rows = []
    for s in FUNDS50[part * 5:(part + 1) * 5]:
        try:
            X = load_min(s, csv)
        except Exception as e:
            print(f"{s}: no minute data ({type(e).__name__}: {str(e)[:80]})", flush=True)
            continue
        for rn, kw in RULES.items():
            pos = {d: lq(X, d, **kw) for d in X.days}
            for k in DELAYS:
                pk = {d: late(v, k) for d, v in pos.items()}
                for b in SLIPS:
                    r = run(X, pk, b)
                    r.index = pd.Index(r.index)
                    a, u = R.split(r.dropna())
                    rows.append((s, rn, k, b, R.stats(a).get("sharpe", np.nan), R.stats(u).get("sharpe", np.nan)))
            print(f"{s} {rn} done", flush=True)
    return pd.DataFrame(rows, columns=["fund", "rule", "delay", "slip_bp", "sharpe_before", "sharpe_since"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--group", required=True, choices=[f"part_{k}" for k in range(10)])
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/zoo7_offline") if args.csv_dir else ROOT / "results"
    df = g_part(args.csv_dir, int(args.group.split("_")[1]))
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / f"zoo7_{args.group}_cells.csv", index=False)
    L = [f"# Zoo 7, {args.group}: {len(df)} execution checks (no new trials)", "",
         "Since-May-2024 Sharpe at each fill delay (rows) and extra slippage (columns), per fund and rule.", ""]
    for (f, rn), g in df.groupby(["fund", "rule"], sort=False):
        pv = g.pivot(index="delay", columns="slip_bp", values="sharpe_since").round(2)
        L += [f"## {f}, {rn}", "", "| Delay (min) | " + " | ".join(f"+{c:g} bp" for c in pv.columns) + " |", "|---" * (len(pv.columns) + 1) + "|"]
        L += [f"| {k} | " + " | ".join(f"{v:.2f}" for v in pv.loc[k]) + " |" for k in pv.index] + [""]
    (out / f"zoo7_{args.group}_summary.md").write_text("\n".join(L) + "\n")
    print(f"{len(df)} checks written", flush=True)


if __name__ == "__main__":
    main()
