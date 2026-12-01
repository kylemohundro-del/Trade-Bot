"""Contract selection shared by the options backtest and the live bot."""
from __future__ import annotations

import math
from datetime import date as Date


def occ(underlying: str, expiry: Date, cp: str, strike: float) -> str:
    """OCC symbol, e.g. SPY261130C00600000."""
    return f"{underlying}{expiry:%y%m%d}{cp}{int(round(strike * 1000)):08d}"


def long_contract(underlying: str, expiry: Date, spot: float, side: int, offset: float) -> str:
    """Call for side=+1, put for side=-1. offset dollars out of the money from the nearest strike."""
    atm = round(spot)
    if side > 0:
        return occ(underlying, expiry, "C", atm + offset)
    return occ(underlying, expiry, "P", atm - offset)


def credit_spread(underlying: str, expiry: Date, spot: float, side: int, offset: float, width: float):
    """(short_symbol, long_symbol). side=+1 -> put credit spread, side=-1 -> call credit spread."""
    if side > 0:
        short_k = math.floor(spot - offset)
        return occ(underlying, expiry, "P", short_k), occ(underlying, expiry, "P", short_k - width)
    short_k = math.ceil(spot + offset)
    return occ(underlying, expiry, "C", short_k), occ(underlying, expiry, "C", short_k + width)


def parse(symbol: str):
    """-> (cp, strike) from an OCC symbol."""
    return symbol[-9], int(symbol[-8:]) / 1000


def intrinsic(symbol: str, spot: float) -> float:
    cp, k = parse(symbol)
    return max(0.0, spot - k) if cp == "C" else max(0.0, k - spot)
