"""
Study 5: outside tech. Bitcoin and Ether, traded the way Alpaca allows: spot only, long or cash
(no margin, no shorting on crypto), 0.25% taker fee per side at the first volume tier.

Family A  daily trend (time-series momentum; Liu & Tsyvinski 2021 report 1-4 week momentum in crypto).
          At 16:00 ET each NYSE day, hold the share of the {7, 14, 28}-day trailing returns that are
          positive (0, 1/3, 2/3 or all of the seat), else cash. Rules fixed before looking at results.
Family B  the noise-band + VWAP intraday momentum the bot trades on tech ETFs, run on crypto during
          US hours (9:30-16:00 ET), vol-targeted the same way. Long-only is what Alpaca allows (capped
          at 1x); long/short is shown for reference only.

Same protocol as Study 1: a sleeve needs Sharpe > 0.5 before May 2024 (at realistic fees) to be
considered; the pass gate is Sharpe >= 1.0 since May 2024 at 0.25% per side and positive at 0.50%.
The last section adds each tradable sleeve to the live tech seats and scores the whole account.

Data: Coinbase Exchange public candles (no key needed), cached under data/crypto.

  python research_crypto.py              # needs internet (runs on GitHub Actions)
  python research_crypto.py --offline    # synthetic prices: plumbing test only
Writes results/crypto_summary.md and results/crypto_daily_returns.csv
"""
from __future__ import annotations

import argparse
import threading
import time as _time
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, time
from pathlib import Path

import numpy as np
import pandas as pd

import config as C
import research_common as R
import signals

ET = "America/New_York"
ROOT = Path(__file__).parent
OUT = ROOT / "results"
CACHE = ROOT / "data" / "crypto"
PRODUCTS = {"BTC": "BTC-USD", "ETH": "ETH-USD"}
HOURLY_FROM = pd.Timestamp("2016-06-01", tz="UTC")     # ETH-USD listed on Coinbase in May 2016
MINUTE_FROM = date(2018, 1, 1)
LOOKBACKS = (7, 14, 28)                                # days, fixed in advance
FEES = {"no fees (reference)": 0.0,
        "realistic (0.25% per side, Alpaca taker)": 0.0025,
        "harsh (0.50% per side)": 0.005}
REAL = "realistic (0.25% per side, Alpaca taker)"
HARSH = "harsh (0.50% per side)"
ACCOUNT = 100_000.0
API = "https://api.exchange.coinbase.com/products/{}/candles"
RATE = 7.0                                             # requests/second across threads (public limit ~10)
COLS = ["open", "high", "low", "close", "volume"]
EMPTY = pd.DataFrame(columns=COLS, index=pd.DatetimeIndex([], tz="UTC"), dtype=float)

# ------------------------------------------------------------------ data
_lock = threading.Lock()
_next_slot = [0.0]


def _throttle():
    with _lock:
        now = _time.monotonic()
        wait = _next_slot[0] - now
        _next_slot[0] = max(now, _next_slot[0]) + 1.0 / RATE
    if wait > 0:
        _time.sleep(wait)


def coinbase_candles(product: str, start: pd.Timestamp, end: pd.Timestamp, gran: int) -> pd.DataFrame:
    """Candles with start times in [start, end] (UTC, at most 300). Index: candle start, UTC."""
    import requests
    params = {"start": start.strftime("%Y-%m-%dT%H:%M:%SZ"), "end": end.strftime("%Y-%m-%dT%H:%M:%SZ"),
              "granularity": gran}
    status, text = None, ""
    for attempt in range(8):
        _throttle()
        try:
            r = requests.get(API.format(product), params=params, timeout=30,
                             headers={"User-Agent": "trade-bot-research"})
        except requests.RequestException as e:
            status, text = "error", str(e)
            _time.sleep(2 ** min(attempt, 4))
            continue
        if r.status_code == 200:
            rows = r.json()
            if not isinstance(rows, list) or not rows:
                return EMPTY.copy()
            df = pd.DataFrame(rows, columns=["t", "low", "high", "open", "close", "volume"]).astype(float)
            df.index = pd.to_datetime(df.pop("t").astype("int64"), unit="s", utc=True)
            return df[COLS].sort_index()
        status, text = r.status_code, r.text[:200]
        _time.sleep(2 ** min(attempt, 4))
    raise RuntimeError(f"{product} candles {start}..{end}: {status} {text}")


class Synthetic:
    """Random-walk prices standing in for Coinbase, for offline plumbing tests."""
    SEEDS = {"BTC-USD": 1, "ETH-USD": 2}

    def __init__(self):
        self.paths = {}

    def path(self, product):
        if product not in self.paths:
            rng = np.random.default_rng(self.SEEDS[product])
            idx = pd.date_range("2022-06-01", "2026-12-04", freq="min", tz="UTC")
            ret = rng.normal(2e-7, 8e-4, len(idx))
            self.paths[product] = pd.Series(100 * np.exp(np.cumsum(ret)), index=idx)
        return self.paths[product]

    def candles(self, product, start, end, gran):
        p = self.path(product)[start:end + pd.Timedelta(seconds=gran - 60)]
        if p.empty:
            return EMPTY.copy()
        g = p.resample(f"{gran}s")
        return pd.DataFrame({"open": g.first(), "high": g.max(), "low": g.min(), "close": g.last(),
                             "volume": g.count() * 1.0}).dropna()


FETCH = coinbase_candles


def hourly(product: str, now: pd.Timestamp) -> pd.DataFrame:
    parts = []
    for year in range(HOURLY_FROM.year, now.year + 1):
        f = CACHE / f"{product}_1h_{year}.parquet"
        if f.exists() and year < now.year:
            parts.append(pd.read_parquet(f))
            continue
        s = max(HOURLY_FROM, pd.Timestamp(f"{year}-01-01", tz="UTC"))
        e = min(now.floor("h"), pd.Timestamp(f"{year + 1}-01-01", tz="UTC"))
        chunks = []
        while s < e:
            ce = min(s + pd.Timedelta(hours=299), e - pd.Timedelta(hours=1))
            chunks.append(FETCH(product, s, ce, 3600))
            s = ce + pd.Timedelta(hours=1)
        df = pd.concat([c for c in chunks if len(c)]) if any(len(c) for c in chunks) else EMPTY.copy()
        df = df[~df.index.duplicated()].sort_index()
        CACHE.mkdir(parents=True, exist_ok=True)
        df.to_parquet(f)
        parts.append(df)
    out = pd.concat(parts).sort_index()
    return out[~out.index.duplicated()]


def session_bounds(d: date):
    o = pd.Timestamp(datetime.combine(d, time(9, 30)), tz=ET).tz_convert("UTC")
    return o, o + pd.Timedelta(minutes=389)


def us_hours_minutes(product: str, days: list[date]) -> pd.DataFrame:
    """1-minute bars 9:30-15:59 ET on NYSE days, ET index of bar start, every minute present."""
    months = {}
    for d in days:
        months.setdefault((d.year, d.month), []).append(d)
    this_month = (date.today().year, date.today().month)
    parts = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        for (y, m), ds in sorted(months.items()):
            f = CACHE / f"{product}_1m_{y}-{m:02d}.parquet"
            if f.exists() and (y, m) != this_month:
                parts.append(pd.read_parquet(f))
                continue
            jobs = []
            for d in ds:
                o, c = session_bounds(d)
                mid = o + pd.Timedelta(minutes=299)
                jobs += [(o, mid), (mid + pd.Timedelta(minutes=1), c)]
            got = list(pool.map(lambda w: FETCH(product, w[0], w[1], 60), jobs))
            got = [g for g in got if len(g)]
            df = pd.concat(got).sort_index() if got else EMPTY.copy()
            df = df[~df.index.duplicated()]
            CACHE.mkdir(parents=True, exist_ok=True)
            df.to_parquet(f)
            parts.append(df)
            print(f"{product} minutes {y}-{m:02d}: {len(df)} bars", flush=True)
    raw = pd.concat(parts).sort_index()
    raw.index = raw.index.tz_convert(ET)
    out = []
    for d in days:
        idx = pd.date_range(pd.Timestamp(datetime.combine(d, time(9, 30)), tz=ET), periods=390, freq="min")
        g = raw.reindex(idx)
        if g["close"].notna().sum() < 300:          # thin or missing day: skip it
            continue
        g["close"] = g["close"].ffill().bfill()
        for c in ("open", "high", "low"):
            g[c] = g[c].fillna(g["close"])
        g["volume"] = g["volume"].fillna(0.0)
        out.append(g)
    return pd.concat(out)


# ------------------------------------------------------------------ strategies
def trend_returns(close_utc: pd.Series, days: list[date], fee: float) -> pd.Series:
    """Family A. Return of each day is earned from the previous NYSE day's 16:00 ET to this one's."""
    c = close_utc.sort_index()
    T = [pd.Timestamp(datetime.combine(d, time(16, 0)), tz=ET).tz_convert("UTC") - pd.Timedelta(hours=1)
         for d in days]
    px = np.array([c.asof(t) for t in T], dtype=float)
    sig = np.zeros(len(days))
    for L in LOOKBACKS:
        back = np.array([c.asof(t - pd.Timedelta(days=L)) for t in T], dtype=float)
        sig += np.where(np.isfinite(back) & np.isfinite(px), (px / back - 1 > 0).astype(float), np.nan)
    pos = np.nan_to_num(sig / len(LOOKBACKS))         # share of the seat held, 0..1
    rets, prev_pos = {}, 0.0
    for i in range(1, len(days)):
        if not (np.isfinite(px[i]) and np.isfinite(px[i - 1])):
            continue
        p = pos[i - 1]
        rets[days[i]] = p * (px[i] / px[i - 1] - 1) - fee * abs(p - prev_pos)
        prev_pos = p
    return pd.Series(rets, dtype=float)


def intraday_returns(sig: pd.DataFrame, fee: float, long_only: bool) -> pd.Series:
    """Family B. Positions from the bot's own rules; fees in % of the notional traded."""
    out = {}
    for d, day in sig.groupby("date", sort=True):
        mult = float(day["mult"].iloc[0])
        if long_only:
            mult = min(mult, 1.0)                       # no margin on crypto
        tgt = day["target"].clip(lower=0).values if long_only else day["target"].values
        px = day["price"].values
        r, pos = 0.0, 0
        for i in range(len(px)):
            if i:
                r += pos * (px[i] / px[i - 1] - 1)
            r -= fee * abs(tgt[i] - pos)
            pos = tgt[i]
        out[d] = r * mult
    return pd.Series(out, dtype=float)


# ------------------------------------------------------------------ report
def main():
    global FETCH, CACHE, OUT, HOURLY_FROM, MINUTE_FROM
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true")
    args = ap.parse_args()
    if args.offline:
        FETCH = Synthetic().candles
        CACHE, OUT = Path("/tmp/crypto_test_cache"), Path("/tmp/crypto_test_out")   # never touch results/
        HOURLY_FROM, MINUTE_FROM = pd.Timestamp("2022-07-01", tz="UTC"), date(2023, 1, 2)

    nyse = pd.read_csv(ROOT / "results" / "basket_daily_returns.csv", index_col=0, parse_dates=True).index.date
    now = pd.Timestamp.now(tz="UTC")
    first_trend = (HOURLY_FROM + pd.Timedelta(days=40)).date()
    trend_days = [d for d in nyse if d >= first_trend]
    minute_days = [d for d in nyse if d >= MINUTE_FROM]

    sleeves, tradable = {}, {}
    for name, product in PRODUCTS.items():
        t0 = _time.time()
        h = hourly(product, now)
        print(f"{product}: {len(h)} hourly candles from {h.index.min()} ({_time.time() - t0:.0f}s)", flush=True)
        for tier, fee in FEES.items():
            sleeves[(f"{name} daily trend", tier)] = trend_returns(h["close"], trend_days, fee)
        tradable[f"{name} daily trend"] = True

        t0 = _time.time()
        bars = us_hours_minutes(product, minute_days)
        print(f"{product}: {len(bars)} US-hours minute bars ({_time.time() - t0:.0f}s)", flush=True)
        sig, _, _ = signals.simulate(bars, 1.0)
        for tier, fee in FEES.items():
            sleeves[(f"{name} US-hours momentum, long-only", tier)] = intraday_returns(sig, fee, True)
            sleeves[(f"{name} US-hours momentum, long/short (reference)", tier)] = intraday_returns(sig, fee, False)
        tradable[f"{name} US-hours momentum, long-only"] = True
        tradable[f"{name} US-hours momentum, long/short (reference)"] = False

    for tier in FEES:   # the pair, equal weight
        for fam in ("daily trend", "US-hours momentum, long-only"):
            a, b = sleeves[(f"BTC {fam}", tier)], sleeves[(f"ETH {fam}", tier)]
            sleeves[(f"BTC+ETH {fam}", tier)] = pd.concat([a, b], axis=1).mean(axis=1, skipna=False).dropna()
            tradable[f"BTC+ETH {fam}"] = True

    names = list(dict.fromkeys(n for n, _ in sleeves))
    L = ["# Study 5: outside tech (Bitcoin and Ether)", "",
         f"Unseen period starts {R.UNSEEN_FROM}. Nothing was tuned. Trend rule: hold the share of "
         f"{', '.join(map(str, LOOKBACKS))}-day trailing returns that are positive, decided at 16:00 ET. "
         "US-hours momentum: the bot's own rules on crypto, 9:30-16:00 ET. Data: Coinbase.", "",
         "## Every sleeve", "",
         "| Strategy | Fees | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | "
         f"Weeks >= {R.TARGET_LABEL} since | Days |",
         "|---|---|---|---|---|---|---|---|"]
    verdict = {}
    for n in names:
        for tier in FEES:
            a, b = R.split(sleeves[(n, tier)])
            sa, sb = R.stats(a), R.stats(b)
            if not sa or not sb:
                L.append(f"| {n} | {tier} | n/a | n/a | n/a | n/a | n/a | {len(a) + len(b)} |")
                continue
            L.append(f"| {n} | {tier} | {sa['sharpe']:.2f} | {sb['sharpe']:.2f} | {sb['cagr']:.1%} | "
                     f"{sb['mdd']:.0%} | {sb['weeks_target']:.0%} | {len(a) + len(b)} |")
        sa = R.stats(R.split(sleeves[(n, REAL)])[0])
        su = R.stats(R.split(sleeves[(n, REAL)])[1])
        sh = R.stats(R.split(sleeves[(n, HARSH)])[1])
        first = bool(sa) and sa["sharpe"] > 0.5
        gate = first and bool(su) and bool(sh) and su["sharpe"] >= 1.0 and sh["sharpe"] > 0
        verdict[n] = ("PASS" if gate else "FAIL") + ("" if tradable[n] else " (not tradable on Alpaca)") + \
            ("" if first else ": filtered out before May 2024")

    L += ["", "## Verdicts", "", "Gate: Sharpe > 0.5 before May 2024, then >= 1.0 since at 0.25% per side and "
          "positive at 0.50%.", ""] + [f"- {n}: **{v}**" for n, v in verdict.items()]

    # Whole account: live tech seats plus a crypto seat
    tech = pd.read_csv(ROOT / "results" / "basket_daily_returns.csv", index_col=0, parse_dates=True)
    cols = [f"{c['symbol']} momentum" for c in C.SEATS.values() if c.get("enabled") and c.get("kind", "shares") == "shares"]
    seat_cap = sum(c["capital"] for c in C.SEATS.values() if c.get("enabled") and c.get("kind", "shares") == "shares")
    tech = tech[cols].dropna()
    tech.index = tech.index.date
    tech_acct = (seat_cap / ACCOUNT) * C.SIZE_MULT * tech.mean(axis=1)
    L += ["", f"## Whole account since May 2024: tech seats at {C.SIZE_MULT:g}x plus a crypto seat", "",
          f"Tech seats: {', '.join(cols)}, ${seat_cap:,.0f} of a ${ACCOUNT:,.0f} account, at {C.SIZE_MULT:g}x the "
          "paper's size (4x cap ignored). Crypto at realistic fees, 1x, no margin.", "",
          "| Crypto seat | Share of account | Correlation with tech | Sharpe | CAGR | Max DD | "
          f"Weeks >= {R.TARGET_LABEL} | Best-case weekly at Kelly |",
          "|---|---|---|---|---|---|---|---|"]
    base = R.stats(R.split(tech_acct)[1])
    L.append(f"| none | 0% | n/a | {base['sharpe']:.2f} | {base['cagr']:.1%} | {base['mdd']:.0%} | "
             f"{base['weeks_target']:.0%} | {base['ceiling_week']:+.2%} |")
    combos = {"tech seats only": tech_acct}
    for n in names:
        if not tradable[n]:
            continue
        cr = sleeves[(n, REAL)]
        both = pd.concat([tech_acct.rename("t"), cr.rename("c")], axis=1).dropna()
        u = both[pd.Index(both.index) >= R.UNSEEN_FROM]
        corr = u["t"].corr(u["c"])
        for w in (0.1, 0.2, 0.3):
            acct = both["t"] + w * both["c"]
            s = R.stats(R.split(acct)[1])
            combos[f"{n} at {w:.0%}"] = acct
            L.append(f"| {n} | {w:.0%} | {corr:.2f} | {s['sharpe']:.2f} | {s['cagr']:.1%} | {s['mdd']:.0%} | "
                     f"{s['weeks_target']:.0%} | {s['ceiling_week']:+.2%} |")

    OUT.mkdir(parents=True, exist_ok=True)
    pd.DataFrame({f"{n} | {t}": s for (n, t), s in sleeves.items() if t == REAL}).to_csv(OUT / "crypto_daily_returns.csv")
    (OUT / "crypto_summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
