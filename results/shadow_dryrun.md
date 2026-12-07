# Shadow test DRY RUN on days the backtests already saw. Not evidence

A plumbing test of `shadow.py` from 2025-12-08: real prices, real IEX bars, the frozen rules. Every day here is inside the data the backtests were built on, so nothing below says whether a lead works.

**Day 250, through 2026-12-04.** Next reading at day 500. Each lead is read only at day 40, 80, 120, 250 and every 250 after, and counts as better or worse only when its difference is bigger than luck explains. Until then the numbers are a running tally.

| Lead | Days | Lead made | Live rule made | Difference | Luck explains up to | Reading |
|---|---|---|---|---|---|---|
| Pressure filter on the SPY, XLK, SMH and TSLA seats | 250 | +$3,153 | +$2,935 | +$218 | $1,570 | Day 250: no verdict, inside what luck explains |
| QQQ seat sits out the day after a shock day (range over 2x normal) | 250 | +$24,799 | +$28,494 | -$3,695 | $13,827 | Day 250: no verdict, inside what luck explains |
| The same with a shock set at 1.5x normal | 250 | +$22,045 | +$28,494 | -$6,449 | $19,939 | Day 250: no verdict, inside what luck explains |
| SPY, XLK, SMH and TSLA seats without the minute exit | 250 | +$3,637 | +$2,935 | +$702 | $2,935 | Day 250: no verdict, inside what luck explains |
| QQQ seat on its old rule (no minute exit, no pressure filter) | 250 | +$23,271 | +$28,494 | -$5,223 | $13,759 | Day 250: no verdict, inside what luck explains |
| QQQ seat deciding hourly, pressure filter, no minute exit | 250 | +$14,370 | +$28,494 | -$14,124 | $23,087 | Day 250: no verdict, inside what luck explains |
| TSLA VWAP band rule, a $5k seat | 250 | +$1,879 | new seat | +$1,879 | $6,493 | Day 250: no verdict, inside what luck explains |
| IBS on four tech funds, $5k, held overnight | 250 | +$1,392 | new seat | +$1,392 | $2,498 | Day 250: no verdict, inside what luck explains |
| QQQ seat as paid real-time data would trade it | 250 | +$22,794 | +$28,494 | -$5,700 | $7,848 | Day 250: no verdict, inside what luck explains |
| For real money later: QQQ hourly through TQQQ / SQQQ, $10k cash | 250 | +$2,274 | new seat | +$2,274 | $4,616 | Day 250: no verdict, inside what luck explains |

How to read it. "Live rule made" is the backtest of the rule that went live Dec 7, on the same days, at the same size. "Minute exit": selling the minute price crosses back through VWAP, the day's average price. "Pressure filter": a new trade needs the last 30 minutes of bars closing on its side. A difference smaller than the luck column says nothing either way. Forty days cannot prove a small edge; they can catch a rule that has stopped working. No orders are placed for any of this.

## Each line

| Line | Days | Made | Live rule | Difference | Difference at harsh costs | Trades | Backtest: difference per 40 days | Days before luck can be ruled out |
|---|---|---|---|---|---|---|---|---|
| SPY seat with the pressure filter | 250 | +$445 | +$232 | +$213 | +$375 | 242 | n/a | n/a |
| XLK seat with the pressure filter | 250 | +$927 | +$1,015 | -$88 | +$21 | 201 | n/a | n/a |
| SMH seat with the pressure filter | 250 | +$290 | +$650 | -$360 | -$294 | 197 | n/a | n/a |
| TSLA seat with the pressure filter | 250 | +$1,491 | +$1,038 | +$453 | +$678 | 228 | n/a | n/a |
| QQQ seat, no trading the day after a shock day (range over 2x normal) | 250 | +$24,799 | +$28,494 | -$3,695 | -$3,161 | 203 | n/a | n/a |
| QQQ seat, no trading the day after a shock day (range over 1.5x normal) | 250 | +$22,045 | +$28,494 | -$6,449 | -$4,631 | 175 | n/a | n/a |
| QQQ seat on its old rule (no minute exit, no pressure filter) | 250 | +$23,271 | +$28,494 | -$5,223 | -$4,902 | 209 | n/a | n/a |
| SPY seat without the minute exit | 250 | +$401 | +$232 | +$169 | +$353 | 236 | n/a | n/a |
| XLK seat without the minute exit | 250 | +$1,383 | +$1,015 | +$369 | +$491 | 198 | n/a | n/a |
| SMH seat without the minute exit | 250 | +$1,136 | +$650 | +$487 | +$607 | 180 | n/a | n/a |
| TSLA seat without the minute exit | 250 | +$717 | +$1,038 | -$322 | -$48 | 221 | n/a | n/a |
| QQQ seat deciding hourly, pressure filter, no minute exit | 250 | +$14,370 | +$28,494 | -$14,124 | -$10,750 | 140 | n/a | n/a |
| QQQ seat as paid real-time data would trade it | 250 | +$22,794 | +$28,494 | -$5,700 | -$5,967 | 221 | n/a | n/a |
| TSLA VWAP band rule, a $5k seat | 250 | +$1,879 | new seat | +$1,879 | -$786 | 372 | n/a | n/a |
| IBS on four tech funds, $5k, held overnight | 250 | +$1,392 | new seat | +$1,392 | +$1,246 | 195 | n/a | n/a |
| QQQ hourly signal through TQQQ / SQQQ, a $10k cash account | 250 | +$2,274 | new seat | +$2,274 | +$1,668 | 154 | n/a | n/a |

The last two columns come from the same rules over May 2024 to Dec 4, 2026 (`shadow.py --history`): what the backtest says the change is worth, and how many trading days of that pace it takes to stand clear of luck. They set expectations; they are not part of the reading.

## The controls

The Dec 7 live rules on full-market prices, the same thing `results/tracking.md` compares the paper account with.

| Seat | Money | Days | Made | Made at harsh costs | Trades |
|---|---|---|---|---|---|
| QQQ | $60,000 | 250 | +$28,494 | +$18,760 | 215 |
| SPY | $5,000 | 250 | +$232 | -$874 | 283 |
| XLK | $5,000 | 250 | +$1,015 | +$205 | 233 |
| SMH | $5,000 | 250 | +$650 | +$76 | 221 |
| TSLA | $5,000 | 250 | +$1,038 | -$796 | 258 |

## Checks

- Rules frozen 2026-12-06, fingerprint 255337c36244 (pinned in tests/test_shadow.py).
- Past days whose numbers changed since the last run: 0
- Problems this run: 0

## Cross-check (before trading costs)

- controls vs the rehearsal's backtest column: 1,250 of 1,250 seat-days agree to the dollar
- paid-data line vs the rehearsal's paid-data column: 250 of 250 seat-days agree to the dollar
