"""
Dress rehearsal: replay recent REAL trading days through the live bot code (run_day.py + bot.py, unchanged)
with a fake clock and a fake broker, feeding it the market data it would really have seen at each moment
(one exchange, IEX, for the newest 15 minutes; full-market data once it is 15 minutes old), and compare
every trade with the backtest of the same days.

It answers, before a change goes live, the question the 40-day paper test asks: does the bot do what its
backtest says? The offline tests (tests/test_bot.py) cannot: their made-up IEX feed is a copy of the
full-market feed. Read-only: prices are downloaded, no order is placed.

  python rehearsal.py --days 10        # on GitHub (Alpaca data keys); writes results/rehearsal.md
  python rehearsal.py --offline        # made-up data, to test this script itself; writes to /tmp

Fills: every order fills at the full-market close of the last finished minute, the price the backtest
uses, so differences come only from what the bot saw and did, not from fill luck. The options seat is
replayed on made-up option prices (real ones cost money): its trades are listed, not scored.
"""
from __future__ import annotations

import argparse
import datetime as dt
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "tests"))

import config as C
import data
import signals
import strategy as S
import test_bot as T                     # the offline test harness: fake clock, fake broker
import tracking
from backtest import run_shares

ET = "America/New_York"
SIP: dict = {}
IEX: dict = {}


def minute_of(stamp) -> int:
    t = pd.Timestamp(stamp)
    return (t.hour - 9) * 60 + t.minute - 30


def real_fetch(sym, start, end, feed="sip", adjustment="raw"):
    """What Alpaca would have returned at the fake clock's "now": finished bars only, and full-market (SIP)
    bars only once they are 15 minutes old (the free plan's rule)."""
    src = IEX[sym] if feed == "iex" else SIP[sym]
    now = pd.Timestamp(T.W.now)
    newest = now - pd.Timedelta(minutes=1 if feed == "iex" else 16)      # latest bar START that qualifies
    i = src.index.searchsorted(pd.Timestamp(start), "left")
    j = src.index.searchsorted(min(pd.Timestamp(end), newest), "right")
    return src.iloc[i:j].copy()


def last_close(sym: str) -> float:
    s = SIP[sym]
    j = s.index.searchsorted(pd.Timestamp(T.W.now) - pd.Timedelta(minutes=1), "right")
    return float(s["close"].iloc[j - 1])


def market(tc, symbol, qty, side, tag, intent=None):
    if len(symbol) > 6:                  # an option: the harness's made-up price
        return T.fake_market(tc, symbol, qty, side, tag, intent)
    T.W.fill(symbol, qty if side == "buy" else -qty)
    T.W.orders.append((T.W.now.strftime("%H:%M"), side, qty, symbol))
    return last_close(symbol), qty


def download(symbols, days: int):
    end = pd.Timestamp.now(tz=ET) - pd.Timedelta(minutes=20)
    start = end - pd.Timedelta(days=int(days * 1.6) + 60)
    for s in symbols:
        SIP[s] = data.fetch_minutes(s, start.to_pydatetime(), end.to_pydatetime(), feed="sip", adjustment="split")
    all_days = sorted(set(SIP[symbols[0]].index.date))
    today = pd.Timestamp.now(tz=ET).date()
    test_days = [d for d in all_days if d < today][-days:]
    first = pd.Timestamp(test_days[0]).tz_localize(ET)
    for s in symbols:
        IEX[s] = data.fetch_minutes(s, first.to_pydatetime(), end.to_pydatetime(), feed="iex")
        print(f"{s}: {len(SIP[s]):,} full-market bars, {len(IEX[s]):,} IEX bars", flush=True)
    return test_days


def made_up(symbols):
    """Offline: the harness's synthetic bars for every symbol; IEX = the same prices with 30% of minutes
    missing and a little noise, so the two feeds disagree the way real ones do."""
    rng = np.random.default_rng(4)
    for k, s in enumerate(symbols):
        b = T.make_bars(seed=3 + k)
        SIP[s] = b
        x = b[rng.random(len(b)) > 0.3].copy()
        noise = 1 + rng.normal(0, 0.0002, len(x))
        for c in ("open", "high", "low", "close"):
            x[c] = x[c] * noise
        x["volume"] = x["volume"] * 0.03
        IEX[s] = x
    return sorted(set(SIP[symbols[0]].index.date))[-3:]


def backtest_trades(sig_day: pd.DataFrame):
    out, pos, entry = [], 0, None
    for r in sig_day.itertuples():
        t = int(r.target)
        if t != pos:
            if pos:
                out.append((entry, int(r.m), pos))
            pos, entry = t, int(r.m)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=10)
    ap.add_argument("--offline", action="store_true")
    args = ap.parse_args()
    out_dir = Path("/tmp/rehearsal_offline") if args.offline else ROOT / "results"
    shares = {s: c for s, c in C.SEATS.items() if c.get("enabled") and c.get("kind", "shares") == "shares"}
    symbols = sorted({c["symbol"] for c in C.SEATS.values() if c.get("enabled")})
    days = made_up(symbols) if args.offline else download(symbols, args.days)

    T.install()
    T.bot.fetch_minutes = real_fetch
    T.B.market = market
    T.BARS = SIP["QQQ"] if "QQQ" in SIP else SIP[symbols[0]]      # the harness prices options off this
    C.TEST_START = "2000-01-01"                                   # the backtest side uses the new rules on every day

    sigs, paid_view = {}, {}
    for seat, cfg in shares.items():
        sym = cfg["symbol"]
        sig = tracking.bot_signals(SIP[sym], cfg, IEX[sym])       # pressure seats: the reading the bot itself had
        sig["mult"] = np.minimum(S.MAX_LEV, sig["mult"] * C.SIZE_MULT)
        if cfg.get("entry_filter") != "pressure":
            full = signals.add_pressure(sig, SIP[sym])
            sig["press_full"] = full["press"]
            sig["press"] = signals.add_bot_pressure(full, SIP[sym], IEX[sym])["press"]
        else:
            # The same seat as a bot with paid real-time full-market data would trade it: the pressure reading
            # comes from the whole market too. (For the other seats the backtest column already is that bot.)
            paid = tracking.bot_signals(SIP[sym], cfg)
            paid["mult"] = np.minimum(S.MAX_LEV, paid["mult"] * C.SIZE_MULT)
            paid_view[seat] = paid
        sigs[seat] = sig

    rows, problems, opt_trades, press_rows, diffs = [], [], 0, [], []
    counts = {"same": 0, "exit differs": 0, "backtest only": 0, "bot only": 0}
    watch_rows = 0
    for day in days:
        T.TEST_DAY = day
        last_bar = SIP[symbols[0]][SIP[symbols[0]].index.date == day].index.max()
        half = last_bar.hour < 15
        T.W.reset(close="13:00" if half else "16:00")
        T.quiet(T.run, "all")
        tr, dec, err, wt = T.W.read("trades.csv"), T.W.read("decisions.csv"), T.W.read("errors.csv"), T.W.read("watch.csv")
        watch_rows += len(wt)
        for e in ([] if err.empty else err.itertuples()):
            problems.append(f"{day} {e.time}: {e.error}")
        if T.W.pos:
            problems.append(f"{day}: positions left open at the end: {T.W.pos}")
        if len(tr):
            opt_trades += int((~tr["seat"].isin(shares)).sum())
        for seat, cfg in shares.items():
            sd = sigs[seat][sigs[seat]["date"] == day]
            if sd.empty:
                problems.append(f"{day} {seat}: no backtest rows for this day")
                continue
            bt = backtest_trades(sd)
            mine = tr[tr["seat"] == seat] if len(tr) else tr
            bot_tr = [(minute_of(r.entry_time), minute_of(r.exit_time), int(r.side)) for r in mine.itertuples()]
            left = list(bot_tr)
            clock = lambda m: f"{9 + (30 + m) // 60}:{(30 + m) % 60:02d}"
            show = lambda t: f"{'long' if t[2] > 0 else 'short'} {clock(t[0])} to {clock(t[1])}"
            for (e, x, s) in bt:
                hit = next((b for b in left if b[0] == e and b[2] == s), None)
                if hit is None:
                    counts["backtest only"] += 1
                    diffs.append(f"{day} {cfg['symbol']}: backtest only, {show((e, x, s))}")
                    continue
                left.remove(hit)
                same = abs(hit[1] - x) <= 1
                counts["same" if same else "exit differs"] += 1
                if not same:
                    diffs.append(f"{day} {cfg['symbol']}: exit differs, bot {show(hit)}, backtest {show((e, x, s))}")
            counts["bot only"] += len(left)
            diffs += [f"{day} {cfg['symbol']}: bot only, {show(b)}" for b in left]
            # No trading costs on either side (the replay's fake broker charges none): this compares decisions.
            one = run_shares(sd, cost_mult=0.0, start_equity=float(cfg["capital"]))
            bt_pnl = float(one["pnl"].iloc[0]) if len(one) else 0.0
            bot_pnl = float(mine["pnl"].sum()) if len(mine) else 0.0
            paid_pnl = bt_pnl
            if seat in paid_view:
                pd_day = paid_view[seat][paid_view[seat]["date"] == day]
                one = run_shares(pd_day, cost_mult=0.0, start_equity=float(cfg["capital"]))
                paid_pnl = float(one["pnl"].iloc[0]) if len(one) else 0.0
            rows.append((str(day), seat, cfg["symbol"], len(bot_tr), len(bt), round(bot_pnl, 2), round(bt_pnl, 2),
                         round(paid_pnl, 2)))
            # the pressure reading at each decision: bot's stitched feed vs the full market
            dd = dec[dec["symbol"] == cfg["symbol"]] if len(dec) else dec
            by_m = sd.set_index("m")
            for r in dd.itertuples():
                if int(r.minute) in by_m.index and hasattr(r, "press"):
                    b = by_m.loc[int(r.minute)]
                    raw = S.decide(b["price"], b["ub"], b["lb"], b["vwap"])
                    press_rows.append((cfg["symbol"], int(r.target) != raw, int(r.target), raw,
                                       float(r.press), float(b["press"]), float(b["press_full"])))
        print(f"{day} done ({'half day' if half else 'full day'})", flush=True)

    R = pd.DataFrame(rows, columns=["day", "seat", "symbol", "bot_trades", "backtest_trades", "bot_pnl", "backtest_pnl",
                                    "paid_pnl"])
    P = pd.DataFrame(press_rows, columns=["symbol", "target_differs", "bot_target", "bt_target", "bot_press", "bt_press", "full_press"])
    total = sum(counts.values())
    L = ["# Dress rehearsal: the live bot code replayed on real days", "",
         f"{len(days)} trading days ({days[0]} to {days[-1]}), {len(shares)} shares seats, fake broker, no orders placed. "
         "The bot saw the data it would really have had: IEX prices for the newest 15 minutes, full-market prices after "
         "that. The backtest sees full-market prices only. Fills on both sides at the full-market close of the minute. "
         "No trading costs on either side, so read the dollar figures as a comparison of decisions only.", "",
         f"- Errors during the replay: {len(problems)}",
         f"- Watcher rows logged: {watch_rows:,} (every enabled seat, every minute between decisions)",
         f"- Shares trades compared: {total}. Same entry and exit: {counts['same']}. Same entry, different exit minute: "
         f"{counts['exit differs']}. In the backtest only: {counts['backtest only']}. In the bot only: {counts['bot only']}.",
         f"- Decisions where the bot's band-rule answer differed from the full-market answer: {int(P['target_differs'].sum())} of {len(P)}"
         if len(P) else "- No decisions recorded",
         f"- Options seat trades (made-up option prices, not scored): {opt_trades}", ""]
    if len(P):
        want = P[P["bt_target"] != 0]
        side = lambda col: (want[col] > 0.5).astype(int) - (want[col] < 0.5).astype(int)
        rebuilt = int((side("bot_press") != side("bt_press")).sum())
        full = int((side("bot_press") != side("full_press")).sum())
        q = want[want["symbol"] == "QQQ"]
        qfull = int(((q["bot_press"] > 0.5) != (q["full_press"] > 0.5)).sum())
        L += [f"Pressure reading at the {len(want)} decisions where the band rule gave a side (all five symbols): the bot's reading "
              f"disagreed with the backtest's rebuilt bot's-eye reading on the side of 0.5 in {rebuilt}, and with the full-market "
              f"reading in {full} (QQQ alone: {qfull} of {len(q)}). The first should be near zero: tracking replays the QQQ filter "
              "with the bot's own view. The second is the price of the free data feed.", ""]
    L += ["| Seat | Days | Bot trades | Backtest trades | Bot P&L $ | Backtest P&L $ | With paid real-time data $ | Daily correlation |",
          "|---|---|---|---|---|---|---|---|"]
    for seat, g in R.groupby("seat", sort=False):
        c = np.corrcoef(g["bot_pnl"], g["backtest_pnl"])[0, 1] if len(g) > 2 and g["bot_pnl"].std() > 0 and g["backtest_pnl"].std() > 0 else np.nan
        paid = f"{g['paid_pnl'].sum():,.0f}" if seat in paid_view else "same"
        L.append(f"| {seat} ({g['symbol'].iloc[0]}) | {len(g)} | {int(g['bot_trades'].sum())} | {int(g['backtest_trades'].sum())} | "
                 f"{g['bot_pnl'].sum():,.0f} | {g['backtest_pnl'].sum():,.0f} | {paid} | {c:.2f} |")
    gap = R["paid_pnl"].sum() - R["bot_pnl"].sum()
    months = max(1.0, len(days) / 21)
    by_day = R.groupby("day")[["paid_pnl", "bot_pnl"]].sum()
    swing = by_day["paid_pnl"] - by_day["bot_pnl"]
    luck = 2 * float(swing.std()) * np.sqrt(len(swing)) if len(swing) > 2 else float("nan")   # two standard errors
    usd = lambda v: f"{'-' if v < 0 else '+'}${abs(v):,.0f}"
    L += ["", "All dollar figures are before trading costs. Bot: the live code on the free data feed. Backtest: full-market "
          "prices, with the QQQ pressure reading rebuilt the way the bot saw it. With paid real-time data: what the bot "
          "would have done with the full market in real time (for seats with no pressure filter that is the backtest "
          "column).", "",
          f"**What the free feed cost over these {len(days)} days:** a bot with paid real-time data made "
          f"${R['paid_pnl'].sum():,.0f}, the bot on the free feed made ${R['bot_pnl'].sum():,.0f}: a difference of "
          f"{usd(gap)}, or {usd(gap / months)} a month against a $99 a month data bill. Luck alone moves this figure by "
          f"about ${luck:,.0f} either way over this many days, so a smaller difference is noise.", ""]
    if problems:
        L += ["## Problems", ""] + [f"- {p}" for p in problems[:40]] + [""]
    if diffs:
        L += ["## Trades that differ", ""] + [f"- {d}" for d in diffs] + [""]
    L += ["## Day by day", "", "| Day | Seat | Bot trades | Backtest trades | Bot P&L $ | Backtest P&L $ | With paid real-time data $ |",
          "|---|---|---|---|---|---|---|"]
    L += [f"| {r.day} | {r.seat} | {r.bot_trades} | {r.backtest_trades} | {r.bot_pnl:,.0f} | {r.backtest_pnl:,.0f} | {r.paid_pnl:,.0f} |"
          for r in R.itertuples()]
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "rehearsal.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[:18 + len(shares)]))
    return 1 if problems else 0


if __name__ == "__main__":
    dt.datetime  # (kept: the harness swaps bot.datetime, not this module's)
    sys.exit(main())
