# Shadow test: every lead, scored on days no backtest has seen

What each February-review lead would have made on each trading day since Dec 7, 2026, beside the live rule it would replace. No orders are placed; the paper test is untouched.

**Day 8, through 2026-12-16.** Next reading at day 40. Each lead is read only at day 40, 80, 120, 250 and every 250 after, and counts as better or worse only when its difference is bigger than luck explains. Until then the numbers are a running tally.

**What to expect.** At the pace the backtests found, the quickest lead here needs about 3.7 years of fresh days to stand clear of luck (last column), and 5 of the 10 need more than ten years. So this page is a tripwire for a rule that breaks and a record that keeps growing. It will not settle the February questions; the ten-year tests in the ledger and the paper test's measured fill cost do that.

| Lead | Days | Lead made, at the live rule's risk | Live rule made | Difference | Luck explains up to | Reading | Backtest pace: days to a verdict |
|---|---|---|---|---|---|---|---|
| Pressure filter on the SPY, XLK, SMH and TSLA seats | 8 | -$140 | -$199 | +$59 | $229 | Too early: day 8 of 40 | 943 (3.7 years) |
| QQQ seat sits out the day after a shock day (range over 2x normal) | 8 | +$692 | +$548 | +$144 | $829 | Too early: day 8 of 40 | 26,938 (107 years) |
| The same with a shock set at 1.5x normal | 8 | +$988 | +$548 | +$440 | $1,104 | Too early: day 8 of 40 | 5,569 (22 years) |
| SPY, XLK, SMH and TSLA seats without the minute exit | 8 | -$319 | -$199 | -$120 | $387 | Too early: day 8 of 40 | 3,965 (16 years) |
| QQQ seat on its old rule (no minute exit, no pressure filter) | 8 | +$564 | +$548 | +$15 | $2,109 | Too early: day 8 of 40 | 9,464 (38 years) |
| QQQ seat deciding hourly, pressure filter, no minute exit | 8 | +$1,487 | +$548 | +$938 | $1,151 | Too early: day 8 of 40 | 512,243 (2,033 years) |
| TSLA VWAP band rule, a $5k seat | 8 | -$25 | new seat | -$25 | $407 | Too early: day 8 of 40 | 929 (3.7 years) |
| IBS on four tech funds, $5k, held overnight | 8 | +$104 | new seat | +$104 | $281 | Too early: day 8 of 40 | 1,528 (6.1 years) |
| QQQ seat as paid real-time data would trade it | 8 | +$755 | +$548 | +$207 | $1,790 | Too early: day 8 of 40 | n/a |
| For real money later: QQQ hourly through TQQQ / SQQQ, $10k cash | 8 | +$209 | new seat | +$209 | $575 | Too early: day 8 of 40 | 957 (3.8 years) |

How to read it. "Live rule made" is the backtest of the rule that went live Dec 7, on the same days, at the same size. "Lead made, at the live rule's risk": the lead's dollars, scaled so its day-to-day swings match the live rule's. The studies judged every rule on return per unit of risk, and a lead that sits out days makes fewer dollars with smaller swings; the scale (fixed from the backtest on Dec 6, listed below with the unscaled dollars) puts both on the same footing. A difference smaller than the luck column says nothing either way. The last column is how long the backtest's own pace would take to clear the luck column: fresh days settle these questions slowly, if ever. What this page can do sooner is catch a rule that has stopped working. "Minute exit": selling the minute price crosses back through VWAP, the day's average price. "Pressure filter": a new trade needs the last 30 minutes of bars closing on its side. No orders are placed for any of this.

## Each line

| Line | Days | Made | Live rule | Risk scale | Difference at the same risk | The same at harsh costs | Trades | Backtest: difference per 40 days | Backtest pace: days to a verdict |
|---|---|---|---|---|---|---|---|---|---|
| SPY seat with the pressure filter | 8 | +$62 | +$89 | 1.01 | -$26 | -$20 | 10 | +$36 | 1,203 (4.8 years) |
| XLK seat with the pressure filter | 8 | +$49 | +$23 | 1.03 | +$27 | +$29 | 5 | +$13 | 27,999 (111 years) |
| SMH seat with the pressure filter | 8 | -$3 | -$38 | 1.04 | +$35 | +$36 | 7 | +$22 | 12,005 (48 years) |
| TSLA seat with the pressure filter | 8 | -$246 | -$273 | 1.02 | +$23 | +$30 | 7 | +$64 | 715 (2.8 years) |
| QQQ seat, no trading the day after a shock day (range over 2x normal) | 8 | +$548 | +$548 | 1.26 | +$144 | +$111 | 5 | +$442 | 26,938 (107 years) |
| QQQ seat, no trading the day after a shock day (range over 1.5x normal) | 8 | +$739 | +$548 | 1.34 | +$440 | +$430 | 4 | +$1,068 | 5,569 (22 years) |
| QQQ seat on its old rule (no minute exit, no pressure filter) | 8 | +$566 | +$548 | 1.00 | +$15 | -$13 | 6 | -$389 | 9,464 (38 years) |
| SPY seat without the minute exit | 8 | +$126 | +$89 | 0.94 | +$30 | +$36 | 11 | -$55 | 1,464 (5.8 years) |
| XLK seat without the minute exit | 8 | +$1 | +$23 | 0.96 | -$22 | -$21 | 6 | -$31 | 8,239 (33 years) |
| SMH seat without the minute exit | 8 | -$115 | -$38 | 0.96 | -$72 | -$71 | 7 | +$12 | 62,681 (249 years) |
| TSLA seat without the minute exit | 8 | -$347 | -$273 | 0.95 | -$56 | -$47 | 7 | -$40 | 9,169 (36 years) |
| QQQ seat deciding hourly, pressure filter, no minute exit | 8 | +$1,388 | +$548 | 1.07 | +$938 | +$986 | 3 | +$87 | 512,243 (2,033 years) |
| QQQ seat as paid real-time data would trade it | 8 | +$755 | +$548 | 1.00 | +$207 | +$178 | 6 | n/a | n/a |
| TSLA VWAP band rule, a $5k seat | 8 | -$25 | new seat | n/a | -$25 | -$52 | 7 | +$542 | 929 (3.7 years) |
| IBS on four tech funds, $5k, held overnight | 8 | +$104 | new seat | n/a | +$104 | +$96 | 10 | +$152 | 1,528 (6.1 years) |
| QQQ hourly signal through TQQQ / SQQQ, a $10k cash account | 8 | +$209 | new seat | n/a | +$209 | +$201 | 3 | +$458 | 957 (3.8 years) |

The last two columns come from the same rules over May 2024 to Dec 4, 2026 (`shadow.py --history`, `results/shadow_reference.md`): what the backtest says the change is worth at the same risk, and how many trading days of that pace it takes to stand clear of luck. They set expectations; they are not part of the reading.

## The controls

The Dec 7 live rules on full-market prices, the same thing `results/tracking.md` compares the paper account with.

| Seat | Money | Days | Made | Made at harsh costs | Trades |
|---|---|---|---|---|---|
| QQQ | $60,000 | 8 | +$548 | +$420 | 5 |
| SPY | $5,000 | 8 | +$89 | +$47 | 12 |
| XLK | $5,000 | 8 | +$23 | +$14 | 6 |
| SMH | $5,000 | 8 | -$38 | -$47 | 8 |
| TSLA | $5,000 | 8 | -$273 | -$306 | 9 |

## Checks

- Rules frozen 2026-12-06, fingerprint e06187eb4850 (pinned in tests/test_shadow.py).
- Past days whose numbers changed since the last run: 0
- Problems this run: 0
