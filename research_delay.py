"""
Study 45: execution-delay check for the live QQQ seat (no new trials: the rule is unchanged).
The backtest fills each decision at the close of its decision minute. The live bot reads that minute's
data and sends a market order a few seconds later. QQQ's edge is thin (it is gone at about 2.4 bp of
extra cost per side), so a fill one or two minutes later could matter. This measures how much.

Rules (written 2026-12-05, before the first run): the live rule at size 1x, $0.0045 a share, but every
fill (entries, exits and the 15:55 close-out) at the close of minute m + D instead of m.
  D = 0 (as tested), 1, 2, 5 minutes.
Study 48 (written 2026-12-05, before its run; realism check, no new trials): the same delays for the
hourly version (Study 23's winner), which a real account would likely run.

  python research_delay.py                       # on GitHub; writes results/delay_*
  python research_delay.py --csv-dir DIR         # offline: DIR/QQQ.csv; writes to /tmp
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
DELAYS = [0, 1, 2, 5]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    ap.add_argument("--symbol", default="QQQ")
    args = ap.parse_args()
    out = Path("/tmp/delay_offline") if args.csv_dir else ROOT / "results"
    b = bars(args.symbol, args.csv_dir)
    factor = b.attrs.get("split_factors")
    cols = {}
    for step in (30, 60):
        sig, wide, _ = signals.simulate(b, 1.0, S.FLAT_MINUTE, step)
        lab = "" if step == 30 else " (hourly)"
        for dly in DELAYS:
            s = sig.copy()
            s["price"] = [wide.at[d, min(int(m) + dly, 390)] for d, m in zip(s["date"], s["m"])]
            for tag, bp in (("", 0.0), (", +1 bp", 1.0)):
                r = run_shares(s, share_factor=factor, slip_bps=bp)["ret"]
                r.index = pd.Index(r.index)
                cols[f"fill {dly} min late{lab}{tag}"] = r
    df = pd.DataFrame(cols).sort_index()
    L = [f"# Study 45: what if {args.symbol}'s fills come late?", "",
         "Same signal, every fill moved D minutes after the decision. No new trials: the rule is unchanged. "
         f"Split at {R.UNSEEN_FROM}.", "",
         "| Fill delay | Sharpe before May 2024 | Sharpe since | Since, with 1 bp extra slippage |", "|---|---|---|---|"]
    for lab in ("", " (hourly)"):
        for dly in DELAYS:
            a, u = R.split(df[f"fill {dly} min late{lab}"].dropna())
            h = R.split(df[f"fill {dly} min late{lab}, +1 bp"].dropna())[1]
            L.append(f"| {dly} min{lab} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | {R.stats(h).get('sharpe', np.nan):.2f} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "delay_summary.md").write_text("\n".join(L) + "\n")
    df.to_csv(out / "delay_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
