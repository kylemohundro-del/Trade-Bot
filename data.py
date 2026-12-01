"""Download and cache SPY 1-minute bars. Alpaca (SIP, 2016 on) if its keys exist, else Databento (Nasdaq, May 2018 on).

Prices are RAW (not dividend-adjusted). The strategy is intraday only, so dividends never touch P&L,
and option strikes must be picked from the price SPY actually traded at that day.
v1.1 used dividend-adjusted history, which shifted old prices down several dollars and broke strike selection."""
from __future__ import annotations

import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pandas as pd

ET = "America/New_York"
CACHE = Path(__file__).parent / "data"


def _client():
    from alpaca.data.historical import StockHistoricalDataClient

    return StockHistoricalDataClient(os.environ["ALPACA_KEY"], os.environ["ALPACA_SECRET"])


def fetch_minutes(symbol: str, start: datetime, end: datetime, feed: str = "sip") -> pd.DataFrame:
    """Regular-session 1-minute bars, ET index of bar START time."""
    from alpaca.data.enums import DataFeed, Adjustment
    from alpaca.data.requests import StockBarsRequest
    from alpaca.data.timeframe import TimeFrame

    req = StockBarsRequest(
        symbol_or_symbols=symbol,
        timeframe=TimeFrame.Minute,
        start=start,
        end=end,
        adjustment=Adjustment.RAW,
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


def load_history(symbol: str = "SPY", start_year: int = 2016) -> pd.DataFrame:
    """Cache one parquet per year; only the current year is refreshed."""
    if not os.environ.get("ALPACA_KEY") and os.environ.get("DATABENTO_KEY"):
        return load_history_databento(symbol, max(start_year, 2018))
    CACHE.mkdir(exist_ok=True)
    frames = []
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    for year in range(start_year, now.year + 1):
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
    return pd.concat(frames).sort_index()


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
