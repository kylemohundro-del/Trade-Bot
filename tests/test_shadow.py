"""
Offline tests for shadow.py (made-up prices, no keys). The point of most of them: each frozen rule in the
shadow test must be the SAME rule the research studies ran, so a shadow line cannot quietly become a new,
unregistered strategy. Each rule is run twice on the same made-up prices, once by shadow.py and once by the
research code that produced the registered trial, and the two must agree minute by minute.

  python tests/test_shadow.py
"""
from __future__ import annotations

import datetime as dt
import pathlib
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd

import config as C
import shadow as SH
import signals
import strategy as S
import tracking
from backtest import COMMISSION, SLIPPAGE, run_shares

FINGERPRINT = "e06187eb4850"      # frozen 2026-12-06. Changing it needs a ledger row saying what changed and why.
RESULTS = []


def check(name, cond, detail=""):
    RESULTS.append(bool(cond))
    print(f"{'PASS' if cond else 'FAIL'}  {name}" + (f"  [{detail}]" if detail and not cond else ""), flush=True)


def vector(sig: pd.DataFrame, d) -> np.ndarray:
    """A day's rows (minutes 30..360, then the 15:55 close-out) as the research code's per-minute positions."""
    g = sig[sig["date"] == d].set_index("m")["target"]
    out = np.zeros(S.SESSION_MINUTES)
    for m in range(30, S.FLAT_MINUTE):
        out[m - 1] = g[min(m, 360)]          # after the 15:30 decision the position is held to 15:55
    return out


def rows_vector(sig: pd.DataFrame, d) -> np.ndarray:
    """The same for a frame that has a row for every minute to 15:54 (the band rule)."""
    g = sig[sig["date"] == d].set_index("m")["target"]
    out = np.zeros(S.SESSION_MINUTES)
    for m in range(30, S.FLAT_MINUTE):
        out[m - 1] = g[m]
    return out


def main():
    days = 110
    B = {s: SH.made_up(11 + k, days=days, price=100.0 + 60 * k) for k, s in enumerate(SH.ALL_SYMBOLS)}
    IEX = {s: SH.made_up_iex(B[s], 50 + k) for k, s in enumerate(SH.SEAT_SYMBOLS)}
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="shadow_test_"))
    for s, b in B.items():
        b.rename_axis("timestamp").to_csv(tmp / f"{s}.csv")

    # ------------------------------------------------ 1. the freeze
    check("1 the frozen rules have not changed", SH.fingerprint() == FINGERPRINT, SH.fingerprint())
    check("1 costs are the share backtest's", abs(SH.PER_SHARE - (COMMISSION + SLIPPAGE)) < 1e-12)
    ids = [r["id"] for r in SH.RULES]
    check("1 every scoreboard row points at rules and controls that exist",
          len(set(ids)) == len(ids) and all(i in ids for a in SH.ARMS for i in a[1]) and all(c in SH.CONTROLS for a in SH.ARMS for c in a[2]))
    used = [i for a in SH.ARMS for i in a[1]]
    check("1 every rule is on the scoreboard exactly once", sorted(used) == sorted(ids))

    # ------------------------------------------------ 2. controls = the bot's own tracking backtest
    frames = {s: SH.frame(B[s], IEX[s]) for s in SH.SEAT_SYMBOLS}
    seat_of = {c["symbol"]: (n, c) for n, c in C.SEATS.items() if c.get("enabled") and c.get("kind", "shares") == "shares"}
    same, compared = True, 0
    for sym, p in SH.CONTROLS.items():
        name, cfg = seat_of.get(sym, (None, None))
        as_frozen = cfg and cfg.get("exit_watch") == "vwap" and cfg.get("step", 30) == 30 and (cfg.get("entry_filter") == "pressure") == p["pressure"]
        if not as_frozen:
            continue        # the bot's rule for this seat has changed since the freeze: the control stays the Dec 7 rule
        t = tracking.bot_signals(B[sym], cfg, IEX[sym])
        t = t[t["date"].astype(str) >= C.TEST_START].reset_index(drop=True)
        mine = SH.seat_sig(frames[sym], p)
        mine = mine[mine["date"].astype(str) >= C.TEST_START].reset_index(drop=True)
        compared += 1
        same = same and len(t) == len(mine) and bool((t["target"].values == mine["target"].values).all()) and len(t) > 0
    check("2 each control is the rule tracking.py replays for that seat", same and compared >= 1, f"{compared} seats compared")
    q = SH.seat_sig(frames["QQQ"], SH.CONTROLS["QQQ"])
    mine = SH.seat_dollars(q, 60_000)
    ok = True
    for d, day in q.groupby("date"):
        one = day.copy()
        one["mult"] = np.minimum(S.MAX_LEV, one["mult"] * SH.SIZE_MULT)
        ok = ok and abs(float(run_shares(one, start_equity=60_000.0)["pnl"].iloc[0]) - mine[d]) < 1e-6
    check("2 dollars per day are backtest.run_shares on fixed money", ok and len(mine) > 50)
    hq = SH.seat_dollars(q, 60_000, slip_bps=1.0)
    check("2 harsh costs only ever cost money", bool((hq <= mine + 1e-9).all()) and hq.sum() < mine.sum())

    # ------------------------------------------------ 3. seat rules = the registered research rules
    from research_batch import f_press, run
    from research_batch2 import load as load_min
    from research_zoo2 import i_vwband
    from research_zoo3 import F_cl, lq, shock
    X = {s: load_min(s, str(tmp)) for s in SH.SEAT_SYMBOLS}
    full = {s: SH.frame(B[s]) for s in SH.SEAT_SYMBOLS}          # full-market pressure, as the studies read it

    def research_kw(p):
        kw = dict(filts=(F_cl(30),) if p["pressure"] else (), vwap_exit=p["exit"] == "B", step=p["step"])
        if p.get("shock"):
            kw["skip"] = shock(p["shock"])
        return kw

    def agrees(sym, p):
        skip = SH.shock_days(B[sym], p["shock"]) if p.get("shock") else ()
        sig = SH.seat_sig(full[sym], {**p, "view": "full"}, skip)
        x, bad, traded = X[sym], 0, 0
        for d in x.days:
            ref = lq(x, d, **research_kw(p))
            got = vector(sig, d)
            traded += int((ref != 0).any())
            bad += int(not np.array_equal(ref, got))
        return bad, traded, len(x.days), sig

    for sym, p in SH.CONTROLS.items():
        bad, traded, n, _ = agrees(sym, p)
        check(f"3 control {sym} = the research live rule, minute by minute", bad == 0 and traded > 20, f"{bad} of {n} days differ, {traded} traded")
    for r in SH.RULES:
        if r["kind"] != "seat":
            continue
        bad, traded, n, sig = agrees(r["symbol"], r)
        check(f"3 {r['id']} = its registered rule, minute by minute", bad == 0 and traded > 15, f"{bad} of {n} days differ, {traded} traded")
    # the study's own arithmetic (1x size, compounding from $100k) on one rule
    r98 = SH.BY_ID["qqq_hourly"]
    sig = SH.seat_sig(full["QQQ"], {**r98, "view": "full"})
    mine = run_shares(sig)["ret"]
    ref = run(X["QQQ"], {d: lq(X["QQQ"], d, **research_kw(r98)) for d in X["QQQ"].days}, 0.0)
    mine.index = pd.Index(mine.index)
    check("3 returns the way the studies computed them", len(ref) > 50 and float((mine.reindex(ref.index) - ref).abs().max()) < 1e-9)
    mine_h = run_shares(sig, slip_bps=1.0)["ret"]
    ref_h = run(X["QQQ"], {d: lq(X["QQQ"], d, **research_kw(r98)) for d in X["QQQ"].days}, 1.0)
    mine_h.index = pd.Index(mine_h.index)
    check("3 harsh-cost returns the way the studies computed them", float((mine_h.reindex(ref_h.index) - ref_h).abs().max()) < 1e-9)
    # the pressure filter must actually bite on these prices, or the tests above prove nothing about it
    a = SH.seat_sig(full["QQQ"], {**SH.LIVE, "view": "full"})["target"].values
    b = SH.seat_sig(full["QQQ"], {**SH.LIVE_Q, "view": "full"})["target"].values
    check("3 the pressure filter changes trades on the test prices", int((a != b).sum()) > 50)
    bot_view = SH.seat_sig(frames["QQQ"], SH.LIVE_Q)["target"].values
    check("3 the bot's view and the full-market view disagree somewhere", int((bot_view != b).sum()) > 0)

    # shock days
    k_ok = True
    for k in (1.5, 2.0):
        mine_days = SH.shock_days(B["QQQ"], k)
        ref_days = {d for d in X["QQQ"].days if shock(k)(X["QQQ"], d)}
        k_ok = k_ok and ref_days == {d for d in mine_days if d in set(X["QQQ"].days)} and len(ref_days) >= 2
    check("3 shock days = research_zoo3.shock", k_ok)

    # ------------------------------------------------ 4. the TSLA band rule = Study 178
    band = SH.band_sig(B["TSLA"], 1.0)
    bad = sum(int(not np.array_equal(i_vwband(X["TSLA"], d), rows_vector(band, d))) for d in X["TSLA"].days)
    traded = sum(int((i_vwband(X["TSLA"], d) != 0).any()) for d in X["TSLA"].days)
    check("4 tsla_band = research_zoo2.i_vwband, minute by minute", bad == 0 and traded > 20 and set(band["date"]) == set(X["TSLA"].days),
          f"{bad} days differ, {traded} traded")
    mine = run_shares(band)["ret"]
    mine.index = pd.Index(mine.index)
    ref = run(X["TSLA"], {d: i_vwband(X["TSLA"], d) for d in X["TSLA"].days}, 0.0)
    check("4 its returns match the study's", float((mine.reindex(ref.index) - ref).abs().max()) < 1e-9)

    # ------------------------------------------------ 5. IBS = the Dec 6 audit's version
    import research_checks
    out = tmp / "ibs_out"
    research_checks.part_ibs(str(tmp), out)
    ref = pd.read_csv(out / "ibs_exec_daily_returns.csv", index_col=0)
    ref.index = [pd.Timestamp(x).date() for x in ref.index]
    r = SH.BY_ID["ibs_tech"]
    funds = {f: B[f] for f in r["symbols"]}
    real, harsh = SH.ibs_returns(funds, r["thr"], r["bps"]), SH.ibs_returns(funds, r["thr"], r["harsh"])
    gap = max(float((real.reindex(ref.index) - ref["decide and fill at 15:55 (real)"]).abs().max()),
              float((harsh.reindex(ref.index) - ref["decide and fill at 15:55 (harsh)"]).abs().max()))
    check("5 ibs_tech = research_checks.part_ibs (decide and fill at 15:55)", gap < 1e-12 and int((real != 0).sum()) > 10, f"gap {gap}")
    first = sorted(real.index)[60]
    late = SH.ibs_returns(funds, r["thr"], r["bps"], first)
    check("5 only positions bought on or after the start count", float(late[late.index <= first].abs().sum()) == 0.0
          and float(real[real.index <= first].abs().sum()) > 0 and float((late[late.index > first] - real[real.index > first]).abs().max()) < 1e-15)

    # ------------------------------------------------ 6. the TQQQ / SQQQ vehicle = Studies 20 / 47
    import research_tqqq
    qsig = signals.simulate(B["QQQ"], 1.0, S.FLAT_MINUTE, 60)[0]
    wide = {s: S.day_matrix(B[s]) for s in ("TQQQ", "SQQQ")}
    ok = True
    for bps in (1.0, 3.0):
        mine, _ = SH.vehicle_returns(qsig, wide, 3.0, bps)
        ref = research_tqqq.run(qsig, wide, 3.0, "lev", bps)
        ok = ok and len(ref) > 50 and float((mine - ref).abs().max()) < 1e-12 and float(ref.abs().sum()) > 0
    check("6 tqqq_hourly = research_tqqq.run", ok)
    _, tr = SH.vehicle_returns(qsig, wide, 3.0, 1.0, "tqqq_hourly", 10_000)
    by_day = pd.Series({t[0]: 0.0 for t in tr})
    for t in tr:
        by_day[t[0]] += t[10]
    mine, _ = SH.vehicle_returns(qsig, wide, 3.0, 1.0)
    mine.index = [str(d) for d in mine.index]
    check("6 its trade list adds up to its daily dollars", float((by_day - mine.reindex(by_day.index) * 10_000).abs().max()) < 0.02 * len(tr))

    # ------------------------------------------------ 7. no day may use prices from later days
    start, last = dt.date(2026, 12, 7), dt.date(2026, 12, 11)
    cut = {s: b[b.index.date <= last] for s, b in B.items()}
    cut_iex = {s: b[b.index.date <= last] for s, b in IEX.items()}
    D1, T1, P1 = SH.compute(cut, cut_iex, start, last)
    D2, T2, P2 = SH.compute(B, IEX, start, dt.date(2026, 12, 18))
    m = D1.merge(D2, on=["date", "id"], suffixes=("_a", "_b"))
    check("7 a day's score does not change when later days arrive",
          len(m) == len(D1) and len(D1) >= 5 * (len(SH.RULES) + len(SH.CONTROLS)) - 5 and float((m["pnl_a"] - m["pnl_b"]).abs().max()) < 0.011,
          f"{len(m)} of {len(D1)} rows, max gap {float((m['pnl_a'] - m['pnl_b']).abs().max()) if len(m) else 'n/a'}")
    check("7 no problems on clean data", not P1 and not P2, "; ".join(P1 + P2))
    check("7 every rule and control is scored every day",
          set(D2["id"]) == set(ids) | {f"control_{s}" for s in SH.CONTROLS} and D2.groupby("id")["date"].nunique().min() >= 9)
    TR = pd.DataFrame(T2, columns=SH.TRADE_COLS)
    seat_ids = [r["id"] for r in SH.RULES if r["kind"] in ("seat", "band")]
    by = TR[TR["id"].isin(seat_ids)].groupby(["date", "id"])["pnl"].sum()
    dd = D2.set_index(["date", "id"])["pnl"]
    check("7 the trade list adds up to the daily dollars", float((by - dd.reindex(by.index)).abs().max()) < 0.06)
    one = dict(SH.RULES[0], until="2026-12-09")
    old_rules = list(SH.RULES)
    SH.RULES[0] = one
    SH.BY_ID[one["id"]] = one
    D3, _, _ = SH.compute(B, IEX, start, dt.date(2026, 12, 18))
    SH.RULES[0] = old_rules[0]
    SH.BY_ID[one["id"]] = old_rules[0]
    check("7 a retired line stops on its end date and keeps its record", D3[D3["id"] == one["id"]]["date"].max() == "2026-12-09"
          and len(D3[D3["id"] == one["id"]]) == 3)

    # ------------------------------------------------ 8. the reading rule
    rng = np.random.default_rng(1)
    noise = pd.Series(rng.normal(0, 100, 300))
    check("8 nothing is read before day 40", SH.reading(noise.iloc[:39] + 500, True).startswith("Too early") and SH.checkpoint(39) == 0)
    check("8 a clear gain reads as better at day 40", "better than the live rule" in SH.reading(noise.iloc[:40] + 60, True))
    check("8 a clear loss reads as worse", "Drop it" in SH.reading(noise.iloc[:40] - 60, True))
    check("8 noise reads as no verdict", "no verdict" in SH.reading(noise.iloc[:40], True))
    mixed = pd.concat([noise.iloc[:40] + 60, noise.iloc[40:60] - 900], ignore_index=True)
    check("8 between readings the last reading stands (no peeking)", "Day 40: better" in SH.reading(mixed, True)
          and SH.checkpoint(79) == 40 and SH.checkpoint(80) == 80 and SH.checkpoint(249) == 120 and SH.checkpoint(499) == 250
          and SH.checkpoint(760) == 750 and SH.next_checkpoint(10) == 40 and SH.next_checkpoint(250) == 500)
    check("8 a new seat is read against zero", "making money beyond luck" in SH.reading(noise.iloc[:40] + 60, False)
          and "No trades" in SH.reading(pd.Series(np.zeros(40)), False))
    c = pd.Series(np.random.default_rng(5).normal(100, 800, 12))
    k = SH.BY_ID["qqq_shock_2x"]["risk"]
    rows = [(f"2026-12-{7 + i:02d}", "control_QQQ", round(v, 2), round(v, 2), 1) for i, v in enumerate(c)]
    rows += [(f"2026-12-{7 + i:02d}", "qqq_shock_2x", round(v / k, 2), round(v / k, 2), 1) for i, v in enumerate(c)]
    rows += [(f"2026-12-{7 + i:02d}", "qqq_old", round(v + 10, 2), round(v + 10, 2), 1) for i, v in enumerate(c)]
    page = SH.render(pd.DataFrame(rows, columns=["date", "id", "pnl", "harsh", "trades"]), [], [], "t", "n", None)
    cell = lambda start, n: [x.strip() for x in [l for l in page if l.startswith(start)][0].split("|")][n]
    old_k = SH.BY_ID["qqq_old"]["risk"]
    want_old = sum(old_k * (v + 10) - v for v in c)
    check("8 a lead with smaller swings and the same return per unit of risk shows no difference",
          k > 1.2 and cell("| QQQ seat sits out", 5) == "$0" and cell("| QQQ seat sits out", 3) == SH.usd(float(c.sum()))
          and cell("| QQQ seat, no trading the day after a shock day (range over 2x", 3) == SH.usd(float((c / k).sum()))
          and cell("| QQQ seat on its old rule", 5) == SH.usd(want_old), cell("| QQQ seat sits out", 5) + " / " + cell("| QQQ seat on its old rule", 5))
    false_alarms = sum(1 for k in range(400) if "no verdict" not in SH.reading(pd.Series(np.random.default_rng(100 + k).normal(0, 1, 40)), True))
    check("8 pure luck trips a reading about 1 time in 50 or less", false_alarms <= 14, f"{false_alarms} of 400")

    # ------------------------------------------------ 9. clock rules
    et = SH.ET
    check("9 held during the bot's hours", SH.market_hours(dt.datetime(2026, 12, 7, 12, 0, tzinfo=et)) and SH.market_hours(dt.datetime(2026, 12, 7, 7, 55, tzinfo=et))
          and not SH.market_hours(dt.datetime(2026, 12, 7, 16, 10, tzinfo=et)) and not SH.market_hours(dt.datetime(2026, 12, 5, 12, 0, tzinfo=et)))
    dd3 = [dt.date(2026, 12, 7), dt.date(2026, 12, 8)]
    check("9 today counts only once full-market prices are in", SH.last_complete_day(dd3, dt.datetime(2026, 12, 8, 16, 15, tzinfo=et)) == dd3[0]
          and SH.last_complete_day(dd3, dt.datetime(2026, 12, 8, 16, 16, tzinfo=et)) == dd3[1]
          and SH.last_complete_day(dd3[:1], dt.datetime(2026, 12, 7, 9, 0, tzinfo=et)) is None)

    # ------------------------------------------------ 10. the whole run, offline
    before = {p.name: p.stat().st_mtime for p in (ROOT / "results").glob("shadow*")}
    out = pathlib.Path("/tmp/shadow_offline")
    for p in out.glob("shadow*"):
        p.unlink()
    rc = SH.main(["--offline"])
    text = (out / "shadow.md").read_text() if (out / "shadow.md").exists() else ""
    check("10 the offline run finishes and writes a scoreboard", rc == 0 and "Day 10, through 2026-12-18" in text and text.count("Too early: day 10 of 40") == len(SH.ARMS))
    check("10 offline never touches results/", before == {p.name: p.stat().st_mtime for p in (ROOT / "results").glob("shadow*")})
    check("10 no em dashes in the scoreboard", chr(8212) not in text and chr(8211) not in text)
    daily = pd.read_csv(out / "shadow_daily.csv", dtype={"date": str})
    daily.loc[(daily["date"] == "2026-12-08") & (daily["id"] == "qqq_hourly"), "pnl"] += 250.0
    daily[daily["id"] != "ibs_tech"].to_csv(out / "shadow_daily.csv", index=False)
    SH.main(["--offline"])
    text = (out / "shadow.md").read_text()
    check("10 a past day that changes is reported", "changed since the last run: 1" in text and "2026-12-08 qqq_hourly" in text)
    real_ibs = SH.ibs_returns

    def broken(*a, **k):
        raise RuntimeError("no prices for SOXX")
    SH.ibs_returns = broken
    rc = SH.main(["--offline"])
    SH.ibs_returns = real_ibs
    text = (out / "shadow.md").read_text()
    kept = pd.read_csv(out / "shadow_daily.csv", dtype={"date": str})
    check("10 a line that cannot be scored keeps its record and is reported", rc == 1 and "ibs_tech" in set(kept["id"])
          and "earlier record kept: ibs_tech" in text and "Problems this run: 2" in text)
    rc = SH.main(["--offline"])
    check("10 and the next clean run is clean again", rc == 0 and "Problems this run: 0" in (out / "shadow.md").read_text())

    # ------------------------------------------------ 11. history mode, offline
    rc = SH.main(["--history", "--csv-dir", str(tmp)])
    ref = pd.read_csv(out / "shadow_reference.csv") if (out / "shadow_reference.csv").exists() else pd.DataFrame()
    check("11 the history check runs offline and writes the reference", rc == 0 and list(ref["id"])[:len(ids)] == ids
          and len(ref) == len(ids) + len(SH.ARMS) and (out / "shadow_reference.md").exists())
    row = ref.set_index("id").loc["qqq_paid"]
    check("11 a line identical to its control has no reference", row["per_day"] != row["per_day"])

    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks passed")
    return 0 if all(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())
