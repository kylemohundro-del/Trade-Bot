"""
Zoo 8: 10,000 random "null" strategies (Kyle, Dec 6, 2026: "10 thousand more"). They answer one question
directly: could the QQQ seat's result, and the IBS tech-fund lead, be luck? A real edge should beat almost
all random strategies that trade the same way. No new trials (results/trials.csv untouched). Written
2026-12-06 before any run.

  QQQ seat (LIVE-Q: half-hour decisions, minute VWAP exit, pressure filter), every trade it made since 2016:
    4,000 sign-flip nulls     the same trades at the same minutes, each one long or short by coin flip
    4,000 random-timing nulls the same number of trades a day with the same holding times, each placed at
                              a random minute between 10:00 and the 15:55 close-out, random direction
  IBS on QQQ SMH XLK SOXX (equal weight, buy a close in the bottom 20% of the day's range, sell next close):
    2,000 shuffled-day nulls  each fund holds the same number of days, picked at random
  Costs as the real strategy ($0.0045 a share intraday, 2 bp a side daily). Result: where the real Sharpe
  ranks among its nulls on each half (before May 2024, since), as a percentile and a p-value.

  python research_zoo8.py                        # on GitHub; writes results/zoo8_*
  python research_zoo8.py --csv-dir DIR          # offline: DIR/QQQ.csv minute, DIR daily CSVs via --daily-dir
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
from research_batch import FLAT, PER_SHARE
from research_batch2 import load as load_min
from research_zoo2 import ETF_COST, panel, run_w
from research_zoo3 import lq

ROOT = Path(__file__).parent
RNG = np.random.default_rng(20261206)
UNSEEN = pd.Timestamp(R.UNSEEN_FROM).date()


def sharpe(m: np.ndarray) -> np.ndarray:
    """Annualized Sharpe of each row of a (draws x days) matrix."""
    sd = m.std(axis=1, ddof=1)
    return np.where(sd > 0, m.mean(axis=1) / sd * np.sqrt(252), np.nan)


def qqq_trades(X):
    """(day index, entry minute, exit minute, side) for every LIVE-Q trade, plus day weights and costs."""
    days = X.days
    tr, mult, cost = [], np.zeros(len(days)), np.zeros(len(days))
    for k, d in enumerate(days):
        p = lq(X, d)
        mult[k] = X.mult[d]
        cost[k] = mult[k] * PER_SHARE / X.daily.at[d, "open"]
        prev, i = 0.0, 0
        while i < len(p):
            if p[i] != 0 and p[i] != prev:
                s, e = int(np.sign(p[i])), i
                j = i
                while j < len(p) and p[j] == p[i]:
                    j += 1
                tr.append((k, e, min(j, FLAT - 1), s))     # entry at minute e+1's close, exit at minute j+1's close
                prev, i = p[i], j
                continue
            prev = p[i]
            i += 1
    return np.array(tr), mult, cost


def g_qqq(csv):
    X = load_min("QQQ", csv)
    days = X.days
    C = np.vstack([X.C.loc[d].values for d in days])
    T, mult, cost = qqq_trades(X)
    k, e, x, s = T[:, 0], T[:, 1], T[:, 2], T[:, 3]
    gross = C[k, x] / C[k, e] - 1
    nd = len(days)
    fees = np.bincount(k, weights=2 * cost[k], minlength=nd)

    def daily(signs, g):
        r = np.zeros((signs.shape[0], nd))
        for j in range(signs.shape[0]):
            r[j] = np.bincount(k, weights=signs[j] * g * mult[k], minlength=nd)
        return r - fees

    real = daily(s[None, :], gross)
    old = np.array([d < UNSEEN for d in days])
    out = {"real": (sharpe(real[:, old])[0], sharpe(real[:, ~old])[0])}
    flips = RNG.choice([-1, 1], size=(4000, len(s)))
    fl = daily(flips, gross)
    out["sign-flip"] = (sharpe(fl[:, old]), sharpe(fl[:, ~old]))
    dur = x - e
    hi = (FLAT - 1) - dur
    rt = np.zeros((4000, nd))
    for j in range(4000):
        e2 = 29 + (RNG.random(len(dur)) * np.maximum(hi - 29, 1)).astype(int)
        g2 = C[k, e2 + dur] / C[k, e2] - 1
        rt[j] = np.bincount(k, weights=RNG.choice([-1, 1], size=len(dur)) * g2 * mult[k], minlength=nd) - fees
    out["random timing"] = (sharpe(rt[:, old]), sharpe(rt[:, ~old]))
    return out, len(s), nd


def g_ibs(csv):
    funds = ["QQQ", "SMH", "XLK", "SOXX"]
    P = panel(funds, csv)
    Cl = P["close"]
    Cl = Cl[Cl.index >= pd.Timestamp("2016-01-01").date()]
    P = {k: v.reindex(Cl.index) for k, v in P.items()}
    ibs = (Cl - P["low"]) / (P["high"] - P["low"]).replace(0, np.nan)
    w = (ibs < 0.2).astype(float) / len(funds)
    old = np.array([d < UNSEEN for d in Cl.index])
    real = run_w(w, Cl, ETF_COST[0]).values
    out = {"real": (sharpe(real[None, old])[0], sharpe(real[None, ~old])[0])}
    sims = np.zeros((2000, len(Cl)))
    valid = Cl.notna().values
    for j in range(2000):
        wj = np.zeros_like(w.values)
        for c in range(len(funds)):
            n = int(w.values[:, c].astype(bool).sum())
            ok = np.nonzero(valid[:, c])[0]
            wj[RNG.choice(ok, size=min(n, len(ok)), replace=False), c] = 1.0 / len(funds)
        sims[j] = run_w(pd.DataFrame(wj, index=Cl.index, columns=Cl.columns), Cl, ETF_COST[0]).values
    out["shuffled days"] = (sharpe(sims[:, old]), sharpe(sims[:, ~old]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    ap.add_argument("--daily-dir")
    args = ap.parse_args()
    out = Path("/tmp/zoo8_offline") if args.csv_dir else ROOT / "results"
    q, ntr, nd = g_qqq(args.csv_dir)
    ib = g_ibs(args.daily_dir if args.csv_dir else None)
    L = ["# Zoo 8: 10,000 random strategies against the QQQ seat and the IBS tech portfolio", "",
         f"No new trials. QQQ seat: {ntr} trades over {nd} days. Split at {R.UNSEEN_FROM}. A percentile of 99 means the real "
         "strategy beat 99% of random strategies built the same way; p = the share of random strategies that did at least as well.", "",
         "| Strategy | Null | Draws | Real Sharpe before / since | Null median before / since | Percentile before / since | p before / since |",
         "|---|---|---|---|---|---|---|"]
    rows = []
    for name, res in (("QQQ seat (LIVE-Q)", q), ("IBS tech portfolio", ib)):
        rb, rs = res["real"]
        for null, (nb, ns) in res.items():
            if null == "real":
                continue
            pb, ps = (nb >= rb).mean(), (ns >= rs).mean()
            L.append(f"| {name} | {null} | {len(nb):,} | {rb:.2f} / {rs:.2f} | {np.nanmedian(nb):.2f} / {np.nanmedian(ns):.2f} | "
                     f"{100 * (1 - pb):.1f} / {100 * (1 - ps):.1f} | {pb:.4f} / {ps:.4f} |")
            rows += [(name, null, "before", v) for v in nb] + [(name, null, "since", v) for v in ns]
    out.mkdir(parents=True, exist_ok=True)
    (out / "zoo8_summary.md").write_text("\n".join(L) + "\n")
    pd.DataFrame(rows, columns=["strategy", "null", "half", "sharpe"]).to_csv(out / "zoo8_nulls.csv", index=False)
    print("\n".join(L))


if __name__ == "__main__":
    main()
