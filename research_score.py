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
"""
from __future__ import annotations

import argparse
import math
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
        "unseen_harsh"]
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
    return pd.read_csv(REGISTRY).reindex(columns=COLS) if REGISTRY.exists() else pd.DataFrame(columns=COLS)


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
    return "PASS"


def from_trades(path: Path, study: str) -> list[dict]:
    """Options trade lists: one trial per variant at Alpaca costs, 5% of bankroll risked per trade."""
    tr = pd.read_csv(path)
    tr = tr[tr["cost"] == "alpaca"]
    days = sorted(pd.to_datetime(pd.read_csv(OUT / "basket_daily_returns.csv", usecols=[0]).iloc[:, 0]).dt.date)
    first, last = pd.to_datetime(tr["date"]).dt.date.min(), pd.to_datetime(tr["date"]).dt.date.max()
    days = [d for d in days if first <= d <= last]
    split = days[len(days) // 2]
    rows = []
    for key, g in tr.groupby("key"):
        daily = g.groupby(pd.to_datetime(g["date"]).dt.date)["r"].sum() * 0.05
        row = trial_row(study, key, daily.reindex(days, fill_value=0.0), split)
        if row:
            rows.append(row)
    return rows


def from_table(path: Path, study: str) -> list[dict]:
    t = pd.read_csv(path)
    return [{"study": study, "variant": f"{r.family} | {r.variant}", "pick_sharpe": r.pick_sharpe,
             "unseen_sharpe": r.test_sharpe, "pick_days": 2090, "unseen_days": 650, "skew": 0.0, "kurt": 3.0,
             "recorded": date.today().isoformat()} for r in t.itertuples() if pd.notna(r.pick_sharpe)]


def scored(reg: pd.DataFrame) -> tuple[pd.DataFrame, float, int]:
    bar, n = luck_bar(reg)
    z0 = luck_z(n)
    out = reg.copy()
    out["dsr"] = [deflated(r, z0) for _, r in out.iterrows()]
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
    args = ap.parse_args()

    reg = load_registry()
    if args.standings:
        s, bar, n = scored(reg)
        print(f"{n} trials on record. Luck bar: the best no-edge trial would show a Sharpe near {bar:.2f} over 8 years "
              f"of pick data ({luck_z(n) * math.sqrt(252 / 505):.2f} over 2 years).\n")
        print("\n".join(table(s[s["dsr"] > 0.5].assign(variant=lambda d: d["study"] + ": " + d["variant"]))))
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
        if args.harsh and args.only:
            for x in rows:
                h = x["variant"].replace(args.only, args.harsh)
                u = R.split(d[h].dropna())[1] if h in d.columns else pd.Series(dtype=float)
                x["unseen_harsh"] = ann(u.mean() / u.std(ddof=1)) if len(u) > 20 and u.std() > 0 else np.nan
    if not rows:
        raise SystemExit("no usable trials in that file")
    reg = pd.concat([reg[reg["study"] != args.study], pd.DataFrame(rows).reindex(columns=COLS)], ignore_index=True)
    s, bar, n = scored(reg)
    mine = s[s["study"] == args.study]
    L = [f"# Luck-adjusted score: {args.study}", "",
         f"{n} trials on record across all studies. The luckiest of {n} strategies with no edge at all would be "
         f"expected to show a Sharpe near {bar:.2f} over 8 years of pick data (more for shorter histories). A trial "
         "survives only if its luck-adjusted score (deflated Sharpe ratio) is above 0.95, and passes only if it "
         "then holds a Sharpe of 1.0 on the unseen half.", "",
         f"Survived the luck bar: {int((mine['dsr'] > 0.95).sum())} of {len(mine)}. "
         f"Passed: {int((mine['verdict'] == 'PASS').sum())}.", ""] + table(mine)
    print("\n".join(L))
    if not args.no_save:
        OUT.mkdir(exist_ok=True)
        reg.to_csv(REGISTRY, index=False)
        (OUT / f"{args.study}_score.md").write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
