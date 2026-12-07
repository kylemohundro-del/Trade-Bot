# Shadow test DRY RUN on days the backtests already saw. Not evidence

A plumbing test of `shadow.py` from 2025-12-08: real prices, real IEX bars, the frozen rules. Every day here is inside the data the backtests were built on, so nothing below says whether a lead works.

**Day 250, through 2026-12-04.** Next reading at day 500. Each lead is read only at day 40, 80, 120, 250 and every 250 after, and counts as better or worse only when its difference is bigger than luck explains. Until then the numbers are a running tally.

**What to expect.** At the pace the backtests found, the quickest lead here needs about 3.7 years of fresh days to stand clear of luck (last column), and 5 of the 10 need more than ten years. So this page is a tripwire for a rule that breaks and a record that keeps growing. It will not settle the February questions; the ten-year tests in the ledger and the paper test's measured fill cost do that.

| Lead | Days | Lead made, at the live rule's risk | Live rule made | Difference | Luck explains up to | Reading | Backtest pace: days to a verdict |
|---|---|---|---|---|---|---|---|
| Pressure filter on the SPY, XLK, SMH and TSLA seats | 250 | +$3,226 | +$2,935 | +$292 | $1,573 | Day 250: no verdict, inside what luck explains | 943 (3.7 years) |
| QQQ seat sits out the day after a shock day (range over 2x normal) | 250 | +$31,321 | +$28,494 | +$2,827 | $16,495 | Day 250: no verdict, inside what luck explains | 26,938 (107 years) |
| The same with a shock set at 1.5x normal | 250 | +$29,474 | +$28,494 | +$980 | $22,531 | Day 250: no verdict, inside what luck explains | 5,569 (22 years) |
| SPY, XLK, SMH and TSLA seats without the minute exit | 250 | +$3,479 | +$2,935 | +$544 | $2,847 | Day 250: no verdict, inside what luck explains | 3,965 (16 years) |
| QQQ seat on its old rule (no minute exit, no pressure filter) | 250 | +$23,178 | +$28,494 | -$5,316 | $13,705 | Day 250: no verdict, inside what luck explains | 9,464 (38 years) |
| QQQ seat deciding hourly, pressure filter, no minute exit | 250 | +$15,391 | +$28,494 | -$13,103 | $23,850 | Day 250: no verdict, inside what luck explains | 512,243 (2,033 years) |
| TSLA VWAP band rule, a $5k seat | 250 | +$1,879 | new seat | +$1,879 | $6,493 | Day 250: no verdict, inside what luck explains | 929 (3.7 years) |
| IBS on four tech funds, $5k, held overnight | 250 | +$1,392 | new seat | +$1,392 | $2,498 | Day 250: no verdict, inside what luck explains | 1,528 (6.1 years) |
| QQQ seat as paid real-time data would trade it | 250 | +$22,794 | +$28,494 | -$5,700 | $7,848 | Day 250: no verdict, inside what luck explains | n/a |
| For real money later: QQQ hourly through TQQQ / SQQQ, $10k cash | 250 | +$2,274 | new seat | +$2,274 | $4,616 | Day 250: no verdict, inside what luck explains | 957 (3.8 years) |

How to read it. "Live rule made" is the backtest of the rule that went live Dec 7, on the same days, at the same size. "Lead made, at the live rule's risk": the lead's dollars, scaled so its day-to-day swings match the live rule's. The studies judged every rule on return per unit of risk, and a lead that sits out days makes fewer dollars with smaller swings; the scale (fixed from the backtest on Dec 6, listed below with the unscaled dollars) puts both on the same footing. A difference smaller than the luck column says nothing either way. The last column is how long the backtest's own pace would take to clear the luck column: fresh days settle these questions slowly, if ever. What this page can do sooner is catch a rule that has stopped working. "Minute exit": selling the minute price crosses back through VWAP, the day's average price. "Pressure filter": a new trade needs the last 30 minutes of bars closing on its side. No orders are placed for any of this.

## Each line

| Line | Days | Made | Live rule | Risk scale | Difference at the same risk | The same at harsh costs | Trades | Backtest: difference per 40 days | Backtest pace: days to a verdict |
|---|---|---|---|---|---|---|---|---|---|
| SPY seat with the pressure filter | 250 | +$445 | +$232 | 1.01 | +$219 | +$368 | 242 | +$36 | 1,203 (4.8 years) |
| XLK seat with the pressure filter | 250 | +$927 | +$1,015 | 1.03 | -$55 | +$29 | 201 | +$13 | 27,999 (111 years) |
| SMH seat with the pressure filter | 250 | +$290 | +$650 | 1.04 | -$349 | -$302 | 197 | +$22 | 12,005 (48 years) |
| TSLA seat with the pressure filter | 250 | +$1,491 | +$1,038 | 1.02 | +$477 | +$676 | 228 | +$64 | 715 (2.8 years) |
| QQQ seat, no trading the day after a shock day (range over 2x normal) | 250 | +$24,799 | +$28,494 | 1.26 | +$2,827 | +$941 | 203 | +$442 | 26,938 (107 years) |
| QQQ seat, no trading the day after a shock day (range over 1.5x normal) | 250 | +$22,045 | +$28,494 | 1.34 | +$980 | +$131 | 175 | +$1,068 | 5,569 (22 years) |
| QQQ seat on its old rule (no minute exit, no pressure filter) | 250 | +$23,271 | +$28,494 | 1.00 | -$5,316 | -$4,957 | 209 | -$389 | 9,464 (38 years) |
| SPY seat without the minute exit | 250 | +$401 | +$232 | 0.94 | +$145 | +$385 | 236 | -$55 | 1,464 (5.8 years) |
| XLK seat without the minute exit | 250 | +$1,383 | +$1,015 | 0.96 | +$316 | +$464 | 198 | -$31 | 8,239 (33 years) |
| SMH seat without the minute exit | 250 | +$1,136 | +$650 | 0.96 | +$442 | +$580 | 180 | +$12 | 62,681 (249 years) |
| TSLA seat without the minute exit | 250 | +$717 | +$1,038 | 0.95 | -$359 | -$3 | 221 | -$40 | 9,169 (36 years) |
| QQQ seat deciding hourly, pressure filter, no minute exit | 250 | +$14,370 | +$28,494 | 1.07 | -$13,103 | -$10,181 | 140 | +$87 | 512,243 (2,033 years) |
| QQQ seat as paid real-time data would trade it | 250 | +$22,794 | +$28,494 | 1.00 | -$5,700 | -$5,967 | 221 | n/a | n/a |
| TSLA VWAP band rule, a $5k seat | 250 | +$1,879 | new seat | n/a | +$1,879 | -$786 | 372 | +$542 | 929 (3.7 years) |
| IBS on four tech funds, $5k, held overnight | 250 | +$1,392 | new seat | n/a | +$1,392 | +$1,246 | 195 | +$152 | 1,528 (6.1 years) |
| QQQ hourly signal through TQQQ / SQQQ, a $10k cash account | 250 | +$2,274 | new seat | n/a | +$2,274 | +$1,668 | 154 | +$458 | 957 (3.8 years) |

The last two columns come from the same rules over May 2024 to Dec 4, 2026 (`shadow.py --history`, `results/shadow_reference.md`): what the backtest says the change is worth at the same risk, and how many trading days of that pace it takes to stand clear of luck. They set expectations; they are not part of the reading.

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

- Rules frozen 2026-12-06, fingerprint e06187eb4850 (pinned in tests/test_shadow.py).
- Past days whose numbers changed since the last run: 0
- Problems this run: 0

## Cross-check (before trading costs)

- controls vs the rehearsal's backtest column: 1,250 of 1,250 seat-days agree to the dollar
- paid-data line vs the rehearsal's paid-data column: 250 of 250 seat-days agree to the dollar
