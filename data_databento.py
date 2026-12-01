"""
Real 0DTE option QUOTES (bid/ask every minute) from Databento OPRA, schema cbbo-1m.
Better than trade bars: the backtest buys at the ask and sells at the bid, like a real fill.

Needs DATABENTO_KEY. New Databento accounts get $125 of free data credit.
Every request is priced first with metadata.get_cost; the run stops before DATABENTO_BUDGET ($) is exceeded.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

import pandas as pd

ET = "America/New_York"
CACHE = Path(__file__).parent / "data" / "opra"
DATASET, SCHEMA = "OPRA.PILLAR", "cbbo-1m"


class BudgetExceeded(RuntimeError):
    pass


def osi(sym: str) -> str:
    """SPY261130C00600000 -> 'SPY   261130C00600000' (6-char padded root, OCC/OSI format)."""
    return f"{sym[:-15]:<6}{sym[-15:]}"


def compact(raw: str) -> str:
    return raw.replace(" ", "")


class Databento:
    def __init__(self, budget: float | None = None):
        import databento as db

        self.client = db.Historical(os.environ["DATABENTO_KEY"])
        self.budget = float(budget if budget is not None else os.environ.get("DATABENTO_BUDGET", "100"))
        self.spent = 0.0
        CACHE.mkdir(parents=True, exist_ok=True)

    def _request(self, symbols: list[str], day) -> dict:
        start = pd.Timestamp(day).tz_localize(ET) + pd.Timedelta(hours=9, minutes=30)
        end = start + pd.Timedelta(hours=6, minutes=35)
        return dict(dataset=DATASET, schema=SCHEMA, symbols=[osi(s) for s in symbols],
                    stype_in="raw_symbol", start=start.isoformat(), end=end.isoformat())

    def _missing(self, symbols: list[str], day) -> list[str]:
        tried_path = CACHE / f"{day}.json"
        tried = set(json.loads(tried_path.read_text())) if tried_path.exists() else set()
        return sorted(set(symbols) - tried)

    def estimate(self, symbols: list[str], day) -> float:
        """Price of the data not cached yet. Metadata calls are free."""
        missing = self._missing(symbols, day)
        return float(self.client.metadata.get_cost(**self._request(missing, day))) if missing else 0.0

    def day(self, symbols: list[str], day) -> pd.DataFrame:
        """Columns: symbol, m (minutes since 9:30 ET), bid, ask. Cached per day."""
        bars_path, tried_path = CACHE / f"{day}.parquet", CACHE / f"{day}.json"
        have = pd.read_parquet(bars_path) if bars_path.exists() else None
        tried = set(json.loads(tried_path.read_text())) if tried_path.exists() else set()
        missing = sorted(set(symbols) - tried)
        if missing:
            req = self._request(missing, day)
            cost = self.client.metadata.get_cost(**req)
            if self.spent + cost > self.budget:
                raise BudgetExceeded(f"next request ${cost:.2f} would pass budget ${self.budget:.0f} (spent ${self.spent:.2f})")
            df = self.client.timeseries.get_range(**req).to_df()
            self.spent += cost
            if len(df):
                t = df.index.tz_convert(ET)
                new = pd.DataFrame({
                    "symbol": df["symbol"].map(compact).values,
                    "m": ((t.hour - 9) * 60 + t.minute - 30).values,
                    "bid": df["bid_px_00"].astype(float).values,
                    "ask": df["ask_px_00"].astype(float).values,
                })
                new = new[(new["m"] >= 1) & (new["m"] <= 390)]
                have = pd.concat([x for x in (have, new) if x is not None and len(x)])
                have.to_parquet(bars_path)
            tried_path.write_text(json.dumps(sorted(tried | set(missing))))
        return have if have is not None else pd.DataFrame(columns=["symbol", "m", "bid", "ask"])
