"""
Close-out check on ten years of trade-by-trade prices. Written 2026-12-07, before its first run.
Kyle asked for it on Dec 7. A realism check of the live rules: no new trials, no orders, nothing in the bot changed.

Why. The backtest fills the 15:55 close-out at the last trade before 15:55:00. The bot's order goes out a few
seconds later. The order-delay check (research_tickdelay.py, Dec 9, 2025 to Dec 7, 2026) found prices jumping in
the first second after 15:55:00, the moment Nasdaq stops taking market-on-close orders and starts publishing its
closing-auction imbalance every second. Three seconds after 15:55:00 the close-out was, against the backtest's
price: TSLA 6.47 bp worse (two standard errors 3.26, 82 close-outs), SMH 6.37 bp better (2.96), XLK 2.09 bp
better (1.95), QQQ 1.50 bp better (1.46), SPY 0.02 bp better (1.00). That was noticed in the data, not
predicted, on one year. This check asks whether it holds on the days that first look did not use.

What it measures. Every 15:55 close-out of the rule each seat went live with on Dec 7 (shadow.CONTROLS, with
the full-market pressure reading, as in the ten-year tests), from 2016 to the last complete day, at the bot's
size. For each one: the last regular on-exchange trade at 15:55:00, which is the backtest's fill, and the same
1 to 60 seconds later (research_tickdelay's reader).

  cost = direction x (price 3 seconds after 15:55:00 / price at 15:55:00 - 1)

direction is +1 when the close-out buys back a short and -1 when it sells a long, so a cost above zero means
the bot's close-out is worse than the backtest assumes.

Reading rule, fixed before the run.
  Test period: close-outs from 2018-10-29, the day Nasdaq moved its market-on-close cutoff and its imbalance
  feed from 15:50 to 15:55, to 2025-12-08, the day before the first look began. The first-look year is shown
  beside it and is not evidence.
  A seat's close-out is CONFIRMED worse (or better) than the backtest's price when its mean cost in the test
  period is more than 2.5 standard errors from zero on the same side as in the first look. More than 2.5
  standard errors on the other side reads "opposite of the first look". Anything else reads "not confirmed".
  Each close-out is one trading day, so a seat's standard error is the plain one; a figure for all seats
  together counts each day once.
  Days before 2018-10-29 are a cross-check of the cause and no part of the rule: if the jump comes from
  Nasdaq's 15:55 cutoff, the first second after 15:55:00 should hold a much smaller share of that minute's
  move before that day than after it.
What a confirmed result means is reported in dollars per 40 days at the bot's size and as a share of the
seat's backtested profit in the test period (shadow.seat_dollars). It changes nothing in the bot. Moving the
close-out to another minute would be a rule change and needs its own study. The result goes to row 10 of
results/february_review.md.

Added after the first run (2026-12-07, results in hand): a table of dollars by calendar year, because the cost
turned out to grow from year to year and the seven-year average hides that. It is a description and no part of
the reading rule. --rerender rebuilds the report from the saved files without downloading anything.

  python research_closeout.py             # on GitHub after 4:16 PM: results/closeout_check.md, closeout_fills.csv
  python research_closeout.py --rerender  # the report again from results/closeout_fills.csv and closeout_backtest_daily.csv
  python research_closeout.py --offline   # self-test, then made-up prices and trades; writes to /tmp only
"""
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

import research_tickdelay as TD
import shadow as SH
import strategy as S

ROOT = Path(__file__).parent
ET = "America/New_York"
CUTOFF_DAY = "2018-10-29"        # Nasdaq's market-on-close cutoff and full imbalance feed moved to 15:55 on this day
FIRST_LOOK_DAY = "2025-12-09"    # the first look (research_tickdelay.py) used the days from here on
SECONDS = 3.0
T_CONFIRM = 2.5
# The first look's mean cost at 3 seconds and its two standard errors, bp (results/tick_delay.md, "The 15:55 close-out").
FIRST_LOOK = {"QQQ": (-1.50, 1.46), "SPY": (-0.02, 1.00), "XLK": (-2.09, 1.95), "SMH": (-6.37, 2.96), "TSLA": (6.47, 3.26)}
PERIODS = ("before the cutoff moved", "test period", "first look")
STEPS = (1, 3, 5, 10, 30, 60)


def period_of(day, cutoff: str = CUTOFF_DAY, first_look: str = FIRST_LOOK_DAY) -> str:
    d = str(day)[:10]
    return PERIODS[0] if d < cutoff else PERIODS[1] if d < first_look else PERIODS[2]


def close_outs(B: dict, log=print) -> tuple:
    """Every 15:55 close-out of the live rules over all of B, and each seat's backtested dollars a day at the
    bot's size (the registered arithmetic, after the backtest's own costs)."""
    days = sorted(set(SH.session(B["QQQ"])["date"]))
    sigs = {}
    F, dropped = TD.all_fills(B, {}, days, log=lambda *a: None, keep=sigs)
    F = F[F["kind"] == "close-out"].reset_index(drop=True)
    daily = {sym: SH.seat_dollars(sig, SH.SEAT_MONEY[sym]) for sym, sig in sigs.items()}
    for sym in SH.SEAT_SYMBOLS:
        log(f"{sym}: {int((F['symbol'] == sym).sum()):,} close-outs, {len(daily.get(sym, []))} backtest days")
    return F, daily, days


def stat(c: pd.Series) -> tuple:
    """Mean, standard error and count of a seat's costs (one close-out a day, so the plain standard error)."""
    c = c.dropna()
    n = len(c)
    if n < 3:
        return float("nan"), float("nan"), n
    return float(c.mean()), float(c.std(ddof=1)) / math.sqrt(n), n


def verdict(mean: float, se: float, first_mean: float) -> str:
    if not (se == se and se > 0):
        return "too few close-outs"
    if abs(mean / se) > T_CONFIRM:
        if np.sign(mean) == np.sign(first_mean):
            return "CONFIRMED worse than the backtest's price" if mean > 0 else "CONFIRMED better than the backtest's price"
        return "opposite of the first look"
    return "not confirmed"


def pm(mean: float, se: float) -> str:
    return "n/a" if mean != mean else f"{mean:+.2f} ± {2 * se:.2f}"


def usd(v: float, sign: bool = True) -> str:
    return TD.usd(v, sign)


def render(M: pd.DataFrame, daily: dict, days: list, feed: str, problems: list, cutoff: str = CUTOFF_DAY,
           first_look: str = FIRST_LOOK_DAY, span: tuple | None = None) -> list:
    """days: every trading day the backtest ran. span: (first, last) day of the prices, for the heading."""
    first_day, last_day = span or (days[0], days[-1])
    have = M[M["p0"].notna()].copy()
    have["period"] = [period_of(d, cutoff, first_look) for d in have["date"]]
    have["cost"] = TD.cost_bp(have, SECONDS)
    have["cost_usd"] = TD.cost_usd(have, SECONDS)
    day_period = pd.Series([period_of(d, cutoff, first_look) for d in days], index=[str(d) for d in days])
    n_test = int((day_period == PERIODS[1]).sum())
    test = have[have["period"] == PERIODS[1]]
    look = have[have["period"] == PERIODS[2]]
    L = ["# Does the 15:55 close-out get the backtest's price? Ten years of trade-by-trade prices", "",
         f"Every 15:55 close-out of the rule each seat went live with on Dec 7, {first_day} to {last_day}, at the bot's size. "
         "A realism check: no new trials, nothing in the bot changed.", "",
         f"The backtest fills the close-out at the last trade before 15:55:00. The bot's order goes out a few seconds later. "
         f"**Cost** is the price {SECONDS:.0f} seconds after 15:55:00 against the backtest's price: above zero means the bot's close-out is "
         "worse than the backtest assumes, below zero better. 1 bp is 0.01% of the money in the order. ± is two standard errors.", "",
         "## The answer", "",
         f"Test period: {cutoff} (the day Nasdaq moved its market-on-close cutoff to 15:55) to the day before {first_look} "
         f"({n_test:,} trading days). These are days the first look did not use. Rule written before the run: a seat is confirmed when "
         f"its cost is more than {T_CONFIRM} standard errors from zero on the same side as in the first look.", "",
         "| Seat | Close-outs | Cost, bp a close-out | Standard errors from zero | First look, bp (one year, not evidence) | Reading | "
         "$ a close-out | $ per 40 days | Seat's backtested profit, $ per 40 days | Cost as a share of that profit |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    total_cost = total_profit = 0.0
    for sym in SH.SEAT_SYMBOLS:
        g = test[test["symbol"] == sym]
        mean, se, n = stat(g["cost"])
        fm, f2 = FIRST_LOOK[sym]
        d = daily.get(sym, pd.Series(dtype=float))
        d = d[[period_of(x, cutoff, first_look) == PERIODS[1] for x in d.index]] if len(d) else d
        profit40 = float(d.sum()) * 40 / n_test if n_test else float("nan")
        cost40 = float(g["cost_usd"].sum()) * 40 / n_test if n_test else float("nan")
        total_cost, total_profit = total_cost + (cost40 if cost40 == cost40 else 0), total_profit + (profit40 if profit40 == profit40 else 0)
        share = f"{cost40 / profit40:+.0%}" if profit40 == profit40 and profit40 > 0 and n >= 3 else "n/a"
        L.append(f"| {sym} (${SH.SEAT_MONEY[sym]:,}) | {n:,} | {pm(mean, se)} | {'n/a' if not se > 0 else format(mean / se, '+.1f')} | "
                 f"{fm:+.2f} ± {f2:.2f} | {verdict(mean, se, fm)} | {usd(float(g['cost_usd'].mean())) if n else 'n/a'} | {usd(cost40)} | "
                 f"{usd(profit40)} | {share} |")
    mu, se = TD.mean_se(test["cost"], test["date"])
    L.append(f"| **All seats** | {len(test):,} | {pm(mu, se)} | {'n/a' if not se > 0 else format(mu / se, '+.1f')} | | | "
             f"{usd(float(test['cost_usd'].mean())) if len(test) else 'n/a'} | {usd(total_cost)} | {usd(total_profit)} | "
             f"{format(total_cost / total_profit, '+.0%') if total_profit > 0 else 'n/a'} |")
    L += ["", "\"Seat's backtested profit\" is the registered backtest at the bot's size over the same days, after its own trading costs. "
          "A cost share of +10% means the close-out takes a tenth of that profit; a negative share means the close-out adds to it.", "",
          "## Longs and shorts, test period", "",
          "Selling a long (an up day for the seat) and buying back a short (a down day), apart.", "",
          "| Seat | Longs closed | Cost, bp | Shorts closed | Cost, bp |", "|---|---|---|---|---|"]
    for sym in SH.SEAT_SYMBOLS:
        g = test[test["symbol"] == sym]
        a, b = g[g["dir"] < 0], g[g["dir"] > 0]
        L.append(f"| {sym} | {len(a):,} | {pm(*stat(a['cost'])[:2])} | {len(b):,} | {pm(*stat(b['cost'])[:2])} |")
    L += ["", "## How long it lasts, test period", "", "Cost in bp a close-out at each delay after 15:55:00.", "",
          "| Seat | " + " | ".join(f"{s}s" for s in STEPS) + " |", "|---|" + "---|" * len(STEPS)]
    for sym in SH.SEAT_SYMBOLS:
        g = test[test["symbol"] == sym]
        L.append(f"| {sym} | " + " | ".join(pm(*stat(TD.cost_bp(g, s))[:2]) for s in STEPS) + " |")
    L += ["", "## Year by year", "", f"Cost at {SECONDS:.0f} seconds, bp a close-out (close-outs in brackets). A year that holds two "
          "periods has a line for each.", "",
          "| Year | " + " | ".join(SH.SEAT_SYMBOLS) + " |", "|---|" + "---|" * len(SH.SEAT_SYMBOLS)]
    have["year"] = have["date"].astype(str).str[:4]
    for y in sorted(set(have["year"])):
        in_year = have[have["year"] == y]
        pers = [per for per in PERIODS if (in_year["period"] == per).any()]
        for per in pers:
            g = in_year[in_year["period"] == per]
            cells = []
            for sym in SH.SEAT_SYMBOLS:
                c = g[g["symbol"] == sym]["cost"]
                cells.append(f"{c.mean():+.1f} ({len(c)})" if len(c) else "none")
            L.append(f"| {y}{'' if len(pers) == 1 else ', ' + per} | " + " | ".join(cells) + " |")
    L += ["", "## Dollars by year", "",
          "Added after the first run, with the result in hand: a description, outside the rule. For each calendar year: what the "
          f"close-out cost per 40 days at the bot's size (at {SECONDS:.0f} seconds; below zero means it added money), over the seat's "
          "backtested profit per 40 days in that year, and the first as a share of the second.", "",
          "| Year | " + " | ".join(SH.SEAT_SYMBOLS) + " |", "|---|" + "---|" * len(SH.SEAT_SYMBOLS)]
    year_days = pd.Series([str(d)[:4] for d in days]).value_counts()
    for y in sorted(set(have["year"])):
        cells, nd = [], int(year_days.get(y, 0))
        for sym in SH.SEAT_SYMBOLS:
            g = have[(have["year"] == y) & (have["symbol"] == sym)]
            d = daily.get(sym, pd.Series(dtype=float))
            profit = float(d[[str(x)[:4] == y for x in d.index]].sum()) * 40 / nd if nd and len(d) else float("nan")
            cost = float(g["cost_usd"].sum()) * 40 / nd if nd else float("nan")
            share = f" ({cost / profit:+.0%})" if profit == profit and profit > 0 else ""
            cells.append(f"{usd(cost)} / {usd(profit)}{share}")
        L.append(f"| {y} | " + " | ".join(cells) + " |")
    L += ["", "## The cause: before and after Nasdaq moved its cutoff to 15:55", "",
          "If the jump comes from Nasdaq's 15:55 cutoff, the first second after 15:55:00 should hold a small share of that minute's move "
          f"before {cutoff} and a large one after. With no jump, one second holds about an eighth of a minute's typical move. "
          "A cross-check, outside the rule.", "",
          "| Seat | Period | Close-outs | Middle 1-second move, bp | Middle 60-second move, bp | First second as a share of the minute | Cost, bp |",
          "|---|---|---|---|---|---|---|"]
    for sym in SH.SEAT_SYMBOLS:
        for per in PERIODS:
            g = have[(have["symbol"] == sym) & (have["period"] == per)]
            if len(g) < 3:
                continue
            a1, a60 = float(g["move1"].abs().median()), float(g["move60"].abs().median())
            L.append(f"| {sym} | {per} | {len(g):,} | {a1:.1f} | {a60:.1f} | {'n/a' if not a60 > 0 else format(a1 / a60, '.0%')} | {pm(*stat(g['cost'])[:2])} |")
    L += ["", "## Checks", ""]
    ratio = (have["p0"] / have["bar_close"]).replace([np.inf, -np.inf], np.nan).dropna()
    base = ratio.round(1).where(ratio.round(1) > 0, 1.0)      # split-adjusted bars against raw trades: 15, 3 or 2 before a split
    off = (ratio / base - 1).abs() * 1e4
    if len(off):
        L.append(f"- The 15:55:00 price read from trades against the minute bar's close (after splits): median gap {off.median():.2f} bp, "
                 f"{(off > 5).mean():.1%} of close-outs more than 5 bp apart.")
    both = have[["next_bar_move", "move60"]].dropna()
    if len(both) > 10:
        L.append(f"- The 60-second move read from trades against the move to the next minute bar's close: correlation "
                 f"{both.corr().iloc[0, 1]:.3f} over {len(both):,} close-outs, median gap {(both['next_bar_move'] - both['move60']).abs().median():.2f} bp.")
    if len(look):
        again = []
        for sym in SH.SEAT_SYMBOLS:
            mean, se, n = stat(look[look["symbol"] == sym]["cost"])
            again.append(f"{sym} {pm(mean, se)} ({n})")
        L.append("- The first-look year measured again here (full-market pressure reading for QQQ, so its close-outs can differ a little): "
                 + ", ".join(again) + ".")
    L.append(f"- Close-outs priced: {len(have):,} of {len(M):,}. Median trades in a close-out's window: "
             f"{int(have['n_trades'].median()) if len(have) else 0:,}. Price feed: {feed}.")
    L.append(f"- Problems: {len(problems)}" + ("" if not problems else " (" + "; ".join(problems[:4]) + ")"))
    return L


def run(B: dict, ticks, feed: str, out: Path, log=print, cutoff: str = CUTOFF_DAY, first_look: str = FIRST_LOOK_DAY) -> pd.DataFrame:
    F, daily, days = close_outs(B, log)
    M = TD.measure(F, ticks, log=log)
    traded = sorted(set().union(*[set(d.index) for d in daily.values()]))      # the days the backtest ran: "per 40 days" counts these
    L = render(M, daily, traded, feed, list(M.attrs.get("errors", [])), cutoff, first_look, span=(days[0], days[-1]))
    out.mkdir(parents=True, exist_ok=True)
    (out / "closeout_check.md").write_text("\n".join(L) + "\n")
    M.assign(period=[period_of(d, cutoff, first_look) for d in M["date"]], feed=feed, first_day=str(days[0]),
             last_day=str(days[-1]), cutoff=cutoff, first_look=first_look).round(6).to_csv(out / "closeout_fills.csv", index=False)
    pd.DataFrame(daily).round(4).to_csv(out / "closeout_backtest_daily.csv", index_label="date")
    log("\n".join(L))
    return M


def rerender(out: Path) -> int:
    """The report again from the saved close-outs and the saved backtest dollars. No downloads."""
    M = pd.read_csv(out / "closeout_fills.csv")
    M["date"] = pd.to_datetime(M["date"]).dt.date
    D = pd.read_csv(out / "closeout_backtest_daily.csv", index_col="date")
    D.index = pd.to_datetime(D.index).date
    daily = {c: D[c].dropna() for c in D.columns}
    cut = {} if "cutoff" not in M.columns else {"cutoff": str(M["cutoff"].iloc[0]), "first_look": str(M["first_look"].iloc[0])}
    L = render(M, daily, sorted(D.index), str(M["feed"].iloc[0]), [], span=(str(M["first_day"].iloc[0]), str(M["last_day"].iloc[0])), **cut)
    (out / "closeout_check.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


def jump_ticks(B: dict, jump_of) -> callable:
    """Offline: the price steps by jump_of(symbol, date) bp half a second after the bar's close and stays there
    (the same wrong prints as research_tickdelay.made_up_ticks must still be ignored)."""
    wide = {s: S.day_matrix(b) for s, b in B.items()}

    def get(sym: str, t0: pd.Timestamp) -> pd.DataFrame:
        d, m = t0.date(), int((t0.hour * 60 + t0.minute) - (9 * 60 + 30))
        w = wide[sym]
        if d not in w.index or m not in w.columns or not np.isfinite(w.at[d, m]):
            return pd.DataFrame(columns=TD.TICK_COLS)
        p0 = float(w.at[d, m])
        p1 = p0 * (1 + jump_of(sym, d) / 1e4)
        rows = [(t0 - pd.Timedelta(seconds=2), p0, "Q", ["@"], "C"), (t0 + pd.Timedelta(milliseconds=500), p1, "Q", ["@"], "C"),
                (t0 + pd.Timedelta(seconds=2), p1 * 1.02, TD.OFF_EXCHANGE, ["@"], "C"), (t0 + pd.Timedelta(seconds=2, milliseconds=5), p1 * 0.97, "Q", ["@", "Z"], "C"),
                (t0 + pd.Timedelta(seconds=40), p1, "P", ["@", "I"], "C")]
        df = pd.DataFrame(rows, columns=TD.TICK_COLS)
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        return df

    return get


def selftest() -> int:
    fails = []

    def check(name, ok, detail=""):
        print(f"{'ok  ' if ok else 'FAIL'} {name}" + (f"  ({detail})" if detail and not ok else ""))
        if not ok:
            fails.append(name)

    B, _, _ = SH.load_offline()
    B = {s: B[s] for s in SH.SEAT_SYMBOLS}
    quiet = lambda *a: None
    F, daily, days = close_outs(B, quiet)
    check("only 15:55 close-outs, one a seat a day at most", len(F) > 20 and (F["m"] == S.FLAT_MINUTE).all() and (F["kind"] == "close-out").all()
          and not F.duplicated(["symbol", "date"]).any())
    for sym in SH.SEAT_SYMBOLS:
        sig = SH.seat_sig(SH.frame(B[sym]), {**SH.CONTROLS[sym], "view": "full"})
        held = sig[(sig["m"] == S.FLAT_MINUTE) & (sig["pos_before"] != 0)]
        f = F[F["symbol"] == sym]
        check(f"{sym}: a close-out for every day the backtest holds a position at 15:55, on the other side of it",
              len(f) == len(held) and list(f["dir"]) == list(-held["pos_before"]), f"{len(f)} vs {len(held)}")
        want = SH.seat_dollars(sig, SH.SEAT_MONEY[sym])
        check(f"{sym}: the backtest's dollars are the registered ones", np.allclose(daily[sym].values, want.values))
    # a close-out that is always 5 bp worse on one seat, 4 bp better on another, untouched elsewhere
    a, b = SH.SEAT_SYMBOLS[0], SH.SEAT_SYMBOLS[1]
    side = {(r.symbol, r.date): r.dir for r in F.itertuples()}
    jump = lambda sym, d: side.get((sym, d), 0) * (5.0 if sym == a else -4.0 if sym == b else 0.0)
    M = TD.measure(F, jump_ticks(B, jump), log=quiet)
    c = TD.cost_bp(M, SECONDS)
    check("a price that steps against the position costs that step, to the seat it was put on",
          np.allclose(c[M["symbol"] == a], 5.0, atol=1e-6) and np.allclose(c[M["symbol"] == b], -4.0, atol=1e-6)
          and np.allclose(c[~M["symbol"].isin([a, b])], 0.0, atol=1e-9))
    check("the step is there from the first second and still there at 60 (wrong prints ignored)",
          np.allclose(TD.cost_bp(M[M["symbol"] == a], 1), 5.0, atol=1e-6) and np.allclose(TD.cost_bp(M[M["symbol"] == a], 60), 5.0, atol=1e-6))
    u = TD.cost_usd(M[M["symbol"] == a], SECONDS)
    fa = F[F["symbol"] == a]
    check("dollars are bp times the money in the close-out", np.allclose(u.values, (fa["shares"] * fa["bar_close"] * 5.0 / 1e4).values))
    # periods and the reading rule
    check("periods: before the cutoff moved, the test period, the first look",
          period_of("2018-10-26") == PERIODS[0] and period_of("2018-10-29") == PERIODS[1] and period_of("2025-12-08") == PERIODS[1]
          and period_of("2025-12-09") == PERIODS[2] and period_of(pd.Timestamp("2020-03-02").date()) == PERIODS[1])
    check("the reading rule", verdict(6.0, 2.0, 6.47).startswith("CONFIRMED worse") and verdict(-6.0, 2.0, -6.37).startswith("CONFIRMED better")
          and verdict(4.9, 2.0, 6.47) == "not confirmed" and verdict(-6.0, 2.0, 6.47) == "opposite of the first look"
          and verdict(1.0, float("nan"), 1.0) == "too few close-outs" and verdict(5.01, 2.0, 0.5).startswith("CONFIRMED worse"))
    mean, se, n = stat(pd.Series([1.0, 2.0, 3.0, 6.0]))
    check("a seat's standard error is the plain one", n == 4 and abs(mean - 3.0) < 1e-12 and abs(se - np.std([1, 2, 3, 6], ddof=1) / 2) < 1e-12)
    # the report on made-up days: the middle third is the test period
    third = len(days) // 3
    cut, look = str(days[third]), str(days[2 * third])
    L = render(M, daily, days, "made up", [], cut, look)
    text = "\n".join(L)
    row = lambda sym: next(ln for ln in L if ln.startswith(f"| {sym} ($"))
    n_a = int(((M["symbol"] == a) & (M["date"].astype(str) >= cut) & (M["date"].astype(str) < look)).sum())
    check("the report: the answer table counts only the test period", f"| {n_a:,} | +5.00 ± 0.00 |" in row(a) and "-4.00 ± 0.00" in row(b), row(a))
    check("the report: no long dash, no missing number", chr(8212) not in text and "nan" not in text.lower() and "## The cause" in text)
    ga = M[(M["symbol"] == a) & (M["date"].astype(str) >= cut) & (M["date"].astype(str) < look)]
    n_test = sum(cut <= str(d) < look for d in days)
    cost40 = float(TD.cost_usd(ga, SECONDS).sum()) * 40 / n_test
    da = daily[a]
    profit40 = float(da[[cut <= str(x) < look for x in da.index]].sum()) * 40 / n_test
    check("the report: dollars per 40 days and the seat's backtested profit", f"| {usd(cost40)} | {usd(profit40)} |" in row(a), row(a))
    check("the report: dollars by year are there", "## Dollars by year" in text and f"| {str(days[0])[:4]} | " in text)
    import contextlib
    import io
    tmp = Path("/tmp/closeout_selftest")
    with contextlib.redirect_stdout(io.StringIO()):
        run(B, jump_ticks(B, jump), "made up", tmp)
        first = (tmp / "closeout_check.md").read_text()
        rerender(tmp)
    again = (tmp / "closeout_check.md").read_text()
    head = lambda t: t.splitlines()[2]
    body = lambda t: [ln for ln in t.splitlines()[3:] if not ln.startswith("- Problems")]
    check("the report rebuilt from the saved files is the same report", body(first) == body(again) and head(first) == head(again),
          next((f"{x} | {y}" for x, y in zip(first.splitlines(), again.splitlines()) if x != y), "length"))
    print(f"\n{'ALL CHECKS PASS' if not fails else str(len(fails)) + ' FAILED: ' + '; '.join(fails)}")
    return 1 if fails else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--rerender", action="store_true")
    ap.add_argument("--from-year", type=int, default=2016)
    ap.add_argument("--feed", default="sip")
    args = ap.parse_args(argv)
    if args.rerender:
        return rerender(Path("/tmp/closeout_offline") if args.offline else ROOT / "results")
    if args.offline:
        bad = selftest()
        B, _, _ = SH.load_offline()
        B = {s: B[s] for s in SH.SEAT_SYMBOLS}
        days = sorted(set(SH.session(B["QQQ"])["date"]))
        run(B, TD.made_up_ticks(B), "made up", Path("/tmp/closeout_offline"), cutoff=str(days[len(days) // 3]), first_look=str(days[2 * len(days) // 3]))
        return bad
    if SH.market_hours():
        print("Held: research does not run Monday to Friday 7:55-16:10 New York time.")
        return 0
    from data import load_history
    now = pd.Timestamp.now(tz=ET)
    last = now.date() if (now.hour, now.minute) >= (16, 16) else (now - pd.Timedelta(days=1)).date()
    B = {}
    for sym in SH.SEAT_SYMBOLS:
        b = SH.retry(lambda: load_history(sym, args.from_year), sym)
        keep = b[b.index < pd.Timestamp(last, tz=ET) + pd.Timedelta(days=1)]
        keep.attrs = dict(b.attrs)
        B[sym] = keep
        print(f"{sym}: {len(keep):,} full-market minute bars, {keep.index[0].date()} to {keep.index[-1].date()}", flush=True)
    ticks = TD.alpaca_ticks(args.feed, before=10, after=62)
    days = sorted(set(SH.session(B["QQQ"])["date"]))
    for d in (days[-2], days[len(days) // 10]):              # one probe now and one early: are old trades served too?
        t0 = TD.bar_close_time(d, S.FLAT_MINUTE)
        probe = TD.path_from_trades(ticks("QQQ", t0), t0)
        print(f"probe: QQQ at 15:55 on {d}: {probe['n'] if probe else 0:,} regular {args.feed} trades in the window", flush=True)
        if not probe:
            print("no trades for that day: stopping before the long download", flush=True)
            return 1
    M = run(B, ticks, args.feed, ROOT / "results", log=lambda *a: print(*a, flush=True))
    return 0 if M["p0"].notna().mean() > 0.9 else 1


if __name__ == "__main__":
    sys.exit(main())
