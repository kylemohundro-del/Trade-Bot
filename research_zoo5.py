"""
Studies 216 to 218, "zoo 5": 1,000 tests Kyle asked for on Dec 6, 2026 ("run 1000 more studies"). Built to
settle the questions zoo 4 left open. Every rule below was written on 2026-12-06 before any of them ran;
each variant is one trial (1,000). Rules and costs as research_zoo3.py / research_zoo4.py.

216 Does the buying-pressure filter (Study 71) help beyond the funds already tested? On 40 more funds:
    LIVE (half-hour decisions, minute VWAP exit, flat 15:55) with the pressure filter; with a 60-minute
    window; with pressure measured since the open. LIVE itself is each fund's reference, not a trial.
    MORE40: MDY RSP VTI IJR IWB IWD IWF IWN IWO XLP XLB XLU XLRE XLC IBB KBE XHB XRT ITB IYR IGV XOP OIH
    GDXJ XME TAN ICLN JETS VNQ VWO FXI EWJ EWZ EWG EWU HYG LQD SLV USO TQQQ                   (120 trials)
217 Is "30 minutes, above 0.5" a plateau or a spike? On each live seat (QQQ SPY XLK SMH TSLA), LIVE with the
    filter at every window of 10, 15, 20, 30, 45, 60, 90 minutes and every threshold of 0.50, 0.52, 0.55,
    0.58, 0.60 (a long needs the close location above it, a short below 1 minus it)        (175 trials)
218 Do zoo 4's broad daily effects carry over to single stocks? On the first 100 stocks of the research
    pool with data: IBS below 0.2, IBS below 0.3, RSI(2), Bollinger reversion, three down closes, turn of
    the month, shock reversal (700); and five equal-weight portfolios over every pool stock, hedged with
    SPY: IBS 0.2, Bollinger, three down closes, turn of the month, shock reversal (5). Stock costs 5 / 10 bp,
    SPY hedge 1 / 2 bp                                                                         (705 trials)

  python research_zoo5.py --group stocks         # stocks | surface_QQQ .. surface_TSLA | more_0 .. more_7
  python research_zoo5.py --group stocks --csv-dir DIR
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
from research_batch import orders, run
from research_batch2 import load as load_min
from research_zoo2 import HEDGE_COST, STK_COST, panel, run_w
from research_zoo3 import F_cl, lq, mat
from research_zoo4 import signals

ROOT = Path(__file__).parent
MORE40 = ("MDY RSP VTI IJR IWB IWD IWF IWN IWO XLP XLB XLU XLRE XLC IBB KBE XHB XRT ITB IYR IGV XOP OIH "
          "GDXJ XME TAN ICLN JETS VNQ VWO FXI EWJ EWZ EWG EWU HYG LQD SLV USO TQQQ").split()
SEATS = ["QQQ", "SPY", "XLK", "SMH", "TSLA"]
WINDOWS = [10, 15, 20, 30, 45, 60, 90]
THRESH = [0.50, 0.52, 0.55, 0.58, 0.60]
STOCK_FAMS = ["205 IBS 0.2", "206 IBS 0.3", "207 RSI(2)", "208 Bollinger reversion", "209 three down closes",
              "211 turn of the month", "213 shock reversal"]


def f_day(X, d, m, r):
    v = mat(X, "clday", lambda: ((((X.C - X.L) / (X.H - X.L).replace(0, np.nan)).fillna(0.5) * X.V).cumsum(axis=1)
                                 / X.V.cumsum(axis=1).replace(0, np.nan)).fillna(0.5)).at[d, m]
    return v > 0.5 if r > 0 else v < 0.5


def g_more(csv, part):
    res, refs = {}, {}
    for s in MORE40[part * 5:(part + 1) * 5]:
        try:
            X = load_min(s, csv)
        except Exception as e:
            print(f"{s}: no minute data ({type(e).__name__}: {str(e)[:80]})", flush=True)
            continue
        base = {d: lq(X, d, filts=()) for d in X.days}
        refs[f"LIVE {s} (reference)"] = (run(X, base, 0.0), run(X, base, X.harsh), orders(base))
        for name, f in ((f"216 {s} + pressure", F_cl(30)), (f"216 {s} + 60-min pressure", F_cl(60)), (f"216 {s} + pressure since the open", f_day)):
            pos = {d: lq(X, d, filts=(f,)) for d in X.days}
            res[name] = (run(X, pos, 0.0), run(X, pos, X.harsh), orders(pos))
        print(f"{s} done", flush=True)
    return res, refs


def g_surface(csv, s):
    X = load_min(s, csv)
    base = {d: lq(X, d, filts=()) for d in X.days}
    refs = {f"LIVE {s} (reference)": (run(X, base, 0.0), run(X, base, X.harsh), orders(base))}
    res = {}
    for w in WINDOWS:
        for t in THRESH:
            pos = {d: lq(X, d, filts=(F_cl(w, t),)) for d in X.days}
            res[f"217 {s} pressure {w} min above {t:.2f}"] = (run(X, pos, 0.0), run(X, pos, X.harsh), orders(pos))
        print(f"{s} window {w} done", flush=True)
    return res, refs


def g_stocks(csv):
    from research_earnings import POOL
    pool = POOL if not csv else sorted(p.stem for p in Path(csv).glob("S*.csv") if p.stem != "SPY")
    P = panel(list(pool) + ["SPY"], csv)
    C = P["close"]
    C = C[C.index >= pd.Timestamp("2016-01-01").date()]
    P = {k: v.reindex(C.index) for k, v in P.items()}
    have = [s for s in pool if s in C and C[s].notna().sum() >= 1000][:100]
    sig = signals(P, C)
    res = {}
    for fam in STOCK_FAMS:
        fn, kind = sig[fam]
        for s in have:
            w = pd.DataFrame({s: fn(s).fillna(0.0)})
            res[f"218 {fam[4:]} {s}"] = (run_w(w, C, STK_COST[0]), run_w(w, C, STK_COST[1]), float(w.diff().abs().sum(axis=1).mean()))
        print(f"{fam} done on {len(have)} stocks", flush=True)
    allp = [s for s in pool if s in C and C[s].notna().sum() >= 500]
    for fam in ("205 IBS 0.2", "208 Bollinger reversion", "209 three down closes", "211 turn of the month", "213 shock reversal"):
        fn, _ = sig[fam]
        w = pd.DataFrame({s: fn(s).fillna(0.0) for s in allp})
        w = w.div(w.sum(axis=1).clip(lower=1), axis=0)
        spy = pd.DataFrame({"SPY": -w.sum(axis=1)})
        tot = lambda sb, hb: run_w(w, C, sb) + run_w(spy, C, hb)
        res[f"218 {fam[4:]} portfolio of all pool stocks, hedged"] = (tot(STK_COST[0], HEDGE_COST[0]), tot(STK_COST[1], HEDGE_COST[1]),
                                                                       float(w.diff().abs().sum(axis=1).mean()))
    return res, {}


GROUPS = {"stocks": g_stocks}
GROUPS.update({f"surface_{s}": (lambda s_: lambda c: g_surface(c, s_))(s) for s in SEATS})
GROUPS.update({f"more_{k}": (lambda k_: lambda c: g_more(c, k_))(k) for k in range(8)})


def breadth_vs_ref(res, refs):
    L = ["", "## Against each fund's plain live rule", "", "| Variant | Funds | Beats LIVE before May 2024 | Beats LIVE since | Both |", "|---|---|---|---|---|"]
    stats = {}
    for name, (real, _, _) in list(refs.items()) + list(res.items()):
        a, u = R.split(real.dropna())
        stats[name] = (R.stats(a).get("sharpe", np.nan), R.stats(u).get("sharpe", np.nan))
    kinds = {}
    for name in res:
        sym, kind = name.split(" ", 2)[1], name.split(" ", 2)[2]
        kinds.setdefault(kind, []).append((sym, stats[name]))
    for kind, items in kinds.items():
        ok = [(sym, st) for sym, st in items if f"LIVE {sym} (reference)" in stats]
        bo = sum(st[0] > stats[f"LIVE {sym} (reference)"][0] for sym, st in ok)
        bn = sum(st[1] > stats[f"LIVE {sym} (reference)"][1] for sym, st in ok)
        bb = sum(st[0] > stats[f"LIVE {sym} (reference)"][0] and st[1] > stats[f"LIVE {sym} (reference)"][1] for sym, st in ok)
        L.append(f"| {kind} | {len(ok)} | {bo} | {bn} | {bb} |")
    return L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--group", required=True, choices=list(GROUPS))
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/zoo5_offline") if args.csv_dir else ROOT / "results"
    res, refs = GROUPS[args.group](args.csv_dir)
    cols = {}
    L = [f"# Zoo 5, {args.group}: {len(res)} tests", "", f"Rules fixed before the run (top of research_zoo5.py). Split at {R.UNSEEN_FROM}.", "",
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
    if args.group.startswith("more_"):
        L += breadth_vs_ref(res, refs)
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(cols).sort_index().to_csv(out / f"zoo5_{args.group}_daily_returns.csv")
    (out / f"zoo5_{args.group}_summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[-8:]))


if __name__ == "__main__":
    main()
