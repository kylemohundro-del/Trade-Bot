"""
Study 248: the IBS tech-fund lead at real 15:55 fills. Written 2026-12-07, before its first run.
Kyle asked for five new studies on Dec 7. A realism check of a rule already on record: no new trials, no orders,
nothing in the bot changed.

Why. The lead (Dec 6 audit, row 7 of the February review, shadow rule "ibs_tech") buys a fund at 15:55 when its
price sits in the bottom 20% of the day's range so far and sells at 15:55 the next day: QQQ, SMH, XLK, SOXX, a
quarter of the money each, 2 bp a buy or sell (5 bp harsh). On record: Sharpe 1.10 before May 2024, 1.02 since,
0.88 since at harsh costs. Both of its orders are priced at the last trade before 15:55:00. The close-out check
(results/closeout_check.md) showed prices jump in the first second after 15:55:00, so an order sent then does
not get that price: TSLA's close-out was confirmed worse, SMH's confirmed better. This lead buys and sells at
that exact second, and its unseen Sharpe is 1.02: a few bp either way decide whether it clears 1.0.

What it measures. Every buy and every sell of the rule on record, 2016 to the last complete day. For each one:
the last regular on-exchange trade at 15:55:00, which is the backtest's fill, and the same 1 to 60 seconds later
(research_tickdelay's reader).

  cost = direction x (price s seconds after 15:55:00 / price at 15:55:00 - 1), +1 for a buy and -1 for a sell

Reading, fixed before the run.
  1. The cost of a buy and of a sell at 3 seconds (an order sent the way the bot sends its 15:55 close-out) and at
     27 seconds (the way it sends an order at a decision; Dec 7 order records), with two standard errors, each
     trading day as one observation. Main period: from 2018-10-29, when Nasdaq moved its cutoff to 15:55. Earlier
     days are shown as a cross-check: no jump is expected there.
  2. The lead's three Sharpes re-priced with every order filled 3 seconds after 15:55:00, and at 27 seconds,
     beside the three on record. The rule's own costs (2 bp and 5 bp a side) stay on top, as registered.
  3. First of all the script must reproduce the three Sharpes on record from minute bars (within 0.03); if it
     does not, nothing else is read.
No pass or fail of its own: the numbers go to row 7 of results/february_review.md. An order that cannot be priced
(no regular trade at 15:55: a half day) keeps the backtest's price and is counted.

  python research_ibsfill.py --rate 16     # on GitHub after 4:16 PM: results/ibs_fill_check.md, ibs_fill_legs.csv
  python research_ibsfill.py --offline     # self-test on made-up prices; writes to /tmp only
  python research_ibsfill.py --rerender    # the report again from the saved files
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
import shadow as SH
import strategy as S

ROOT = Path(__file__).parent
ET = "America/New_York"
RULE = next(r for r in SH.RULES if r["id"] == "ibs_tech")
FUNDS, THR, BPS, HARSH, ON_RECORD, MONEY = RULE["symbols"], RULE["thr"], RULE["bps"], RULE["harsh"], RULE["expect"], RULE["money"]
CUTOFF_DAY = "2018-10-29"
FILLS = {"at the bar's close (the backtest)": 0.0, "3 seconds after 15:55:00": 3.0, "27 seconds after 15:55:00": 27.0}
STEPS = (1, 3, 5, 10, 20, 30, 60)


def legs_of(B: dict) -> tuple:
    """Every buy and sell of the rule: one row per order (TD.FILL_COLS), and each fund's signal table
    (shadow.ibs_legs: sig, entry, exit, gross)."""
    rows, tables = [], {}
    begin = max(S.day_matrix(B[f]).index.min() for f in FUNDS)          # the first day every fund has prices
    for f in FUNDS:
        L = SH.ibs_legs(B[f], THR)
        L = L[pd.Index(L.index) >= begin]
        tables[f] = L
        days = list(L.index)
        stake = MONEY / len(FUNDS)
        for i, d in enumerate(days):
            if not L["sig"].iloc[i]:
                continue
            shares = int(stake / L["entry"].iloc[i])
            rows.append((d, f, S.FLAT_MINUTE, "15:55", +1, "buy", shares, float(L["entry"].iloc[i])))
            if np.isfinite(L["exit"].iloc[i]):
                rows.append((days[i + 1], f, S.FLAT_MINUTE, "15:55", -1, "sell", shares, float(L["exit"].iloc[i])))
    return pd.DataFrame(rows, columns=TD.FILL_COLS), tables


def book(tables: dict, moves: dict | None, bps: float) -> pd.Series:
    """The rule's daily return on the whole stake, booked on the day a position is sold (shadow.ibs_returns'
    arithmetic). moves: {(fund, date): price move in bp from the bar's close to the fill}; None or a missing
    entry leaves the bar's price."""
    parts = []
    for f, L in tables.items():
        if moves is None:
            gross = L["gross"]
        else:
            me = pd.Series([moves.get((f, d), 0.0) for d in L.index], index=L.index)      # the buy, on the signal day
            nxt = list(L.index[1:]) + [None]
            mx = pd.Series([moves.get((f, d), 0.0) if d is not None else 0.0 for d in nxt], index=L.index)   # the sell, a day later
            gross = ((1 + L["gross"]) * (1 + mx / 1e4) / (1 + me / 1e4) - 1).where(L["sig"], 0.0).fillna(0.0)
        parts.append((gross.where(L["sig"], 0.0) - L["sig"].astype(float) * 2 * bps / 1e4).shift(1).fillna(0.0))
    idx = parts[0].index
    for p in parts[1:]:
        idx = idx.union(p.index)
    r = sum(p.reindex(idx).fillna(0.0) for p in parts) / len(parts)
    r.index = pd.Index(r.index)
    return r


def three(real: pd.Series, harsh: pd.Series) -> tuple:
    sh = lambda x: R.stats(x).get("sharpe", float("nan"))
    a, u = R.split(real)
    return sh(a), sh(u), sh(R.split(harsh)[1])


def moves_at(M: pd.DataFrame, s: float) -> dict:
    """{(fund, date): move in bp} at s seconds for every priced order (a buy and a sell at the same moment share it)."""
    have = M[M["p0"].notna()]
    mv = TD.move_at(have, s) if s > 0 else have["move1"] * 0.0
    return {(sym, d): float(v) for sym, d, v in zip(have["symbol"], have["date"], mv)}


def nf(v: float) -> str:
    return "n/a" if v != v else f"{v:.2f}"


def pm(x: pd.Series, dates) -> str:
    mu, se = TD.mean_se(x, dates)
    return "n/a" if mu != mu else f"{mu:+.2f} ± {2 * se:.2f}"


def render(M: pd.DataFrame, tables: dict, feed: str, problems: list, span: tuple) -> tuple:
    have = M[M["p0"].notna()].copy()
    have["since"] = have["date"].astype(str) >= CUTOFF_DAY
    base = three(book(tables, None, BPS), book(tables, None, HARSH))
    ok = all(abs(a - b) <= 0.03 for a, b in zip(base, ON_RECORD))
    L = ["# The IBS tech-fund lead at real 15:55 fills (Study 248)", "",
         f"{span[0]} to {span[1]}. Every buy and sell of the rule on record: {', '.join(FUNDS)}, buy at 15:55 when the price is in the "
         "bottom 20% of the day's range so far, sell at 15:55 the next day. A realism check: no new trials, nothing in the bot changed.", "",
         "The backtest fills both orders at the last trade before 15:55:00. Prices jump in the first second after it, when Nasdaq starts "
         "publishing its closing-auction imbalance. **Cost** is the price a few seconds later against the backtest's price: above zero "
         "means a real order does worse than the backtest (buys higher or sells lower). 1 bp is 0.01%. ± is two standard errors, each "
         "trading day one observation.", "",
         "## First: does this script reproduce the lead on record?", "",
         f"On record: {ON_RECORD[0]:.2f} before May 2024, {ON_RECORD[1]:.2f} since, {ON_RECORD[2]:.2f} since at harsh costs. "
         f"Here, from minute bars: {nf(base[0])} / {nf(base[1])} / {nf(base[2])}. " + ("It matches." if ok else "**IT DOES NOT MATCH: read nothing below.**"), "",
         "## The lead at real fills", "",
         "| Orders filled | Sharpe before May 2024 | Sharpe since | Sharpe since, harsh costs |", "|---|---|---|---|"]
    D = {}
    for name, s in FILLS.items():
        mv = None if s == 0 else moves_at(M, s)
        real, harsh = book(tables, mv, BPS), book(tables, mv, HARSH)
        a, u, h = three(real, harsh)
        D[f"IBS tech, {name} (real)"], D[f"IBS tech, {name} (harsh)"] = real, harsh
        L.append(f"| {name} | {nf(a)} | {nf(u)} | {nf(h)} |")
    L += ["", "3 seconds is how the bot sends its 15:55 close-out today; 27 seconds is how long an order at a decision took on Dec 7. "
          "The rule's own costs (2 bp a buy or sell, 5 bp harsh) are charged in every row, as on record.", "",
          f"## What an order costs, from {CUTOFF_DAY}", "",
          "Cost in bp at each delay after 15:55:00.", "",
          "| Order | Orders | " + " | ".join(f"{s}s" for s in STEPS) + " |", "|---|---|" + "---|" * len(STEPS)]
    main = have[have["since"]]
    for label, g in (("buy", main[main["dir"] > 0]), ("sell, the next day", main[main["dir"] < 0]), ("both", main)):
        L.append(f"| {label} | {len(g):,} | " + " | ".join(pm(TD.cost_bp(g, s), g["date"]) for s in STEPS) + " |")
    L += ["", "By fund, 3 seconds after 15:55:00:", "", "| Fund | Buys | Cost of a buy, bp | Sells | Cost of a sell, bp | A round trip, bp |", "|---|---|---|---|---|---|"]
    for f in FUNDS + ["All four"]:
        g = main if f == "All four" else main[main["symbol"] == f]
        b, s_ = g[g["dir"] > 0], g[g["dir"] < 0]
        rt = (TD.mean_se(TD.cost_bp(b, 3), b["date"])[0] if len(b) > 2 else float("nan")) + (TD.mean_se(TD.cost_bp(s_, 3), s_["date"])[0] if len(s_) > 2 else float("nan"))
        L.append(f"| {f} | {len(b):,} | {pm(TD.cost_bp(b, 3), b['date'])} | {len(s_):,} | {pm(TD.cost_bp(s_, 3), s_['date'])} | "
                 f"{'n/a' if rt != rt else format(rt, '+.2f')} |")
    old = have[~have["since"]]
    L += ["", f"Before {CUTOFF_DAY}, when the cutoff was not at 15:55 (no jump expected): a buy cost "
          f"{pm(TD.cost_bp(old[old['dir'] > 0], 3), old[old['dir'] > 0]['date'])} bp and a sell {pm(TD.cost_bp(old[old['dir'] < 0], 3), old[old['dir'] < 0]['date'])} bp "
          f"at 3 seconds ({len(old):,} orders).", "",
          "## Year by year", "", "Cost of a round trip (a buy plus the sell) at 3 seconds, bp, and the number of buys.", "",
          "| Year | Buys | Cost of a buy | Cost of a sell | Round trip |", "|---|---|---|---|---|"]
    have["year"] = have["date"].astype(str).str[:4]
    for y in sorted(set(have["year"])):
        g = have[have["year"] == y]
        b, s_ = TD.cost_bp(g[g["dir"] > 0], 3), TD.cost_bp(g[g["dir"] < 0], 3)
        L.append(f"| {y} | {len(b):,} | {b.mean():+.2f} | {s_.mean():+.2f} | {b.mean() + s_.mean():+.2f} |" if len(b) and len(s_) else f"| {y} | {len(b)} | n/a | n/a | n/a |")
    ratio = (have["p0"] / have["bar_close"]).replace([np.inf, -np.inf], np.nan).dropna()
    base_r = ratio.round(1).where(ratio.round(1) > 0, 1.0)
    off = (ratio / base_r - 1).abs() * 1e4
    both = have[["next_bar_move", "move60"]].dropna()
    L += ["", "## Checks", "",
          f"- The 15:55:00 price read from trades against the minute bar's close (after splits): median gap {off.median():.2f} bp, "
          f"{(off > 5).mean():.1%} of orders more than 5 bp apart." if len(off) else "- No orders priced.",
          (f"- The 60-second move read from trades against the move to the next minute bar's close: correlation {both.corr().iloc[0, 1]:.3f} "
           f"over {len(both):,} orders." if len(both) > 10 else "- Too few orders for the 60-second cross-check."),
          f"- Orders priced: {len(have):,} of {len(M):,}; the rest keep the backtest's price. Price feed: {feed}.",
          f"- Problems: {len(problems)}" + ("" if not problems else " (" + "; ".join(problems[:4]) + ")")]
    return L, pd.DataFrame(D)


def measure(B: dict, ticks, log=print) -> tuple:
    F, tables = legs_of(B)
    wide = {f: S.day_matrix(B[f]) for f in FUNDS}
    F["next_bar_move"] = [(wide[s].at[d, m + 1] / wide[s].at[d, m] - 1) * 1e4 if (m + 1) in wide[s].columns else np.nan
                          for s, d, m in zip(F["symbol"], F["date"], F["m"])]
    log(f"{len(F):,} orders ({int((F['dir'] > 0).sum()):,} buys), {F.drop_duplicates(['symbol', 'date']).shape[0]:,} moments to price")
    return TD.measure(F, ticks, log=log), tables


def save(M: pd.DataFrame, tables: dict, L: list, D: pd.DataFrame, out: Path, feed: str, span: tuple):
    out.mkdir(parents=True, exist_ok=True)
    (out / "ibs_fill_check.md").write_text("\n".join(L) + "\n")
    M.assign(feed=feed, first_day=str(span[0]), last_day=str(span[1])).round(6).to_csv(out / "ibs_fill_legs.csv", index=False)
    D.round(8).to_csv(out / "ibs_fill_daily_returns.csv")
    T = pd.concat({f: t for f, t in tables.items()}, names=["fund", "date"]).reset_index()
    T.round(8).to_csv(out / "ibs_fill_signals.csv", index=False)


def run(B: dict, ticks, feed: str, out: Path, log=print) -> pd.DataFrame:
    M, tables = measure(B, ticks, log)
    days = sorted(set().union(*[set(t.index) for t in tables.values()]))
    span = (days[0], days[-1])
    L, D = render(M, tables, feed, list(M.attrs.get("errors", [])), span)
    save(M, tables, L, D, out, feed, span)
    log("\n".join(L))
    return M


def rerender(out: Path) -> int:
    M = pd.read_csv(out / "ibs_fill_legs.csv")
    M["date"] = pd.to_datetime(M["date"]).dt.date
    T = pd.read_csv(out / "ibs_fill_signals.csv")
    T["date"] = pd.to_datetime(T["date"]).dt.date
    tables = {f: g.drop(columns="fund").set_index("date") for f, g in T.groupby("fund", sort=False)}
    L, D = render(M, tables, str(M["feed"].iloc[0]), [], (str(M["first_day"].iloc[0]), str(M["last_day"].iloc[0])))
    (out / "ibs_fill_check.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


def selftest() -> int:
    import research_closeout as RC
    fails = []

    def check(name, ok, detail=""):
        print(f"{'ok  ' if ok else 'FAIL'} {name}" + (f"  ({detail})" if detail and not ok else ""))
        if not ok:
            fails.append(name)

    quiet = lambda *a: None
    B, _, _ = SH.load_offline()
    B = {f: B[f] for f in FUNDS}
    F, tables = legs_of(B)
    n_sig = sum(int(t["sig"].sum()) for t in tables.values())
    check("a buy for every signal and a sell the next day", int((F["dir"] > 0).sum()) == n_sig and int((F["dir"] < 0).sum()) >= n_sig - len(FUNDS)
          and (F["m"] == S.FLAT_MINUTE).all() and n_sig > 20)
    first = max(S.day_matrix(B[f]).index.min() for f in FUNDS)
    want = SH.ibs_returns({f: B[f] for f in FUNDS}, THR, BPS)
    want = want[want.index >= first]
    got = book(tables, None, BPS)
    check("at the bar's price the book is the rule on record (shadow.ibs_returns)", np.allclose(got.values, want.reindex(got.index).values))
    check("no moves and zero moves are the same book", np.allclose(book(tables, {}, BPS).values, got.values))
    # every buy 5 bp worse, sells untouched: each round trip loses about 5 bp
    side = {(r.symbol, r.date): r.dir for r in F.itertuples() if r.dir > 0}
    M, _ = measure(B, RC.jump_ticks(B, lambda sym, d: 5.0 if (sym, d) in side else 0.0), quiet)
    mv = moves_at(M, 3.0)
    sells_only = {(r.symbol, r.date) for r in F.itertuples() if r.dir < 0} - set(side)
    check("the step is read on buy days and not on other days", all(abs(mv[k] - 5.0) < 1e-6 for k in side) and all(abs(mv[k]) < 1e-9 for k in sells_only))
    worse = book(tables, mv, BPS)
    lost = (got - worse).sum() * len(FUNDS) * 1e4
    both_days = sum(1 for (f, d) in side if tables[f]["sig"].shift(1).fillna(False).loc[d])      # bought again the day it sold: the sell pays the step too
    check("a buy 5 bp worse costs each trade about 5 bp", abs(lost - 5.0 * (n_sig - both_days)) < 0.05 * n_sig + 5.0 * 1e-3 * n_sig, f"{lost:.2f} vs {5.0 * (n_sig - both_days):.2f}")
    c = TD.cost_bp(M[M["p0"].notna()], 3.0)
    check("cost is +5 for those buys", np.allclose(c[(M["dir"] > 0).values], 5.0, atol=1e-6))
    # sells 4 bp lower: cost of a sell +4, the book loses
    M2, _ = measure(B, RC.jump_ticks(B, lambda sym, d: -4.0 if (sym, d) in sells_only else 0.0), quiet)
    c2 = TD.cost_bp(M2, 3.0)
    is_pure_sell = np.array([(s, d) in sells_only for s, d in zip(M2["symbol"], M2["date"])])
    check("a sell 4 bp lower is a cost of 4", np.allclose(c2[is_pure_sell & (M2["dir"] < 0).values], 4.0, atol=1e-6)
          and book(tables, moves_at(M2, 3.0), BPS).sum() < got.sum())
    check("27 seconds is read between 25 and 30", abs(TD.move_at(M, 27.0).iloc[0] - (M["move25"].iloc[0] + 0.4 * (M["move30"].iloc[0] - M["move25"].iloc[0]))) < 1e-9)
    a, u, h = three(got, book(tables, None, HARSH))
    check("harsh costs lower the Sharpe", h < u or not (u == u))
    days = sorted(set().union(*[set(t.index) for t in tables.values()]))
    L, D = render(M, tables, "made up", [], (days[0], days[-1]))
    text = "\n".join(L)
    check("the report: no long dash; says so when the lead on record is not reproduced (made-up prices never match it)",
          chr(8212) not in text and "IT DOES NOT MATCH" in text and "## The lead at real fills" in text and len(D.columns) == 6)
    import contextlib
    import io
    tmp = Path("/tmp/ibsfill_selftest")
    with contextlib.redirect_stdout(io.StringIO()):
        run(B, RC.jump_ticks(B, lambda sym, d: 5.0 if (sym, d) in side else 0.0), "made up", tmp, quiet)
        one = (tmp / "ibs_fill_check.md").read_text()
        rerender(tmp)
    two = (tmp / "ibs_fill_check.md").read_text()
    same = [x for x, y in zip(one.splitlines(), two.splitlines()) if x != y and not x.startswith("- Problems")]
    check("the report rebuilt from the saved files is the same report", not same and len(one.splitlines()) == len(two.splitlines()), same[0][:200] if same else "")
    print(f"\n{'ALL CHECKS PASS' if not fails else str(len(fails)) + ' FAILED: ' + '; '.join(fails)}")
    return 1 if fails else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rate", type=float, default=16.0)
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--rerender", action="store_true")
    ap.add_argument("--feed", default="sip")
    args = ap.parse_args(argv)
    if args.rerender:
        return rerender(Path("/tmp/ibsfill_selftest") if args.offline else ROOT / "results")
    if args.offline:
        return selftest()
    if SH.market_hours():
        print("Held: research does not run Monday to Friday 7:55-16:10 New York time.")
        return 0
    from data import load_history
    now = pd.Timestamp.now(tz=ET)
    last = now.date() if (now.hour, now.minute) >= (16, 16) else (now - pd.Timedelta(days=1)).date()
    B = {}
    for f in FUNDS:
        b = SH.retry(lambda: load_history(f, 2016), f)
        keep = b[b.index < pd.Timestamp(last, tz=ET) + pd.Timedelta(days=1)]
        keep.attrs = dict(b.attrs)
        B[f] = keep
        print(f"{f}: {len(keep):,} full-market minute bars, {keep.index[0].date()} to {keep.index[-1].date()}", flush=True)
    ticks = TD.alpaca_ticks(args.feed, per_minute=args.rate, before=10, after=62)
    M = run(B, ticks, args.feed, ROOT / "results", log=lambda *a: print(*a, flush=True))
    return 0 if M["p0"].notna().mean() > 0.9 else 1


if __name__ == "__main__":
    sys.exit(main())
