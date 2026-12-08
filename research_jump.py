"""
Studies 244 and 245: go with the closing-auction jump. Written 2026-12-07, before the first run.
Kyle asked for five new studies on Dec 7. Research only: reads prices, places no orders, changes nothing in the bot.

Why. At 15:55:00 Nasdaq stops taking market-on-close orders and starts publishing its closing-auction order
imbalance every second. The close-out check (results/closeout_check.md) found prices jumping in that first
second: since October 2018 it holds 35% to 49% of the whole minute's move, 56% to 87% in the last year, against
a fifth or less before the cutoff moved there. A jump made by a published imbalance is information the auction
still has to absorb, so the price may keep going. A look at the OLDER HALF ONLY (close-outs before 2024-05-01
in results/closeout_fills.csv, the days a seat held a position): going with the first 3 seconds' move for the
next 57 seconds made +0.86 bp on QQQ (two standard errors 0.78), +1.04 on SPY (0.70), +1.02 on XLK (0.71),
+0.68 on SMH (0.84), +1.21 on TSLA (1.52), before any cost. 1 bp is 0.01%. Nothing after 2024-05-01 was looked at.

Rules, fixed before the run.
  Days      every weekday from 2020-07-01 to the last complete day (one night of the free data limit decides
            the start). Pick half: before 2024-05-01. Unseen half: after.
  Prices    the last regular on-exchange trade at a moment (research_ticks.Prints).
  Jump      J = price at 15:55:03 / price at 15:55:00 - 1.
  Entry     "any jump": |J| is at least 1 bp.
            "big jump": |J| is at least 1 bp and at least the middle |J| of that symbol's previous 60 readings
            (it needs 20; only earlier days are used).
            Side: with the jump. Buy if J > 0, sell short if J < 0.
  Order     sent at 15:55:05, two seconds after the jump is read.
  Fill      realistic: the worst regular on-exchange print in the two seconds after the order (the highest for
            a buy, the lowest for a sell; with no print in those two seconds, the last price at their end),
            plus $0.0045 a share each way, the project's commission and slippage.
  Exit      "out 15:59": a market order at 15:59:00. "out 15:56": at 15:56:00. Filled the same way: the worst
            print of the two seconds after it.
  Harsh     the protocol's extra cost on top: 1 bp a side for the ETFs, 3 bp a side for the stocks.
  Trials    each symbol x {any jump, big jump} x {out 15:59, out 15:56}, and the same four for the study's
            symbols together (a day's return is the average over the symbols; a symbol that did not trade
            counts as zero).
            Study 244: QQQ SPY XLK SMH: 20 trials.
            Study 245: TSLA AAPL MSFT NVDA AMZN, the five largest Nasdaq-listed stocks today, a list picked
            with hindsight (the caveat of Study 9): 24 trials.
  Returns   per dollar of position, no leverage (the Sharpe does not depend on size). Dollar figures in the
            report are for $100,000 of position.
  Reading   research_score.py's two bars: deflated Sharpe above 0.95 on the pick half given every trial on
            record, then a Sharpe of at least 1.0 on the unseen half at realistic fills and above zero at harsh.
Shown beside the trials, not trials themselves: the same trades at neutral fills (the last print at the order
time), so what the fill model costs is in plain sight; the size of the jump by year; the move after the jump
by size of jump.
What a pass would mean: a $5k paper probe seat with Kyle's OK, after a check that the bot can read the jump from
its own free feed (IEX), which this study does not test. What it would not mean: a change to any live seat.

  python research_jump.py --group etf --rate 50       # on GitHub after 4:16 PM: results/jump_etf_*
  python research_jump.py --group stocks --rate 60
  python research_jump.py --offline                   # self-test, then a made-up tape; writes to /tmp only
  python research_jump.py --group etf --rerender      # the report again from results/jump_etf_readings.csv
"""
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
import research_ticks as RT

ROOT = Path(__file__).parent
FIRST_DAY = "2020-07-01"
GROUPS = {"etf": ("study244-closing-jump-etfs", ["QQQ", "SPY", "XLK", "SMH"], 1.0, "The four funds together"),
          "stocks": ("study245-closing-jump-stocks", ["TSLA", "AAPL", "MSFT", "NVDA", "AMZN"], 3.0, "The five stocks together")}
MIN_JUMP = 1.0            # bp
LOOKBACK, MIN_HISTORY = 60, 20
PER_SHARE = 0.0045
ENTRIES = ("any jump", "big jump")
EXITS = {"out 15:59": "x59", "out 15:56": "x56"}
FIELDS = ["p0", "p3", "e_last", "e_hi", "e_lo", "x56_last", "x56_hi", "x56_lo", "nA", "x59_last", "x59_hi", "x59_lo", "nB"]
MONEY = 100_000


# ---------------------------------------------------------------- reading the tape

def read_day(tape, sym: str, day) -> dict:
    """One symbol on one day: the prices this study needs, from two short windows of trades."""
    t = lambda hms: RT.at(day, hms)
    A = RT.Prints(tape.trades(sym, t("15:54:55"), t("15:56:02.5")))
    p0 = A.last(t("15:55:00"))
    if not p0 == p0:
        return {"none": True}                       # a holiday, a half day, or nothing printed just before 15:55
    row = {"p0": p0, "p3": A.last(t("15:55:03")), "e_last": A.last(t("15:55:05")), "e_hi": A.worst(t("15:55:05"), +1),
           "e_lo": A.worst(t("15:55:05"), -1), "x56_last": A.last(t("15:56:00")), "x56_hi": A.worst(t("15:56:00"), +1),
           "x56_lo": A.worst(t("15:56:00"), -1), "nA": len(A)}
    B = RT.Prints(tape.trades(sym, t("15:58:58"), t("15:59:02.5")))
    row.update({"x59_last": B.last(t("15:59:00")), "x59_hi": B.worst(t("15:59:00"), +1), "x59_lo": B.worst(t("15:59:00"), -1), "nB": len(B)})
    return row


def read_all(tape, symbols: list, days: list, log=print) -> tuple:
    keys = [(sym, d) for d in days for sym in symbols]
    got = RT.run_all(keys, lambda k: read_day(tape, k[0], k[1]), tape, log=log)
    rows = [{"date": d, "symbol": sym, **r} for (sym, d), r in got.items() if "p0" in r]
    problems = sorted({r["error"] for r in got.values() if "error" in r})
    reached = {d for (_, d) in got}
    return pd.DataFrame(rows, columns=["date", "symbol"] + FIELDS), problems, len(got) < len(keys), (min(reached) if reached else None)


# ---------------------------------------------------------------- the rules

def decide(Rd: pd.DataFrame) -> pd.DataFrame:
    """Adds to one symbol's readings (oldest first): jump in bp, the side, and whether each entry rule trades.
    The "big jump" bar is the middle |jump| of the previous LOOKBACK readings: earlier days only."""
    d = Rd.sort_values("date").reset_index(drop=True).copy()
    d["jump"] = (d["p3"] / d["p0"] - 1) * 1e4
    usual = d["jump"].abs().shift(1).rolling(LOOKBACK, min_periods=MIN_HISTORY).median()
    d["side"] = np.sign(d["jump"]).fillna(0).astype(int)
    d["any jump"] = d["jump"].abs() >= MIN_JUMP
    d["big jump"] = d["any jump"] & usual.notna() & (d["jump"].abs() >= usual)
    d["usual"] = usual
    return d


def trade_returns(d: pd.DataFrame, exit_key: str, extra_bp: float = 0.0, neutral: bool = False) -> pd.Series:
    """Return per dollar of position for a trade with the jump on every row of d (the entry rule picks the rows
    afterwards). Realistic: buy at the highest print after the order and sell at the lowest after the exit
    (the reverse for a short), $0.0045 a share each way, plus extra_bp a side. Neutral: last prints, same commission."""
    long = d["side"] > 0
    if neutral:
        entry, exit_ = d["e_last"], d[f"{exit_key}_last"]
    else:
        entry = d["e_hi"].where(long, d["e_lo"])
        exit_ = d[f"{exit_key}_lo"].where(long, d[f"{exit_key}_hi"])
    gross = d["side"] * (exit_ / entry - 1)
    return gross - PER_SHARE / entry - PER_SHARE / exit_ - 2 * extra_bp / 1e4


def daily_returns(readings: pd.DataFrame, symbols: list, harsh_bp: float, together: str) -> tuple:
    """Every trial's daily return (zero on a day without a trade), on the days any symbol has a reading."""
    cal = sorted(set(readings["date"]))
    cols, trades = {}, []
    for sym in symbols:
        d = decide(readings[readings["symbol"] == sym])
        for entry in ENTRIES:
            for exit_name, key in EXITS.items():
                take = d[entry] & d[[f"{key}_last", f"{key}_hi", f"{key}_lo", "e_hi", "e_lo", "e_last"]].notna().all(axis=1)
                for label, kw in (("(real)", {}), ("(harsh)", {"extra_bp": harsh_bp}), ("(neutral fills)", {"neutral": True})):
                    r = trade_returns(d, key, **kw).where(take, 0.0)
                    cols[f"{sym} {entry}, {exit_name} {label}"] = pd.Series(r.values, index=d["date"].values).reindex(cal, fill_value=0.0)
                t = d[take].assign(symbol=sym, entry=entry, exit=exit_name, real=trade_returns(d, key)[take] * 1e4,
                                   neutral=trade_returns(d, key, neutral=True)[take] * 1e4)
                trades.append(t[["date", "symbol", "entry", "exit", "side", "jump", "real", "neutral"]])
    D = pd.DataFrame(cols, index=cal)
    for entry in ENTRIES:
        for exit_name in EXITS:
            for label in ("(real)", "(harsh)", "(neutral fills)"):
                D[f"{together} {entry}, {exit_name} {label}"] = D[[f"{s} {entry}, {exit_name} {label}" for s in symbols]].mean(axis=1)
    return D, (pd.concat(trades, ignore_index=True) if trades else pd.DataFrame())


# ---------------------------------------------------------------- the report

def sharpe(r: pd.Series) -> float:
    r = r.dropna()
    sd = float(r.std(ddof=1)) if len(r) > 20 else 0.0
    return float(r.mean() / sd * math.sqrt(252)) if sd > 1e-12 else float("nan")     # the same return every day has no Sharpe


def num(v: float, f: str = "+.2f") -> str:
    return "n/a" if v != v else format(v, f)


def pm(x: pd.Series) -> str:
    x = x.dropna()
    return "n/a" if len(x) < 3 else f"{x.mean():+.2f} ± {2 * x.std(ddof=1) / math.sqrt(len(x)):.2f}"


def render(readings: pd.DataFrame, group: str, problems: list, cut_short: bool, oldest, requests: int = 0) -> tuple:
    study, symbols, harsh_bp, together = GROUPS[group]
    D, T = daily_returns(readings, symbols, harsh_bp, together)
    cal = list(D.index)
    unseen = pd.Index(cal) >= R.UNSEEN_FROM
    L = [f"# Go with the 15:55 jump: {', '.join(symbols)} ({study})", "",
         f"{cal[0]} to {cal[-1]} ({len(cal):,} trading days: {int((~unseen).sum()):,} before May 2024, {int(unseen.sum()):,} since). "
         "Research only: no orders, nothing in the bot changed.", "",
         "The rule: read the price move of the first 3 seconds after 15:55:00, the moment Nasdaq starts publishing its "
         "closing-auction imbalance. If it is at least 1 bp (0.01%), go with it at 15:55:05 and get out at 15:59:00 or 15:56:00. "
         "\"Big jump\" also asks for a jump at least as big as that symbol's usual one over its last 60 days. "
         "**Realistic** fills pay the worst print of the two seconds after each order, plus $0.0045 a share. **Harsh** adds "
         f"{harsh_bp:.0f} bp on every buy and sell. \"Neutral\" fills at the last print and is only there to show what the fill model costs. "
         "Sharpe is return per unit of risk; above 1.0 is good.", ""]
    if cut_short:
        L += [f"**This run was cut short by its time limit: it reached back to {oldest}. The older days are missing.**", ""]
    L += ["## The answer", "",
          "The two bars are applied by research_score.py (its table is in the score file). Here: every trial's own numbers.", "",
          "| Trial | Trades | Days traded | Won | Per trade, neutral fills, bp | Per trade, realistic, bp | Sharpe before May 2024 | "
          f"Sharpe since | Sharpe since, harsh | $ per 40 days on ${MONEY:,}, since May 2024 |", "|---|---|---|---|---|---|---|---|---|---|"]
    names = [f"{s} {e}, {x}" for s in symbols + [together] for e in ENTRIES for x in EXITS]
    for name in names:
        real, harsh = D[f"{name} (real)"], D[f"{name} (harsh)"]
        if name.startswith(together):
            entry, exit_name = name[len(together) + 1:].split(", ")
            t = T[(T["entry"] == entry) & (T["exit"] == exit_name)] if len(T) else T
            traded = float((real != 0).mean())
        else:
            sym, rest = name.split(" ", 1)
            entry, exit_name = rest.split(", ")
            t = T[(T["symbol"] == sym) & (T["entry"] == entry) & (T["exit"] == exit_name)] if len(T) else T
            traded = len(t) / len(cal)
        L.append(f"| {name} | {len(t):,} | {traded:.0%} | {'n/a' if not len(t) else format(float((t['real'] > 0).mean()), '.0%')} | "
                 f"{pm(t['neutral']) if len(t) else 'n/a'} | {pm(t['real']) if len(t) else 'n/a'} | {num(sharpe(real[~unseen]))} | "
                 f"{num(sharpe(real[unseen]))} | {num(sharpe(harsh[unseen]))} | {RT.TD.usd(float(real[unseen].mean()) * MONEY * 40) if unseen.any() else 'n/a'} |")
    L += ["", "\"Per trade\" is the average over the whole period, ± two standard errors. \"Together\" rows count each symbol's trade.", "",
          "## How big the jump is", "", "The middle size of the first 3 seconds' move after 15:55:00, bp, and how often it is 1 bp or more.", "",
          "| Year | " + " | ".join(symbols) + " |", "|---|" + "---|" * len(symbols)]
    Rd = readings.assign(jump=(readings["p3"] / readings["p0"] - 1) * 1e4, year=readings["date"].astype(str).str[:4])
    for y in sorted(set(Rd["year"])):
        cells = []
        for sym in symbols:
            j = Rd[(Rd["year"] == y) & (Rd["symbol"] == sym)]["jump"].abs()
            cells.append(f"{j.median():.1f} ({(j >= MIN_JUMP).mean():.0%})" if len(j) else "none")
        L.append(f"| {y} | " + " | ".join(cells) + " |")
    L += ["", "## What happens after the jump", "",
          "Going with the jump from the last print at 15:55:03, before any cost: the move to 15:55:05, to 15:56:00 and to 15:59:00, bp, "
          "by size of jump. A description, not a trial.", "",
          "| Days | Jump | Readings | To 15:55:05 | To 15:56:00 | To 15:59:00 |", "|---|---|---|---|---|---|"]
    Rd["side"] = np.sign(Rd["jump"])
    for a in ("e_last", "x56_last", "x59_last"):
        Rd[f"go_{a}"] = Rd["side"] * (Rd[a] / Rd["p3"] - 1) * 1e4
    Rd["half"] = np.where(pd.Index(Rd["date"]) >= R.UNSEEN_FROM, "since May 2024", "before May 2024")
    for half in ("before May 2024", "since May 2024"):
        for lo, hi, label in ((MIN_JUMP, 2, "1 to 2 bp"), (2, 5, "2 to 5 bp"), (5, 1e9, "5 bp or more"), (0, MIN_JUMP, "under 1 bp (no trade)")):
            g = Rd[(Rd["half"] == half) & (Rd["jump"].abs() >= lo) & (Rd["jump"].abs() < hi) & (Rd["side"] != 0)]
            L.append(f"| {half} | {label} | {len(g):,} | {pm(g['go_e_last'])} | {pm(g['go_x56_last'])} | {pm(g['go_x59_last'])} |")
    priced = readings[["x59_last", "x59_hi", "x59_lo", "e_hi", "e_lo"]].notna().all(axis=1)
    L += ["", "## Checks", "",
          f"- Readings: {len(readings):,} symbol-days with a price at 15:55:00, of which {int(priced.sum()):,} have every price a trade needs. "
          f"Middle number of prints: {int(readings['nA'].median()) if len(readings) else 0:,} in the 67 seconds around 15:55, "
          f"{int(readings['nB'].median()) if len(readings) else 0:,} in the 4 seconds around 15:59.",
          f"- Weekdays with no reading for any symbol (holidays and half days) are left out. Requests sent: {requests:,}.",
          f"- Problems: {len(problems)}" + ("" if not problems else " (" + "; ".join(problems[:4]) + ")")]
    return L, D


def save(readings: pd.DataFrame, group: str, L: list, D: pd.DataFrame, out: Path, meta: dict | None = None):
    out.mkdir(parents=True, exist_ok=True)
    (out / f"jump_{group}_summary.md").write_text("\n".join(L) + "\n")
    D.round(8).to_csv(out / f"jump_{group}_daily_returns.csv")
    r = readings.copy()
    for k, v in (meta or {}).items():
        r[k] = v
    r.to_csv(out / f"jump_{group}_readings.csv", index=False)


def run(group: str, tape, days: list, out: Path, log=print) -> pd.DataFrame:
    study, symbols, _, _ = GROUPS[group]
    readings, problems, cut_short, oldest = read_all(tape, symbols, days, log)
    if readings.empty:
        log("no readings at all")
        return readings
    L, D = render(readings, group, problems, cut_short, oldest, getattr(tape, "requests", 0))
    save(readings, group, L, D, out, {"cut_short": cut_short, "oldest": str(oldest), "requests": getattr(tape, "requests", 0)})
    log("\n".join(L))
    return readings


def rerender(group: str, out: Path) -> int:
    r = pd.read_csv(out / f"jump_{group}_readings.csv")
    r["date"] = pd.to_datetime(r["date"]).dt.date
    L, D = render(r[["date", "symbol"] + FIELDS], group, [], bool(r["cut_short"].iloc[0]), r["oldest"].iloc[0], int(r["requests"].iloc[0]))
    (out / f"jump_{group}_summary.md").write_text("\n".join(L) + "\n")
    D.round(8).to_csv(out / f"jump_{group}_daily_returns.csv")
    print("\n".join(L))
    return 0


# ---------------------------------------------------------------- offline

class MadeUpTape:
    """A tape with known answers. plan(sym, day) -> None (no trading that day) or
    (jump_bp, move_to_1556_bp, move_to_1559_bp, spread): the price is 100 until 15:55:00, steps by the jump at
    15:55:01, and then moves WITH the jump's sign by the two given amounts; every later moment prints at
    mid + spread/2 and mid - spread/2."""

    def __init__(self, plan, stop_after: int | None = None):
        self.plan, self.requests, self.stop_after = plan, 0, stop_after

    def expired(self) -> bool:
        return self.stop_after is not None and self.requests >= self.stop_after

    def trades(self, sym, start, end):
        self.requests += 1
        day = start.date()
        p = self.plan(sym, day)
        if p is None:
            return pd.DataFrame(columns=RT.TD.TICK_COLS)
        jump, m56, m59, spread = p
        s = 1 if jump >= 0 else -1
        after = 100.0 * (1 + jump / 1e4)
        t = lambda hms: RT.at(day, hms)
        pts = [(t("15:54:57"), 100.0, 0.0), (t("15:55:01"), after, 0.0), (t("15:55:04"), after, 0.0), (t("15:55:05.5"), after, spread),
               (t("15:55:59"), after * (1 + s * m56 / 1e4), 0.0), (t("15:56:00.5"), after * (1 + s * m56 / 1e4), spread),
               (t("15:58:59"), after * (1 + s * m59 / 1e4), 0.0), (t("15:59:00.5"), after * (1 + s * m59 / 1e4), spread)]
        rows = []
        for ts, mid, sp in pts:
            if not (start <= ts <= end):
                continue
            for px in ({mid} if sp == 0 else {mid + sp / 2, mid - sp / 2}):
                rows.append((ts, px, "Q", ["@"], "C"))
            rows.append((ts + pd.Timedelta(milliseconds=5), mid * 1.05, RT.TD.OFF_EXCHANGE, ["@"], "C"))      # must be ignored
        df = pd.DataFrame(rows, columns=RT.TD.TICK_COLS)
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        return df


def selftest() -> int:
    fails = []

    def check(name, ok, detail=""):
        print(f"{'ok  ' if ok else 'FAIL'} {name}" + (f"  ({detail})" if detail and not ok else ""))
        if not ok:
            fails.append(name)

    quiet = lambda *a: None
    days = RT.weekdays("2026-09-01", "2026-12-04")
    holiday = days[5]
    cost = 2 * PER_SHARE / 100.0 * 1e4                 # about 0.9 bp on a $100 price, both ways
    near = lambda a, b, tol=0.02: abs(a - b) < tol

    # 1. one symbol, no spread: +5 bp jump, then +1 bp by 15:56 and +3 bp by 15:59
    tape = MadeUpTape(lambda sym, d: None if d == holiday else (5.0, 1.0, 3.0, 0.0))
    Rd, problems, cut, oldest = read_all(tape, ["QQQ"], days, quiet)
    check("a holiday has no reading; every other weekday has one", len(Rd) == len(days) - 1 and not problems and not cut)
    d = decide(Rd)
    check("the jump is read in bp, off-exchange prints ignored", near(d["jump"].iloc[0], 5.0, 1e-6) and (d["side"] == 1).all())
    r59, r56 = trade_returns(d, "x59") * 1e4, trade_returns(d, "x56") * 1e4
    check("a long with the jump makes the later move less commission", near(r59.iloc[0], 3.0 - cost) and near(r56.iloc[0], 1.0 - cost), f"{r59.iloc[0]:.3f} {r56.iloc[0]:.3f}")
    check("harsh costs take 2 x the extra bp", near((trade_returns(d, "x59", extra_bp=3.0) * 1e4).iloc[0], 3.0 - cost - 6.0))
    check("the big-jump rule waits for 20 earlier readings", int(d["big jump"].sum()) == len(d) - MIN_HISTORY and not d["big jump"].iloc[:MIN_HISTORY].any())

    # 2. a short, and a 2-cent spread: realistic fills pay it twice, neutral fills do not
    tape = MadeUpTape(lambda sym, d: (-4.0, 2.0, 2.0, 0.02))
    d = decide(read_all(tape, ["QQQ"], days[:30], quiet)[0])
    neutral, real = trade_returns(d, "x59", neutral=True) * 1e4, trade_returns(d, "x59") * 1e4
    check("a short with a down jump makes the later fall", (d["side"] == -1).all() and near(neutral.iloc[0], 2.0 - cost, 0.03), f"{neutral.iloc[0]:.3f}")
    check("realistic fills pay the spread on the way in and on the way out", near(neutral.iloc[0] - real.iloc[0], 2.0, 0.03), f"{(neutral - real).iloc[0]:.3f}")

    # 3. jumps too small to trade; a price that comes back costs money
    d = decide(read_all(MadeUpTape(lambda sym, d: (0.5, 5.0, 5.0, 0.0)), ["QQQ"], days[:30], quiet)[0])
    check("a jump under 1 bp is no trade", not d["any jump"].any() and not d["big jump"].any())
    d = decide(read_all(MadeUpTape(lambda sym, d: (6.0, -2.0, -6.0, 0.0)), ["QQQ"], days[:30], quiet)[0])
    check("a jump that reverses loses the reversal and the commission", near((trade_returns(d, "x59") * 1e4).iloc[0], -6.0 - cost))

    # 4. the big-jump bar uses earlier days only
    size = {d: (3.0 if i % 2 else 8.0) for i, d in enumerate(sorted(days))}
    plan = lambda sym, d: (size[d], 1.0, 1.0, 0.0)
    a = decide(read_all(MadeUpTape(plan), ["QQQ"], days, quiet)[0])
    last = sorted(days)[-1]
    size2 = dict(size)
    size2[last] = 50.0
    b = decide(read_all(MadeUpTape(lambda sym, d: (size2[d], 1.0, 1.0, 0.0)), ["QQQ"], days, quiet)[0])
    check("changing the last day changes no earlier decision", a["big jump"].iloc[:-1].equals(b["big jump"].iloc[:-1]) and bool(b["big jump"].iloc[-1]))
    late = a.iloc[MIN_HISTORY + 5:]
    check("a big jump is one at least as big as the usual one", (late["big jump"] == (late["jump"].abs() >= late["usual"])).all()
          and late["big jump"].any() and not late["big jump"].all())

    # 5. the study's files: zeros on days without a trade, the symbols together are their average
    def plan5(sym, d):
        if d == holiday:
            return None
        return {"QQQ": (5.0, 1.0, 3.0, 0.0), "SPY": (0.4, 1.0, 1.0, 0.0), "XLK": (-3.0, 2.0, 1.0, 0.01), "SMH": (2.0, -1.0, -2.0, 0.0)}[sym]
    readings = read_all(MadeUpTape(plan5), GROUPS["etf"][1], days, quiet)[0]
    L, D = render(readings, "etf", [], False, min(days), 123)
    tog = GROUPS["etf"][3]
    col = lambda s: D[f"{s} any jump, out 15:59 (real)"]
    check("a symbol that never jumps has zero return every day", (col("SPY") == 0).all() and holiday not in D.index and len(D) == len(days) - 1)
    check("together is the average of the symbols", np.allclose(col(tog), (col("QQQ") + col("SPY") + col("XLK") + col("SMH")) / 4))
    check("harsh is realistic less 2 bp a trade for a fund", np.allclose(D["QQQ any jump, out 15:59 (harsh)"], col("QQQ") - 2e-4))
    check("20 trials for the funds, 24 for the stocks",
          sum(c.endswith("(real)") for c in D.columns) == 20 and len(GROUPS["stocks"][1]) * 4 + 4 == 24)
    text = "\n".join(L)
    check("the report: no long dash, no missing number where there is data", chr(8212) not in text and "nan" not in text.lower() and "## The answer" in text)
    row = next(ln for ln in L if ln.startswith("| QQQ any jump, out 15:59 |"))
    check("the report's line for one trial", f"| {len(days) - 1:,} | 100% | 100% |" in row and f"{3.0 - cost:+.2f} ± 0.00" in row, row)

    # 6. a run cut short keeps the newest days and says so; the report can be rebuilt from the saved readings
    short = MadeUpTape(plan5, stop_after=60)
    readings_s, _, cut, oldest = read_all(short, GROUPS["etf"][1], days, quiet)
    check("a run cut short keeps the newest days and is flagged", cut and 0 < len(readings_s) < len(readings) and str(oldest) > str(min(days))
          and max(readings_s["date"]) == max(days))
    import contextlib
    import io
    tmp = Path("/tmp/jump_selftest")
    with contextlib.redirect_stdout(io.StringIO()):
        run("etf", MadeUpTape(plan5), days, tmp, log=quiet)
        first = (tmp / "jump_etf_summary.md").read_text()
        rerender("etf", tmp)
    check("the report rebuilt from the saved readings is the same report", first == (tmp / "jump_etf_summary.md").read_text())
    # 7. research_score.py can read the file
    d = pd.read_csv(tmp / "jump_etf_daily_returns.csv", index_col=0, parse_dates=True)
    check("the daily file has one row a trading day and the three kinds of column",
          len(d) == len(days) - 1 and sum("(harsh)" in c for c in d.columns) == 20 and sum("(neutral fills)" in c for c in d.columns) == 20)
    print(f"\n{'ALL CHECKS PASS' if not fails else str(len(fails)) + ' FAILED: ' + '; '.join(fails)}")
    return 1 if fails else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--group", choices=list(GROUPS), default="etf")
    ap.add_argument("--rate", type=float, default=50.0)
    ap.add_argument("--hours", type=float, default=5.4)
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--rerender", action="store_true")
    args = ap.parse_args(argv)
    if args.rerender:
        return rerender(args.group, Path("/tmp/jump_selftest") if args.offline else ROOT / "results")
    if args.offline:
        return selftest()
    import shadow as SH
    if SH.market_hours():
        print("Held: research does not run Monday to Friday 7:55-16:10 New York time.")
        return 0
    now = pd.Timestamp.now(tz=RT.ET)
    last = now.date() if (now.hour, now.minute) >= (16, 16) else (now - pd.Timedelta(days=1)).date()
    tape = RT.Tape(args.rate, stop_at=RT.stop_time(args.hours))
    print(f"{GROUPS[args.group][0]}: {GROUPS[args.group][1]}, {FIRST_DAY} to {last}, {args.rate:.0f} requests a minute, stops at {tape.stop_at:%H:%M}", flush=True)
    readings = run(args.group, tape, RT.weekdays(FIRST_DAY, last), ROOT / "results", log=lambda *a: print(*a, flush=True))
    return 0 if len(readings) else 1


if __name__ == "__main__":
    sys.exit(main())
