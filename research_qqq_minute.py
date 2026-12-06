"""
Study 53: watch QQQ every minute, but act only on a confirmed change (Kyle's design: constant monitoring,
with a rule that ignores minute-to-minute noise). Study 52 checks the plain rule more often; this adds a
deadband so frequent checks do not mean frequent trades.

Rules (written 2026-12-06, before the first run). Every minute from 10:00 to 15:30, the live rule's raw
signal is computed (long above the noise band and VWAP, short below both, else flat), on split-adjusted
prices up to that minute. Size 1x, flat at 15:55, $0.0045 a share; harsh adds 1 bp per side.
  A  confirmation 5: change position only after the raw signal has shown the new value for 5 minutes in a row
  B  confirmation 15: the same with 15 minutes
  C  band in, VWAP out: enter long the minute price is above the band and VWAP (short: below both); once in,
     exit only when price crosses back through VWAP (not merely back inside the band)
  D  C, with entries needing 5 minutes of confirmation                                    (4 trials)

  python research_qqq_minute.py                  # on GitHub; writes results/qqq_minute_*
  python research_qqq_minute.py --csv-dir DIR    # offline: DIR/QQQ.csv; writes to /tmp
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


def confirmed(raw: np.ndarray, n: int) -> np.ndarray:
    """Position follows raw only after raw has held a new value for n minutes in a row."""
    pos, run_val, run_len, out = 0, raw[0], 0, []
    for x in raw:
        run_len = run_len + 1 if x == run_val else 1
        run_val = x
        if x != pos and run_len >= n:
            pos = x
        out.append(pos)
    return np.array(out)


def band_in_vwap_out(price, ub, lb, vwap, n_entry: int = 1) -> np.ndarray:
    pos, side, streak, out = 0, 0, 0, []
    for p, u, l, v in zip(price, ub, lb, vwap):
        want = 1 if (p > u and p > v) else -1 if (p < l and p < v) else 0
        if (pos == 1 and p < v) or (pos == -1 and p > v):
            pos = 0
        if want and want == side:
            streak += 1
        else:
            side, streak = want, (1 if want else 0)
        if pos == 0 and want and streak >= n_entry:
            pos = want
        out.append(pos)
    return np.array(out)


def rebuild(sig: pd.DataFrame, fn) -> pd.DataFrame:
    s = sig.copy()
    parts = []
    for _, g in s.groupby("date", sort=False):
        body = g[g["m"] < g["m"].max()]
        t = fn(body)
        parts.append(np.r_[t, 0])
    s["target"] = np.concatenate(parts).astype(int)
    s["pos_before"] = s.groupby("date")["target"].shift(1).fillna(0).astype(int)
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/qqq_minute_offline") if args.csv_dir else ROOT / "results"
    b = bars("QQQ", args.csv_dir)
    factor = b.attrs.get("split_factors")
    base, _, _ = signals.simulate(b, 1.0, S.FLAT_MINUTE, 30)
    sig1, _, _ = signals.simulate(b, 1.0, S.FLAT_MINUTE, 1)
    variants = {
        "baseline (live rule, every 30 minutes)": base,
        "A: every minute, 5-minute confirmation": rebuild(sig1, lambda g: confirmed(g["target"].values, 5)),
        "B: every minute, 15-minute confirmation": rebuild(sig1, lambda g: confirmed(g["target"].values, 15)),
        "C: every minute, band in, VWAP out": rebuild(sig1, lambda g: band_in_vwap_out(g["price"].values, g["ub"].values, g["lb"].values, g["vwap"].values)),
        "D: C with 5-minute entry confirmation": rebuild(sig1, lambda g: band_in_vwap_out(g["price"].values, g["ub"].values, g["lb"].values, g["vwap"].values, 5)),
    }
    cols, orders = {}, {}
    for name, s in variants.items():
        for tag, bp in ((" (real)", 0.0), (" (harsh)", 1.0)):
            r = run_shares(s, share_factor=factor, slip_bps=bp)["ret"]
            r.index = pd.Index(r.index)
            cols[name + tag] = r
        orders[name] = int((s["target"] != s["pos_before"]).sum()) / s["date"].nunique()
        print(f"{name} done", flush=True)
    df = pd.DataFrame(cols).sort_index()
    L = ["# Study 53: QQQ watched every minute, acting only on confirmed changes", "",
         f"Size 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at {R.UNSEEN_FROM}. Rules fixed before the run "
         "(top of research_qqq_minute.py).", "",
         "| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |", "|---|---|---|---|---|"]
    for name in variants:
        a, u = R.split(df[name + " (real)"].dropna())
        h = R.split(df[name + " (harsh)"].dropna())[1]
        L.append(f"| {name} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {orders[name]:.2f} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "qqq_minute_summary.md").write_text("\n".join(L) + "\n")
    df.drop(columns=[c for c in df.columns if c.startswith("baseline")]).to_csv(out / "qqq_minute_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
