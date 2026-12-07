"""
Two checks from the Dec 6 audit. Neither is a new strategy: no trials are added.

  --part outlook   What 40 trading days of the live setup have looked like, at the size the bot really
                   trades. (The first version, given to Kyle on Dec 6, multiplied 1x backtest returns by 3.
                   The bot's size is min(4, 3 x 2% / volatility): the 4x cap binds on most QQQ days, so that
                   version overstated the dollar swings.) QQQ seat = LIVE-Q (half-hour decisions, minute VWAP
                   exit, pressure filter) on $60k; SPY, XLK, SMH, TSLA = LIVE on $5k each; options seat =
                   Study 57's rule G trades at 8.75% of a $10k bankroll (not compounded).
  --part ibs       The IBS tech-fund lead (Studies 106, 145, 186, 214) on prices an order could really get.
                   The daily-bar studies decided on the closing price and bought at that same closing price.
                   Here: QQQ, SMH, XLK, SOXX from minute bars; IBS = (price - day low) / (day high - day low)
                   at 15:55; buy when it is below 0.2; sell at 15:55 the next day. Fill at 15:55 (same minute),
                   at 15:58 (three minutes late), and, for reference, decided and filled at the 16:00 close.
                   Equal weight (a quarter of the book per fund), no leverage, 2 bp a side (5 bp harsh); every
                   signal day is costed as its own round trip.

  python research_checks.py --part outlook        # on GitHub; writes results/outlook_40day.md
  python research_checks.py --part ibs            # on GitHub; writes results/ibs_exec_summary.md
  python research_checks.py --part ibs --csv-dir DIR
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import config as C
import research_common as R
import strategy as S
from research_batch import FLAT, run
from research_batch2 import load as load_min
from research_zoo3 import F_cl, lq

ROOT = Path(__file__).parent


def live_seat(sym: str, csv, filts):
    """One shares seat at the bot's own size: min(4, SIZE_MULT x 2% / 14-day volatility). Returns (X, positions, size)."""
    X = load_min(sym, csv)
    X.mult = {d: S.size_multiplier(X.daily, d, S.TARGET_VOL * C.SIZE_MULT) for d in X.days}
    X.days = [d for d in X.days if X.mult[d] is not None]
    pos = {d: lq(X, d, filts=filts) for d in X.days}
    lev = pd.Series({d: X.mult[d] for d in X.days})
    print(f"{sym}: average size {lev.mean():.2f}x, at the 4x cap on {np.mean(lev >= S.MAX_LEV - 1e-9):.0%} of days", flush=True)
    return X, pos, lev


def dollars(X, pos, capital: float, slip: float) -> pd.Series:
    r = run(X, pos, slip)
    r.index = pd.Index(r.index)
    return r * capital


def windows(x: pd.Series, n: int = 40) -> pd.Series:
    return x.rolling(n).sum().dropna()


def part_outlook(csv, out):
    seats = {"QQQ": (60_000, (F_cl(30),)), "SPY": (5_000, ()), "XLK": (5_000, ()), "SMH": (5_000, ()), "TSLA": (5_000, ())}
    L = ["# What 40 trading days of the live setup have looked like", "",
         "Backtest of the rules that go live Dec 7, at the bot's own size (up to 4 times each seat's money): QQQ $60k with "
         "the pressure filter; SPY, XLK, SMH, TSLA $5k each; every seat with the minute VWAP exit. Each row is every "
         "40-trading-day stretch in the period. Perfect fills unless the row says otherwise; a 1-minute-late fill has cost "
         "about a sixth of QQQ's edge (Study 99).", "",
         "| What | Period | Stretches | Losing | 1 in 10 worse than | Typical (median) | 1 in 10 better than | Worst |", "|---|---|---|---|---|---|---|---|"]
    since = pd.Timestamp(R.UNSEEN_FROM).date()
    out_rows = {}
    built = {sym: live_seat(sym, csv, filts) for sym, (cap, filts) in seats.items()}
    qlev = built["QQQ"][2]
    for slip, tag in ((0.0, ""), (1.0, ", fills 1 bp worse")):
        d = {sym: dollars(built[sym][0], built[sym][1], seats[sym][0], slip * (3.0 if sym == "TSLA" else 1.0)) for sym in seats}
        D = pd.DataFrame(d).fillna(0.0)
        scopes = {"QQQ seat": D["QQQ"], "All five shares seats": D.sum(axis=1)}
        t_path = ROOT / "results" / "optexits_vwap_trades.csv"
        if slip == 0.0 and t_path.exists():
            t = pd.read_csv(t_path)
            t = t[(t["cost"] == "alpaca") & t["key"].str.startswith("G")]
            o = t.groupby(pd.to_datetime(t["date"]).dt.date)["r"].sum() * 0.0875 * 10_000
            first = min(o.index)
            both = D.sum(axis=1)[D.index >= first]
            scopes["All seats with the options seat"] = both + o.reindex(both.index).fillna(0.0)
            scopes["Options seat alone"] = o.reindex(both.index).fillna(0.0)
        for name, x in scopes.items():
            for per, y in (("2016 on", x), ("May 2024 on", x[x.index >= since])):
                if name.startswith(("All seats with", "Options")) and per == "2016 on":
                    per, y = f"{min(x.index)} on", x
                elif name.startswith(("All seats with", "Options")):
                    continue
                w = windows(y)
                if len(w) < 20:
                    continue
                p = np.percentile(w, [10, 50, 90])
                L.append(f"| {name}{tag} | {per} | {len(w):,} | {np.mean(w < 0):.0%} | {p[0]:+,.0f} | {p[1]:+,.0f} | {p[2]:+,.0f} | {w.min():+,.0f} |")
                out_rows[(name + tag, per)] = (np.mean(w < 0), p[0], p[1], p[2], w.min())
        if slip == 0.0:
            day = D.sum(axis=1)
            L_extra = [f"A normal day for the five shares seats moves about ${day[day.index >= since].std():,.0f} up or down; "
                       f"the worst day since May 2024 was ${day[day.index >= since].min():,.0f}, the best ${day[day.index >= since].max():,.0f}. "
                       f"QQQ's seat averaged {qlev.mean():.1f} times its money and sat at the 4x cap on {np.mean(qlev >= 3.999):.0%} of days."]
    L += ["", "Dollar amounts are 40-day totals."] + L_extra
    (out / "outlook_40day.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


def part_ibs(csv, out):
    funds = ["QQQ", "SMH", "XLK", "SOXX"]
    variants = {"decide and fill at 15:55": (FLAT, FLAT), "decide at 15:55, fill at 15:58": (FLAT, 388),
                "decide and fill at the 16:00 close (reference)": (390, 390)}
    per_fund, cols = {}, {}
    for f in funds:
        X = load_min(f, csv)
        days = list(X.C.index)
        H, Lo, Cc = X.H.loc[days], X.L.loc[days], X.C.loc[days]
        for name, (dm, fm) in variants.items():
            hi = H.iloc[:, :dm].max(axis=1)
            lo = Lo.iloc[:, :dm].min(axis=1)
            px = Cc[dm]
            ibs = (px - lo) / (hi - lo).replace(0, np.nan)
            sig = (ibs < 0.2)
            entry = Cc[fm]
            exit_next = Cc[FLAT].shift(-1) if dm == FLAT else Cc[390].shift(-1)
            gross = (exit_next / entry - 1).where(sig, 0.0).fillna(0.0)
            for tag, bps in (("real", 2.0), ("harsh", 5.0)):
                r = (gross - sig.astype(float) * 2 * bps / 1e4).shift(1).fillna(0.0)      # booked on the exit day
                r.index = pd.Index(r.index)
                per_fund[(f, name, tag)] = r
        print(f"{f} done ({len(days)} days from {days[0]})", flush=True)
    L = ["# The IBS tech-fund lead on prices an order could get", "",
         "Buy when the price at the decision minute sits in the bottom 20% of the day's range so far; sell at the same "
         "minute the next day. Minute bars; a quarter of the book per fund; no leverage; 2 bp a side (5 bp harsh), every "
         f"signal day costed as its own round trip. Split at {R.UNSEEN_FROM}. No new trials: this re-prices an existing lead.", "",
         "| Version | Fund | Sharpe before May 2024 | Sharpe since | Since, harsh | Days held |", "|---|---|---|---|---|---|"]
    for name in variants:
        idx = None
        for f in funds:
            idx = per_fund[(f, name, "real")].index if idx is None else idx.union(per_fund[(f, name, "real")].index)
        port = {tag: sum(per_fund[(f, name, tag)].reindex(idx).fillna(0.0) for f in funds) / len(funds) for tag in ("real", "harsh")}
        start = max(per_fund[(f, name, "real")].index.min() for f in funds)
        for label, real, harsh in [("portfolio of the four", port["real"][port["real"].index >= start], port["harsh"][port["harsh"].index >= start])] + \
                                  [(f, per_fund[(f, name, "real")], per_fund[(f, name, "harsh")]) for f in funds]:
            a, u = R.split(real)
            h = R.split(harsh)[1]
            held = float((real != 0).mean())
            L.append(f"| {name} | {label} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                     f"{R.stats(h).get('sharpe', np.nan):.2f} | {held:.0%} |")
            if label.startswith("portfolio"):
                cols[f"{name} (real)"], cols[f"{name} (harsh)"] = real, harsh
    out.mkdir(parents=True, exist_ok=True)
    (out / "ibs_exec_summary.md").write_text("\n".join(L) + "\n")
    pd.DataFrame(cols).sort_index().to_csv(out / "ibs_exec_daily_returns.csv")
    print("\n".join(L))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", required=True, choices=["outlook", "ibs"])
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/checks_offline") if args.csv_dir else ROOT / "results"
    out.mkdir(parents=True, exist_ok=True)
    (part_outlook if args.part == "outlook" else part_ibs)(args.csv_dir, out)


if __name__ == "__main__":
    main()
