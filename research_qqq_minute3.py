"""
Study 58: minute-native entry rules for QQQ (Kyle's standing rule: every seat is decided every minute;
if minute data hurts, the fix is a better reading of it). Studies 52 to 54 found no every-minute entry
rule that beat the half-hour entries. These read the minute data differently. Every version counts.

Rules (written 2026-12-06, before the first run). Size 1x, flat at 15:55, $0.0045 a share; harsh adds
1 bp per side. Decisions every minute from 10:00 to 15:30 on split-adjusted prices up to that minute;
fills at that minute's price.
  A  smoothed price: an exponential moving average of the minute closes with a 15-minute half-life,
     tested against the noise band and VWAP every minute (long above both, short below both, else flat)
  B  the same with a 30-minute half-life
  C  re-entry penalty: the live rule every minute, but after the seat goes flat the band it must clear
     to enter again is 50% wider, shrinking back to normal over the next 60 minutes
  D  agreement: enter only when the live rule at the last half-hour decision says the same side AND
     the price is beyond the band by at least a quarter of the band's distance from the open; exit
     the minute the live rule no longer says that side                                    (4 trials)

  python research_qqq_minute3.py                 # on GitHub; writes results/qqq_minute3_*
  python research_qqq_minute3.py --csv-dir DIR   # offline: DIR/QQQ.csv; writes to /tmp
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


def decide(p, ub, lb, v):
    return 1 if (p > ub and p > v) else -1 if (p < lb and p < v) else 0


def ema_rule(p, ub, lb, v, wide_row, m, half_life):
    a = 1 - 0.5 ** (1 / half_life)
    e = pd.Series(wide_row[1:391]).ewm(alpha=a, adjust=False).mean().values      # minutes 1..390, causal
    return np.array([decide(e[mi - 1], u, l, vw) for mi, u, l, vw in zip(m, ub, lb, v)])


def reentry_penalty(p, ub, lb, v, o):
    pos, since_exit, out = 0, 10 ** 6, []
    for pi, u, l, vw, oi in zip(p, ub, lb, v, o):
        widen = 1 + 0.5 * max(0.0, 1 - since_exit / 60)
        uu, ll = oi + (u - oi) * widen, oi - (oi - l) * widen
        raw = decide(pi, u, l, vw)
        if pos != 0 and raw != pos:
            pos, since_exit = 0, 0
        if pos == 0:
            want = decide(pi, uu, ll, vw)
            if want:
                pos = want
        since_exit += 1
        out.append(pos)
    return np.array(out)


def agreement(m, p, ub, lb, v, o, raw):
    pos, half_sig, out = 0, 0, []
    for mi, pi, u, l, vw, oi, r in zip(m, p, ub, lb, v, o, raw):
        if mi % 30 == 0:
            half_sig = int(r)
        if pos != 0 and r != pos:
            pos = 0
        if pos == 0 and half_sig != 0 and r == half_sig:
            beyond = (pi - u) / max(u - oi, 1e-9) if half_sig > 0 else (l - pi) / max(oi - l, 1e-9)
            if beyond >= 0.25:
                pos = half_sig
        out.append(pos)
    return np.array(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/qqq_minute3_offline") if args.csv_dir else ROOT / "results"
    b = bars("QQQ", args.csv_dir)
    factor = b.attrs.get("split_factors")
    base, _, _ = signals.simulate(b, 1.0, S.FLAT_MINUTE, 30)
    sig1, wide, _ = signals.simulate(b, 1.0, S.FLAT_MINUTE, 1)
    names = {"A": "A: 15-minute smoothed price, every minute", "B": "B: 30-minute smoothed price, every minute",
             "C": "C: every minute, wider band to re-enter after an exit", "D": "D: every minute, agree with the half-hour signal and clear the band by a quarter"}
    variants = {"baseline (live rule, every 30 minutes)": base}
    for key, name in names.items():
        s = sig1.copy()
        parts = []
        for d, g in s.groupby("date", sort=False):
            body = g[g["m"] < g["m"].max()]
            m = body["m"].values.astype(int)
            p, ub, lb, v, o, raw = (body[c].values for c in ("price", "ub", "lb", "vwap", "open", "target"))
            if key in ("A", "B"):
                row = np.r_[np.nan, wide.loc[d].reindex(range(1, 391)).ffill().bfill().values]
                t = ema_rule(p, ub, lb, v, row, m, 15 if key == "A" else 30)
            elif key == "C":
                t = reentry_penalty(p, ub, lb, v, o)
            else:
                t = agreement(m, p, ub, lb, v, o, raw)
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
    L = ["# Study 58: minute-native entry rules for QQQ", "",
         f"Size 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at {R.UNSEEN_FROM}. Rules fixed before the run "
         "(top of research_qqq_minute3.py).", "",
         "| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |", "|---|---|---|---|---|"]
    for name in variants:
        a_, u_ = R.split(df[name + " (real)"].dropna())
        h = R.split(df[name + " (harsh)"].dropna())[1]
        L.append(f"| {name} | {R.stats(a_).get('sharpe', np.nan):.2f} | {R.stats(u_).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {orders[name]:.2f} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "qqq_minute3_summary.md").write_text("\n".join(L) + "\n")
    df.drop(columns=[c for c in df.columns if c.startswith("baseline")]).to_csv(out / "qqq_minute3_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
