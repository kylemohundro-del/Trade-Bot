"""
Studies 219 to 223, "zoo 6": 2,000 tests Kyle asked for on Dec 6, 2026 ("2000 more tests"). Aimed at his
standing rule: now that the buying-pressure filter screens out minute noise, do decisions MORE OFTEN than
every 30 minutes finally work? Plus breadth for the minute exit, the filter on other rules and on stocks,
and the small QQQ wins from zoo 3. Every rule below was written on 2026-12-06 before any of them ran; each
variant is one trial (2,000). Rules and costs as research_zoo3.py; FUNDS60 = zoo 4's INTRA + zoo 5's MORE40.

219 Decision frequency on FUNDS60: decisions every 5, 10, 15, 20, 45, 60, 90 minutes from 10:00 to 15:30,
    minute VWAP exit, with and without the pressure filter (every 30 minutes is LIVE, the reference) (840)
220 The minute VWAP exit's breadth: FUNDS60 with half-hour decisions and NO minute exit (LIVE, with the
    exit, is the reference) (60)
221 Zoo 3's small wins and the shock skip across FUNDS60: LIVE with the shock skip at 1.5x, 2.5x, 3x; hourly
    decisions with pressure, no minute exit; LIVE + pressure with a 3-sigma30 profit target; LIVE + pressure
    skipping the day after a 2% down day; LIVE + pressure with the VWAP exit only on heavy volume; LIVE +
    pressure with a 90-minute time stop (480)
222 The pressure filter as confirmation for OTHER rules, on the first 32 of FUNDS60: 15-minute opening range
    breakout, first-hour range breakout, VWAP band trend, volatility breakout, prior-day high/low breakout,
    each alone and with the filter (a trade is skipped when the last 30 minute bars do not close on its side
    at its entry minute) (320)
223 Single stocks: LIVE, LIVE + pressure, LIVE + pressure + shock skip on the first 100 stocks of the research
    pool outside the 10 megacaps (harsh 3 bp) (300)

  python research_zoo6.py --group freq_0         # freq_0..freq_11, rules_0..rules_5, stocks_0..stocks_9
  python research_zoo6.py --group freq_0 --csv-dir DIR
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
from research_batch import orders, run
from research_batch2 import cl_win, prior_hl, williams
from research_batch2 import load as load_min
from research_zoo2 import i_vwband, range_break
from research_zoo3 import E_target, E_time, F_cl, SKIPS, lq, shock, vwap_volume_ok
from research_zoo4 import INTRA
from research_zoo5 import MORE40

ROOT = Path(__file__).parent
FUNDS60 = INTRA + MORE40
MEGA = set("AAPL MSFT NVDA AMZN META GOOGL AVGO NFLX AMD COST".split())
P30 = (F_cl(30),)


def gated(fn):
    """Skip any trade whose entry minute's 30-minute close location is not on its side."""
    def f(X, d):
        p = fn(X, d).copy()
        cl = cl_win(X, 30).loc[d].values
        i = 0
        while i < len(p):
            if p[i] != 0 and (i == 0 or p[i - 1] != p[i]) and (i == 0 or p[i - 1] == 0 or np.sign(p[i - 1]) != np.sign(p[i])):
                side = np.sign(p[i])
                ok = cl[i] > 0.5 if side > 0 else cl[i] < 0.5
                if not ok:
                    j = i
                    while j < len(p) and np.sign(p[j]) == side:
                        p[j] = 0.0
                        j += 1
                    i = j
                    continue
            i += 1
        return p
    return f


def freq_variants():
    v = {}
    for k in (5, 10, 15, 20, 45, 60, 90):
        v[f"219 every {k} min"] = dict(filts=(), step=k)
        v[f"219 every {k} min + pressure"] = dict(filts=P30, step=k)
    v["220 no minute exit"] = dict(filts=(), vwap_exit=False)
    v["221 shock skip 1.5x"] = dict(filts=(), skip=shock(1.5))
    v["221 shock skip 2.5x"] = dict(filts=(), skip=shock(2.5))
    v["221 shock skip 3x"] = dict(filts=(), skip=shock(3.0))
    v["221 hourly + pressure, no minute exit"] = dict(filts=P30, step=60, vwap_exit=False)
    v["221 pressure + 3-sigma30 target"] = dict(filts=P30, exits=(E_target(3.0),))
    v["221 pressure + skip after a 2% down day"] = dict(filts=P30, skip=SKIPS["skip after a 2% down day"])
    v["221 pressure + VWAP exit only on heavy volume"] = dict(filts=P30, vwap_ok=vwap_volume_ok)
    v["221 pressure + 90-minute time stop"] = dict(filts=P30, exits=(E_time(90),))
    return v


RULES = {"15-min opening range": lambda x, d: range_break(x, d, 15, 16), "first-hour range": lambda x, d: range_break(x, d, 60, 61),
         "VWAP band trend": i_vwband, "volatility breakout": williams, "prior-day high/low": prior_hl}


def per_symbol(csv, syms, variants, harsh=None, ref=True):
    res, refs = {}, {}
    for s in syms:
        try:
            X = load_min(s, csv)
        except Exception as e:
            print(f"{s}: no minute data ({type(e).__name__}: {str(e)[:80]})", flush=True)
            continue
        if harsh:
            X.harsh = harsh
        if ref:
            base = {d: lq(X, d, filts=()) for d in X.days}
            refs[f"LIVE {s} (reference)"] = (run(X, base, 0.0), run(X, base, X.harsh), orders(base))
        for name, kw in variants.items():
            pos = {d: (kw(X, d) if callable(kw) else lq(X, d, **kw)) for d in X.days}
            n = name.split(" ", 1)
            res[f"{n[0]} {s} {n[1]}"] = (run(X, pos, 0.0), run(X, pos, X.harsh), orders(pos))
        print(f"{s} done", flush=True)
    return res, refs


def g_freq(csv, k):
    return per_symbol(csv, FUNDS60[k * 5:(k + 1) * 5], freq_variants())


def g_rules(csv, k):
    v = {}
    for nm, fn in RULES.items():
        v[f"222 {nm}"] = fn
        v[f"222 {nm} + pressure"] = gated(fn)
    return per_symbol(csv, FUNDS60[:32][k * 6:(k + 1) * 6], v, ref=False)


def g_stocks(csv, k):
    from research_earnings import POOL
    pool = [s for s in POOL if s not in MEGA][:100]
    v = {"223 LIVE": dict(filts=()), "223 LIVE + pressure": dict(filts=P30), "223 LIVE + pressure + shock skip": dict(filts=P30, skip=shock(2.0))}
    return per_symbol(csv, pool[k * 10:(k + 1) * 10], v, harsh=3.0, ref=False)


# Reruns of the symbols Alpaca's rate limit stopped on the first pass (same rules, same trials)
REDO_FUNDS = ["IWB", "IWO", "XRT", "ICLN", "VNQ", "EWU"]
REDO_RULES = ['GLD', 'MDY', 'IWD']
REDO_STOCKS = ["INTC", "SNAP", "XOM", "UNH", "GILD", "NKE", "SBUX", "COF", "GM"]


def g_redo_rules(csv):
    v = {}
    for nm, fn in RULES.items():
        v[f"222 {nm}"] = fn
        v[f"222 {nm} + pressure"] = gated(fn)
    return per_symbol(csv, REDO_RULES, v, ref=False)


def g_redo_stocks(csv):
    v = {"223 LIVE": dict(filts=()), "223 LIVE + pressure": dict(filts=P30), "223 LIVE + pressure + shock skip": dict(filts=P30, skip=shock(2.0))}
    return per_symbol(csv, REDO_STOCKS, v, harsh=3.0, ref=False)


GROUPS = {"redo_funds_a": lambda c: per_symbol(c, REDO_FUNDS[:3], freq_variants()), "redo_funds_b": lambda c: per_symbol(c, REDO_FUNDS[3:], freq_variants()),
          "redo_rules": g_redo_rules, "redo_stocks": g_redo_stocks}
GROUPS.update({f"freq_{k}": (lambda k_: lambda c: g_freq(c, k_))(k) for k in range(12)})
GROUPS.update({f"rules_{k}": (lambda k_: lambda c: g_rules(c, k_))(k) for k in range(6)})
GROUPS.update({f"stocks_{k}": (lambda k_: lambda c: g_stocks(c, k_))(k) for k in range(10)})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--group", required=True, choices=list(GROUPS))
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/zoo6_offline") if args.csv_dir else ROOT / "results"
    res, refs = GROUPS[args.group](args.csv_dir)
    cols = {}
    L = [f"# Zoo 6, {args.group}: {len(res)} tests", "", f"Rules fixed before the run (top of research_zoo6.py). Split at {R.UNSEEN_FROM}.", "",
         "| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |", "|---|---|---|---|---|"]
    for name, (real, harsh, turn) in list(refs.items()) + list(res.items()):
        real, harsh = real.copy(), harsh.copy()
        real.index, harsh.index = pd.Index(real.index), pd.Index(harsh.index)
        a, u = R.split(real.dropna())
        h = R.split(harsh.dropna())[1]
        L.append(f"| {name} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {turn:.2f} |")
        if name in res:
            cols[f"{name} (real)"], cols[f"{name} (harsh)"] = real, harsh
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(cols).sort_index().to_csv(out / f"zoo6_{args.group}_daily_returns.csv")
    (out / f"zoo6_{args.group}_summary.md").write_text("\n".join(L) + "\n")
    print(f"{len(res)} tests written", flush=True)


if __name__ == "__main__":
    main()
