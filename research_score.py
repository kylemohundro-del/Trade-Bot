"""
One luck bar for every study.

  python research_score.py <study> <daily_returns.csv> [--only TEXT] [--harsh TEXT]   # each column = one trial
        --only "(+2 bp)" --harsh "(+5 bp)": trials are the columns named "... (+2 bp)"; the same strategy at
        harsh costs is the column with "(+5 bp)" in its place
  python research_score.py <study> <options_trades.csv> --trades         # options studies (trade lists)
  python research_score.py <study> results/zoo_variants.csv --table      # a table that already has the Sharpes
  python research_score.py --standings                                   # where every recorded trial stands

Why: the more strategies we test, the better the best one looks by luck alone. So every trial ever run is
recorded in results/trials.csv, and the bar a new strategy must clear is computed from all of them:

  luck bar   = how strong the luckiest of N no-edge trials would be expected to look on the pick half
               (expected maximum of N t-statistics; Bailey & Lopez de Prado 2014, "The Deflated Sharpe Ratio")
  survives   = deflated Sharpe ratio on the pick half above 0.95 (the odds its true Sharpe beats the luck bar)
  passes     = survives, and Sharpe >= 1.0 on the unseen half (May 2024 on), and still above 0 there at
               harsh costs when the study supplies them (--harsh)

Each trial is judged by its own t-statistic (Sharpe x sqrt(years), corrected for skew and fat tails), so
a 2-year options history needs a higher Sharpe than an 8-year shares history. The spread of a no-edge
Sharpe is taken from theory (1 / sqrt(years)), not from the spread of our own trials: strategies that lose
to costs have very negative Sharpes, and counting those as "noise" would push the bar out of reach.

The script records the study's trials (replacing an earlier run of the same study), recomputes the bar,
and writes results/<study>_score.md.

Two rules added 2026-12-06, after one day's batches took the registry from 468 to 5,000 trials:

  trials_at   Each trial is judged against the number of trials on record WHEN IT WAS SCORED ("all trials so
              far"), and keeps that verdict. Before this, every verdict was recomputed against the latest
              total, so 4,500 later tests of QQQ-rule tweaks had quietly turned the original QQQ rule itself
              (tested first, from a published paper) into "luck-level". A NEW strategy still faces the full
              count. Rows recorded before this rule are back-filled in study-number order.
  copy_of     A trial whose daily returns move with a live seat's own backtest (correlation 0.7 or more) is a
              variant of that seat, not a new strategy. It would clear the luck bar just by being a copy, so
              its verdict reads "variant of the QQQ seat": judge it against that seat's baseline in the study's
              own summary. Only a plain PASS earns a probe seat.
"""
from __future__ import annotations

import argparse
import math
import re
from datetime import date
from pathlib import Path
from statistics import NormalDist

import numpy as np
import pandas as pd

import research_common as R

ROOT = Path(__file__).parent
OUT = ROOT / "results"
REGISTRY = OUT / "trials.csv"
COLS = ["study", "variant", "pick_sharpe", "unseen_sharpe", "pick_days", "unseen_days", "skew", "kurt", "recorded",
        "unseen_harsh", "trials_at", "copy_of"]
# The live seats' own backtests (file in results/, column). A trial that moves with one of them is a variant of it.
LIVE_REFS = {
    "QQQ seat": [("batch_s71_daily_returns.csv", "close location agrees (real)"),
                 ("qqq_exits_daily_returns.csv", "B: exit on a VWAP cross (real)")],
    "SPY seat": [("exits_spy_daily_returns.csv", "B: exit on a VWAP cross (real)")],
    "XLK seat": [("exits_xlk_daily_returns.csv", "B: exit on a VWAP cross (real)")],
    "SMH seat": [("exits_smh_daily_returns.csv", "B: exit on a VWAP cross (real)")],
    "TSLA seat": [("exits_tsla_daily_returns.csv", "B: exit on a VWAP cross (real)")],
}
COPY_CORR = 0.7
SEAT_ORIGINS = ("study1-etfs", "study9-megacaps")     # where the seats' own rules were first tested: never "copies"
# Variants by construction whose scored file is no longer in results/ under the same column names
KNOWN_VARIANTS = {"study23-qqq-tune": "QQQ seat"}
N01 = NormalDist()
GAMMA = 0.5772156649


def ann(x: float) -> float:
    return x * math.sqrt(252)


def trial_row(study: str, name: str, r: pd.Series, split=None) -> dict | None:
    r = pd.Series(r).dropna()
    idx = pd.Index(r.index)
    cut = R.UNSEEN_FROM if split is None else split
    a, b = r[idx < cut], r[idx >= cut]
    if len(a) < 120 or a.std() == 0:
        return None
    z = (a - a.mean()) / a.std(ddof=1)
    return {"study": study, "variant": name, "pick_sharpe": ann(a.mean() / a.std(ddof=1)),
            "unseen_sharpe": ann(b.mean() / b.std(ddof=1)) if len(b) > 20 and b.std() > 0 else np.nan,
            "pick_days": len(a), "unseen_days": len(b), "skew": float((z ** 3).mean()), "kurt": float((z ** 4).mean()),
            "recorded": date.today().isoformat()}


def load_registry() -> pd.DataFrame:
    reg = pd.read_csv(REGISTRY).reindex(columns=COLS) if REGISTRY.exists() else pd.DataFrame(columns=COLS)
    reg["copy_of"] = reg["copy_of"].astype(object).where(reg["copy_of"].notna(), "")
    return reg


def study_number(study: str) -> int:
    m = re.match(r"study(\d+)", str(study))
    return int(m.group(1)) if m else 10 ** 6


def fill_trials_at(reg: pd.DataFrame) -> pd.DataFrame:
    """Rows without trials_at (recorded before 2026-12-06): the number of trials in studies numbered up to
    and including theirs. Study numbers were handed out in the order the studies were registered."""
    reg = reg.copy()
    if reg["trials_at"].notna().all():
        return reg
    num = reg["study"].map(study_number)
    upto = num.map(num.value_counts().sort_index().cumsum())
    reg["trials_at"] = reg["trials_at"].where(reg["trials_at"].notna(), upto)
    return reg


_REFS = None


def live_refs() -> dict:
    global _REFS
    if _REFS is None:
        _REFS = {}
        for seat, sources in LIVE_REFS.items():
            for f, col in sources:
                if (OUT / f).exists():
                    d = pd.read_csv(OUT / f, index_col=0, parse_dates=True)
                    if col in d.columns:
                        x = d[col].dropna()
                        x.index = pd.Index(x.index.date)
                        _REFS.setdefault(seat, []).append(x)
    return _REFS


def copy_of(study: str, r: pd.Series) -> str:
    """Name of the live seat this trial's daily returns move with (correlation >= COPY_CORR), or ""."""
    if str(study).startswith(SEAT_ORIGINS):
        return ""
    r = pd.Series(r).dropna()
    r.index = pd.Index(r.index)
    best, name = COPY_CORR, ""
    for seat, refs in live_refs().items():
        for x in refs:
            j = r.index.intersection(x.index)
            if len(j) < 250 or r[j].std() == 0:
                continue
            c = float(np.corrcoef(r[j].values, x[j].values)[0, 1])
            if c >= best:
                best, name = c, seat
    return name


def luck_z(n: int) -> float:
    """Expected t-statistic of the best of n trials that have no edge at all."""
    if n < 3:
        return 0.0
    return (1 - GAMMA) * N01.inv_cdf(1 - 1 / n) + GAMMA * N01.inv_cdf(1 - 1 / (n * math.e))


def luck_bar(reg: pd.DataFrame, days: int = 2090) -> tuple[float, int]:
    """(annualized Sharpe the luckiest of N no-edge trials would show over `days` of history, N)."""
    n = int(reg["pick_sharpe"].notna().sum())
    return luck_z(n) * math.sqrt(252 / days), n


def t_stat(row) -> float:
    sr = row["pick_sharpe"] / math.sqrt(252)
    den = 1 - row["skew"] * sr + (row["kurt"] - 1) / 4 * sr ** 2
    return sr * math.sqrt(max(row["pick_days"] - 1, 1)) / math.sqrt(den) if den > 0 else 0.0


def deflated(row, z0: float) -> float:
    return N01.cdf(t_stat(row) - z0)


def verdict(row) -> str:
    if row["dsr"] <= 0.95:
        return "luck-level"
    if not (row["unseen_sharpe"] >= 1.0):
        return "beat the luck bar, failed unseen"
    if row.get("unseen_harsh") <= 0:      # NaN (not supplied) compares False and does not block
        return "passed, but loses at harsh costs"
    if isinstance(row.get("copy_of"), str) and row.get("copy_of"):
        return f"variant of the {row['copy_of']}"     # clears the bar by being a copy: judge it against its baseline
    return "PASS"


def from_trades(path: Path, study: str) -> list[dict]:
    """Options trade lists: one trial per variant at Alpaca costs, 5% of bankroll risked per trade. When the list
    also has Schwab-cost rows (added 2026-12-06, Studies 224-243), they are the harsh test of the unseen half."""
    allt = pd.read_csv(path)
    tr = allt[allt["cost"] == "alpaca"]
    harsh = allt[allt["cost"] == "schwab"]
    days = sorted(pd.to_datetime(pd.read_csv(OUT / "basket_daily_returns.csv", usecols=[0]).iloc[:, 0]).dt.date)
    first, last = pd.to_datetime(tr["date"]).dt.date.min(), pd.to_datetime(tr["date"]).dt.date.max()
    days = [d for d in days if first <= d <= last]
    split = days[len(days) // 2]
    rows = []
    for key, g in tr.groupby("key"):
        daily = g.groupby(pd.to_datetime(g["date"]).dt.date)["r"].sum() * 0.05
        row = trial_row(study, key, daily.reindex(days, fill_value=0.0), split)
        if row:
            h = harsh[harsh["key"] == key]
            if len(h):
                dh = (h.groupby(pd.to_datetime(h["date"]).dt.date)["r"].sum() * 0.05).reindex(days, fill_value=0.0)
                u = dh[pd.Index(dh.index) >= split]
                row["unseen_harsh"] = ann(u.mean() / u.std(ddof=1)) if len(u) > 20 and u.std() > 0 else np.nan
            rows.append(row)
    return rows


def from_table(path: Path, study: str) -> list[dict]:
    t = pd.read_csv(path)
    return [{"study": study, "variant": f"{r.family} | {r.variant}", "pick_sharpe": r.pick_sharpe,
             "unseen_sharpe": r.test_sharpe, "pick_days": 2090, "unseen_days": 650, "skew": 0.0, "kurt": 3.0,
             "recorded": date.today().isoformat()} for r in t.itertuples() if pd.notna(r.pick_sharpe)]


def scored(reg: pd.DataFrame) -> tuple[pd.DataFrame, float, int]:
    """Each trial against the trials on record when it was scored (trials_at); the bar and n returned are
    today's, the ones a NEW strategy faces."""
    bar, n = luck_bar(reg)
    out = fill_trials_at(reg)
    out["dsr"] = [deflated(r, luck_z(int(r["trials_at"]))) for _, r in out.iterrows()]
    out["verdict"] = [verdict(r) for _, r in out.iterrows()]
    return out, bar, n


def table(df: pd.DataFrame) -> list[str]:
    harsh = df["unseen_harsh"].notna().any()
    L = ["| Trial | Sharpe, pick half | Luck-adjusted score | Sharpe, unseen half | " + ("Unseen at harsh costs | " if harsh else "") + "Verdict |",
         "|---|---|---|---|---|" + ("---|" if harsh else "")]
    for r in df.sort_values("dsr", ascending=False).itertuples():
        h = (f"{r.unseen_harsh:.2f} | " if pd.notna(r.unseen_harsh) else "n/a | ") if harsh else ""
        L.append(f"| {r.variant} | {r.pick_sharpe:.2f} | {r.dsr:.2f} | {r.unseen_sharpe:.2f} | {h}{r.verdict} |")
    return L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("study", nargs="?")
    ap.add_argument("csv", nargs="?")
    ap.add_argument("--only", help="keep columns whose name contains this text")
    ap.add_argument("--harsh", help="text that replaces --only in the name of each trial's harsh-cost column")
    ap.add_argument("--trades", action="store_true")
    ap.add_argument("--table", action="store_true")
    ap.add_argument("--standings", action="store_true")
    ap.add_argument("--no-save", action="store_true", help="score without recording (for offline tests)")
    ap.add_argument("--retag", action="store_true",
                    help="back-fill trials_at and copy_of for rows recorded before those columns existed")
    args = ap.parse_args()

    reg = load_registry()
    if args.retag:
        reg = fill_trials_at(reg)
        s, _, _ = scored(reg)
        index, cache, tagged, unknown = {}, {}, 0, 0
        for f in sorted(OUT.glob("*daily_returns*.csv")):
            for c in pd.read_csv(f, nrows=0).columns[1:]:
                index.setdefault(c, []).append(f)
        for study, seat in KNOWN_VARIANTS.items():
            reg.loc[(reg["study"] == study) & (reg["copy_of"] == ""), "copy_of"] = seat
        for i, r in s[(s["dsr"] > 0.95) & (s["copy_of"] == "")].iterrows():
            if r["study"] in KNOWN_VARIANTS:
                continue
            found = False
            for f in index.get(r["variant"], []):
                if f not in cache:
                    d = pd.read_csv(f, index_col=0, parse_dates=True)
                    d.index = pd.Index(d.index.date)
                    cache[f] = d
                x = cache[f][r["variant"]].dropna()
                a = x[pd.Index(x.index) < R.UNSEEN_FROM]
                if len(a) > 2 and a.std() > 0 and abs(ann(a.mean() / a.std(ddof=1)) - r["pick_sharpe"]) < 1e-6:
                    reg.loc[i, "copy_of"] = copy_of(r["study"], x)       # the series this row was scored from
                    tagged += bool(reg.loc[i, "copy_of"])
                    found = True
                    break
            unknown += not found
            if not found:
                print(f"  no return series found for {r['study']}: {r['variant']}")
        reg.to_csv(REGISTRY, index=False)
        print(f"trials_at filled for {len(reg)} rows; {tagged} rows tagged as variants of a live seat; "
              f"{unknown} rows above the bar had no return series to check")
        return
    if args.standings:
        s, bar, n = scored(reg)
        print(f"{n} trials on record. A NEW strategy must beat a Sharpe near {bar:.2f} over 8 years of pick data "
              f"({luck_z(n) * math.sqrt(252 / 505):.2f} over 2 years). Each row below was judged against the trials "
              "on record when it was scored.\n")
        own = s[(s["copy_of"] == "") & (s["dsr"] > 0.5)]
        print("## Strategies in their own right (only a plain PASS earns a probe seat)\n")
        print("\n".join(table(own.assign(variant=lambda d: d["study"] + ": " + d["variant"]))))
        var = s[s["verdict"].str.startswith("variant")]
        print(f"\n## Variants of live seats that clear the bar as copies: {len(var)} "
              "(judge each against its seat's baseline in the study's own summary)\n")
        print(var.groupby(["copy_of", "study"]).size().rename("trials").reset_index().to_string(index=False))
        return
    if not (args.study and args.csv):
        ap.error("need a study name and a file (or --standings)")

    path = Path(args.csv)
    if args.trades:
        rows = from_trades(path, args.study)
    elif args.table:
        rows = from_table(path, args.study)
    else:
        d = pd.read_csv(path, index_col=0, parse_dates=True)
        d.index = pd.Index(d.index.date)
        cols = [c for c in d.columns if not args.only or args.only in c]
        rows = [x for x in (trial_row(args.study, c, d[c]) for c in cols) if x]
        for x in rows:
            x["copy_of"] = copy_of(args.study, d[x["variant"]])
        if args.harsh and args.only:
            for x in rows:
                h = x["variant"].replace(args.only, args.harsh)
                u = R.split(d[h].dropna())[1] if h in d.columns else pd.Series(dtype=float)
                x["unseen_harsh"] = ann(u.mean() / u.std(ddof=1)) if len(u) > 20 and u.std() > 0 else np.nan
    if not rows:
        raise SystemExit("no usable trials in that file")
    reg = fill_trials_at(reg)                       # older rows keep the count they were scored against
    new = pd.DataFrame(rows).reindex(columns=COLS)
    new["copy_of"] = new["copy_of"].astype(object).where(new["copy_of"].notna(), "")
    reg = pd.concat([reg[reg["study"] != args.study], new], ignore_index=True)
    reg.loc[reg["study"] == args.study, "trials_at"] = int(reg["pick_sharpe"].notna().sum())
    s, bar, n = scored(reg)
    mine = s[s["study"] == args.study]
    L = [f"# Luck-adjusted score: {args.study}", "",
         f"{n} trials on record across all studies. The luckiest of {n} strategies with no edge at all would be "
         f"expected to show a Sharpe near {bar:.2f} over 8 years of pick data (more for shorter histories). A trial "
         "survives only if its luck-adjusted score (deflated Sharpe ratio) is above 0.95, and passes only if it "
         "then holds a Sharpe of 1.0 on the unseen half. A trial that moves with a live seat's own backtest is "
         "marked as a variant of that seat: compare it with the seat's baseline, not with the luck bar.", "",
         f"Survived the luck bar: {int((mine['dsr'] > 0.95).sum())} of {len(mine)}. "
         f"Passed: {int((mine['verdict'] == 'PASS').sum())}.", ""] + table(mine)
    print("\n".join(L))
    if not args.no_save:
        OUT.mkdir(exist_ok=True)
        reg.to_csv(REGISTRY, index=False)
        (OUT / f"{args.study}_score.md").write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
