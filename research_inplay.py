"""
Study 41: the bot's momentum rule on "stocks in play". On days when a large stock trades far more than
usual early in the session (news, earnings, upgrades), its price tends to trend for the rest of the day
(Zarattini, Barbon and Aziz 2024 build their opening-range study on the same idea). Study 4 tested an
opening-range breakout on such stocks and failed on costs; this tests the bot's own rule instead.

Rules (written 2026-12-05, before the first run):
  Universe  each January, the 50 most traded stocks of the prior year (as Studies 14 and 24).
  In play   at 10:00, the stock's volume since the open is more than M times its average volume to
            10:00 over the previous 14 trading days.
  Trade     on in-play days only, the live momentum rule on that stock (noise band + VWAP, decisions
            10:00 to 15:30, flat 15:55, volatility-sized up to 4x), equal money in each in-play stock.
  A  M = 3       B  M = 2                                                                (2 trials)
  Costs     $0.0045 a share plus 2 bp per side realistic, 5 bp harsh.

  python research_inplay.py                      # on GitHub; writes results/inplay_*
  python research_inplay.py --csv-dir DIR        # offline: DIR/<SYMBOL>.csv minute bars; writes to /tmp
"""
from __future__ import annotations

import argparse
import time
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
import signals
import strategy as S
from backtest import run_shares
from research_liquid import POOL
from research_qqq_ablate import volume_matrix
from research_reversal import FIRST_YEAR, members_by_year

ROOT = Path(__file__).parent
MULTS = {"A: volume 3x normal by 10:00": 3.0, "B: volume 2x normal by 10:00": 2.0}
COSTS = {"2 bp": 2.0, "5 bp": 5.0}
TIME_BUDGET_MIN = 280


def minute_bars(sym: str, csv_dir: str | None) -> pd.DataFrame:
    if csv_dir:
        b = pd.read_csv(Path(csv_dir) / f"{sym}.csv", index_col="timestamp")
        b.index = pd.to_datetime(b.index, utc=True).tz_convert("America/New_York")
        return b
    from data import load_history
    return load_history(sym, FIRST_YEAR - 1)


def daily_dollar(b: pd.DataFrame) -> pd.Series:
    g = b.groupby((b.index + pd.Timedelta(minutes=1)).date)
    return (g["close"].last() * g["volume"].sum())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    t0 = time.time()
    out = Path("/tmp/inplay_offline") if args.csv_dir else ROOT / "results"
    pool = sorted(p.stem for p in Path(args.csv_dir).glob("*.csv")) if args.csv_dir else POOL
    rets = {name: {c: {} for c in COSTS} for name in MULTS}
    inplay_days = {name: {} for name in MULTS}
    notes, all_days = [], set()
    # Membership from daily bars (cheap); minute bars are then loaded one stock at a time to save memory.
    if args.csv_dir:
        dollar = pd.DataFrame({s: daily_dollar(minute_bars(s, args.csv_dir)) for s in pool})
    else:
        from research_reversal import load as load_daily
        _, dollar = load_daily(pool, None)
    members = members_by_year(dollar)
    wanted = {s for names in members.values() for s in names}
    for sym in sorted(wanted):
        if (time.time() - t0) / 60 > TIME_BUDGET_MIN:
            notes.append(f"{sym}: not run (out of time)")
            continue
        try:
            b = minute_bars(sym, args.csv_dir)
        except Exception as e:
            notes.append(f"{sym}: skipped ({type(e).__name__})")
            continue
        if b.empty:
            continue
        all_days |= {d for d in (b.index + pd.Timedelta(minutes=1)).date if d.year >= FIRST_YEAR}
        factor = b.attrs.get("split_factors")
        sig, _, _ = signals.simulate(b, 1.0, S.FLAT_MINUTE)
        cv = volume_matrix(b)
        del b
        ratio = (cv[30] / cv[30].rolling(14, min_periods=14).mean().shift(1))
        years = {y for y, names in members.items() if sym in names}
        for name, m in MULTS.items():
            days = {d for d, x in ratio.items() if np.isfinite(x) and x > m and d.year in years}
            s_ = sig.copy()
            s_.loc[~s_["date"].isin(days) & (s_["m"] < s_["m"].max()), "target"] = 0
            s_["pos_before"] = s_.groupby("date")["target"].shift(1).fillna(0).astype(int)
            for c, bp in COSTS.items():
                r = run_shares(s_, share_factor=factor, slip_bps=bp)["ret"]
                r.index = pd.Index(r.index)
                rets[name][c][sym] = r[r.index.isin(days)]
            inplay_days[name][sym] = days
        print(f"{sym}: in play on {len(inplay_days[list(MULTS)[0]][sym])} days at 3x ({time.time() - t0:.0f}s)", flush=True)
    cols = {}
    for name in MULTS:
        for c in COSTS:
            df = pd.DataFrame(rets[name][c])
            port = df.mean(axis=1, skipna=True)           # equal money across the stocks in play that day
            cols[f"{name} ({c})"] = port
    df = pd.DataFrame(cols).sort_index()
    df = df[[d.year >= FIRST_YEAR for d in df.index]]
    df = df.reindex(sorted(all_days)).fillna(0.0)
    L = ["# Study 41: momentum on stocks in play", ""]
    if notes:
        L += ["Left out: " + "; ".join(notes), ""]
    L += ["Each January: the 50 most traded stocks of the prior year. A stock is in play when its volume by 10:00 is M times "
          "its normal volume to 10:00; that day it trades the live momentum rule. Equal money across stocks in play. "
          f"Costs: $0.0045/share plus 2 bp (realistic) or 5 bp (harsh) per side. Split at {R.UNSEEN_FROM}. Sharpe is over all "
          "days (days with nothing in play count as zero). Rules fixed before the run (top of research_inplay.py).", "",
          "| Trial | Sharpe before May 2024 (2 bp) | Sharpe since (2 bp) | Since at 5 bp | Days with a stock in play |", "|---|---|---|---|---|"]
    for name in MULTS:
        r = df[f"{name} (2 bp)"]
        a, u = R.split(r)
        h = R.split(df[f"{name} (5 bp)"])[1]
        L.append(f"| {name} | {R.stats(a).get('sharpe', np.nan):.2f} | {R.stats(u).get('sharpe', np.nan):.2f} | "
                 f"{R.stats(h).get('sharpe', np.nan):.2f} | {(r != 0).mean():.0%} |")
    out.mkdir(parents=True, exist_ok=True)
    (out / "inplay_summary.md").write_text("\n".join(L) + "\n")
    df.to_csv(out / "inplay_daily_returns.csv")
    print("\n".join(L))
    print(f"{(time.time() - t0) / 60:.1f} min")


if __name__ == "__main__":
    main()
