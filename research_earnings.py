"""
Studies 134 and 135: earnings, with real announcement dates (Study 16 waited on a free calendar; Study 24
had to guess events from price and volume and failed).

Dates come from the SEC's own records: every US company files an 8-K with Item 2.02 ("Results of
Operations") when it releases earnings, and EDGAR stamps the minute it was accepted. Free and complete
back to 2001. Accepted before 9:30 ET = the market reacts that day; after 16:00 = the next trading day.

Universe: each January, the 100 most traded stocks of the prior year (dollar volume) from a pool of about
170 large US stocks. Caveat: the pool is today's list, so it leans toward survivors; long-short and
market-hedged designs below are less exposed to that than long-only.

Rules (written 2026-12-06, before the first run). Every position is hedged with an equal dollar amount of
SPY, so only the stock's move relative to the market counts. Book = equal weight across open positions,
flat when none. Costs per buy or sell: 5 bp on the stock + 1 bp on the SPY hedge (realistic), 10 + 2 bp
(harsh). Split-adjusted daily closes. Pick half before 2024-05-01.

Study 134, post-earnings drift (Bernard and Thomas 1989; Brandt, Kishore, Santa-Clara, Venkatachalam
2008 "earnings announcement return"). EAR = the stock's return minus SPY's over the reaction (close
before the reaction day to the close of the day after it). At that close, long if EAR is in the top 20%
of all EARs in the previous 250 trading days (at least 50 of them), short if in the bottom 20%.
  A  hold 20 trading days          B  hold 60 trading days                                  (2 trials)
Study 135, earnings announcement premium (Frazzini and Lamont 2007; Barber, De George, Lehavy, Trueman
2013): stocks tend to rise into scheduled announcements. Expected date = the reaction day of the same
quarter a year earlier, moved one year on (nearest trading day). Skip if the company already reported in
the 40 trading days before entry.
  A  long from the close 5 days before the expected date to the close of the day after it
  B  long from the close 10 days before to the close the day before (avoids the announcement itself) (2)

  python research_earnings.py                    # on GitHub; writes results/earnings_*
  python research_earnings.py --csv-dir DIR      # offline: DIR/<SYM>.csv daily (date, close, volume, adj_close)
                                                 # and DIR/events.csv (symbol, accepted ET); writes to /tmp
  then: python research_score.py study134-135-earnings results/earnings_daily_returns.csv --only "(real)" --harsh "(harsh)"
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R

ROOT = Path(__file__).parent
CACHE = ROOT / "data" / "edgar"
UA = {"User-Agent": "Trade-Bot research kylemohundro-del@users.noreply.github.com", "Accept-Encoding": "gzip, deflate"}
FIRST_YEAR = 2016
UNIVERSE_N = 100
COSTS = {"real": (5.0, 1.0), "harsh": (10.0, 2.0)}
POOL = ("AAPL MSFT AMZN GOOGL META NVDA TSLA NFLX AMD AVGO INTC CSCO MU QCOM ORCL CRM ADBE PYPL XYZ SHOP UBER SNAP "
        "ROKU ZM PLTR COIN HOOD SMCI MSTR SNOW ABNB RBLX BAC JPM C WFC GS MS V MA BRK.B XOM CVX BA GE CAT JNJ PFE MRK "
        "UNH GILD ABBV LLY MRNA AMGN BMY DIS HD WMT COST NKE SBUX MCD CMG PG KO T VZ CMCSA RIVN LCID "
        "ACN AIG AMT AXP BK BKNG BLK CHTR CL COF COP CVS DE DHR DUK EMR F FDX GD GM HON IBM INTU ISRG KHC LIN LMT "
        "LOW MDLZ MDT MET MMM MO NEE NOW PEP PM RTX SCHW SO SPG TGT TMO TMUS TXN UNP UPS USB AMAT LRCX KLAC ADI "
        "MRVL PANW CRWD DDOG ZS NET TEAM WDAY ADSK EA TTWO EBAY ETSY DASH LYFT PINS TWLO DOCU OKTA MDB ANET FTNT "
        "ON MCHP NXPI SLB OXY HAL DVN MPC VLO PSX EOG FCX NEM CCL RCL DAL UAL AAL LUV MAR HLT ELV CI HUM REGN "
        "VRTX BIIB ZTS SYK BSX ABT TJX ROST DG DLTR KR WBA LULU").split()


# ---------------------------------------------------------------- earnings dates from EDGAR

def _get(url):
    import requests
    for k in range(5):
        r = requests.get(url, headers=UA, timeout=30)
        if r.status_code == 200:
            time.sleep(0.15)                       # SEC asks for at most 10 requests a second
            return r.json()
        time.sleep(2 + 3 * k)
    r.raise_for_status()


def earnings_times(symbols) -> pd.DataFrame:
    """symbol, accepted (ET): every 8-K with Item 2.02 since 2015."""
    CACHE.mkdir(parents=True, exist_ok=True)
    tick = {v["ticker"].upper().replace("-", "."): int(v["cik_str"]) for v in _get("https://www.sec.gov/files/company_tickers.json").values()}
    rows = []
    for sym in symbols:
        cik = tick.get(sym)
        if cik is None:
            print(f"{sym}: no CIK at the SEC", flush=True)
            continue
        path = CACHE / f"{cik}.json"
        if path.exists() and time.time() - path.stat().st_mtime < 5 * 86400:
            acc = json.loads(path.read_text())
        else:
            sub = _get(f"https://data.sec.gov/submissions/CIK{cik:010d}.json")
            pages = [sub["filings"]["recent"]] + [_get(f"https://data.sec.gov/submissions/{f['name']}") for f in sub["filings"].get("files", [])]
            acc = []
            for p in pages:
                for form, items, t in zip(p.get("form", []), p.get("items", []), p.get("acceptanceDateTime", [])):
                    if form == "8-K" and "2.02" in str(items) and t >= "2015":
                        acc.append(t)
            path.write_text(json.dumps(sorted(set(acc))))
        rows += [(sym, a) for a in acc]
    ev = pd.DataFrame(rows, columns=["symbol", "accepted"])
    ev["accepted"] = pd.to_datetime(ev["accepted"], utc=True).dt.tz_convert("America/New_York")
    return ev


def reaction_days(ev: pd.DataFrame, days: pd.Index) -> pd.DataFrame:
    """Day the market first trades on the news; repeat filings within 10 trading days count once."""
    arr = np.array(days, dtype="datetime64[D]")
    out = []
    for sym, g in ev.sort_values("accepted").groupby("symbol"):
        last = -999
        for t in g["accepted"]:
            d = np.datetime64(t.date())
            before_open = (t.hour, t.minute) < (9, 30)
            after_close = t.hour >= 16
            i = int(np.searchsorted(arr, d, side="left" if not after_close else "right"))
            if not before_open and not after_close:
                i = int(np.searchsorted(arr, d, side="left"))      # during the session: that day
            if i >= len(arr) or i - last < 10:
                continue
            last = i
            out.append((sym, i))
    return pd.DataFrame(out, columns=["symbol", "i"])


# ---------------------------------------------------------------- prices and universe

def load_daily(symbols, csv_dir):
    px, dollar = {}, {}
    for sym in list(symbols) + ["SPY"]:
        try:
            if csv_dir:
                d = pd.read_csv(Path(csv_dir) / f"{sym}.csv", index_col=0, parse_dates=True)
                d.index = pd.Index(d.index.date)
            else:
                from data import daily_bars
                for k in range(8):                   # Alpaca's rate limit: wait and retry, never drop a stock for it
                    try:
                        d = daily_bars(sym, FIRST_YEAR - 1)
                        break
                    except Exception as e:
                        if "too many requests" not in str(e).lower() or k == 7:
                            raise
                        time.sleep(15 + 10 * k)
        except Exception as e:
            print(f"{sym}: no prices ({type(e).__name__}: {str(e)[:80]})", flush=True)
            continue
        if d.empty:
            continue
        px[sym] = d["adj_close"]
        dollar[sym] = d["close"] * d["volume"]
    return pd.DataFrame(px).sort_index(), pd.DataFrame(dollar).sort_index()


def members(dollar: pd.DataFrame) -> dict[int, set]:
    yr = pd.Index([d.year for d in dollar.index])
    cnt = dollar.notna().groupby(yr).sum()
    tot = dollar.drop(columns=["SPY"], errors="ignore").groupby(yr).sum().where(cnt.drop(columns=["SPY"], errors="ignore") >= 120)
    return {y + 1: set(tot.loc[y].dropna().sort_values(ascending=False).index[:UNIVERSE_N]) for y in tot.index}


# ---------------------------------------------------------------- book

def book(px: pd.DataFrame, trades: list[tuple], costs: tuple) -> pd.Series:
    """trades: (symbol, side, entry index, exit index); each earns side x (stock - SPY) from the day after
    entry through the exit day. Each open position is 1/N of the book that day; its buy is charged on its
    first day in the book and its sale on its last."""
    ret = px.pct_change(fill_method=None)
    exv = ret.sub(ret["SPY"], axis=0).values
    n_days = len(px)
    pnl, cnt = np.zeros(n_days), np.zeros(n_days)
    col = {sym: k for k, sym in enumerate(px.columns)}
    per_side = (costs[0] + costs[1]) / 1e4
    for sym, side, a, b in trades:
        if b >= n_days or sym not in col or b <= a:
            continue
        r = np.nan_to_num(exv[a + 1:b + 1, col[sym]])
        pnl[a + 1:b + 1] += side * r
        pnl[a + 1] -= per_side
        pnl[b] -= per_side
        cnt[a + 1:b + 1] += 1
    return pd.Series(np.where(cnt > 0, pnl / np.maximum(cnt, 1), 0.0), index=px.index)


def drift_trades(px, rx, mem, hold):
    days = list(px.index)
    ret = px.pct_change(fill_method=None)
    exv = ret.sub(ret["SPY"], axis=0)
    ears = []
    for r in rx.itertuples():
        i = r.i
        if i < 1 or i + 1 >= len(days) or r.symbol not in px.columns:
            continue
        e = (1 + exv[r.symbol].iloc[i]) * (1 + exv[r.symbol].iloc[i + 1]) - 1
        if np.isfinite(e):
            ears.append((i + 1, r.symbol, e))
    ears.sort()
    hist, trades = [], []
    for j, sym, e in ears:
        past = [x for (k, x) in hist if j - 250 <= k < j]
        hist.append((j, e))
        if len(past) < 50 or sym not in mem.get(days[j].year, set()):
            continue
        lo, hi = np.percentile(past, [20, 80])
        side = 1 if e >= hi else -1 if e <= lo else 0
        if side:
            trades.append((sym, side, j, j + hold))
    return trades


def premium_trades(px, rx, mem, before, after):
    days = list(px.index)
    arr = np.array(days, dtype="datetime64[D]")
    by_sym = {s: sorted(g["i"].tolist()) for s, g in rx.groupby("symbol")}
    trades = []
    for sym, idx in by_sym.items():
        for i in idx:
            exp_day = np.datetime64((pd.Timestamp(days[i]) + pd.DateOffset(years=1)).date())
            k = int(np.searchsorted(arr, exp_day, side="left"))
            a, b = k - before, k + after
            if a < 1 or b >= len(days) or sym not in mem.get(days[a].year, set()):
                continue
            if any(a - 40 <= x <= a for x in idx):      # already reported this quarter (known at entry)
                continue
            trades.append((sym, 1, a, b))
    return trades


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/earnings_offline") if args.csv_dir else ROOT / "results"
    pool = POOL if not args.csv_dir else sorted(p.stem for p in Path(args.csv_dir).glob("*.csv") if p.stem not in ("SPY", "events"))
    px, dollar = load_daily(pool, args.csv_dir)
    px = px[px.index >= pd.Timestamp(f"{FIRST_YEAR}-01-01").date()]
    mem = members(dollar)
    if args.csv_dir:
        ev = pd.read_csv(Path(args.csv_dir) / "events.csv")
        ev["accepted"] = pd.to_datetime(ev["accepted"]).dt.tz_localize("America/New_York")
    elif (ROOT / "data_sec" / "earnings_events.csv").exists():
        # pulled from the SEC on Kyle's Mac (pull_sec.py): the SEC refuses GitHub's servers
        ev = pd.read_csv(ROOT / "data_sec" / "earnings_events.csv")
        ev["accepted"] = pd.to_datetime(ev["accepted_utc"], utc=True).dt.tz_convert("America/New_York")
    else:
        ev = earnings_times([s for s in px.columns if s != "SPY"])
    rx = reaction_days(ev, px.index)
    per_year = rx.assign(y=[px.index[i].year for i in rx["i"]]).groupby("y").size()
    print("earnings events by year:", per_year.to_dict(), flush=True)
    variants = {
        "134 A: drift, hold 20 days": drift_trades(px, rx, mem, 20),
        "134 B: drift, hold 60 days": drift_trades(px, rx, mem, 60),
        "135 A: premium, 5 days before to the day after": premium_trades(px, rx, mem, 5, 1),
        "135 B: premium, 10 days before to the day before": premium_trades(px, rx, mem, 10, -1),
    }
    cols, L = {}, ["# Studies 134 and 135: earnings drift and the earnings announcement premium", "",
                   f"Announcement times from SEC 8-K Item 2.02 filings ({len(rx)} reactions, {len(set(rx['symbol']))} companies; "
                   f"per year {per_year.to_dict()}). Universe: each year's 100 most traded of a {len(pool)}-stock pool. Every position "
                   "hedged with SPY. Costs per side 5 + 1 bp (realistic), 10 + 2 bp (harsh). Rules fixed before the run "
                   f"(top of research_earnings.py). Split at {R.UNSEEN_FROM}.", "",
                   "| Version | Trades | Sharpe before May 2024 | Sharpe since | Since, harsh | Avg excess per trade |", "|---|---|---|---|---|---|"]
    ret = px.pct_change(fill_method=None)
    exv = ret.sub(ret["SPY"], axis=0)
    for name, tr in variants.items():
        for tag, c in COSTS.items():
            cols[f"{name} ({tag})"] = book(px, tr, c)
        a, u = R.split(cols[f"{name} (real)"])
        h = R.split(cols[f"{name} (harsh)"])[1]
        per = [s * ((1 + exv[sym].iloc[x + 1:y + 1]).prod() - 1) for sym, s, x, y in tr if y < len(px)]
        L.append(f"| {name} | {len(tr)} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {np.nanmean(per):+.2%} |")
    out.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(cols)
    df.index = pd.Index(df.index)
    df.to_csv(out / "earnings_daily_returns.csv")
    (out / "earnings_summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
