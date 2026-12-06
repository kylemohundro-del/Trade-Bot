"""
Studies 205 to 216, "zoo 4": 1,000 tests Kyle asked for on Dec 6, 2026 ("1000 more tests / studies of your
choosing"), built as a BREADTH check: an effect that is real should work on most funds of its kind, while
a fluke shows up on a few. Every rule below was written on 2026-12-06 before any of them ran; each variant
is one trial (1,000). Costs and splits as research_zoo2.py (daily ETFs 2 bp per side realistic, 5 bp
harsh; intraday as research_batch.py). Nothing changes the bot before the February review.

DAILY GRID: 9 effects x 100 funds (group daily_grid, 900 trials)
205 IBS below 0.2: hold to the next close            206 IBS below 0.3
207 RSI(2) below 10 above the 200-day, out above 70 or after 5 days
208 Bollinger reversion: below the 20-day mean - 2 std, out above the mean
209 Three down closes in a row: hold to the next close (Connors)
210 Overnight hold: buy the close, sell the next open
211 Turn of the month: last trading day to the third of the next month
212 200-day trend: hold while above the 200-day average
213 Shock reversal: buy the close of a shock day (range over twice its 14-day average) that closed in the
    lower half of its range; sell the next close
Funds (100): FUNDS below.

PORTFOLIOS a February seat would trade (group portfolios, 20 trials), each fund's signal at 1/N weight
214 IBS below 0.2 on TECH, USBROAD, SECTORS, INTL, EQUITY (5); RSI(2) on the same five (5); overnight on
    USBROAD and EQUITY (2); turn of the month on EQUITY and BONDS (2); Bollinger on USBROAD and SECTORS (2);
    three down closes on USBROAD and EQUITY (2); shock reversal on EQUITY and TECH (2)

INTRADAY BREADTH of the shock skip and the pressure filter (groups intraday_a .. intraday_d, 80 trials)
215 On 20 funds, the live rule (LIVE: half-hour decisions 10:00-15:30, minute VWAP exit, flat 15:55) with
    the shock skip (Study 129); with the pressure filter (Study 71); with both; and hourly decisions with
    the shock skip (no minute exit). LIVE itself is shown as each fund's reference, not a trial.
    INTRA: SPY QQQ IWM DIA XLK XLF XLE XLV SMH SOXX GLD TLT EEM EFA XBI KRE GDX ARKK XLY XLI

  python research_zoo4.py --group daily_grid     # daily_grid portfolios intraday_a intraday_b intraday_c intraday_d
  python research_zoo4.py --group daily_grid --csv-dir DIR
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
from research_batch import orders, run
from research_batch2 import load as load_min
from research_zoo2 import ETF_COST, panel, run_on, run_w, sig_boll, sig_ibs, sig_rsi2, sig_tom
from research_zoo3 import lq, shock

ROOT = Path(__file__).parent
USBROAD = "SPY QQQ IWM DIA MDY RSP VTI IJR IWB IWD IWF IWN IWO".split()
SECTORS = "XLK XLF XLE XLV XLY XLP XLI XLB XLU XLRE XLC".split()
INDUSTRY = "SMH SOXX IBB XBI KRE KBE XHB XRT ITB IYR IGV XOP OIH GDX GDXJ XME TAN ICLN JETS ARKK VNQ".split()
INTL = "EFA EEM VWO FXI EWJ EWZ EWG EWU EWC EWA EWY EWT INDA EWW EZU EWH EWS EWP EWI".split()
BONDS = "TLT IEF SHY LQD HYG TIP AGG EMB MUB BND".split()
COMMOD = "GLD SLV USO UNG DBA DBC CPER".split()
FX = "UUP FXE FXY FXB".split()
VOL = "VXX SVXY".split()
LEVER = "TQQQ SQQQ SPXL UPRO TNA SOXL".split()
FACTOR = "MTUM QUAL USMV VLUE SIZE IUSG IUSV".split()
FUNDS = USBROAD + SECTORS + INDUSTRY + INTL + BONDS + COMMOD + FX + VOL + LEVER + FACTOR
TECH = "QQQ SMH XLK SOXX IGV".split()
EQUITY = USBROAD + SECTORS + INDUSTRY + INTL + FACTOR
INTRA = "SPY QQQ IWM DIA XLK XLF XLE XLV SMH SOXX GLD TLT EEM EFA XBI KRE GDX ARKK XLY XLI".split()


def signals(P, C):
    O, H, L = P["open"], P["high"], P["low"]
    rng = (H - L) / O
    shock_day = rng > 2 * rng.rolling(14).mean().shift(1)
    lower = (C - L) / (H - L).replace(0, np.nan) < 0.5
    ibs = (C - L) / (H - L).replace(0, np.nan)
    return {
        "205 IBS 0.2": (lambda s: sig_ibs(P, s), "close"),
        "206 IBS 0.3": (lambda s: (ibs[s] < 0.3).astype(float), "close"),
        "207 RSI(2)": (lambda s: sig_rsi2(P, s), "close"),
        "208 Bollinger reversion": (lambda s: sig_boll(P, s), "close"),
        "209 three down closes": (lambda s: ((C[s] < C[s].shift(1)) & (C[s].shift(1) < C[s].shift(2)) & (C[s].shift(2) < C[s].shift(3))).astype(float), "close"),
        "210 overnight": (lambda s: C[s].notna().astype(float), "overnight"),
        "211 turn of the month": (lambda s: sig_tom(P, s), "close"),
        "212 200-day trend": (lambda s: (C[s] > C[s].rolling(200).mean()).astype(float), "close"),
        "213 shock reversal": (lambda s: (shock_day[s] & lower[s]).astype(float), "close"),
    }


def load_daily(csv, names):
    P = panel(names, csv)
    C = P["close"]
    C = C[C.index >= pd.Timestamp("2016-01-01").date()]
    return {k: v.reindex(C.index) for k, v in P.items()}, C


def g_daily_grid(csv):
    P, C = load_daily(csv, FUNDS)
    res = {}
    for fam, (fn, kind) in signals(P, C).items():
        for s in FUNDS:
            if s not in C or C[s].notna().sum() < 500:
                print(f"{s}: too little history, skipped", flush=True)
                continue
            w = pd.DataFrame({s: fn(s).fillna(0.0)})
            f = (lambda b: run_on(w, C, P["open"], b)) if kind == "overnight" else (lambda b: run_w(w, C, b))
            res[f"{fam} {s}"] = (f(ETF_COST[0]), f(ETF_COST[1]), float(w.diff().abs().sum(axis=1).mean()))
        print(f"{fam} done", flush=True)
    return res


def g_portfolios(csv):
    P, C = load_daily(csv, sorted(set(FUNDS)))
    sig = signals(P, C)
    groups = {"TECH": TECH, "USBROAD": USBROAD, "SECTORS": SECTORS, "INTL": INTL, "EQUITY": EQUITY, "BONDS": BONDS}
    plan = [("205 IBS 0.2", g) for g in ("TECH", "USBROAD", "SECTORS", "INTL", "EQUITY")] + \
           [("207 RSI(2)", g) for g in ("TECH", "USBROAD", "SECTORS", "INTL", "EQUITY")] + \
           [("210 overnight", g) for g in ("USBROAD", "EQUITY")] + [("211 turn of the month", g) for g in ("EQUITY", "BONDS")] + \
           [("208 Bollinger reversion", g) for g in ("USBROAD", "SECTORS")] + [("209 three down closes", g) for g in ("USBROAD", "EQUITY")] + \
           [("213 shock reversal", g) for g in ("EQUITY", "TECH")]
    res = {}
    for fam, g in plan:
        fn, kind = sig[fam]
        mem = [s for s in groups[g] if s in C and C[s].notna().sum() >= 500]
        w = pd.DataFrame({s: fn(s).fillna(0.0) / len(mem) for s in mem})
        f = (lambda b: run_on(w, C, P["open"], b)) if kind == "overnight" else (lambda b: run_w(w, C, b))
        res[f"214 {fam[4:]} portfolio {g}"] = (f(ETF_COST[0]), f(ETF_COST[1]), float(w.diff().abs().sum(axis=1).mean()))
    return res


def g_intraday(csv, part):
    syms = INTRA[part * 5:(part + 1) * 5]
    res, refs = {}, {}
    for s in syms:
        try:
            X = load_min(s, csv)
        except Exception as e:
            print(f"{s}: no minute data ({type(e).__name__}: {str(e)[:80]})", flush=True)
            continue
        base = {d: lq(X, d, filts=()) for d in X.days}
        refs[f"LIVE {s} (reference)"] = (run(X, base, 0.0), run(X, base, X.harsh), orders(base))
        for name, kw in ((f"215 {s} + shock skip", dict(filts=(), skip=shock(2.0))), (f"215 {s} + pressure", dict()),
                         (f"215 {s} + pressure + shock skip", dict(skip=shock(2.0))),
                         (f"215 {s} hourly + shock skip", dict(filts=(), step=60, vwap_exit=False, skip=shock(2.0)))):
            pos = {d: lq(X, d, **kw) for d in X.days}
            res[name] = (run(X, pos, 0.0), run(X, pos, X.harsh), orders(pos))
        print(f"{s} done", flush=True)
    return res, refs


GROUPS = {"daily_grid": g_daily_grid, "portfolios": g_portfolios,
          "intraday_a": lambda c: g_intraday(c, 0), "intraday_b": lambda c: g_intraday(c, 1),
          "intraday_c": lambda c: g_intraday(c, 2), "intraday_d": lambda c: g_intraday(c, 3)}


def breadth(res):
    rows = []
    for name, (real, _, _) in res.items():
        fam = name.rsplit(" ", 1)[0]
        a, u = R.split(real.dropna())
        rows.append((fam, R.stats(a).get("sharpe", np.nan), R.stats(u).get("sharpe", np.nan)))
    df = pd.DataFrame(rows, columns=["fam", "pick", "since"])
    L = ["", "## Breadth: how many funds each effect works on", "",
         "| Effect | Funds | Positive in both halves | Median Sharpe before May 2024 | Median since |", "|---|---|---|---|---|"]
    for fam, g in df.groupby("fam"):
        both = ((g["pick"] > 0) & (g["since"] > 0)).mean()
        L.append(f"| {fam} | {len(g)} | {both:.0%} | {g['pick'].median():.2f} | {g['since'].median():.2f} |")
    return L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--group", required=True, choices=list(GROUPS))
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/zoo4_offline") if args.csv_dir else ROOT / "results"
    got = GROUPS[args.group](args.csv_dir)
    res, refs = got if isinstance(got, tuple) else (got, {})
    cols = {}
    L = [f"# Zoo 4, {args.group}: {len(res)} tests", "", f"Rules fixed before the run (top of research_zoo4.py). Split at {R.UNSEEN_FROM}.", "",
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
    if args.group == "daily_grid":
        L += breadth(res)
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(cols).sort_index().to_csv(out / f"zoo4_{args.group}_daily_returns.csv")
    (out / f"zoo4_{args.group}_summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[-15:]))


if __name__ == "__main__":
    main()
