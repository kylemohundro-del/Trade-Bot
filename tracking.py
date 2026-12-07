"""
Daily check: is the paper bot doing what the backtest says it should, day by day?

For each shares seat, the backtest is re-run over the same days the bot traded, with the same rules
and capital, and daily P&L is compared. Large gaps point to bugs, missed runs, or slippage the
backtest doesn't charge. The paper test can only be trusted if the two track closely.

For each options seat, every trade the bot made is set beside the same trade in the options backtest,
priced from real bid/ask quotes (Databento, a day later): did the paper account fill at prices a real
order would have got? Needs DATABENTO_KEY; skipped without it.

  python tracking.py                       # Alpaca keys, logs/trades.csv
  python tracking.py --csv bars.csv --logs DIR   # offline test
Writes results/tracking.md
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv")
    ap.add_argument("--logs", default=str(ROOT / "logs"))
    args = ap.parse_args()

    path = Path(args.logs) / "trades.csv"
    dec_path = Path(args.logs) / "decisions.csv"
    tr = pd.read_csv(path) if path.exists() else pd.DataFrame(columns=["date", "seat", "pnl"])
    dec = pd.read_csv(dec_path) if dec_path.exists() else pd.DataFrame(columns=["time", "minute", "symbol"])
    tr["date"] = tr["date"].astype(str)
    run_days = sorted({str(x)[:10] for x in dec["time"]} | set(tr["date"]))   # every day the bot ran
    L = ["# Paper vs backtest tracking", ""]
    if not run_days:
        L.append("No paper trading days yet.")
    else:
        L += ["Each row re-runs the backtest on the days the bot ran. Good tracking: correlation near 1, "
              "small gap per day, no missed days.", "",
              "Dollar figures are daily returns times the seat's capital on that day. The last column is the gap "
              "per dollar bought or sold (1 bp = 0.01%): above zero means paper did better than the backtest. "
              "The backtest's profit is gone if real fills run about 2.4 bp worse on every buy and sell for QQQ, "
              "about 5 bp for TSLA (cost stress tables in results/basket_summary.md and basket_megacaps_summary.md).", "",
              "| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |",
              "|---|---|---|---|---|---|---|---|---|"]
        details, checks = [], []
        first, last = pd.Timestamp(run_days[0]), pd.Timestamp(run_days[-1])
        for seat, cfg in C.SEATS.items():
            if not cfg.get("enabled") or cfg.get("kind", "shares") != "shares":
                continue
            t = tr[tr["seat"] == seat]
            bars = load_bars(cfg["symbol"], (first - timedelta(days=45)).to_pydatetime(),
                             (last + timedelta(days=1)).to_pydatetime(), args.csv)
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
            # Compare daily returns on the capital the seat had that day, so neither backtest compounding
            # nor a later change of seat size can distort the scale.
            cap = pd.Series({d: C.seat_capital(seat, d) for d in days})
            paper = t.groupby("date")["pnl"].sum().reindex(days, fill_value=0.0)
            back = bt["ret"].reindex(days, fill_value=0.0) * cap
            traded = float((t["qty"] * (t["entry"] + t["exit"])).groupby(t["date"]).sum().reindex(days, fill_value=0.0).sum()) if len(t) else 0.0
            gap = paper - back
            corr = np.corrcoef(paper, back)[0, 1] if len(days) > 2 and paper.std() > 0 and back.std() > 0 else np.nan
            missed = int(((paper == 0) & (back != 0)).sum())
            opposite = int(((np.sign(paper) * np.sign(back)) < 0).sum())
            gap_bp = f"{gap.sum() / traded * 1e4:+.1f}" if traded > 0 else "n/a"
            L.append(f"| {seat} ({cfg['symbol']}) | {len(days)} | {paper.sum():,.0f} | {back.sum():,.0f} | "
                     f"{gap.mean():+,.0f} | {corr:.2f} | {missed} | {opposite} | {gap_bp} |")
            worst = gap.abs().sort_values(ascending=False).head(3)
            for d in worst.index:
                if abs(gap[d]) > 0:
                    details.append(f"- {seat} {d}: paper {paper[d]:+,.2f} vs backtest {back[d]:+,.2f}")
            # Decision by decision on the latest day: did the bot see what the backtest sees?
            dd = dec[(dec["time"].astype(str).str[:10] == run_days[-1]) & (dec["symbol"] == cfg["symbol"])]
            s = sig[sig["date"].astype(str) == run_days[-1]].set_index("m")
            for r in dd.itertuples():
                if r.minute not in s.index:
                    continue
                b = s.loc[r.minute]
                # the band rule's own answer on each side (the pressure filter is compared in its own column)
                bt = S.decide(b["price"], b["ub"], b["lb"], b["vwap"])
                flag = " **differs**" if int(r.target) != bt else ""
                bp, rp = b.get("press", np.nan), getattr(r, "press", np.nan)
                pflag = " **differs**" if (pd.notna(bp) and pd.notna(rp) and (float(rp) > 0.5) != (float(bp) > 0.5)) else ""
                ptxt = f"{float(rp):.2f} / {float(bp):.2f}{pflag}" if pd.notna(bp) and pd.notna(rp) else "n/a"
                checks.append(f"| {str(r.time)[11:16]} | {cfg['symbol']} | {r.price:.2f} / {b['price']:.2f} | "
                              f"{r.ub:.2f} / {b['ub']:.2f} | {r.lb:.2f} / {b['lb']:.2f} | {r.vwap:.2f} / {b['vwap']:.2f} | "
                              f"{int(r.target):+d} / {bt:+d}{flag} | {r.leverage:.2f} / {b['mult']:.2f} | {ptxt} |")
        if details:
            L += ["", "Biggest daily gaps:", ""] + details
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
    OUT.mkdir(exist_ok=True)
    (OUT / "tracking.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
