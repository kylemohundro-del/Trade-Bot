"""
Study 137: insiders buying their own company's stock (Lakonishok and Lee 2001; Cohen, Malloy and Pomorski
2012). Executives and directors must report every trade on SEC Form 4 within two business days. Open-market
purchases (code P) are rare in large companies and are made with the insider's own money.

Data: the SEC's quarterly "Insider Transactions Data Sets" (every Form 3/4/5, free, 2006 on).

Rules (written 2026-12-06, before the first run).
  Universe  the same as Studies 134-135: each January, the 100 most traded stocks of the prior year from
            research_earnings.POOL.
  Event     on a filing date, the company's officers and directors together filed open-market purchases
            (transaction code P, shares acquired) worth at least $100,000.
  Trade     buy at the close of the trading day AFTER the filing date (filings can arrive after the close),
            hedged with an equal dollar amount of SPY; repeat events while a position is open are ignored.
  A  hold 20 trading days          B  hold 60 trading days                                     (2 trials)
  Book and costs as Studies 134-135 (equal weight across open positions; 5 + 1 bp per side realistic,
  10 + 2 bp harsh). Pick half before 2024-05-01.

  python research_insiders.py                    # on GitHub; writes results/insiders_*
  python research_insiders.py --csv-dir DIR      # offline: DIR/<SYM>.csv daily and DIR/insiders.csv
                                                 # (symbol, filed, value); writes to /tmp
"""
from __future__ import annotations

import argparse
import io
import time
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
from research_earnings import COSTS, POOL, UA, book, load_daily, members

ROOT = Path(__file__).parent
CACHE = ROOT / "data" / "insiders"
URL = "https://www.sec.gov/files/structureddata/data/insider-transactions-data-sets/{y}q{q}_form345.zip"
MIN_VALUE = 100_000


def quarter_purchases(y: int, q: int) -> pd.DataFrame:
    import requests
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / f"{y}q{q}.parquet"
    if path.exists():
        return pd.read_parquet(path)
    for k in range(4):
        r = requests.get(URL.format(y=y, q=q), headers=UA, timeout=120)
        if r.status_code == 200:
            break
        time.sleep(3 + 5 * k)
    if r.status_code != 200:
        print(f"{y}q{q}: HTTP {r.status_code}", flush=True)
        return pd.DataFrame(columns=["symbol", "filed", "value"])
    time.sleep(0.2)
    z = zipfile.ZipFile(io.BytesIO(r.content))
    rd = lambda name: pd.read_csv(z.open(next(n for n in z.namelist() if n.upper().endswith(name))), sep="\t", dtype=str,
                                  on_bad_lines="skip", low_memory=False)
    sub = rd("SUBMISSION.TSV")[["ACCESSION_NUMBER", "FILING_DATE", "ISSUERTRADINGSYMBOL", "DOCUMENT_TYPE"]]
    own = rd("REPORTINGOWNER.TSV")[["ACCESSION_NUMBER", "RPTOWNER_RELATIONSHIP"]]
    tr = rd("NONDERIV_TRANS.TSV")[["ACCESSION_NUMBER", "TRANS_CODE", "TRANS_SHARES", "TRANS_PRICEPERSHARE", "TRANS_ACQUIRED_DISP_CD"]]
    tr = tr[(tr["TRANS_CODE"] == "P") & (tr["TRANS_ACQUIRED_DISP_CD"] == "A")]
    tr["value"] = pd.to_numeric(tr["TRANS_SHARES"], errors="coerce") * pd.to_numeric(tr["TRANS_PRICEPERSHARE"], errors="coerce")
    rel = own.groupby("ACCESSION_NUMBER")["RPTOWNER_RELATIONSHIP"].apply(lambda s: " ".join(s.dropna().astype(str)).lower())
    insider = rel[rel.str.contains("officer|director")].index
    tr = tr[tr["ACCESSION_NUMBER"].isin(insider)]
    m = tr.merge(sub[sub["DOCUMENT_TYPE"].isin(["4", "4/A"])], on="ACCESSION_NUMBER")
    m["filed"] = pd.to_datetime(m["FILING_DATE"], format="mixed", errors="coerce").dt.date
    m["symbol"] = m["ISSUERTRADINGSYMBOL"].str.upper().str.strip().str.replace("-", ".", regex=False)
    out = m.groupby(["symbol", "filed"], as_index=False)["value"].sum()
    out.to_parquet(path)
    print(f"{y}q{q}: {len(out)} insider purchase days", flush=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/insiders_offline") if args.csv_dir else ROOT / "results"
    pool = POOL if not args.csv_dir else sorted(p.stem for p in Path(args.csv_dir).glob("*.csv") if p.stem not in ("SPY", "events", "insiders"))
    px, dollar = load_daily(pool, args.csv_dir)
    px = px[px.index >= pd.Timestamp("2016-01-01").date()]
    mem = members(dollar)
    if args.csv_dir:
        ins = pd.read_csv(Path(args.csv_dir) / "insiders.csv")
        ins["filed"] = pd.to_datetime(ins["filed"]).dt.date
    elif (ROOT / "data_sec" / "insider_purchases.csv").exists():
        ins = pd.read_csv(ROOT / "data_sec" / "insider_purchases.csv")       # pulled on Kyle's Mac (pull_sec.py)
        ins["filed"] = pd.to_datetime(ins["filed"]).dt.date
    else:
        now = pd.Timestamp.now()
        qs = [(y, q) for y in range(2016, now.year + 1) for q in range(1, 5) if pd.Timestamp(y, 3 * q, 1) < now - pd.Timedelta(days=45)]
        ins = pd.concat([quarter_purchases(y, q) for y, q in qs], ignore_index=True)
    ins = ins[ins["symbol"].isin(px.columns) & (ins["value"] >= MIN_VALUE)]
    days = list(px.index)
    arr = np.array(days, dtype="datetime64[D]")
    ev = sorted({(s, int(np.searchsorted(arr, np.datetime64(f), side="right"))) for s, f in zip(ins["symbol"], ins["filed"])}, key=lambda x: x[1])
    per_year = pd.Series([days[i].year for _, i in ev if i < len(days)]).value_counts().sort_index().to_dict()
    print("insider purchase events by year:", per_year, flush=True)
    cols, L = {}, ["# Study 137: insiders buying their own stock", "",
                   f"Open-market purchases by officers and directors of at least ${MIN_VALUE:,} on one filing date (SEC Form 4 data sets), "
                   f"universe as Studies 134-135; {len(ev)} events, per year {per_year}. Bought at the close the day after filing, hedged "
                   f"with SPY. Costs 5 + 1 bp per side (realistic), 10 + 2 bp (harsh). Split at {R.UNSEEN_FROM}.", "",
                   "| Version | Trades | Sharpe before May 2024 | Sharpe since | Since, harsh | Avg excess per trade |", "|---|---|---|---|---|---|"]
    ret = px.pct_change(fill_method=None)
    exv = ret.sub(ret["SPY"], axis=0)
    for name, hold in (("A: hold 20 days", 20), ("B: hold 60 days", 60)):
        trades, busy = [], {}
        for sym, i in ev:
            if i >= len(days) or i < busy.get(sym, -1) or sym not in mem.get(days[i].year, set()):
                continue
            trades.append((sym, 1, i, i + hold))
            busy[sym] = i + hold
        for tag, c in COSTS.items():
            cols[f"{name} ({tag})"] = book(px, trades, c)
        a, u = R.split(cols[f"{name} (real)"])
        h = R.split(cols[f"{name} (harsh)"])[1]
        per = [(1 + exv[s].iloc[x + 1:y + 1]).prod() - 1 for s, _, x, y in trades if y < len(px)]
        L.append(f"| {name} | {len(trades)} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {np.nanmean(per) if per else np.nan:+.2%} |")
    out.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(cols)
    df.index = pd.Index(df.index)
    df.to_csv(out / "insiders_daily_returns.csv")
    (out / "insiders_summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
