"""Download and cache 1-minute bars. Alpaca (SIP, 2016 on) if its keys exist, else Databento (Nasdaq, May 2018 on).

The cache holds RAW prices (what actually traded; they never change). Signals use SPLIT-adjusted prices:
load_history() rescales old bars to today's share count. Without that, a split looks like a -50% day:
the 14-day volatility estimate explodes and the strategy trades at a tenth of its size for three weeks
(XLK split 2-for-1 on 2025-12-05, SMH on 2023-05-05), and the band is wrong on the split day.
Prices are never dividend-adjusted: the strategy is intraday only, and option strikes must be picked
from the price that actually traded (the options backtest asks for raw prices)."""
from __future__ import annotations

import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pandas as pd

ET = "America/New_York"
CACHE = Path(__file__).parent / "data"


def with_timeout(client, seconds: float):
    """Alpaca's SDK sends requests with no timeout, so one stalled connection would hang the trading day.
    Give every request of this client a timeout (seconds without a byte from the server)."""
    session = getattr(client, "_session", None)
    if session is not None and not getattr(session, "_has_timeout", False):
        send = session.request

        def request(method, url, **kw):
            kw.setdefault("timeout", seconds)
            return send(method, url, **kw)

        session.request = request
        session._has_timeout = True
    return client


def _client():
    from alpaca.data.historical import StockHistoricalDataClient

    return with_timeout(StockHistoricalDataClient(os.environ["ALPACA_KEY"], os.environ["ALPACA_SECRET"]), 30)


def fetch_minutes(symbol: str, start: datetime, end: datetime, feed: str = "sip",
                  adjustment: str = "raw") -> pd.DataFrame:
    """Regular-session 1-minute bars, ET index of bar START time. adjustment: "raw" or "split"
    (the live bot asks for "split" so a split inside its 30-day window cannot distort sizing)."""
    from alpaca.data.enums import DataFeed, Adjustment
    from alpaca.data.requests import StockBarsRequest
    from alpaca.data.timeframe import TimeFrame

    req = StockBarsRequest(
        symbol_or_symbols=symbol,
        timeframe=TimeFrame.Minute,
        start=start,
        end=end,
        adjustment=Adjustment(adjustment),
        feed=DataFeed(feed),
    )
    df = _client().get_stock_bars(req).df
    if df.empty:
        return df
    df = df.xs(symbol, level="symbol")[["open", "high", "low", "close", "volume"]]
    df.index = df.index.tz_convert(ET)
    t = df.index.time
    keep = (t >= pd.Timestamp("09:30").time()) & (t < pd.Timestamp("16:00").time())
    return df[keep]


def fetch_option_minutes(symbols: list[str], day) -> pd.DataFrame:
    """1-minute bars for option contracts on one day. Columns: symbol, open..volume; ET bar-start index.
    Alpaca option history starts February 2024. Contracts that never traded return nothing."""
    from alpaca.data.historical.option import OptionHistoricalDataClient
    from alpaca.data.requests import OptionBarsRequest
    from alpaca.data.timeframe import TimeFrame

    client = OptionHistoricalDataClient(os.environ["ALPACA_KEY"], os.environ["ALPACA_SECRET"])
    start = pd.Timestamp(day).tz_localize(ET) + pd.Timedelta(hours=9, minutes=30)
    req = OptionBarsRequest(symbol_or_symbols=symbols, timeframe=TimeFrame.Minute,
                            start=start.to_pydatetime(), end=(start + pd.Timedelta(hours=7)).to_pydatetime())
    df = client.get_option_bars(req).df
    import time
    time.sleep(0.35)  # stay under the free plan's 200 requests/minute
    if df.empty:
        return pd.DataFrame(columns=["symbol", "open", "high", "low", "close", "volume"])
    df = df.reset_index().set_index("timestamp")
    df.index = df.index.tz_convert(ET)
    return df[["symbol", "open", "high", "low", "close", "volume"]]


def load_option_day(symbols: list[str], day) -> pd.DataFrame:
    """Cached per day; fetches only symbols not already cached."""
    import json

    folder = CACHE / "options"
    folder.mkdir(parents=True, exist_ok=True)
    bars_path, tried_path = folder / f"{day}.parquet", folder / f"{day}.json"
    have = pd.read_parquet(bars_path) if bars_path.exists() else None
    tried = set(json.loads(tried_path.read_text())) if tried_path.exists() else set()
    missing = sorted(set(symbols) - tried)
    if missing:
        new = fetch_option_minutes(missing, day)
        have = pd.concat([x for x in (have, new) if x is not None and len(x)]) if (have is not None or len(new)) else new
        if have is not None and len(have):
            have.to_parquet(bars_path)
        tried_path.write_text(json.dumps(sorted(tried | set(missing))))
    return have if have is not None else pd.DataFrame(columns=["symbol", "close"])


def daily_bars(symbol: str, start_year: int = 2016) -> pd.DataFrame:
    """Daily bars by date: open, close and volume as they traded (raw), and the split-adjusted open and close.
    Empty when Alpaca has nothing under that symbol."""
    from alpaca.data.enums import Adjustment, DataFeed
    from alpaca.data.requests import StockBarsRequest
    from alpaca.data.timeframe import TimeFrame

    end = datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(minutes=20)
    got = {}
    for adj in (Adjustment.RAW, Adjustment.SPLIT):
        req = StockBarsRequest(symbol_or_symbols=symbol, timeframe=TimeFrame.Day, start=datetime(start_year, 1, 1),
                               end=end, adjustment=adj, feed=DataFeed.SIP)
        df = _client().get_stock_bars(req).df
        if df.empty:
            return pd.DataFrame(columns=["open", "close", "volume", "adj_open", "adj_close"])
        d = df.xs(symbol, level="symbol")[["open", "close", "volume"]]
        d.index = d.index.tz_convert(ET).date
        got[adj] = d
    out = got[Adjustment.RAW].copy()
    out["adj_close"] = got[Adjustment.SPLIT]["close"]
    out["adj_open"] = got[Adjustment.SPLIT]["open"]
    return out


def split_factors(symbol: str, start_year: int = 2016) -> pd.Series:
    """date -> multiplier that puts that day's raw prices on today's share count (1.0 when no split
    came later). Taken from Alpaca's own split-adjusted daily closes, so no split is guessed."""
    d = daily_bars(symbol, start_year)
    return snap_factors((d["adj_close"] / d["close"]).dropna())


def snap_factors(f: pd.Series) -> pd.Series:
    """Adjusted closes are rounded to the cent, so adjusted/raw wobbles around the true ratio (0.50002,
    7.9996 ...). Left alone, that rescales each day by a slightly different amount and moves prices
    against the band by a fraction of a basis point. Snap each value to the exact split ratio."""
    from fractions import Fraction

    def snap(x: float) -> float:
        fr = Fraction(float(x)).limit_denominator(200)
        v = fr.numerator / fr.denominator
        return v if v > 0 and abs(v / x - 1) < 0.003 else float(x)

    return f.map(snap)


def apply_split_factors(bars: pd.DataFrame, factors: pd.Series) -> pd.DataFrame:
    """Rescale raw bars (prices x factor, volume / factor). Days with no factor keep the nearest one."""
    if bars.empty or factors.empty or (factors == 1.0).all():
        return bars
    dates = pd.Index(bars.index.date)
    f = factors.reindex(sorted(set(dates) | set(factors.index))).ffill().bfill().reindex(dates).values
    out = bars.copy()
    for c in ("open", "high", "low", "close"):
        out[c] = out[c].values * f
    out["volume"] = out["volume"].values / f
    return out


def load_history(symbol: str = "SPY", start_year: int = 2016, adjust: str = "split",
                 end_year: int | None = None) -> pd.DataFrame:
    """Cache one raw parquet per year; only the current year is refreshed.
    adjust="split" (default) returns split-adjusted prices for signals; "raw" returns what traded.
    end_year: last year to load (default: this year)."""
    if not os.environ.get("ALPACA_KEY") and os.environ.get("DATABENTO_KEY"):
        return load_history_databento(symbol, max(start_year, 2018))
    CACHE.mkdir(exist_ok=True)
    frames = []
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    for year in range(start_year, min(end_year or now.year, now.year) + 1):
        path = CACHE / f"{symbol}_{year}_raw.parquet"
        if path.exists() and year < now.year:
            frames.append(pd.read_parquet(path))
            continue
        start = datetime(year, 1, 1)
        # Free plan: SIP history allowed if it ends at least 15 minutes ago.
        end = min(datetime(year + 1, 1, 1), now - timedelta(minutes=20))
        print(f"downloading {symbol} {year} (Alpaca SIP) ...", flush=True)
        df = fetch_minutes(symbol, start, end)
        df.to_parquet(path)
        frames.append(df)
    bars = pd.concat(frames).sort_index()
    if adjust == "split":
        f = split_factors(symbol, start_year)
        n = int((f != 1.0).sum())
        if n:
            print(f"{symbol}: split-adjusting {n} days (factors {sorted(set(f.round(4)))})", flush=True)
        bars = apply_split_factors(bars, f)
        bars.attrs["split_factors"] = f      # backtests charge costs on the shares actually traded that day
    return bars


def load_history_databento(symbol: str = "SPY", start_year: int = 2018) -> pd.DataFrame:
    """SPY 1-minute bars from Databento Nasdaq TotalView (XNAS.ITCH, data from 2018-05-01).
    Nasdaq prints only: prices match the consolidated tape to the penny for SPY; volume (for VWAP) is a subset."""
    import databento as db

    client = db.Historical(os.environ["DATABENTO_KEY"])
    budget = float(os.environ.get("DATABENTO_EQUITY_BUDGET", "10"))
    spent, frames = 0.0, []
    CACHE.mkdir(exist_ok=True)
    today = pd.Timestamp.now(tz=ET).normalize()
    for year in range(start_year, today.year + 1):
        path = CACHE / f"{symbol}_{year}_xnas.parquet"
        if path.exists() and year < today.year:
            frames.append(pd.read_parquet(path))
            continue
        start = max(pd.Timestamp(f"{year}-01-01", tz=ET), pd.Timestamp("2018-05-01", tz=ET))
        end = min(pd.Timestamp(f"{year + 1}-01-01", tz=ET), today)  # historical data is T+1
        req = dict(dataset="XNAS.ITCH", schema="ohlcv-1m", symbols=[symbol],
                   start=start.isoformat(), end=end.isoformat())
        cost = client.metadata.get_cost(**req)
        if spent + cost > budget:
            raise RuntimeError(f"SPY minute data would cost ${spent + cost:.2f}, over DATABENTO_EQUITY_BUDGET ${budget:.0f}")
        print(f"downloading {symbol} {year} (Databento XNAS, ${cost:.2f}) ...", flush=True)
        df = client.timeseries.get_range(**req).to_df()
        spent += cost
        df = df[["open", "high", "low", "close", "volume"]].astype(float)
        df.index = df.index.tz_convert(ET)
        t = df.index.time
        df = df[(t >= pd.Timestamp("09:30").time()) & (t < pd.Timestamp("16:00").time())]
        df.to_parquet(path)
        frames.append(df)
    print(f"Databento SPY minute data cost: ${spent:.2f}")
    return pd.concat(frames).sort_index()
