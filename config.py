"""Bot v1.1 settings. Change numbers here, not in the code."""

SYMBOL = "SPY"
VM = 1.0                    # noise-band multiplier for the shares seat (paper's base case)
# Size of the shares seats, as a multiple of the paper's 2% daily volatility target. Per-seat cap stays 4x.
# 3.0 since 2026-12-04: about a third of the backtest's growth-optimal (Kelly) multiple of 8.6x, and still
# below Kelly if the real edge is only half the backtest's. Backtest since May 2024 at 3x: about 38% a year,
# worst drawdown about -36%, worst day about -8.5% of the seats' capital (less in calm markets, where the cap binds).
SIZE_MULT = 3.0
SIZE_MULT_FROM = "2026-12-04"   # first trading day at this size (tracking uses 1.0 before it)
BUG_STOP_PCT = 10.0         # account-level circuit breaker for malfunctions only (paper acct ~$100k)

# Alpaca rules for 0DTE SPY: no new positions after 3:30 PM ET, auto-liquidation from 3:45 PM ET.
OPTIONS_LAST_ENTRY = 330    # 15:00 check is the last options entry
OPTIONS_FLAT_MINUTE = 360   # 15:30 check closes all options

# Sizing. No dollar cap. Each options seat compounds its own bankroll.
# "auto": True -> use results/live_params.json from the walk-forward backtest
#   (variant + bet size picked on the first half of history, kept only if it held up on the second half).
KELLY_MULT = 1.0            # THE AGGRESSION KNOB. 1.0 = full Kelly = fastest long-run growth.
                            # 0.5 = half the growth, far smaller drawdowns. 2.0 = zero growth. Above 2.0 = shrinks to zero.
MAX_RISK_PCT = 0.50         # hard ceiling on risk per trade, whatever the knob says
PROBE_RISK_PCT = 0.02       # size for a seat that failed on unseen data; never less than 1 contract,
                            # so the seat keeps producing live evidence

SEATS = {
    # Momentum on shares, vol-targeted up to 4x, $20k each: at most $320k of the paper account's $400k
    # buying power, so orders are never rejected for lack of buying power.
    # The four ETFs whose momentum Sharpe was > 0.5 before May 2024 (research_basket.py, chosen on the
    # first half only). As a portfolio they held a 1.06 Sharpe on the unseen period.
    "mom_shares": {"enabled": True, "kind": "shares", "symbol": "SPY", "capital": 20_000},
    "mom_qqq": {"enabled": True, "kind": "shares", "symbol": "QQQ", "capital": 20_000},
    "mom_xlk": {"enabled": True, "kind": "shares", "symbol": "XLK", "capital": 20_000},
    "mom_smh": {"enabled": True, "kind": "shares", "symbol": "SMH", "capital": 20_000},

    # QQQ 0DTE: buy an at-the-money call on a long signal, a put on a short signal (Study 7). Avg profit per
    # dollar risked: +0.145 on the pick half, +0.101 on the unseen half (403 trades). Bets half the pick-half
    # Kelly (17.5% -> 8.75% of the seat's bankroll per trade): full Kelly busted in 27% of reshuffled test years,
    # half Kelly in 1% (median 2.2x a year, but an 83% chance of a 50% drawdown in a year).
    "mom_qqq_long_0dte": {"enabled": True, "kind": "long_0dte", "symbol": "QQQ", "auto": False, "vm": 1.0,
                          "strike_offset": 0, "risk_pct": 0.0875, "bankroll": 10_000, "max_trades_per_day": 4,
                          "since": "2026-12-07"},   # first trading day (tracking ignores earlier days)

    # SPY 0DTE seats: failed walk-forward (Study 2) as SPY's signal faded. Off since Dec 7, 2026; QQQ's seat
    # replaces them. Their history stays in the logs.
    # Seat 2: buy 0DTE calls on a long signal, puts on a short signal.
    "mom_long_0dte": {"enabled": False, "kind": "long_0dte", "symbol": "SPY", "auto": True, "vm": 1.0, "strike_offset": 2,
                      "risk_pct": 0.10, "bankroll": 1_000, "max_trades_per_day": 4},

    # Seat 3: sell 0DTE credit spreads in the signal's direction.
    "mom_credit_0dte": {"enabled": False, "kind": "credit_0dte", "symbol": "SPY", "auto": True, "vm": 1.0,
                        "short_offset": 1, "width": 1,
                        "risk_pct": 0.10, "bankroll": 1_000, "min_credit": 0.10, "max_trades_per_day": 4},
}
# risk_pct = share of the seat's CURRENT bankroll put at risk per trade
#   (long: premium paid; credit spread: max loss). 0.25 = a full loss costs 25% of the bankroll.
# bankroll: starting virtual bankroll per seat. $1,000 mirrors a real starting stake.
# A seat that drops below 10% of its start is marked BUSTED, counted, and reset (paper only).

OPTION_COSTS = {
    # fee per contract; slip per share on trade-bar data; quote_slip per share beyond the bid/ask on quote data
    "alpaca": {"fee": 0.05, "slip": 0.02, "quote_slip": 0.00},
    "schwab": {"fee": 0.65, "slip": 0.03, "quote_slip": 0.01},   # stress case
}
