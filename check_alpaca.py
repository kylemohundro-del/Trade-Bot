"""Connection check: Alpaca paper account, settings the bot needs, and data feeds.
Writes logs/connection_check.md. Never prints keys or the account number (public repo)."""
from __future__ import annotations

import os
import traceback
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")
OUT = Path(__file__).parent / "logs" / "connection_check.md"
lines = [f"# Alpaca connection check", "", f"Run at {datetime.now(ET):%Y-%m-%d %H:%M %Z}", ""]


def check(name, fn):
    try:
        lines.append(f"- PASS {name}: {fn()}")
    except Exception as e:
        lines.append(f"- FAIL {name}: {type(e).__name__}: {str(e)[:200]}")
        traceback.print_exc()


lines.append(f"- {'PASS' if os.environ.get('ALPACA_KEY') else 'FAIL'} ALPACA_KEY secret present")
lines.append(f"- {'PASS' if os.environ.get('ALPACA_SECRET') else 'FAIL'} ALPACA_SECRET secret present")

import broker as B

tc = B.trading()


def acct():
    a = tc.get_account()
    return (f"status {getattr(a.status, 'value', a.status)}, equity ${float(a.equity):,.0f}, "
            f"buying power ${float(a.buying_power):,.0f}, multiplier {a.multiplier}, "
            f"shorting {'on' if a.shorting_enabled else 'OFF'}, options level {a.options_trading_level}, "
            f"PDT flag {a.pattern_day_trader}, blocked {a.trading_blocked or a.account_blocked}")


def clock():
    c = tc.get_clock()
    return f"market {'OPEN' if c.is_open else 'closed'}, next open {c.next_open.astimezone(ET):%a %m/%d %H:%M} ET"


def positions():
    p = B.positions(tc)
    return f"{len(p)} open positions {p if p else ''}"


def spy_history():
    from data import fetch_minutes
    end = datetime.now(ET) - timedelta(minutes=20)
    df = fetch_minutes("SPY", end - timedelta(days=5), end, feed="sip")
    return f"{len(df)} SIP minute bars, last {df.index[-1]:%m/%d %H:%M} close ${df['close'].iloc[-1]:.2f}"


def spy_iex():
    from data import fetch_minutes
    end = datetime.now(ET)
    df = fetch_minutes("SPY", end - timedelta(days=4), end, feed="iex")
    return f"{len(df)} IEX minute bars, last {df.index[-1]:%m/%d %H:%M}"


def option_quote():
    import options_util as U
    from alpaca.data.historical.option import OptionHistoricalDataClient
    from alpaca.data.enums import OptionsFeed
    from alpaca.data.requests import OptionChainRequest
    c = OptionHistoricalDataClient(os.environ["ALPACA_KEY"], os.environ["ALPACA_SECRET"])
    chain = c.get_option_chain(OptionChainRequest(underlying_symbol="SPY", feed=OptionsFeed.INDICATIVE,
                                                  expiration_date_lte=(datetime.now(ET) + timedelta(days=4)).date()))
    syms = sorted(chain)[:3]
    q = B.quotes(syms)
    return f"SPY chain {len(chain)} contracts, sample quotes {{{', '.join(f'{s}: {b}/{a}' for s, (b, a) in q.items())}}}"


check("trading API + account", acct)
check("market clock", clock)
check("positions", positions)
check("SPY history (SIP)", spy_history)
check("SPY real-time (IEX)", spy_iex)
check("option quotes (indicative)", option_quote)

OUT.parent.mkdir(exist_ok=True)
OUT.write_text("\n".join(lines) + "\n")
print("\n".join(lines))
