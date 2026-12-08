"""
Study 247: the TSLA VWAP band rule at real fills. Written 2026-12-07, before its first run.
Kyle asked for five new studies on Dec 7. A realism check of a rule already on record: no new trials, no orders,
nothing in the bot changed.

Why. Row 6 of the February review: the one new strategy that passed both bars (Study 178: Sharpe 1.63 before May
2024, 1.30 since, 0.45 since at 3 bp of extra cost a side; "thin after costs"). It can trade on any minute, about
3.2 trades a day, so every order is a minute-level order: the bot sends those about 17 seconds after the bar and
they fill about 20 seconds after it (Dec 7 order records). The backtest fills at the bar's close. Tonight's checks
showed TSLA's real fills leave the backtest's where prices move fast (the 15:55 close-out: 2.6 bp worse over seven
years, 4 to 12 bp since 2024). A rule that is thin after 3 bp needs its real cost measured before February.

What it measures. Every buy and sell of the rule on record (shadow.band_sig, band width 1.0, a $5,000 seat) on the
unseen half (2024-05-01 on) and on the last 250 trading days of the pick half, newest first (one night's data
limit decides how far back). For each order, from trade-by-trade prices:
  the backtest's fill   the last regular on-exchange trade at the bar's close
  delay                 the last trade 20 seconds later (3 seconds for the 15:55 close-out)
  real fill             the worst print of the two seconds after that: the highest for a buy, the lowest for a
                        sell (the delay, plus what crossing the spread costs)
  cost = direction x (price / the backtest's fill - 1), +1 for a buy and -1 for a sell

Reading, fixed before the run.
  1. The script must first reproduce the three Sharpes on record from minute bars (within 0.02). If it does not,
     nothing else is read.
  2. Cost of an order in bp by kind (entry, VWAP exit, 15:55 close-out): delay alone, and real fill, with two
     standard errors, each trading day as one observation.
  3. The rule at the bot's size on the days covered: Sharpe and dollars per 40 days at the backtest's fills and
     with every order at its real fill, for the unseen half and for the pick-half days. The backtest's own $0.0045
     a share is charged in both. An order that cannot be priced keeps the backtest's price and is counted.
No pass or fail of its own: the numbers go to row 6 of results/february_review.md.

  python research_bandfill.py --rate 20     # on GitHub after 4:16 PM: results/band_fill_check.md, band_fill_orders.csv
  python research_bandfill.py --offline     # self-test on made-up prices; writes to /tmp only
  python research_bandfill.py --rerender    # the report again from the saved files
"""
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
import research_tickdelay as TD
import research_ticks as RT
import shadow as SH
import strategy as S

ROOT = Path(__file__).parent
ET = "America/New_York"
RULE = next(r for r in SH.RULES if r["id"] == "tsla_band")
SYM, K, MONEY, TRIAL = RULE["symbol"], RULE["k"], RULE["money"], tuple(RULE["trial"])
ON_RECORD = (1.63, 1.30, 0.45)                 # results/shadow_reference.md, the registered trial
PICK_DAYS = 250
DELAY, DELAY_CLOSE = 20.0, 3.0
KIND = {"decision entry": "entry", "decision exit": "VWAP exit", "minute exit": "VWAP exit", "close-out": "15:55 close-out"}
READ = ["p0", "d20", "hi20", "lo20", "d3", "hi3", "lo3", "n"]


def on_record(sig: pd.DataFrame, bars: pd.DataFrame) -> tuple:
    """The rule the way its study ran it (shadow.history): 1x volatility size, compounding; harsh adds 3 bp a side."""
    from backtest import run_shares
    f = bars.attrs.get("split_factors")
    real, harsh = run_shares(sig, share_factor=f)["ret"], run_shares(sig, share_factor=f, slip_bps=SH.HARSH_BP[SYM])["ret"]
    sh = lambda x: R.stats(x).get("sharpe", float("nan"))
    a, u = R.split(real)
    return sh(a), sh(u), sh(R.split(harsh)[1])


def orders_of(sig: pd.DataFrame, first_day) -> pd.DataFrame:
    """Every buy and sell from first_day on, one row per order, newest first."""
    F = TD.fills_of(sig[sig["date"] >= first_day], SYM, MONEY)
    F["kind"] = F["kind"].map(KIND)
    return F.sort_values(["date", "m"], ascending=[False, True]).reset_index(drop=True)


def read_moment(tape, day, m: int) -> dict:
    """The prices around one bar's close: the last trade at the close, 20 and 3 seconds later, and the highest and
    lowest print of the two seconds after each."""
    t0 = TD.bar_close_time(day, m)
    P = RT.Prints(tape.trades(SYM, t0 - pd.Timedelta(seconds=10), t0 + pd.Timedelta(seconds=DELAY + 2.5)))
    p0 = P.last(t0)
    if not p0 == p0:
        return {"none": True}
    a, b = t0 + pd.Timedelta(seconds=DELAY), t0 + pd.Timedelta(seconds=DELAY_CLOSE)
    return {"p0": p0, "d20": P.last(a), "hi20": P.worst(a, +1), "lo20": P.worst(a, -1), "d3": P.last(b), "hi3": P.worst(b, +1),
            "lo3": P.worst(b, -1), "n": len(P)}


def read_all(tape, F: pd.DataFrame, log=print) -> tuple:
    keys = list(dict.fromkeys((d, int(m)) for d, m in zip(F["date"], F["m"])))       # newest first, one per moment
    got = RT.run_all(keys, lambda k: read_moment(tape, k[0], k[1]), tape, log=log)
    rows = []
    for r in F.itertuples():
        g = got.get((r.date, int(r.m)))
        rows.append([g.get(c, np.nan) for c in READ] if g and "p0" in g else [np.nan] * len(READ))
    M = pd.concat([F, pd.DataFrame(rows, columns=READ, index=F.index)], axis=1)
    reached = {d for (d, _) in got}
    M["reached"] = [d in reached and (d, int(m)) in got for d, m in zip(M["date"], M["m"])]
    problems = sorted({g["error"] for g in got.values() if "error" in g})
    return M, problems, len(got) < len(keys), (min(reached) if reached else None)


def add_costs(M: pd.DataFrame) -> pd.DataFrame:
    """cost_delay / cost_real in bp and usd_delay / usd_real in dollars at the bot's size, for every priced order."""
    M = M.copy()
    close = M["kind"] == "15:55 close-out"
    buy = M["dir"] > 0
    later = M["d3"].where(close, M["d20"])
    worst = (M["hi3"].where(buy, M["lo3"])).where(close, M["hi20"].where(buy, M["lo20"]))
    M["cost_delay"] = M["dir"] * (later / M["p0"] - 1) * 1e4
    M["cost_real"] = M["dir"] * (worst / M["p0"] - 1) * 1e4
    money = M["shares"] * M["bar_close"]
    M["usd_delay"], M["usd_real"] = money * M["cost_delay"] / 1e4, money * M["cost_real"] / 1e4
    return M


def pm(x: pd.Series, dates) -> str:
    mu, se = TD.mean_se(x, dates)
    return "n/a" if mu != mu else f"{mu:+.2f} ± {2 * se:.2f}"


def sharpe(x: pd.Series) -> float:
    x = x.dropna()
    sd = float(x.std(ddof=1)) if len(x) > 20 else 0.0
    return float(x.mean() / sd * math.sqrt(252)) if sd > 1e-12 else float("nan")


def nf(v: float) -> str:
    return "n/a" if v != v else f"{v:.2f}"


def render(M: pd.DataFrame, daily: pd.Series, record: tuple, problems: list, cut_short: bool, oldest, first_day, requests: int = 0) -> list:
    M = add_costs(M)
    have = M[M["p0"].notna()]
    ok = all(abs(a - b) <= 0.02 for a, b in zip(record, ON_RECORD))
    # a run cut short may have priced only part of its oldest day: count the days after it
    covered = sorted(d for d in daily.index if (d > oldest if cut_short and oldest is not None else d >= first_day))
    day_cost = lambda col: have.groupby("date")[col].sum().reindex(covered, fill_value=0.0)
    base = daily.reindex(covered).fillna(0.0)
    books = {"at the bar's close (the backtest)": base, "20 seconds later, last trade (delay only)": base - day_cost("usd_delay"),
             "20 seconds later, worst print (a real order)": base - day_cost("usd_real")}
    unseen = pd.Index(covered) >= R.UNSEEN_FROM
    L = [f"# The {SYM} VWAP band rule at real fills (Study 247)", "",
         f"{covered[0]} to {covered[-1]} ({len(covered):,} trading days: {int((~unseen).sum()):,} before May 2024, {int(unseen.sum()):,} since), "
         f"a ${MONEY:,} seat at the bot's size. A realism check of the rule on record: no new trials, nothing in the bot changed.", "",
         "The rule buys when the price is above VWAP by more than a normal 30-minute move, sells short when below by as much, gets out the "
         "minute the price is back across VWAP, and is flat at 15:55. The backtest fills at the close of the bar. A real order from the bot "
         "fills about 20 seconds later (3 seconds for the 15:55 close-out). **Cost** is counted against us: above zero means the real "
         "order did worse than the backtest. 1 bp is 0.01%. ± is two standard errors, each trading day one observation.", ""]
    if cut_short:
        L += [f"**This run was cut short by its time limit: it reached back to {oldest}. Older days are missing.**", ""]
    L += ["## First: does this script reproduce the rule on record?", "",
          f"On record: {ON_RECORD[0]:.2f} before May 2024, {ON_RECORD[1]:.2f} since, {ON_RECORD[2]:.2f} since at 3 bp of extra cost a side. "
          f"Here, from minute bars: {nf(record[0])} / {nf(record[1])} / {nf(record[2])}. " + ("It matches." if ok else "**IT DOES NOT MATCH: read nothing below.**"), "",
          "## The rule at real fills", "",
          f"At the bot's size on the days covered. The backtest's own $0.0045 a share is charged in every row.", "",
          "| Orders filled | Sharpe, pick-half days | $ per 40 days, pick-half days | Sharpe since May 2024 | $ per 40 days since May 2024 |", "|---|---|---|---|---|"]
    for name, x in books.items():
        a, u = x[~unseen], x[unseen]
        L.append(f"| {name} | {nf(sharpe(a))} | {TD.usd(float(a.mean()) * 40) if len(a) else 'n/a'} | {nf(sharpe(u))} | {TD.usd(float(u.mean()) * 40) if len(u) else 'n/a'} |")
    L += ["", "## What an order costs", "",
          "| Kind of order | Orders | Delay only, bp | A real order, bp | A real order, $ an order | Share that cost money |", "|---|---|---|---|---|---|"]
    for kind in ("entry", "VWAP exit", "15:55 close-out", "all"):
        g = have if kind == "all" else have[have["kind"] == kind]
        if len(g) < 3:
            L.append(f"| {kind} | {len(g)} | n/a | n/a | n/a | n/a |")
            continue
        L.append(f"| {kind} | {len(g):,} | {pm(g['cost_delay'], g['date'])} | {pm(g['cost_real'], g['date'])} | {TD.usd(float(g['usd_real'].mean()))} | "
                 f"{(g['cost_real'] > 0).mean():.0%} |")
    L += ["", "\"Delay only\" is the last trade 20 seconds after the bar (3 for the close-out) against the last trade at the bar's close. "
          "\"A real order\" pays the worst print of the next two seconds, so it includes crossing the spread.", "",
          "By year, a real order, bp:", "", "| Year | Orders | Entry | VWAP exit | 15:55 close-out | All |", "|---|---|---|---|---|---|"]
    for y in sorted({str(d)[:4] for d in have["date"]}):
        g = have[have["date"].astype(str).str[:4] == y]
        cell = lambda k: (f"{g[g['kind'] == k]['cost_real'].mean():+.2f}" if (g["kind"] == k).any() else "none")
        L.append(f"| {y} | {len(g):,} | {cell('entry')} | {cell('VWAP exit')} | {cell('15:55 close-out')} | {g['cost_real'].mean():+.2f} |")
    per_day = len(M[M["date"].isin(covered)]) / max(len(covered), 1)
    L += ["", "## Checks", "",
          f"- Orders: {len(M):,} on the days asked for, {per_day:.1f} a day; priced {len(have):,}; the rest keep the backtest's price. "
          f"Middle number of prints in an order's 32 seconds: {int(have['n'].median()) if len(have) else 0:,}. Requests sent: {requests:,}.",
          f"- The price at the bar's close read from trades against the minute bar's close: median gap "
          f"{((have['p0'] / have['bar_close']).pipe(lambda r: (r / r.round(1).where(r.round(1) > 0, 1.0) - 1).abs() * 1e4)).median():.2f} bp." if len(have) else "- No orders priced.",
          f"- Problems: {len(problems)}" + ("" if not problems else " (" + "; ".join(problems[:4]) + ")")]
    return L


def save(M: pd.DataFrame, daily: pd.Series, L: list, out: Path, meta: dict):
    out.mkdir(parents=True, exist_ok=True)
    (out / "band_fill_check.md").write_text("\n".join(L) + "\n")
    m = M.copy()
    for k, v in meta.items():
        m[k] = v
    m.round(6).to_csv(out / "band_fill_orders.csv", index=False)
    daily.round(6).rename("backtest_usd").to_csv(out / "band_fill_backtest_daily.csv", index_label="date")


def run(bars: pd.DataFrame, tape, out: Path, log=print, pick_days: int = PICK_DAYS) -> pd.DataFrame:
    sig = SH.band_sig(bars, K)
    record = on_record(sig, bars)
    log(f"on record {ON_RECORD}, here {tuple(round(x, 2) if x == x else x for x in record)}")
    days = sorted(set(sig["date"]))
    pick = [d for d in days if d < R.UNSEEN_FROM]
    first_day = pick[-pick_days] if len(pick) >= pick_days else days[0]
    F = orders_of(sig, first_day)
    log(f"{len(F):,} orders from {first_day}, {F.drop_duplicates(['date', 'm']).shape[0]:,} moments to price")
    M, problems, cut_short, oldest = read_all(tape, F, log)
    daily = SH.seat_dollars(sig, MONEY)
    daily = daily[[d >= first_day for d in daily.index]]
    L = render(M, daily, record, problems, cut_short, oldest, first_day, getattr(tape, "requests", 0))
    save(M, daily, L, out, {"record": "/".join(f"{x:.4f}" for x in record), "cut_short": cut_short, "oldest": str(oldest),
                            "first_day": str(first_day), "requests": getattr(tape, "requests", 0)})
    log("\n".join(L))
    return M


def rerender(out: Path) -> int:
    M = pd.read_csv(out / "band_fill_orders.csv")
    M["date"] = pd.to_datetime(M["date"]).dt.date
    D = pd.read_csv(out / "band_fill_backtest_daily.csv", index_col="date")["backtest_usd"]
    D.index = pd.to_datetime(D.index).date
    as_day = lambda v: None if str(v) in ("None", "nan") else pd.Timestamp(str(v)).date()
    L = render(M, D, tuple(float(x) for x in str(M["record"].iloc[0]).split("/")), [], bool(M["cut_short"].iloc[0]), as_day(M["oldest"].iloc[0]),
               as_day(M["first_day"].iloc[0]), int(M["requests"].iloc[0]))
    (out / "band_fill_check.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


class MadeUpTape:
    """Offline: the price at the bar's close is the bar's close; half a second later it steps by step(day, m) bp
    and stays; 20.5 and 3.5 seconds after the close it prints at mid + spread/2 and mid - spread/2."""

    def __init__(self, bars: pd.DataFrame, step, spread: float = 0.0, stop_after: int | None = None):
        self.wide, self.step, self.spread, self.requests, self.stop_after = S.day_matrix(bars), step, spread, 0, stop_after

    def expired(self) -> bool:
        return self.stop_after is not None and self.requests >= self.stop_after

    def trades(self, sym, start, end):
        self.requests += 1
        t0 = start + pd.Timedelta(seconds=10)
        d, m = t0.date(), int((t0.hour * 60 + t0.minute) - (9 * 60 + 30))
        if d not in self.wide.index or m not in self.wide.columns or not np.isfinite(self.wide.at[d, m]):
            return pd.DataFrame(columns=TD.TICK_COLS)
        p0 = float(self.wide.at[d, m])
        p1 = p0 * (1 + self.step(d, m) / 1e4)
        rows = [(t0 - pd.Timedelta(seconds=1), p0, "Q", ["@"], "C"), (t0 + pd.Timedelta(milliseconds=500), p1, "Q", ["@"], "C"),
                (t0 + pd.Timedelta(seconds=1), p1 * 1.03, TD.OFF_EXCHANGE, ["@"], "C")]
        for s in (3.5, 20.5):
            for px in ({p1} if self.spread == 0 else {p1 + self.spread / 2, p1 - self.spread / 2}):
                rows.append((t0 + pd.Timedelta(seconds=s), px, "P", ["@", "I"], "C"))
        df = pd.DataFrame(rows, columns=TD.TICK_COLS)
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        return df


def selftest() -> int:
    fails = []

    def check(name, ok, detail=""):
        print(f"{'ok  ' if ok else 'FAIL'} {name}" + (f"  ({detail})" if detail and not ok else ""))
        if not ok:
            fails.append(name)

    quiet = lambda *a: None
    bars = SH.load_offline()[0][SYM]
    sig = SH.band_sig(bars, K)
    days = sorted(set(sig["date"]))
    F = orders_of(sig, days[0])
    trades = SH.seat_trades(sig, "x", SYM, MONEY)
    check("two orders for every trade of the rule on record", len(F) == 2 * len(trades) and len(trades) > 20, f"{len(F)} vs {2 * len(trades)}")
    check("orders are entries, VWAP exits and 15:55 close-outs, newest day first",
          set(F["kind"]) <= {"entry", "VWAP exit", "15:55 close-out"} and (F["kind"] == "entry").sum() == len(trades)
          and F["date"].iloc[0] == max(F["date"]) and ((F["kind"] == "15:55 close-out") == (F["m"] == S.FLAT_MINUTE)).all())
    daily = SH.seat_dollars(sig, MONEY)
    cash = -(F["dir"] * F["shares"] * F["bar_close"]).groupby(F["date"]).sum()
    fees = (F["shares"] * SH.PER_SHARE).groupby(F["date"]).sum()
    check("the orders' cash flow less $0.0045 a share is the backtest's dollars", np.allclose((cash - fees).reindex(daily.index, fill_value=0.0).values, daily.values, atol=0.01))

    # every order 2 bp against it after the bar, no spread
    side = {(r.date, int(r.m)): r.dir for r in F.itertuples()}
    flips = {k for k in side if int(((F["date"] == k[0]) & (F["m"] == k[1])).sum()) > 1}
    M, problems, cut, oldest = read_all(MadeUpTape(bars, lambda d, m: 2.0 * side.get((d, m), 0)), F, quiet)
    C = add_costs(M)
    plain = np.array([(d, int(m)) not in flips for d, m in zip(C["date"], C["m"])])
    check("a price that steps 2 bp against every order costs 2 bp, delay and real alike", not problems and not cut and plain.sum() > 10
          and np.allclose(C.loc[plain, "cost_delay"], 2.0, atol=1e-6) and np.allclose(C.loc[plain, "cost_real"], 2.0, atol=1e-6))
    check("in dollars: 2 bp of the money in the order", np.allclose(C.loc[plain, "usd_real"], (C["shares"] * C["bar_close"] * 2e-4)[plain]))
    # a 4-cent spread and no step: delay costs nothing, a real order pays half the spread
    M2 = add_costs(read_all(MadeUpTape(bars, lambda d, m: 0.0, spread=0.04), F, quiet)[0])
    half = 0.02 / M2["p0"] * 1e4
    check("a spread with no move: delay costs nothing, a real order pays half the spread",
          np.allclose(M2["cost_delay"].abs().where(M2["cost_delay"].abs() > half * 1.01, 0.0), 0.0) and np.allclose(M2["cost_real"], half, atol=1e-6),
          f"{M2['cost_real'].iloc[0]:.3f} vs {half.iloc[0]:.3f}")
    L = render(M, daily, (1.0, 1.0, 1.0), [], False, None, days[0], 7)
    text = "\n".join(L)
    covered = len(daily)
    base40, real40 = float(daily.mean()) * 40, float((daily - C.groupby("date")["usd_real"].sum().reindex(daily.index, fill_value=0.0)).mean()) * 40
    check("the report: real fills take the orders' cost off the backtest's dollars",
          f"| {TD.usd(base40)} |" in text and f"| {TD.usd(real40)} |" in text and real40 < base40, text[text.find("## The rule at real fills"):][:600])
    check("the report: says so when the rule on record is not reproduced; no long dash, no missing number",
          "IT DOES NOT MATCH" in text and chr(8212) not in text and "nan" not in text.lower())
    cutM, _, cut, oldest = read_all(MadeUpTape(bars, lambda d, m: 0.0, stop_after=40), F, quiet)
    check("a run cut short keeps the newest days and is flagged", cut and oldest is not None and oldest > days[0] and cutM["p0"].notna().sum() < len(F)
          and cutM.loc[cutM["p0"].notna(), "date"].max() == max(F["date"]))
    Ls = render(cutM, daily, (1.0, 1.0, 1.0), [], True, oldest, days[0], 40)
    after = min(d for d in daily.index if d > oldest)
    check("a short run reports only the days it reached in full", Ls[2].startswith(f"{after} to ") and "cut short" in "\n".join(Ls))
    import contextlib
    import io
    tmp = Path("/tmp/bandfill_selftest")
    with contextlib.redirect_stdout(io.StringIO()):
        run(bars, MadeUpTape(bars, lambda d, m: 2.0 * side.get((d, m), 0), spread=0.02), tmp, quiet, pick_days=10 ** 6)
        one = (tmp / "band_fill_check.md").read_text()
        rerender(tmp)
    two = (tmp / "band_fill_check.md").read_text()
    diff = [x for x, y in zip(one.splitlines(), two.splitlines()) if x != y and not x.startswith("- Problems")]
    check("the report rebuilt from the saved files is the same report", not diff and len(one.splitlines()) == len(two.splitlines()), diff[0][:200] if diff else "")
    print(f"\n{'ALL CHECKS PASS' if not fails else str(len(fails)) + ' FAILED: ' + '; '.join(fails)}")
    return 1 if fails else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rate", type=float, default=20.0)
    ap.add_argument("--hours", type=float, default=5.4)
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--rerender", action="store_true")
    args = ap.parse_args(argv)
    if args.rerender:
        return rerender(Path("/tmp/bandfill_selftest") if args.offline else ROOT / "results")
    if args.offline:
        return selftest()
    if SH.market_hours():
        print("Held: research does not run Monday to Friday 7:55-16:10 New York time.")
        return 0
    from data import load_history
    now = pd.Timestamp.now(tz=ET)
    last = now.date() if (now.hour, now.minute) >= (16, 16) else (now - pd.Timedelta(days=1)).date()
    b = SH.retry(lambda: load_history(SYM, 2016), SYM)
    bars = b[b.index < pd.Timestamp(last, tz=ET) + pd.Timedelta(days=1)]
    bars.attrs = dict(b.attrs)
    print(f"{SYM}: {len(bars):,} full-market minute bars, {bars.index[0].date()} to {bars.index[-1].date()}", flush=True)
    tape = RT.Tape(args.rate, stop_at=RT.stop_time(args.hours))
    print(f"{args.rate:.0f} requests a minute, stops at {tape.stop_at:%H:%M}", flush=True)
    M = run(bars, tape, ROOT / "results", log=lambda *a: print(*a, flush=True))
    return 0 if M["p0"].notna().mean() > 0.5 else 1


if __name__ == "__main__":
    sys.exit(main())
