"""Bot v1.1 settings. Change numbers here, not in the code."""

SYMBOL = "SPY"
VM = 1.0                    # noise-band multiplier for the shares seat (paper's base case)
# Size of the shares seats, as a multiple of the paper's 2% daily volatility target. Per-seat cap stays 4x.
# 3.0 since 2026-12-04: about a third of the backtest's growth-optimal (Kelly) multiple (8.3x for the four
# ETFs on corrected data), and still below Kelly if the real edge is only half the backtest's. Measured
# before the Dec 5 data fix, the four ETFs at 3x made about 38% a year since May 2024 with a worst drawdown
# near -36% and a worst day near -8.5% of the seats' capital (less in calm markets, where the cap binds).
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
    # Momentum on shares, sized by volatility up to 4x per seat. The shares seats add up to $80k: at most
    # $320k of the paper account's $400k buying power, so orders are never rejected for lack of buying power
    # (tests/test_bot.py checks the sum).
    #
    # Sizes follow the evidence (Dec 5 review on corrected data; results/study1-etfs_score.md):
    #   QQQ   passed both bars: Sharpe 1.59 before May 2024 (luck-adjusted score 0.99), 1.32 since. Full seat.
    #   SPY, XLK, SMH   did not clear the luck bar (scores 0.87, 0.62, 0.91) and ran 0.50, 0.82, 0.75 since.
    #         They move with QQQ (correlations 0.57 to 0.82), and the four together (0.98 since) trailed QQQ
    #         alone on both halves. Kept as $5k test seats so their paper record continues.
    #   TSLA  Study 9: 1.61 before (score 0.99), 1.10 since, 0.88 with 1 bp of extra slippage per side.
    #         New winners start small. Caveat: it came from a list picked with hindsight; Study 10 tests the
    #         idea on a list picked without it.
    # capital_log: (first trading day at that size, capital). tracking.py scores each day at the size the bot
    # really used. Add a line here whenever a seat's capital changes.
    # Kyle's standing rule (Dec 6): every seat is watched every minute ("Nothing stays on half-hour decisions.
    # Everything is minute. If there's an issue, it's with how we interpret the data, not with how frequently
    # we view it."). exit_watch "vwap": between decisions, the seat goes flat the minute price crosses VWAP
    # against it (Studies 51, 55), then waits for the next decision. Entries stay on the decision times: every
    # minute-level entry rule tested so far lost (Studies 52 to 54, 58, 60).
    "mom_shares": {"enabled": True, "kind": "shares", "symbol": "SPY", "capital": 5_000, "exit_watch": "vwap",
                   "capital_log": [("2026-12-03", 20_000), ("2026-12-07", 5_000)]},
    # entry_filter "pressure" (Studies 71, 81, 83): a new entry also needs the last 30 minutes' bars closing on
    # its side of their range. QQQ only: better on all three counts on full-market data and on the bot's own
    # data (IEX for the newest 15 minutes); mixed on SPY, XLK, SMH and TSLA, so they trade without it.
    "mom_qqq": {"enabled": True, "kind": "shares", "symbol": "QQQ", "capital": 60_000, "exit_watch": "vwap", "entry_filter": "pressure",
                "capital_log": [("2026-12-03", 20_000), ("2026-12-07", 60_000)]},
    "mom_xlk": {"enabled": True, "kind": "shares", "symbol": "XLK", "capital": 5_000, "exit_watch": "vwap",
                "capital_log": [("2026-12-03", 20_000), ("2026-12-07", 5_000)]},
    # SMH: on history the minute exit cost it a little (1.12 / 0.72 vs 1.26 / 0.75); on by Kyle's rule.
    "mom_smh": {"enabled": True, "kind": "shares", "symbol": "SMH", "capital": 5_000, "exit_watch": "vwap",
                "capital_log": [("2026-12-03", 20_000), ("2026-12-07", 5_000)]},
    "mom_tsla": {"enabled": True, "kind": "shares", "symbol": "TSLA", "capital": 5_000, "exit_watch": "vwap",
                 "since": "2026-12-07"},   # first trading day (tracking ignores earlier days)

    # QQQ 0DTE: buy an at-the-money call on a long signal, a put on a short signal (Study 7). Avg profit per
    # dollar risked: +0.145 on the pick half, +0.101 on the unseen half (403 trades). Bets half the pick-half
    # Kelly (17.5% -> 8.75% of the seat's bankroll per trade): full Kelly busted in 27% of reshuffled test years,
    # half Kelly in 1% (median 2.2x a year, but an 83% chance of a 50% drawdown in a year).
    # Decides hourly from its first day (Kyle, Dec 5): Study 28 found hourly beat half-hourly on both halves
    # (+0.175 / +0.142 per dollar risked vs +0.144 / +0.102), mostly by paying the option spread half as often.
    # Against every trial on record its luck-adjusted score is 0.68 (two years of option data is a short
    # history), so it is a test seat riding a proven signal. Bankroll stays $10k until it meets the scoreboard
    # gate on paper (40 trades, profit factor 1.3 or better, logs/report.md) with fills that match real quotes
    # (results/tracking.md, options table); then $20k.
    "mom_qqq_long_0dte": {"enabled": True, "kind": "long_0dte", "symbol": "QQQ", "auto": False, "vm": 1.0,
                          "strike_offset": 0, "risk_pct": 0.0875, "bankroll": 10_000, "max_trades_per_day": 4,
                          "step": 60,               # hourly decisions, 10:00 to 15:00, flat 15:30 (Study 28)
                          # Watched every minute; sells when QQQ crosses VWAP against the trade (Kyle's rule).
                          # On history this lowered profit per dollar risked from +0.142 to +0.106 (Study 57).
                          "exit_watch": "vwap",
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


def seat_capital(seat: str, day) -> float:
    """Capital a shares seat traded with on `day` (YYYY-MM-DD): the latest capital_log entry on or before it."""
    cfg = SEATS[seat]
    cap = float(cfg["capital"])
    log = sorted(cfg.get("capital_log", []))
    if log:
        cap = float(log[0][1])
        for start, value in log:
            if str(day)[:10] >= start:
                cap = float(value)
    return cap


SHARES_CAPITAL_LIMIT = 80_000   # sum of enabled shares seats; x4 leverage cap = $320k of $400k buying power

# The 40-day paper test restarted on this day with the Dec 5-6 changes (new sizes, hourly options entries,
# every seat watched every minute). tracking.py compares paper with backtest from here.
TEST_START = "2026-12-07"
