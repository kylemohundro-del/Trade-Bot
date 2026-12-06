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

Study 55 (written 2026-12-06, before its run): the same four rules, unchanged, on SPY, XLK, SMH and TSLA
  (--symbol), 4 trials each, to decide which live shares seats get the minute-watched exit.
Study 56 (written 2026-12-06, before its run): QQQ with HOURLY entries (Study 23) plus rule B, the
  minute-watched VWAP exit (Study 51) (--entry-step 60), 1 trial.

  python research_qqq_exits.py [--symbol SPY] [--entry-step 60]   # on GitHub; writes results/qqq_exits_* (or exits_<sym>[_h60]_*)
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


def day_targets(g: pd.DataFrame, rule: str, sigma30: float, entry_step: int = 30) -> np.ndarray:
    pos, entry, out = 0, np.nan, []
    for m, raw, p, v in zip(g["m"].values, g["target"].values, g["price"].values, g["vwap"].values):
        if m % entry_step == (0 if entry_step == 30 else 30):      # decision times: every 30 min, or hourly from 10:00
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
    ap.add_argument("--symbol", default="QQQ")
    ap.add_argument("--entry-step", type=int, default=30, choices=[30, 60])
    args = ap.parse_args()
    sym = args.symbol.upper()
    fname = "qqq_exits" if (sym == "QQQ" and args.entry_step == 30) else f"exits_{sym.lower()}" + ("_h60" if args.entry_step == 60 else "")
    out = Path(f"/tmp/{fname}_offline") if args.csv_dir else ROOT / "results"
    b = bars(sym, args.csv_dir)
    factor = b.attrs.get("split_factors")
    base, _, _ = signals.simulate(b, 1.0, S.FLAT_MINUTE, args.entry_step)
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
            parts.append(np.r_[day_targets(body, key, vol.get(d, np.nan), args.entry_step), 0])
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
    title = "Study 51: QQQ shares seat" if fname == "qqq_exits" else (f"Study 56: {sym} with hourly entries" if args.entry_step == 60 else f"Study 55: {sym} shares seat")
    L = [f"# {title} with exits watched every minute", "",
         f"Entries at the {'hourly' if args.entry_step == 60 else 'half-hour'} decisions; exits checked every minute; the baseline row uses the same entries with no minute exits. Size 1x, flat 15:55, $0.0045 a share; harsh adds "
         f"1 bp per side. Split at {R.UNSEEN_FROM}. Rules fixed before the run (top of research_qqq_exits.py).", "",
         "| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |", "|---|---|---|---|---|"]
    for name in variants:
        a, u = R.split(df[name + " (real)"].dropna())
        h = R.split(df[name + " (harsh)"].dropna())[1]
        L.append(f"| {name} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {orders[name]:.2f} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{fname}_summary.md").write_text("\n".join(L) + "\n")
    df.drop(columns=[c for c in df.columns if c.startswith("baseline")]).to_csv(out / f"{fname}_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
