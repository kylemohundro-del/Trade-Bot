"""
Daily check: is the paper bot doing what the backtest says it should, day by day?

For each shares seat, the backtest is re-run over the same days the bot traded, with the same rules
and capital, and daily P&L is compared. Large gaps point to bugs, missed runs, or slippage the
backtest doesn't charge. The paper test can only be trusted if the two track closely.

The tables count the paper test from config.TEST_START; the warm-up days before it are listed at the bottom.

What the fills cost: every order the shares seats sent since the test started is set beside the price that
triggered it (the price the bot saw, and the full-market close of that minute, where the backtest fills),
with the seconds from the bar's close to the order from Alpaca's own order records (read-only). This is the
fill cost alone: trades the data feed added or removed are not in it.

For each options seat, every trade the bot made is set beside the same trade in the options backtest,
priced from real bid/ask quotes (Databento, a day later): did the paper account fill at prices a real
order would have got? Needs DATABENTO_KEY; skipped without it.

  python tracking.py                       # Alpaca keys, logs/trades.csv; writes results/tracking.md
  python tracking.py --csv bars.csv --logs DIR   # offline test; writes /tmp/tracking_offline/tracking.md
"""
from __future__ import annotations

import argparse
import os
from datetime import timedelta
from pathlib import Path

import numpy as np
import pandas as pd

import config as C
import strategy as S
import signals
from backtest import run_shares

ROOT = Path(__file__).parent
OUT = ROOT / "results"


def load_bars(sym: str, start, end, csv: str | None) -> pd.DataFrame:
    if csv:
        b = pd.read_csv(csv, index_col="timestamp")
        b.index = pd.to_datetime(b.index, utc=True).tz_convert("America/New_York")
        return b
    from data import fetch_minutes
    # The free plan serves full-market (SIP) bars only once they are 15+ minutes old.
    et = "America/New_York"
    start = pd.Timestamp(start).tz_localize(et)
    end = min(pd.Timestamp(end).tz_localize(et), pd.Timestamp.now(tz=et) - pd.Timedelta(minutes=16))
    return fetch_minutes(sym, start.to_pydatetime(), end.to_pydatetime(), feed="sip", adjustment="split")


def load_iex(sym: str, start, end) -> pd.DataFrame:
    """IEX minute bars (the bot's real-time feed) for the days the new rules have traded."""
    from data import fetch_minutes
    et = "America/New_York"
    start = pd.Timestamp(start).tz_localize(et)
    end = min(pd.Timestamp(end).tz_localize(et), pd.Timestamp.now(tz=et) - pd.Timedelta(minutes=1))
    if end <= start:
        return pd.DataFrame(columns=["open", "high", "low", "close", "volume"])
    return fetch_minutes(sym, start.to_pydatetime(), end.to_pydatetime(), feed="iex")


def bot_signals(bars: pd.DataFrame, cfg: dict, iex: pd.DataFrame | None = None) -> pd.DataFrame:
    """The backtest of what the bot really did each day. Before TEST_START: half-hour decisions only.
    From TEST_START, for exit_watch="vwap" seats: the same decisions plus the minute VWAP-cross exit
    (Study 51 rule B, shared code in signals.day_targets). A seat with the pressure filter is replayed
    with the reading the bot itself had (iex: its real-time bars; Study 83's rule) when they are supplied,
    else with the full-market reading."""
    base, _, _ = signals.simulate(bars, cfg.get("vm", C.VM))
    if cfg.get("exit_watch") != "vwap":
        return base
    sig1, _, _ = signals.simulate(bars, cfg.get("vm", C.VM), None, 1)
    pressure = cfg.get("entry_filter") == "pressure"       # Studies 71 / 83
    if pressure:
        sig1 = signals.add_pressure(sig1, bars)
        sig1["press_full"] = sig1["press"]
        if iex is not None and len(iex):
            sig1 = signals.add_bot_pressure(sig1, bars, iex)
    new = signals.watched_exits(sig1, "B", cfg.get("step", 30), pressure=pressure)
    return pd.concat([base[base["date"].astype(str) < C.TEST_START], new[new["date"].astype(str) >= C.TEST_START]],
                     ignore_index=True)


def options_section(tr: pd.DataFrame, run_days: list[str], first, last) -> list[str]:
    """Each options trade the bot made vs the same trade priced from real quotes."""
    seats = {s: c for s, c in C.SEATS.items() if c.get("enabled") and c.get("kind") == "long_0dte"}
    if not seats or not os.environ.get("DATABENTO_KEY"):
        return []
    import backtest_options as BO
    import options_util as U
    from data_databento import Databento

    dbn = Databento(budget=float(os.environ.get("DATABENTO_BUDGET", "2")))
    today = pd.Timestamp.now(tz="America/New_York").date()
    cost = C.OPTION_COSTS["alpaca"]
    L, rows, summary = [], [], []
    for seat, cfg in seats.items():
        days = [d for d in run_days if d >= str(cfg.get("since", "")) and pd.Timestamp(d).date() < today]
        if not days:
            continue
        sym = cfg["symbol"]
        bars = load_bars(sym, (first - timedelta(days=45)).to_pydatetime(), (last + timedelta(days=1)).to_pydatetime(), None)
        step = cfg.get("step", 30)
        sig, wide, _ = signals.simulate(bars, cfg.get("vm", C.VM), BO.FLAT if step != 30 else None, step)
        BO.SYMBOL = sym
        # From TEST_START a watched seat also sells the minute QQQ crosses VWAP (Study 57 rule G) and may buy
        # again at the next decision: replay it with the study's own simulator.
        watched = cfg.get("exit_watch") == "vwap"
        under_all = {}
        if watched:
            import research_optexits as OE
            OE.SYMBOL = sym
            s1, _, _ = signals.simulate(bars, cfg.get("vm", C.VM), BO.FLAT, 1)
            under_all = {d: dict(zip(g["m"].astype(int), zip(g["price"], g["vwap"]))) for d, g in s1.groupby("date")}
        t = tr[tr["seat"] == seat]
        paper_r, back_r, entry_gaps, exit_gaps, n_paper, n_back = [], [], [], [], 0, 0
        for d in days:
            dd = pd.Timestamp(d).date()
            day_sig = sig[sig["date"] == dd]
            paper = t[t["date"] == d]
            w_day = watched and d >= C.TEST_START
            want = {U.long_contract(sym, dd, r.price, r.target, cfg["strike_offset"]) for r in day_sig.itertuples()
                    if r.target != 0 and (w_day or r.target != r.pos_before) and r.m <= BO.LAST_ENTRY}
            syms = sorted(want | set(paper["symbols"]))
            if not syms or dd not in wide.index:
                continue
            prices = BO.option_prices(dbn.day(syms, dd))
            closes = wide.loc[dd].values
            sims = (OE.simulate_day(day_sig, dd, prices, {"vwap": True}, cost, closes, under_all.get(dd)) if w_day else
                    BO.simulate_day(day_sig, dd, prices, closes, "long", {"strike_offset": cfg["strike_offset"]}, cost))
            back = {b["entry_m"]: b for b in sims}
            seen = set()
            for p in paper.itertuples():
                et = pd.Timestamp(p.entry_time)
                m = (et.hour - 9) * 60 + et.minute - 30
                xt = pd.Timestamp(p.exit_time)
                xm = (xt.hour - 9) * 60 + xt.minute - 30
                # what a real order for the bot's own contract would have paid / received at those minutes
                _, ask, _ = BO.quote(prices, p.symbols, m, cost)
                bid, _, _ = BO.quote(prices, p.symbols, xm, cost, closes[min(xm, len(closes)) - 1], True)
                b = back.get(m)
                seen.add(m)
                n_paper += 1
                paper_r.append(p.r)
                if ask:
                    entry_gaps.append(p.entry / ask - 1)
                if bid:
                    exit_gaps.append(p.exit / bid - 1)
                if b:
                    back_r.append(b["r"])
                rows.append(f"| {d} {et:%H:%M} | {p.symbols} | {p.entry:.2f} / {ask if ask else float('nan'):.2f} | "
                            f"{p.exit:.2f} / {bid if bid is not None else float('nan'):.2f} | {p.r:+.2f} / "
                            f"{(b['r'] if b else float('nan')):+.2f} | {'' if b and b['sym'] == p.symbols else ('backtest picked ' + b['sym'] if b else 'not in backtest')} |")
            for m, b in back.items():
                n_back += 1
                if m not in seen:
                    back_r.append(b["r"])
                    rows.append(f"| {d} {9 + (30 + m) // 60:02d}:{(30 + m) % 60:02d} | {b['sym']} | none / {b['entry']:.2f} | "
                                f"none | none / {b['r']:+.2f} | bot did not trade |")
        avg = lambda x: (f"{np.mean(x):+.3f}" if len(x) else "n/a")
        pct = lambda x: (f"{np.mean(x):+.1%}" if len(x) else "n/a")
        summary.append(f"| {seat} ({sym}) | {len(days)} | {n_paper} / {n_back} | {avg(paper_r)} / {avg(back_r)} | "
                       f"{pct(entry_gaps)} | {pct(exit_gaps)} |")
    if not summary:
        return []
    L += ["", "## Options seats: paper fills vs real quotes", "",
          "Real prices are the bid and ask at the decision minute (Databento); the bot's order goes in about 15 seconds later. "
          "Entry gap above zero means the paper account paid more than the real ask; exit gap below zero "
          "means it received less than the real bid. Gaps near zero mean paper fills are believable.", "",
          "| Seat | Days | Trades bot / backtest | Avg r bot / backtest | Entry price vs real ask | Exit price vs real bid |",
          "|---|---|---|---|---|---|"] + summary
    L += ["", "| Time | Contract | Entry: bot / real ask | Exit: bot / real bid | r: bot / backtest | Note |",
          "|---|---|---|---|---|---|"] + rows[-40:]
    return L


# ---------------------------------------------------------------- what the fills cost

FILL_KINDS = ("decision entry", "decision exit", "minute exit", "close-out")
EXIT_KIND = {"signal": "decision exit", "vwap_exit": "minute exit", "eod": "close-out"}


def minute_of(stamp) -> int:
    """Minutes since 9:30 of a log time stamp, by the minute it falls in (10:00:15 -> 30): the bar the bot had just seen."""
    t = pd.Timestamp(stamp)
    return (t.hour * 60 + t.minute) - (9 * 60 + 30)


def paper_fills(tr: pd.DataFrame, dec: pd.DataFrame, watch: pd.DataFrame, full: dict) -> pd.DataFrame:
    """Every buy and sell the shares seats made, one row per order, beside the price that triggered it.
      bot_px   the price the bot saw at that moment: decisions.csv at a half-hour decision, watch.csv for a
               minute exit (rounded to a cent there); none for the 15:55 close-out, which is not a price decision
      full_px  the full-market close of that minute, which is where the backtest fills the order
    dir is +1 for a buy and -1 for a sell, so a cost above zero means the paper fill was worse.
    full: {symbol: strategy.day_matrix of full-market bars}."""
    dec_px = {(str(t), str(sym)): float(px) for t, sym, px in zip(dec.get("time", []), dec.get("symbol", []), dec.get("price", []))}
    watch_px = {(str(t), str(seat)): float(px) for t, seat, px in zip(watch.get("time", []), watch.get("seat", []), watch.get("price", []))}
    rows = []
    for r in tr.itertuples():
        seat, sym, side = str(r.seat), str(r.symbols), int(r.side)
        cfg = C.SEATS.get(seat, {})
        if cfg.get("kind", "shares") != "shares" or sym != cfg.get("symbol"):
            continue
        legs = [(str(r.entry_time), side, "decision entry", float(r.entry), dec_px.get((str(r.entry_time), sym))),
                (str(r.exit_time), -side, EXIT_KIND.get(str(r.reason), "other"), float(r.exit), None)]
        kind = legs[1][2]
        if kind == "decision exit":
            legs[1] = legs[1][:4] + (dec_px.get((str(r.exit_time), sym)),)
        elif kind == "minute exit":
            legs[1] = legs[1][:4] + (watch_px.get((str(r.exit_time), seat)),)
        for stamp, d, kind, fill, bot_px in legs:
            day, m = pd.Timestamp(stamp).date(), minute_of(stamp)
            wide = full.get(sym)
            full_px = float(wide.at[day, m]) if wide is not None and day in wide.index and m in wide.columns else np.nan
            if not (np.isfinite(full_px) and 0.8 < fill / full_px < 1.25):     # a missing bar, or a split not yet in the bars
                full_px = np.nan
            bot_px = float(bot_px) if bot_px is not None and bot_px == bot_px and bot_px > 0 else np.nan
            rows.append({"date": str(day), "time": stamp[11:19], "seat": seat, "symbol": sym, "kind": kind, "dir": d,
                         "qty": int(r.qty), "fill": fill, "bot_px": bot_px, "full_px": full_px, "m": m,
                         "cost_bot_bp": d * (fill / bot_px - 1) * 1e4, "cost_full_bp": d * (fill / full_px - 1) * 1e4,
                         "cost_full_usd": d * int(r.qty) * (fill - full_px), "money": int(r.qty) * fill})
    cols = ["date", "time", "seat", "symbol", "kind", "dir", "qty", "fill", "bot_px", "full_px", "m", "cost_bot_bp",
            "cost_full_bp", "cost_full_usd", "money"]
    return pd.DataFrame(rows, columns=cols)


def paper_orders(days: list) -> pd.DataFrame | None:
    """The paper account's filled orders on these days, from Alpaca's own records: when each was sent and when it
    filled. Read-only. None when there are no keys or the request fails (the report then leaves the timing out)."""
    try:
        import broker as B
        from alpaca.common.enums import Sort
        from alpaca.trading.enums import QueryOrderStatus
        from alpaca.trading.requests import GetOrdersRequest
        tc, rows = B.trading(), []
        et = lambda v: (pd.Timestamp(v).tz_localize("UTC") if pd.Timestamp(v).tzinfo is None else pd.Timestamp(v)).tz_convert("America/New_York")
        for d in days:
            a = pd.Timestamp(d).tz_localize("America/New_York")
            got = tc.get_orders(GetOrdersRequest(status=QueryOrderStatus.CLOSED, after=a.to_pydatetime(),
                                                 until=(a + pd.Timedelta(days=1)).to_pydatetime(), limit=500, direction=Sort.ASC))
            for o in got:
                if not o.filled_at or not o.filled_avg_price or not o.symbol:
                    continue
                rows.append({"date": str(d), "symbol": str(o.symbol), "dir": 1 if str(getattr(o.side, "value", o.side)).lower() == "buy" else -1,
                             "price": float(o.filled_avg_price), "qty": float(o.filled_qty or 0),
                             "sent": et(o.submitted_at or o.created_at), "filled": et(o.filled_at)})
        return pd.DataFrame(rows, columns=["date", "symbol", "dir", "price", "qty", "sent", "filled"])
    except Exception as e:
        print(f"order records unavailable ({type(e).__name__}: {str(e)[:120]})", flush=True)
        return None


def add_order_times(F: pd.DataFrame, orders: pd.DataFrame | None) -> pd.DataFrame:
    """sent_s / filled_s: seconds from the close of the bar that triggered the order to the moment Alpaca's records
    say it was sent and filled. Orders are matched on day, symbol, side, size and fill price."""
    F = F.copy()
    F["sent_s"], F["filled_s"] = np.nan, np.nan
    if orders is None or orders.empty or F.empty:
        return F
    used = set()
    for i, r in F.iterrows():
        o = orders[(orders["date"] == r["date"]) & (orders["symbol"] == r["symbol"]) & (orders["dir"] == r["dir"])
                   & ((orders["qty"] - r["qty"]).abs() < 0.5) & ((orders["price"] - r["fill"]).abs() < 0.00011)
                   & ~orders.index.isin(used)]
        if o.empty:
            continue
        bar = pd.Timestamp(f"{r['date']} {r['time'][:5]}:00").tz_localize("America/New_York")
        o = o.assign(gap=((o["sent"] - bar).dt.total_seconds()).abs()).sort_values("gap")
        k = o.index[0]
        used.add(k)
        F.at[i, "sent_s"] = (orders.at[k, "sent"] - bar).total_seconds()
        F.at[i, "filled_s"] = (orders.at[k, "filled"] - bar).total_seconds()
    return F


def mean_pm(x: pd.Series, dates) -> str:
    """Mean, with ± two standard errors once there are three trading days (a day is one observation)."""
    dates = pd.Series(np.asarray(dates), index=x.index)
    ok = x.notna()
    x, dates = x[ok], dates[ok]
    if x.empty:
        return "n/a"
    mu, g = float(x.mean()), dates.nunique()
    if g < 3:
        return f"{mu:+.1f}"
    day = (x - mu).groupby(dates.values).sum()
    return f"{mu:+.1f} ± {2 * np.sqrt(float((day ** 2).sum()) * g / (g - 1)) / len(x):.1f}"


def secs(x: pd.Series) -> str:
    x = x.dropna()
    return "n/a" if x.empty else f"{x.median():.0f}s"


def fill_cost_section(F: pd.DataFrame, last_day: str) -> list:
    """The fill-cost tables. F: paper_fills (with order times) for the test's days."""
    F = F[F["kind"].isin(FILL_KINDS)]
    if F.empty:
        return []
    timed = F["sent_s"].notna().any()
    L = ["", "## What the fills cost", "",
         "Every order the shares seats sent since the test started, beside the price that triggered it. **Cost** above zero "
         "means the paper fill was worse than that price (bought higher or sold lower); below zero, better. "
         "\"Price the bot saw\" is its own free-feed price at that moment. \"Full-market close\" is that minute's close on the "
         "whole market, which is where the backtest fills: that column is the cost the backtest does not charge, and "
         "the backtest's QQQ profit is gone at about 2.4 bp on every buy and sell. Trades the data feed added or removed "
         "are not in this table (it has only orders the bot sent), so it is the fill cost alone. "
         "± is two standard errors and needs three trading days."
         + (" \"Sent after\" is the time from the close of the bar to the order reaching Alpaca, from Alpaca's own order records." if timed else ""), "",
         "| Seat | Orders | Cost vs the price the bot saw, bp | Cost vs the full-market close, bp | Same in dollars | Sent after (middle order) | Filled after |",
         "|---|---|---|---|---|---|---|"]
    def line(name, g, weighted=False):
        usd = g["cost_full_usd"].sum(skipna=True)
        if weighted:
            ok = g["cost_full_usd"].notna()
            bp_full = f"{usd / g.loc[ok, 'money'].sum() * 1e4:+.1f} (by dollars)" if ok.any() and g.loc[ok, "money"].sum() > 0 else "n/a"
            okb = g["cost_bot_bp"].notna()
            bp_bot = (f"{(g.loc[okb, 'cost_bot_bp'] * g.loc[okb, 'money']).sum() / g.loc[okb, 'money'].sum():+.1f} (by dollars)"
                      if okb.any() and g.loc[okb, "money"].sum() > 0 else "n/a")
        else:
            bp_bot, bp_full = mean_pm(g["cost_bot_bp"], g["date"]), mean_pm(g["cost_full_bp"], g["date"])
        return (f"| {name} | {len(g)} | {bp_bot} | {bp_full} | {'-' if usd < 0 else '+'}${abs(usd):,.2f} | "
                f"{secs(g['sent_s'])} | {secs(g['filled_s'])} |")
    for seat, cfg in C.SEATS.items():
        g = F[F["seat"] == seat]
        if len(g):
            L.append(line(f"{seat} ({cfg['symbol']})", g))
    L.append(line("**All seats**", F, weighted=True))
    L += ["", "| Kind of order | Orders | Cost vs the price the bot saw, bp | Cost vs the full-market close, bp | Same in dollars | Sent after (middle order) | Filled after |",
          "|---|---|---|---|---|---|---|"]
    names = {"decision entry": "entry at a half-hour decision", "decision exit": "exit at a half-hour decision",
             "minute exit": "minute exit (VWAP cross)", "close-out": "15:55 close-out"}
    for kind in FILL_KINDS:
        g = F[F["kind"] == kind]
        if len(g):
            L.append(line(names[kind], g))
    today = F[F["date"] == last_day]
    if len(today):
        L += ["", f"Orders on {last_day}:", "",
              "| Time | Seat | Order | Fill | Bot saw | Full-market close | Cost vs bot, bp | Cost vs full market, bp | Sent after |",
              "|---|---|---|---|---|---|---|---|---|"]
        num = lambda v, f: ("n/a" if v != v else format(v, f))
        for r in today.sort_values(["time", "seat"]).itertuples():
            L.append(f"| {r.time} | {r.seat} | {'buy' if r.dir > 0 else 'sell'} {r.qty} {r.symbol}, {names[r.kind]} | {r.fill:.4f} | "
                     f"{num(r.bot_px, '.2f')} | {num(r.full_px, '.2f')} | {num(r.cost_bot_bp, '+.1f')} | {num(r.cost_full_bp, '+.1f')} | "
                     f"{num(r.sent_s, '.0f')}{'s' if r.sent_s == r.sent_s else ''} |")
    return L


def seat_row(seat: str, cfg: dict, t: pd.DataFrame, bt: pd.DataFrame, days: list) -> tuple:
    """One line of the paper-vs-backtest table over `days`, and its three biggest daily gaps."""
    # Compare daily returns on the capital the seat had that day, so neither backtest compounding
    # nor a later change of seat size can distort the scale.
    cap = pd.Series({d: C.seat_capital(seat, d) for d in days})
    paper = t.groupby("date")["pnl"].sum().reindex(days, fill_value=0.0)
    back = bt["ret"].reindex(days, fill_value=0.0) * cap
    tt = t[t["date"].isin(days)]
    traded = float((tt["qty"] * (tt["entry"] + tt["exit"])).sum()) if len(tt) else 0.0
    gap = paper - back
    corr = np.corrcoef(paper, back)[0, 1] if len(days) > 2 and paper.std() > 0 and back.std() > 0 else np.nan
    missed = int(((paper == 0) & (back != 0)).sum())
    opposite = int(((np.sign(paper) * np.sign(back)) < 0).sum())
    gap_bp = f"{gap.sum() / traded * 1e4:+.1f}" if traded > 0 else "n/a"
    row = (f"| {seat} ({cfg['symbol']}) | {len(days)} | {paper.sum():,.0f} | {back.sum():,.0f} | "
           f"{gap.mean():+,.0f} | {'n/a' if corr != corr else format(corr, '.2f')} | {missed} | {opposite} | {gap_bp} |")
    worst = gap.abs().sort_values(ascending=False).head(3)
    return row, [f"- {seat} {d}: paper {paper[d]:+,.2f} vs backtest {back[d]:+,.2f}" for d in worst.index if abs(gap[d]) > 0]


TABLE_HEAD = ["| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |",
              "|---|---|---|---|---|---|---|---|---|"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv")
    ap.add_argument("--logs", default=str(ROOT / "logs"))
    ap.add_argument("--out")
    args = ap.parse_args()

    logs = Path(args.logs)
    read = lambda name, cols: (pd.read_csv(logs / name) if (logs / name).exists() else pd.DataFrame(columns=cols))
    tr = read("trades.csv", ["date", "seat", "pnl"])
    dec = read("decisions.csv", ["time", "minute", "symbol"])
    watch = read("watch.csv", ["time", "seat", "price"])
    tr["date"] = tr["date"].astype(str)
    run_days = sorted({str(x)[:10] for x in dec["time"]} | set(tr["date"]))   # every day the bot ran
    test_days = [d for d in run_days if d >= C.TEST_START]
    L = ["# Paper vs backtest tracking", ""]
    if not run_days:
        L.append("No paper trading days yet.")
    else:
        L += [f"The paper test started {C.TEST_START}: day {len(test_days)} of 40. The tables count from that day; "
              "the warm-up days before it are at the bottom.", "",
              "Each row re-runs the backtest on the days the bot ran. Good tracking: correlation near 1, "
              "small gap per day, no missed days.", "",
              "Dollar figures are daily returns times the seat's capital on that day. The last column is the whole gap "
              "per dollar bought or sold (1 bp = 0.01%): above zero means paper did better than the backtest. It mixes two "
              "things: what fills cost, and trades the free data feed added, removed or moved. The fill-cost table below "
              "shows the first one alone. "
              "The backtest's profit is gone if real fills run about 2.4 bp worse on every buy and sell for QQQ, "
              "about 5 bp for TSLA (cost stress tables in results/basket_summary.md and basket_megacaps_summary.md).", ""]
        rows, warm_rows, details, checks, full = [], [], [], [], {}
        first, last = pd.Timestamp(run_days[0]), pd.Timestamp(run_days[-1])
        for seat, cfg in C.SEATS.items():
            if not cfg.get("enabled") or cfg.get("kind", "shares") != "shares":
                continue
            t = tr[tr["seat"] == seat]
            bars = load_bars(cfg["symbol"], (first - timedelta(days=45)).to_pydatetime(),
                             (last + timedelta(days=1)).to_pydatetime(), args.csv)
            full[cfg["symbol"]] = S.day_matrix(bars)
            iex = None
            if cfg.get("entry_filter") == "pressure" and not args.csv and str(last.date()) >= C.TEST_START:
                try:
                    iex = load_iex(cfg["symbol"], max(first, pd.Timestamp(C.TEST_START)), last + timedelta(days=1))
                except Exception as e:          # without it the replay falls back to the full-market reading
                    print(f"{seat}: IEX bars unavailable ({type(e).__name__}: {str(e)[:120]})", flush=True)
            sig = bot_signals(bars, cfg, iex)
            # Same size the bot used each day: the paper's size before SIZE_MULT_FROM, SIZE_MULT x after (cap unchanged).
            k = np.where(sig["date"].astype(str) >= C.SIZE_MULT_FROM, C.SIZE_MULT, 1.0)
            sig["mult"] = np.minimum(S.MAX_LEV, sig["mult"] * k)
            bt = run_shares(sig, start_equity=float(cfg["capital"]))
            bt.index = [str(d) for d in bt.index]
            days = [d for d in bt.index if d in run_days and d >= str(cfg.get("since", ""))]
            if not days:
                continue
            in_test = [d for d in days if d >= C.TEST_START]
            warm = [d for d in days if d < C.TEST_START]
            if in_test:
                row, worst = seat_row(seat, cfg, t, bt, in_test)
                rows.append(row)
                details += worst
            if warm:
                warm_rows.append(seat_row(seat, cfg, t, bt, warm)[0])
            # Decision by decision on the latest day: did the bot see what the backtest sees?
            dd = dec[(dec["time"].astype(str).str[:10] == run_days[-1]) & (dec["symbol"] == cfg["symbol"])]
            s = sig[sig["date"].astype(str) == run_days[-1]].set_index("m")
            for r in dd.itertuples():
                if r.minute not in s.index:
                    continue
                b = s.loc[r.minute]
                # the band rule's own answer on each side (the pressure filter is compared in its own column)
                bt_target = S.decide(b["price"], b["ub"], b["lb"], b["vwap"])
                flag = " **differs**" if int(r.target) != bt_target else ""
                bp, rp = b.get("press", np.nan), getattr(r, "press", np.nan)
                pflag = " **differs**" if (pd.notna(bp) and pd.notna(rp) and (float(rp) > 0.5) != (float(bp) > 0.5)) else ""
                ptxt = f"{float(rp):.2f} / {float(bp):.2f}{pflag}" if pd.notna(bp) and pd.notna(rp) else "n/a"
                checks.append(f"| {str(r.time)[11:16]} | {cfg['symbol']} | {r.price:.2f} / {b['price']:.2f} | "
                              f"{r.ub:.2f} / {b['ub']:.2f} | {r.lb:.2f} / {b['lb']:.2f} | {r.vwap:.2f} / {b['vwap']:.2f} | "
                              f"{int(r.target):+d} / {bt_target:+d}{flag} | {r.leverage:.2f} / {b['mult']:.2f} | {ptxt} |")
        L += TABLE_HEAD + (rows or ["| no test days yet | | | | | | | | |"])
        if details:
            L += ["", "Biggest daily gaps:", ""] + details
        if test_days:
            try:
                fills = paper_fills(tr[tr["date"] >= C.TEST_START], dec, watch, full)
                fills = add_order_times(fills, None if args.csv else paper_orders(test_days))
                L += fill_cost_section(fills, test_days[-1])
            except Exception as e:      # a problem in this table must never hide the tracking above
                L += ["", f"Fill-cost table failed: {type(e).__name__}: {str(e)[:200]}"]
        if checks:
            L += ["", f"## Decisions on {run_days[-1]}: bot / backtest", "",
                  "Bot values come from free real-time data at the moment it ran (a late run shows its clock time); "
                  "backtest values come from full-market minute bars at the scheduled time. Close location is the "
                  "QQQ entry filter (Studies 71/83). The backtest's value is rebuilt from the same mix of bars the bot uses "
                  "(IEX for the newest 15 minutes, full market before that), so the two should agree; a **differs** there means "
                  "the bot's real-time bars arrived late or changed afterwards.", "",
                  "| Time | Symbol | Price | Upper band | Lower band | VWAP | Target | Leverage | Close location |",
                  "|---|---|---|---|---|---|---|---|---|"] + checks
        if not args.csv:
            try:
                L += options_section(tr, run_days, first, last)
            except Exception as e:      # the options check must never hide the shares check
                L += ["", f"Options check failed: {type(e).__name__}: {str(e)[:200]}"]
        if warm_rows:
            L += ["", f"## Before the test started (warm-up days, not counted)", "",
                  f"The days the bot ran before {C.TEST_START}, at the old sizes and rules.", ""] + TABLE_HEAD + warm_rows
    out = Path(args.out) if args.out else (Path("/tmp/tracking_offline") if args.csv else OUT)   # an offline test never writes results/
    out.mkdir(parents=True, exist_ok=True)
    (out / "tracking.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
