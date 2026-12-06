"""
Study 37: where does the QQQ strategy's edge come from? Each version removes or restricts one piece
of the live rule. Each counts as a trial; a version that beats the live rule must clear the luck bar
like anything else.

Rules (written 2026-12-05, before the first run). Live QQQ rule otherwise unchanged (size 1x, exit
15:55, $0.0045 a share; harsh = 1 bp extra slippage per side).
  A  morning only: decisions 10:00 to 12:30 (flat from 13:00)
  B  afternoon only: decisions from 13:00 to 15:30
  C  band only: enter on the noise band alone, ignore the VWAP condition
  D  high-volume days only: trade at a decision only if QQQ's volume so far today is above its
     average volume to that minute over the previous 14 days                              (4 trials)

  python research_qqq_ablate.py                  # on GitHub; writes results/qqq_ablate_*
  python research_qqq_ablate.py --csv-dir DIR    # offline: DIR/QQQ.csv; writes to /tmp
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


def volume_matrix(b: pd.DataFrame) -> pd.DataFrame:
    x = b.copy()
    end = x.index + pd.Timedelta(minutes=1)
    x["date"], x["m"] = end.date, [S.minute_index(t) for t in end]
    x = x[(x["m"] >= 1) & (x["m"] <= S.SESSION_MINUTES)]
    v = x.pivot_table(index="date", columns="m", values="volume", aggfunc="sum").reindex(columns=range(1, 391)).fillna(0.0)
    return v.cumsum(axis=1)


def restrict(sig: pd.DataFrame, keep: pd.Series) -> pd.DataFrame:
    s = sig.copy()
    s.loc[~keep & (s["m"] < s["m"].max()), "target"] = 0
    s["pos_before"] = s.groupby("date")["target"].shift(1).fillna(0).astype(int)
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/qqq_ablate_offline") if args.csv_dir else ROOT / "results"
    b = bars("QQQ", args.csv_dir)
    factor = b.attrs.get("split_factors")
    sig, _, _ = signals.simulate(b, 1.0, S.FLAT_MINUTE)
    band_only = sig.copy()
    band_only["target"] = np.where(band_only["price"] > band_only["ub"], 1, np.where(band_only["price"] < band_only["lb"], -1, 0))
    band_only.loc[band_only["m"] == band_only["m"].max(), "target"] = 0
    band_only["pos_before"] = band_only.groupby("date")["target"].shift(1).fillna(0).astype(int)
    cv = volume_matrix(b)
    avg = cv.rolling(14, min_periods=14).mean().shift(1)
    hi = (cv > avg).stack()
    high_vol = pd.Series([bool(hi.get((d, m), False)) for d, m in zip(sig["date"], sig["m"])], index=sig.index)
    variants = {"baseline (live rule)": sig,
                "A: morning only": restrict(sig, sig["m"] <= 180),
                "B: afternoon only": restrict(sig, sig["m"] > 180),
                "C: band only, no VWAP condition": band_only,
                "D: high-volume days only": restrict(sig, high_vol)}
    cols = {}
    for name, s in variants.items():
        for tag, bp in ((" (real)", 0.0), (" (harsh)", 1.0)):
            r = run_shares(s, share_factor=factor, slip_bps=bp)["ret"]
            r.index = pd.Index(r.index)
            cols[name + tag] = r
    df = pd.DataFrame(cols).sort_index()
    L = ["# Study 37: taking the QQQ strategy apart", "",
         f"Live QQQ rule at size 1x, exit 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at {R.UNSEEN_FROM}. "
         "Rules fixed before the run (top of research_qqq_ablate.py).", "",
         "| Version | Sharpe before May 2024 | Sharpe since | Since, harsh |", "|---|---|---|---|"]
    for name in variants:
        a, u = R.split(df[name + " (real)"].dropna())
        h = R.split(df[name + " (harsh)"].dropna())[1]
        L.append(f"| {name} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | {R.stats(h).get('sharpe', np.nan):.2f} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "qqq_ablate_summary.md").write_text("\n".join(L) + "\n")
    df.drop(columns=[c for c in df.columns if c.startswith("baseline")]).to_csv(out / "qqq_ablate_daily_returns.csv")
    print("\n".join(L))


if __name__ == "__main__":
    main()
