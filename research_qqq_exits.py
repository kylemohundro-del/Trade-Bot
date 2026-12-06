"""
Study 51: the QQQ shares seat enters at the half-hour decisions exactly as now, but its exits are watched
every minute (Kyle's question: why wait for the next check to get out?). Study 53 changes entries too;
this changes only how fast the seat leaves.

Rules (written 2026-12-06, before the first run). Size 1x, flat at 15:55, $0.0045 a share; harsh adds
1 bp per side. At each half-hour decision the seat takes the live rule's target, as now. Between
decisions, every minute, it goes flat (and waits for the next decision) when:
  A  the live rule, computed that minute, no longer says the same side (back inside the band or across VWAP)
  B  price crosses back through VWAP against the position
  C  price has moved against the entry by 1x the normal 30-minute move (14-day daily volatility scaled to
     30 minutes, up to yesterday)
  D  the same at 2x                                                                       (4 trials)

  python research_qqq_exits.py                   # on GitHub; writes results/qqq_exits_*
  python research_qqq_exits.py --csv-dir DIR     # offline: DIR/QQQ.csv; writes to /tmp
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


def day_targets(g: pd.DataFrame, rule: str, sigma30: float) -> np.ndarray:
    pos, entry, out = 0, np.nan, []
    for m, raw, p, v in zip(g["m"].values, g["target"].values, g["price"].values, g["vwap"].values):
        if m % 30 == 0:                                   # the live decision times
            if raw != pos:
                pos, entry = int(raw), p
        elif pos != 0:
            hit = False
            if rule == "A":
                hit = raw != pos
            elif rule == "B":
                hit = (pos > 0 and p < v) or (pos < 0 and p > v)
            elif rule in ("C", "D") and np.isfinite(sigma30):
                k = 1.0 if rule == "C" else 2.0
                hit = pos * (p / entry - 1) <= -k * sigma30
            if hit:
                pos = 0
        out.append(pos)
    return np.array(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/qqq_exits_offline") if args.csv_dir else ROOT / "results"
    b = bars("QQQ", args.csv_dir)
    factor = b.attrs.get("split_factors")
    base, _, _ = signals.simulate(b, 1.0, S.FLAT_MINUTE, 30)
    sig1, wide, _ = signals.simulate(b, 1.0, S.FLAT_MINUTE, 1)
    vol = np.log(wide[390]).diff().rolling(14).std().shift(1) * np.sqrt(30 / 390)
    variants = {"baseline (live rule)": base}
    names = {"A": "A: exit the minute the rule stops agreeing", "B": "B: exit on a VWAP cross",
             "C": "C: stop at 1x the normal 30-minute move", "D": "D: stop at 2x the normal 30-minute move"}
    for key, name in names.items():
        s = sig1.copy()
        parts = []
        for d, g in s.groupby("date", sort=False):
            body = g[g["m"] < g["m"].max()]
            parts.append(np.r_[day_targets(body, key, vol.get(d, np.nan)), 0])
        s["target"] = np.concatenate(parts).astype(int)
        s["pos_before"] = s.groupby("date")["target"].shift(1).fillna(0).astype(int)
        variants[name] = s
    cols, orders = {}, {}
    for name, s in variants.items():
        for tag, bp in ((" (real)", 0.0), (" (harsh)", 1.0)):
            r = run_shares(s, share_factor=factor, slip_bps=bp)["ret"]
            r.index = pd.Index(r.index)
            cols[name + tag] = r
        orders[name] = int((s["target"] != s["pos_before"]).sum()) / s["date"].nunique()
        print(f"{name} done", flush=True)
    df = pd.DataFrame(cols).sort_index()
    L = ["# Study 51: QQQ shares seat with exits watched every minute", "",
         f"Entries at the half-hour decisions as now; exits checked every minute. Size 1x, flat 15:55, $0.0045 a share; harsh adds "
         f"1 bp per side. Split at {R.UNSEEN_FROM}. Rules fixed before the run (top of research_qqq_exits.py).", "",
         "| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |", "|---|---|---|---|---|"]
    for name in variants:
        a, u = R.split(df[name + " (real)"].dropna())
        h = R.split(df[name + " (harsh)"].dropna())[1]
        L.append(f"| {name} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {orders[name]:.2f} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "qqq_exits_summary.md").write_text("\n".join(L) + "\n")
    df.drop(columns=[c for c in df.columns if c.startswith("baseline")]).to_csv(out / "qqq_exits_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
