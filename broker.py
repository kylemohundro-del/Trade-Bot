"""Thin Alpaca wrappers. Paper account only."""
from __future__ import annotations

import os
import time
import uuid

from alpaca.trading.client import TradingClient
from alpaca.trading.enums import OrderClass, OrderSide, PositionIntent, TimeInForce
from alpaca.trading.requests import GetOrderByIdRequest, MarketOrderRequest, OptionLegRequest

from data import with_timeout

PAPER = True  # v1.x never trades real money
REQUEST_TIMEOUT = 20   # seconds; see data.with_timeout


def trading() -> TradingClient:
    return with_timeout(TradingClient(os.environ["ALPACA_KEY"], os.environ["ALPACA_SECRET"], paper=PAPER), REQUEST_TIMEOUT)


def _coid(tag: str) -> str:
    return f"{tag}-{uuid.uuid4().hex[:10]}"


def _status(o) -> str:
    return str(getattr(o.status, "value", o.status)).lower()


def settle(tc, order, timeout: int = 20):
    """Wait for a fill. If not filled in time, cancel the rest. Returns (order, filled_qty)."""
    end, o = time.time() + timeout, order
    while time.time() < end:
        o = tc.get_order_by_id(order.id, filter=GetOrderByIdRequest(nested=True))
        if _status(o) == "filled":
            break
        if _status(o) in ("canceled", "expired", "rejected"):
            break
        time.sleep(1)
    if _status(o) not in ("filled", "canceled", "expired", "rejected"):
        try:
            tc.cancel_order_by_id(order.id)
            time.sleep(2)
        except Exception:
            pass
        o = tc.get_order_by_id(order.id, filter=GetOrderByIdRequest(nested=True))
    return o, int(float(o.filled_qty or 0))


def market(tc, symbol: str, qty: int, side: str, tag: str, intent: PositionIntent | None = None):
    """Returns (avg_fill_price or None, filled_qty)."""
    req = MarketOrderRequest(symbol=symbol, qty=qty, time_in_force=TimeInForce.DAY,
                             side=OrderSide.BUY if side == "buy" else OrderSide.SELL,
                             client_order_id=_coid(tag), position_intent=intent)
    o, filled = settle(tc, tc.submit_order(req))
    return (float(o.filled_avg_price) if o.filled_avg_price else None), filled


def spread(tc, short_sym: str, long_sym: str, qty: int, tag: str, opening: bool):
    """Opening: sell short leg, buy long leg. Closing: the reverse.
    Returns (net per share or None, filled_qty). net = credit when opening, debit when closing."""
    if opening:
        legs = [OptionLegRequest(symbol=short_sym, ratio_qty=1, side=OrderSide.SELL, position_intent=PositionIntent.SELL_TO_OPEN),
                OptionLegRequest(symbol=long_sym, ratio_qty=1, side=OrderSide.BUY, position_intent=PositionIntent.BUY_TO_OPEN)]
    else:
        legs = [OptionLegRequest(symbol=short_sym, ratio_qty=1, side=OrderSide.BUY, position_intent=PositionIntent.BUY_TO_CLOSE),
                OptionLegRequest(symbol=long_sym, ratio_qty=1, side=OrderSide.SELL, position_intent=PositionIntent.SELL_TO_CLOSE)]
    req = MarketOrderRequest(qty=qty, order_class=OrderClass.MLEG, time_in_force=TimeInForce.DAY,
                             legs=legs, client_order_id=_coid(tag))
    o, filled = settle(tc, tc.submit_order(req))
    px = {leg.symbol: float(leg.filled_avg_price) for leg in (o.legs or []) if leg.filled_avg_price}
    net = (px[short_sym] - px[long_sym]) if (short_sym in px and long_sym in px) else None
    return net, filled


def quotes(symbols: list[str]) -> dict:
    """symbol -> (bid, ask). Free plan = indicative feed."""
    from alpaca.data.enums import OptionsFeed
    from alpaca.data.historical.option import OptionHistoricalDataClient
    from alpaca.data.requests import OptionLatestQuoteRequest

    c = with_timeout(OptionHistoricalDataClient(os.environ["ALPACA_KEY"], os.environ["ALPACA_SECRET"]), REQUEST_TIMEOUT)
    q = c.get_option_latest_quote(OptionLatestQuoteRequest(symbol_or_symbols=symbols, feed=OptionsFeed.INDICATIVE))
    return {s: (float(v.bid_price or 0), float(v.ask_price or 0)) for s, v in q.items()}


def _signed_qty(p) -> int:
    q = abs(float(p.qty))
    side = str(getattr(p.side, "value", p.side)).lower()
    return int(-q if side == "short" else q)


def positions(tc) -> dict:
    """symbol -> signed quantity (negative = short)."""
    return {p.symbol: _signed_qty(p) for p in tc.get_all_positions()}


def position_details(tc) -> dict:
    """symbol -> (signed quantity, average entry price)."""
    return {p.symbol: (_signed_qty(p), float(p.avg_entry_price or 0)) for p in tc.get_all_positions()}
