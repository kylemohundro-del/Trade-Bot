# Shadow test: every lead, scored on days no backtest has seen

What each February-review lead would have made on each trading day since Dec 7, 2026, beside the live rule it would replace. No orders are placed; the paper test is untouched.

**Day 5, through 2026-12-11.** Next reading at day 40. Each lead is read only at day 40, 80, 120, 250 and every 250 after, and counts as better or worse only when its difference is bigger than luck explains. Until then the numbers are a running tally.

**What to expect.** At the pace the backtests found, the quickest lead here needs about 3.7 years of fresh days to stand clear of luck (last column), and 5 of the 10 need more than ten years. So this page is a tripwire for a rule that breaks and a record that keeps growing. It will not settle the February questions; the ten-year tests in the ledger and the paper test's measured fill cost do that.

| Lead | Days | Lead made, at the live rule's risk | Live rule made | Difference | Luck explains up to | Reading | Backtest pace: days to a verdict |
|---|---|---|---|---|---|---|---|
| Pressure filter on the SPY, XLK, SMH and TSLA seats | 5 | +$135 | +$97 | +$38 | $81 | Too early: day 5 of 40 | 943 (3.7 years) |
| QQQ seat sits out the day after a shock day (range over 2x normal) | 5 | +$933 | +$739 | +$194 | $833 | Too early: day 5 of 40 | 26,938 (107 years) |
| The same with a shock set at 1.5x normal | 5 | +$1,243 | +$739 | +$504 | $1,045 | Too early: day 5 of 40 | 5,569 (22 years) |
| SPY, XLK, SMH and TSLA seats without the minute exit | 5 | -$87 | +$97 | -$184 | $245 | Too early: day 5 of 40 | 3,965 (16 years) |
| QQQ seat on its old rule (no minute exit, no pressure filter) | 5 | +$1,289 | +$739 | +$551 | $1,468 | Too early: day 5 of 40 | 9,464 (38 years) |
| QQQ seat deciding hourly, pressure filter, no minute exit | 5 | +$1,487 | +$739 | +$748 | $1,072 | Too early: day 5 of 40 | 512,243 (2,033 years) |
| TSLA VWAP band rule, a $5k seat | 5 | +$31 | new seat | +$31 | $79 | Too early: day 5 of 40 | 929 (3.7 years) |
| IBS on four tech funds, $5k, held overnight | 5 | +$87 | new seat | +$87 | $217 | Too early: day 5 of 40 | 1,528 (6.1 years) |
| QQQ seat as paid real-time data would trade it | 5 | +$1,168 | +$739 | +$429 | $1,695 | Too early: day 5 of 40 | n/a |
| For real money later: QQQ hourly through TQQQ / SQQQ, $10k cash | 5 | +$209 | new seat | +$209 | $580 | Too early: day 5 of 40 | 957 (3.8 years) |

How to read it. "Live rule made" is the backtest of the rule that went live Dec 7, on the same days, at the same size. "Lead made, at the live rule's risk": the lead's dollars, scaled so its day-to-day swings match the live rule's. The studies judged every rule on return per unit of risk, and a lead that sits out days makes fewer dollars with smaller swings; the scale (fixed from the backtest on Dec 6, listed below with the unscaled dollars) puts both on the same footing. A difference smaller than the luck column says nothing either way. The last column is how long the backtest's own pace would take to clear the luck column: fresh days settle these questions slowly, if ever. What this page can do sooner is catch a rule that has stopped working. "Minute exit": selling the minute price crosses back through VWAP, the day's average price. "Pressure filter": a new trade needs the last 30 minutes of bars closing on its side. No orders are placed for any of this.

## Each line

| Line | Days | Made | Live rule | Risk scale | Difference at the same risk | The same at harsh costs | Trades | Backtest: difference per 40 days | Backtest pace: days to a verdict |
|---|---|---|---|---|---|---|---|---|---|
| SPY seat with the pressure filter | 5 | +$224 | +$224 | 1.01 | +$3 | +$3 | 5 | +$36 | 1,203 (4.8 years) |
| XLK seat with the pressure filter | 5 | +$52 | +$52 | 1.03 | +$2 | +$2 | 4 | +$13 | 27,999 (111 years) |
| SMH seat with the pressure filter | 5 | -$7 | -$42 | 1.04 | +$35 | +$36 | 5 | +$22 | 12,005 (48 years) |
| TSLA seat with the pressure filter | 5 | -$137 | -$137 | 1.02 | -$2 | -$2 | 4 | +$64 | 715 (2.8 years) |
| QQQ seat, no trading the day after a shock day (range over 2x normal) | 5 | +$739 | +$739 | 1.26 | +$194 | +$168 | 4 | +$442 | 26,938 (107 years) |
| QQQ seat, no trading the day after a shock day (range over 1.5x normal) | 5 | +$930 | +$739 | 1.34 | +$504 | +$504 | 3 | +$1,068 | 5,569 (22 years) |
| QQQ seat on its old rule (no minute exit, no pressure filter) | 5 | +$1,295 | +$739 | 1.00 | +$551 | +$551 | 4 | -$389 | 9,464 (38 years) |
| SPY seat without the minute exit | 5 | +$203 | +$224 | 0.94 | -$34 | -$33 | 5 | -$55 | 1,464 (5.8 years) |
| XLK seat without the minute exit | 5 | +$53 | +$52 | 0.96 | -$1 | -$1 | 4 | -$31 | 8,239 (33 years) |
| SMH seat without the minute exit | 5 | -$119 | -$42 | 0.96 | -$72 | -$71 | 5 | +$12 | 62,681 (249 years) |
| TSLA seat without the minute exit | 5 | -$227 | -$137 | 0.95 | -$78 | -$77 | 4 | -$40 | 9,169 (36 years) |
| QQQ seat deciding hourly, pressure filter, no minute exit | 5 | +$1,388 | +$739 | 1.07 | +$748 | +$767 | 3 | +$87 | 512,243 (2,033 years) |
| QQQ seat as paid real-time data would trade it | 5 | +$1,168 | +$739 | 1.00 | +$429 | +$429 | 4 | n/a | n/a |
| TSLA VWAP band rule, a $5k seat | 5 | +$31 | new seat | n/a | +$31 | +$18 | 4 | +$542 | 929 (3.7 years) |
| IBS on four tech funds, $5k, held overnight | 5 | +$87 | new seat | n/a | +$87 | +$84 | 4 | +$152 | 1,528 (6.1 years) |
| QQQ hourly signal through TQQQ / SQQQ, a $10k cash account | 5 | +$209 | new seat | n/a | +$209 | +$201 | 3 | +$458 | 957 (3.8 years) |

The last two columns come from the same rules over May 2024 to Dec 4, 2026 (`shadow.py --history`, `results/shadow_reference.md`): what the backtest says the change is worth at the same risk, and how many trading days of that pace it takes to stand clear of luck. They set expectations; they are not part of the reading.

## The controls

The Dec 7 live rules on full-market prices, the same thing `results/tracking.md` compares the paper account with.

| Seat | Money | Days | Made | Made at harsh costs | Trades |
|---|---|---|---|---|---|
| QQQ | $60,000 | 5 | +$739 | +$639 | 4 |
| SPY | $5,000 | 5 | +$224 | +$209 | 5 |
| XLK | $5,000 | 5 | +$52 | +$46 | 4 |
| SMH | $5,000 | 5 | -$42 | -$48 | 6 |
| TSLA | $5,000 | 5 | -$137 | -$150 | 4 |

## Checks

- Rules frozen 2026-12-06, fingerprint e06187eb4850 (pinned in tests/test_shadow.py).
- Past days whose numbers changed since the last run: 0
- Problems this run: 0
