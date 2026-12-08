"""
Study 246: what real orders cost, at the real bid and ask. Written 2026-12-07, before its first run.
Kyle asked for five new studies on Dec 7. A realism check of rules already on record: no new trials, no orders,
nothing in the bot changed.

Why. Every backtest here charges $0.0045 a share on each buy and sell and fills at the last trade of the bar. A
real market order fills later, and at the ask when it buys and the bid when it sells. The order-delay check
measured the waiting (nothing, on last trades). This measures the whole thing against real quotes, for the two
things that matter for money: the live rules, and the TQQQ / SQQQ route planned for real money.

Part A, the live rules. The fills of the order-delay check (results/tick_delay_fills.csv: the rule each seat went
live with on Dec 7, Dec 9, 2025 to Dec 7, 2026, with the last trade at each bar's close already read). For each
fill: the bid and ask in force when the bot's order fills, which is 27 seconds after the bar at a decision, 20 for
a minute exit and 3 for the 15:55 close-out (Alpaca's order records for Dec 7).
Part B, the TQQQ / SQQQ route (shadow rule "tqqq_hourly": QQQ's hourly signal bought as TQQQ or SQQQ in a cash
account; on record 1.14 / 1.28 / 1.01 with $0.0045 a share plus 1 bp a side, 3 bp in the harsh row). Every buy and
sell over the same days: the last trade at the bar's close, and the bid and ask 27 seconds later (3 for the 15:55
close-out).

  all-in cost = direction x (ask for a buy, bid for a sell / the backtest's fill - 1)
  not charged = all-in cost - what the rule on record charges for that order

Reading, fixed before the run. ± is two standard errors, each trading day one observation; a figure is past a
line only if it is past it by more than its ±.
  QQQ seat        not charged under 0.5 bp a fill: the backtest's costs hold. Over 1 bp: the seat's edge is in
                  question (at +1 bp its Sharpe since May 2024 is 0.84, and gone at 2.4 bp: Study 100). In between: thin.
  The $5k seats   the same number, reported (they break at 0.5 to 1 bp of extra cost: zoo 7).
  TQQQ / SQQQ     all-in cost at or under the record's charge (1 bp + $0.0045 a share): the record holds. Up to
                  the harsh charge (3 bp + $0.0045): the harsh row, 1.01 since May 2024, is the honest one. Past that:
                  the route's numbers do not hold.
The numbers go to rows 4 and 5 of results/february_review.md and to the real-money review. A fill with no quote
in the 30 seconds before its fill time is left out and counted.

  python research_quotecost.py --rate 21     # on GitHub after 4:16 PM: results/quote_cost.md, quote_cost_fills.csv
  python research_quotecost.py --offline     # self-test on made-up prices and quotes; writes to /tmp only
  python research_quotecost.py --rerender    # the report again from the saved fills
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

import research_tickdelay as TD
import research_ticks as RT
import shadow as SH
import signals
import strategy as S

ROOT = Path(__file__).parent
ET = "America/New_York"
RULE = next(r for r in SH.RULES if r["id"] == "tqqq_hourly")
PER_SHARE = SH.PER_SHARE
FILL_SECONDS = dict(TD.SECONDS_SEEN)                         # decisions 27, minute exits 20, close-out 3
VEHICLE_SECONDS = {"entry": 27.0, "exit": 27.0, "close-out": 3.0}
COLS = ["part", "date", "symbol", "m", "time", "dir", "kind", "shares", "bar_close", "p0", "seconds", "bid", "ask"]


def minute(clock: str) -> int:
    h, mm = clock.split(":")
    return int(h) * 60 + int(mm) - (9 * 60 + 30)


def live_fills(M: pd.DataFrame) -> pd.DataFrame:
    """Part A: the order-delay check's priced fills, with the seconds after the bar at which each order fills."""
    F = M[M["p0"].notna()][["date", "symbol", "m", "time", "dir", "kind", "shares", "bar_close", "p0"]].copy()
    F["seconds"] = F["kind"].map(FILL_SECONDS)
    F.insert(0, "part", "live")
    return F


def vehicle_fills(B: dict, first_day, last_day) -> pd.DataFrame:
    """Part B: every buy and sell of the TQQQ / SQQQ rule on record between the two days (always long one of the two)."""
    qsig = signals.simulate(B["QQQ"], 1.0, S.FLAT_MINUTE, RULE["step"])[0]
    wide = {s: S.day_matrix(B[s]) for s in ("TQQQ", "SQQQ")}
    _, trades = SH.vehicle_returns(qsig, wide, SH.SIZE_MULT, RULE["bps"], RULE["id"], RULE["money"])
    rows = []
    for d, _, inst, _, t_in, _, t_out, ep, xp, shares, _ in trades:
        day = pd.Timestamp(d).date()
        if not (first_day <= day <= last_day):
            continue
        m_out = minute(t_out)
        rows.append(("vehicle", day, inst, minute(t_in), t_in, +1, "entry", shares, ep, np.nan, VEHICLE_SECONDS["entry"]))
        kind = "close-out" if m_out >= S.FLAT_MINUTE else "exit"
        rows.append(("vehicle", day, inst, m_out, t_out, -1, kind, shares, xp, np.nan, VEHICLE_SECONDS[kind]))
    return pd.DataFrame(rows, columns=COLS[:-2])


def read_fill(tape, sym: str, day, m: int, seconds: float, need_p0: bool) -> dict:
    """The bid and ask `seconds` after the bar's close, and (Part B) the last regular on-exchange trade at the close."""
    t0 = TD.bar_close_time(day, m)
    out = {}
    if need_p0:
        out["p0"] = RT.Prints(tape.trades(sym, t0 - pd.Timedelta(seconds=10), t0 + pd.Timedelta(milliseconds=500))).last(t0)
    q = tape.quote(sym, t0 + pd.Timedelta(seconds=seconds))
    out["bid"], out["ask"] = (q["bid"], q["ask"]) if q else (np.nan, np.nan)
    return out


def read_all(tape, F: pd.DataFrame, log=print) -> tuple:
    F = F.sort_values(["date", "m"], ascending=[False, True]).reset_index(drop=True)
    need = {(r.symbol, r.date, int(r.m), float(r.seconds)): (r.part == "vehicle") for r in F.itertuples()}
    got = RT.run_all(list(need), lambda k: read_fill(tape, k[0], k[1], k[2], k[3], need[k]), tape, log=log)
    bid, ask, p0 = [], [], []
    for r in F.itertuples():
        g = got.get((r.symbol, r.date, int(r.m), float(r.seconds)), {})
        bid.append(g.get("bid", np.nan))
        ask.append(g.get("ask", np.nan))
        p0.append(g.get("p0", r.p0) if r.part == "vehicle" else r.p0)
    F["bid"], F["ask"], F["p0"] = bid, ask, p0
    problems = sorted({g["error"] for g in got.values() if "error" in g})
    return F, problems, len(got) < len(need)


def add_costs(F: pd.DataFrame) -> pd.DataFrame:
    F = F.copy()
    fill = F["ask"].where(F["dir"] > 0, F["bid"])
    mid = (F["bid"] + F["ask"]) / 2
    F["all_in"] = F["dir"] * (fill / F["p0"] - 1) * 1e4
    F["half_spread"] = (F["ask"] - F["bid"]) / 2 / mid * 1e4
    F["charged"] = PER_SHARE / F["p0"] * 1e4 + np.where(F["part"] == "vehicle", RULE["bps"], 0.0)
    F["harsh_charged"] = PER_SHARE / F["p0"] * 1e4 + np.where(F["part"] == "vehicle", RULE["harsh"], 0.0)
    F["not_charged"] = F["all_in"] - F["charged"]
    F["usd_not_charged"] = F["shares"] * F["bar_close"] * F["not_charged"] / 1e4
    return F


def mean_pm(x: pd.Series, dates) -> tuple:
    mu, se = TD.mean_se(x, dates)
    return mu, 2 * se


def pm(x: pd.Series, dates) -> str:
    mu, e = mean_pm(x, dates)
    return "n/a" if mu != mu else f"{mu:+.2f} ± {e:.2f}"


def read_qqq(mu: float, e: float) -> str:
    if mu != mu:
        return "too few fills to read"
    if mu + e < 0.5:
        return "under 0.5 bp: the backtest's costs hold"
    if mu - e > 1.0:
        return "over 1 bp: the seat's edge is in question"
    if mu - e > 0.5:
        return "between 0.5 and 1 bp: thin"
    return "not clearly under 0.5 bp: read with its ±"


def read_vehicle(all_in: float, e: float, charged: float, harsh: float) -> str:
    if all_in != all_in:
        return "too few fills to read"
    if all_in - e > harsh:
        return "past the harsh charge: the route's numbers do not hold"
    if all_in - e > charged:
        return "past the record's charge: the harsh row is the honest one"
    return "at or under the record's charge: the record holds"


def render(F: pd.DataFrame, n_days: int, span: tuple, feed: str, problems: list, cut_short: bool, requests: int = 0) -> list:
    F = add_costs(F)
    have = F[F["all_in"].notna()]
    A, B = have[have["part"] == "live"], have[have["part"] == "vehicle"]
    L = ["# What real orders cost, at the real bid and ask (Study 246)", "",
         f"{span[0]} to {span[1]} ({n_days} trading days). A realism check of rules on record: no new trials, nothing in the bot changed.", "",
         "Each order is priced where a market order really fills: at the ask for a buy and the bid for a sell, at the moment the bot's "
         "order fills (27 seconds after the bar at a decision, 20 for a minute exit, 3 for the 15:55 close-out). **All-in cost** is that "
         "price against the backtest's fill, the last trade of the bar. The backtest already charges $0.0045 a share; **not charged** is "
         "what is left. Above zero means real orders cost more than the backtest says. 1 bp is 0.01%. ± is two standard errors, each "
         "trading day one observation.", ""]
    if cut_short:
        L += ["**This run was cut short by its time limit: the oldest days are missing.**", ""]
    L += ["## The live rules", "",
          "| Seat | Fills | Half the bid-ask spread, bp (middle) | All-in cost, bp | The backtest charges, bp | Not charged, bp | Not charged, $ per 40 days | Reading |",
          "|---|---|---|---|---|---|---|---|"]
    for sym in SH.SEAT_SYMBOLS + ["All seats"]:
        g = A if sym == "All seats" else A[A["symbol"] == sym]
        if len(g) < 3:
            L.append(f"| {sym} | {len(g)} | n/a | n/a | n/a | n/a | n/a | |")
            continue
        mu, e = mean_pm(g["not_charged"], g["date"])
        name = sym if sym == "All seats" else f"{sym} (${SH.SEAT_MONEY[sym]:,})"
        L.append(f"| {name} | {len(g):,} | {g['half_spread'].median():.2f} | {pm(g['all_in'], g['date'])} | {g['charged'].mean():.2f} | "
                 f"{pm(g['not_charged'], g['date'])} | {TD.usd(float(g['usd_not_charged'].sum()) * 40 / n_days)} | "
                 f"{read_qqq(mu, e) if sym == 'QQQ' else ''} |")
    L += ["", "By kind of order, all seats, and QQQ alone:", "", "| Order | Fills | All-in cost, bp | QQQ fills | QQQ all-in cost, bp | QQQ half spread, bp (middle) |",
          "|---|---|---|---|---|---|"]
    for kind in TD.KINDS:
        g, q = A[A["kind"] == kind], A[(A["kind"] == kind) & (A["symbol"] == "QQQ")]
        L.append(f"| {kind} | {len(g):,} | {pm(g['all_in'], g['date'])} | {len(q):,} | {pm(q['all_in'], q['date'])} | "
                 f"{'n/a' if not len(q) else format(q['half_spread'].median(), '.2f')} |")
    L += ["", "## The TQQQ / SQQQ route", "",
          f"The rule on record charges $0.0045 a share plus {RULE['bps']:.0f} bp on every buy and sell ({RULE['harsh']:.0f} bp in its harsh row).", "",
          "| Fund | Fills | Price (middle) | Half the bid-ask spread, bp (middle) | All-in cost, bp | The record charges, bp | The harsh row charges, bp | Reading |",
          "|---|---|---|---|---|---|---|---|"]
    for sym in ("TQQQ", "SQQQ", "Both"):
        g = B if sym == "Both" else B[B["symbol"] == sym]
        if len(g) < 3:
            L.append(f"| {sym} | {len(g)} | n/a | n/a | n/a | n/a | n/a | |")
            continue
        mu, e = mean_pm(g["all_in"], g["date"])
        L.append(f"| {sym} | {len(g):,} | ${g['p0'].median():,.2f} | {g['half_spread'].median():.2f} | {pm(g['all_in'], g['date'])} | "
                 f"{g['charged'].mean():.2f} | {g['harsh_charged'].mean():.2f} | {read_vehicle(mu, e, float(g['charged'].mean()), float(g['harsh_charged'].mean())) if sym == 'Both' else ''} |")
    L += ["", "By kind of order: " + "; ".join(f"{k} {pm(B[B['kind'] == k]['all_in'], B[B['kind'] == k]['date'])} bp ({int((B['kind'] == k).sum()):,})"
                                                for k in ("entry", "exit", "close-out")) + ".", "",
          "## Checks", "",
          f"- Fills priced: {len(A):,} of {int((F['part'] == 'live').sum()):,} for the live rules, {len(B):,} of {int((F['part'] == 'vehicle').sum()):,} for the "
          f"TQQQ / SQQQ route (the rest had no quote in the 30 seconds before their fill time, or no trade at the bar's close).",
          f"- Quotes with the ask below the bid are left out. Price feed: {feed}. Requests sent: {requests:,}.",
          f"- Problems: {len(problems)}" + ("" if not problems else " (" + "; ".join(problems[:4]) + ")")]
    return L


def save(F: pd.DataFrame, L: list, out: Path, meta: dict):
    out.mkdir(parents=True, exist_ok=True)
    (out / "quote_cost.md").write_text("\n".join(L) + "\n")
    f = F.copy()
    for k, v in meta.items():
        f[k] = v
    f.round(6).to_csv(out / "quote_cost_fills.csv", index=False)


def run(M: pd.DataFrame, B: dict, tape, out: Path, feed: str = "sip", log=print) -> pd.DataFrame:
    A = live_fills(M)
    first_day, last_day = min(A["date"]), max(A["date"])
    n_days = int(M["n_days"].iloc[0]) if "n_days" in M.columns else A["date"].nunique()
    span = (str(M["first_day"].iloc[0]), str(M["last_day"].iloc[0])) if "first_day" in M.columns else (str(first_day), str(last_day))
    V = vehicle_fills(B, first_day, last_day)
    log(f"{len(A):,} live fills, {len(V):,} TQQQ / SQQQ fills, {first_day} to {last_day}")
    F, problems, cut_short = read_all(tape, pd.concat([A, V], ignore_index=True), log)
    L = render(F, n_days, span, feed, problems, cut_short, getattr(tape, "requests", 0))
    save(F, L, out, {"n_days": n_days, "first_day": span[0], "last_day": span[1], "feed": feed, "cut_short": cut_short,
                     "requests": getattr(tape, "requests", 0)})
    log("\n".join(L))
    return F


def rerender(out: Path) -> int:
    F = pd.read_csv(out / "quote_cost_fills.csv")
    F["date"] = pd.to_datetime(F["date"]).dt.date
    L = render(F[COLS], int(F["n_days"].iloc[0]), (str(F["first_day"].iloc[0]), str(F["last_day"].iloc[0])), str(F["feed"].iloc[0]), [],
               bool(F["cut_short"].iloc[0]), int(F["requests"].iloc[0]))
    (out / "quote_cost.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


class MadeUpTape:
    """Offline: the last trade at a bar's close is the bar's close; the quote `seconds` later sits around
    close x (1 + drift bp) with the given spread in dollars."""

    def __init__(self, B: dict, drift_bp: float = 0.0, spread: float = 0.02, stop_after: int | None = None):
        self.wide = {s: S.day_matrix(b) for s, b in B.items()}
        self.drift, self.spread, self.requests, self.stop_after = drift_bp, spread, 0, stop_after

    def expired(self) -> bool:
        return self.stop_after is not None and self.requests >= self.stop_after

    def _close(self, sym, t):
        d, m = t.date(), int((t.hour * 60 + t.minute) - (9 * 60 + 30))
        w = self.wide[sym]
        return float(w.at[d, m]) if d in w.index and m in w.columns and np.isfinite(w.at[d, m]) else None

    def trades(self, sym, start, end):
        self.requests += 1
        t0 = start + pd.Timedelta(seconds=10)
        p = self._close(sym, t0)
        if p is None:
            return pd.DataFrame(columns=TD.TICK_COLS)
        df = pd.DataFrame([(t0 - pd.Timedelta(seconds=1), p, "Q", ["@"], "C"), (t0 - pd.Timedelta(seconds=2), p * 1.04, TD.OFF_EXCHANGE, ["@"], "C")],
                          columns=TD.TICK_COLS)
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        return df

    def quote(self, sym, t, lookback: float = 30.0):
        self.requests += 1
        p = self._close(sym, t.floor("min"))
        if p is None:
            return None
        mid = p * (1 + self.drift / 1e4)
        return {"bid": mid - self.spread / 2, "ask": mid + self.spread / 2, "time": t}


def selftest() -> int:
    fails = []

    def check(name, ok, detail=""):
        print(f"{'ok  ' if ok else 'FAIL'} {name}" + (f"  ({detail})" if detail and not ok else ""))
        if not ok:
            fails.append(name)

    quiet = lambda *a: None
    B, IEX, _ = SH.load_offline()
    days = TD.trading_days(B["QQQ"], 40, pd.Timestamp("2026-12-18").date())
    Fl, _ = TD.all_fills({s: B[s] for s in SH.SEAT_SYMBOLS}, IEX, days, quiet)
    M = TD.measure(Fl, TD.made_up_ticks({s: B[s] for s in SH.SEAT_SYMBOLS}), log=quiet)
    M["n_days"], M["first_day"], M["last_day"] = len(days), str(days[0]), str(days[-1])
    A = live_fills(M)
    check("part A is the order-delay check's fills, each with its seconds", len(A) == int(M["p0"].notna().sum())
          and set(A["seconds"]) <= {27.0, 20.0, 3.0} and (A.loc[A["kind"] == "close-out", "seconds"] == 3.0).all()
          and (A.loc[A["kind"] == "minute exit", "seconds"] == 20.0).all())
    V = vehicle_fills(B, days[0], days[-1])
    qsig = signals.simulate(B["QQQ"], 1.0, S.FLAT_MINUTE, RULE["step"])[0]
    _, trades = SH.vehicle_returns(qsig, {s: S.day_matrix(B[s]) for s in ("TQQQ", "SQQQ")}, SH.SIZE_MULT, RULE["bps"], RULE["id"], RULE["money"])
    in_span = [t for t in trades if str(days[0]) <= t[0] <= str(days[-1])]
    check("part B: a buy and a sell for every trade of the rule on record, always long TQQQ or SQQQ",
          len(V) == 2 * len(in_span) and len(in_span) > 5 and set(V["symbol"]) <= {"TQQQ", "SQQQ"} and int(V["dir"].sum()) == 0
          and (V.loc[V["kind"] == "close-out", "m"] == S.FLAT_MINUTE).all() and (V.loc[V["kind"] != "close-out", "m"] % 60 == 30).all())
    # no drift, a 2-cent spread: every order pays half the spread
    F, problems, cut = read_all(MadeUpTape(B, 0.0, 0.02), pd.concat([A, V], ignore_index=True), quiet)
    C = add_costs(F)
    live, veh = C[C["part"] == "live"], C[C["part"] == "vehicle"]
    check("with no move, an order pays half the spread", not problems and not cut and C["all_in"].notna().all()
          and np.allclose(veh["all_in"], 0.01 / veh["p0"] * 1e4, atol=1e-6) and np.allclose(veh["half_spread"], veh["all_in"], atol=1e-3))
    check("the live fills' reference is the trade price already on file", np.allclose(live["all_in"], live["dir"] * ((live["bar_close"] + live["dir"] * 0.01) / live["p0"] - 1) * 1e4, atol=1e-6))
    check("not charged is the all-in cost less $0.0045 a share (plus 1 bp on the TQQQ / SQQQ route)",
          np.allclose(live["not_charged"], live["all_in"] - PER_SHARE / live["p0"] * 1e4) and np.allclose(veh["charged"], PER_SHARE / veh["p0"] * 1e4 + RULE["bps"])
          and np.allclose(veh["harsh_charged"] - veh["charged"], RULE["harsh"] - RULE["bps"]))
    # prices 3 bp higher at fill time: buys pay 3 bp more, sells get 3 bp more
    C3 = add_costs(read_all(MadeUpTape(B, 3.0, 0.0), V, quiet)[0])
    check("a price that rose 3 bp costs a buy 3 bp and pays a sell 3 bp", np.allclose(C3.loc[C3["dir"] > 0, "all_in"], 3.0, atol=1e-6)
          and np.allclose(C3.loc[C3["dir"] < 0, "all_in"], -3.0, atol=1e-6))
    check("the readings follow the rule", read_qqq(0.1, 0.2).startswith("under 0.5") and read_qqq(1.5, 0.3).startswith("over 1")
          and read_qqq(0.8, 0.1).startswith("between") and read_qqq(0.45, 0.2).startswith("not clearly")
          and read_vehicle(0.9, 0.2, 1.05, 3.05).startswith("at or under") and read_vehicle(2.0, 0.3, 1.05, 3.05).startswith("past the record")
          and read_vehicle(4.0, 0.5, 1.05, 3.05).startswith("past the harsh") and read_vehicle(1.2, 0.3, 1.05, 3.05).startswith("at or under"))
    L = render(F, len(days), (str(days[0]), str(days[-1])), "made up", [], False, 9)
    text = "\n".join(L)
    check("the report: both parts, no long dash, no missing number", "## The live rules" in text and "## The TQQQ / SQQQ route" in text
          and chr(8212) not in text and "nan" not in text.lower() and "| Both |" in text)
    short, _, cut = read_all(MadeUpTape(B, 0.0, 0.02, stop_after=30), pd.concat([A, V], ignore_index=True), quiet)
    check("a run cut short keeps the newest days and is flagged", cut and short["bid"].notna().sum() < len(short)
          and short.loc[short["bid"].notna(), "date"].max() == max(short["date"]))
    import contextlib
    import io
    tmp = Path("/tmp/quotecost_selftest")
    with contextlib.redirect_stdout(io.StringIO()):
        run(M, B, MadeUpTape(B, 1.0, 0.02), tmp, "made up", quiet)
        one = (tmp / "quote_cost.md").read_text()
        rerender(tmp)
    two = (tmp / "quote_cost.md").read_text()
    diff = [x for x, y in zip(one.splitlines(), two.splitlines()) if x != y and not x.startswith("- Problems")]
    check("the report rebuilt from the saved fills is the same report", not diff and len(one.splitlines()) == len(two.splitlines()), diff[0][:200] if diff else "")
    print(f"\n{'ALL CHECKS PASS' if not fails else str(len(fails)) + ' FAILED: ' + '; '.join(fails)}")
    return 1 if fails else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rate", type=float, default=21.0)
    ap.add_argument("--hours", type=float, default=5.4)
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--rerender", action="store_true")
    ap.add_argument("--feed", default="sip")
    args = ap.parse_args(argv)
    if args.rerender:
        return rerender(Path("/tmp/quotecost_selftest") if args.offline else ROOT / "results")
    if args.offline:
        return selftest()
    if SH.market_hours():
        print("Held: research does not run Monday to Friday 7:55-16:10 New York time.")
        return 0
    from data import load_history
    M = pd.read_csv(ROOT / "results" / "tick_delay_fills.csv")
    M["date"] = pd.to_datetime(M["date"]).dt.date
    last = max(M["date"])
    B = {}
    for sym in ("QQQ", "TQQQ", "SQQQ"):
        b = SH.retry(lambda: load_history(sym, 2016), sym)
        keep = b[b.index < pd.Timestamp(last, tz=ET) + pd.Timedelta(days=1)]
        keep.attrs = dict(b.attrs)
        B[sym] = keep
        print(f"{sym}: {len(keep):,} full-market minute bars, {keep.index[0].date()} to {keep.index[-1].date()}", flush=True)
    tape = RT.Tape(args.rate, feed=args.feed, stop_at=RT.stop_time(args.hours))
    print(f"{args.rate:.0f} requests a minute, stops at {tape.stop_at:%H:%M}", flush=True)
    probe = tape.quote("QQQ", TD.bar_close_time(sorted(set(M["date"]))[-2], 30) + pd.Timedelta(seconds=27))
    print(f"probe: QQQ quote read: {'yes' if probe else 'NO'}", flush=True)
    if not probe:
        print("no quote for the probe: stopping", flush=True)
        return 1
    F = run(M, B, tape, ROOT / "results", args.feed, log=lambda *a: print(*a, flush=True))
    return 0 if F["bid"].notna().mean() > 0.5 else 1


if __name__ == "__main__":
    sys.exit(main())
