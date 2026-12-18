# Shadow test: every lead, scored on days no backtest has seen

What each February-review lead would have made on each trading day since Dec 7, 2026, beside the live rule it would replace. No orders are placed; the paper test is untouched.

**Day 10, through 2026-12-18.** Next reading at day 40. Each lead is read only at day 40, 80, 120, 250 and every 250 after, and counts as better or worse only when its difference is bigger than luck explains. Until then the numbers are a running tally.

**What to expect.** At the pace the backtests found, the quickest lead here needs about 3.7 years of fresh days to stand clear of luck (last column), and 5 of the 10 need more than ten years. So this page is a tripwire for a rule that breaks and a record that keeps growing. It will not settle the February questions; the ten-year tests in the ledger and the paper test's measured fill cost do that.

| Lead | Days | Lead made, at the live rule's risk | Live rule made | Difference | Luck explains up to | Reading | Backtest pace: days to a verdict |
|---|---|---|---|---|---|---|---|
| Pressure filter on the SPY, XLK, SMH and TSLA seats | 10 | +$462 | +$387 | +$75 | $227 | Too early: day 10 of 40 | 943 (3.7 years) |
| QQQ seat sits out the day after a shock day (range over 2x normal) | 10 | +$4,777 | +$3,782 | +$995 | $1,756 | Too early: day 10 of 40 | 26,938 (107 years) |
| The same with a shock set at 1.5x normal | 10 | +$5,312 | +$3,782 | +$1,530 | $2,189 | Too early: day 10 of 40 | 5,569 (22 years) |
| SPY, XLK, SMH and TSLA seats without the minute exit | 10 | +$206 | +$387 | -$182 | $395 | Too early: day 10 of 40 | 3,965 (16 years) |
| QQQ seat on its old rule (no minute exit, no pressure filter) | 10 | +$3,784 | +$3,782 | +$2 | $2,080 | Too early: day 10 of 40 | 9,464 (38 years) |
| QQQ seat deciding hourly, pressure filter, no minute exit | 10 | +$4,489 | +$3,782 | +$707 | $1,738 | Too early: day 10 of 40 | 512,243 (2,033 years) |
| TSLA VWAP band rule, a $5k seat | 10 | -$41 | new seat | -$41 | $468 | Too early: day 10 of 40 | 929 (3.7 years) |
| IBS on four tech funds, $5k, held overnight | 10 | +$104 | new seat | +$104 | $280 | Too early: day 10 of 40 | 1,528 (6.1 years) |
| QQQ seat as paid real-time data would trade it | 10 | +$3,989 | +$3,782 | +$207 | $1,767 | Too early: day 10 of 40 | n/a |
| For real money later: QQQ hourly through TQQQ / SQQQ, $10k cash | 10 | +$596 | new seat | +$596 | $936 | Too early: day 10 of 40 | 957 (3.8 years) |

How to read it. "Live rule made" is the backtest of the rule that went live Dec 7, on the same days, at the same size. "Lead made, at the live rule's risk": the lead's dollars, scaled so its day-to-day swings match the live rule's. The studies judged every rule on return per unit of risk, and a lead that sits out days makes fewer dollars with smaller swings; the scale (fixed from the backtest on Dec 6, listed below with the unscaled dollars) puts both on the same footing. A difference smaller than the luck column says nothing either way. The last column is how long the backtest's own pace would take to clear the luck column: fresh days settle these questions slowly, if ever. What this page can do sooner is catch a rule that has stopped working. "Minute exit": selling the minute price crosses back through VWAP, the day's average price. "Pressure filter": a new trade needs the last 30 minutes of bars closing on its side. No orders are placed for any of this.

## Each line

| Line | Days | Made | Live rule | Risk scale | Difference at the same risk | The same at harsh costs | Trades | Backtest: difference per 40 days | Backtest pace: days to a verdict |
|---|---|---|---|---|---|---|---|---|---|
| SPY seat with the pressure filter | 10 | +$309 | +$336 | 1.01 | -$23 | -$16 | 12 | +$36 | 1,203 (4.8 years) |
| XLK seat with the pressure filter | 10 | +$245 | +$219 | 1.03 | +$34 | +$35 | 8 | +$13 | 27,999 (111 years) |
| SMH seat with the pressure filter | 10 | +$137 | +$102 | 1.04 | +$41 | +$41 | 8 | +$22 | 12,005 (48 years) |
| TSLA seat with the pressure filter | 10 | -$243 | -$270 | 1.02 | +$23 | +$30 | 9 | +$64 | 715 (2.8 years) |
| QQQ seat, no trading the day after a shock day (range over 2x normal) | 10 | +$3,782 | +$3,782 | 1.26 | +$995 | +$941 | 7 | +$442 | 26,938 (107 years) |
| QQQ seat, no trading the day after a shock day (range over 1.5x normal) | 10 | +$3,973 | +$3,782 | 1.34 | +$1,530 | +$1,494 | 6 | +$1,068 | 5,569 (22 years) |
| QQQ seat on its old rule (no minute exit, no pressure filter) | 10 | +$3,800 | +$3,782 | 1.00 | +$2 | -$25 | 8 | -$389 | 9,464 (38 years) |
| SPY seat without the minute exit | 10 | +$374 | +$336 | 0.94 | +$15 | +$22 | 13 | -$55 | 1,464 (5.8 years) |
| XLK seat without the minute exit | 10 | +$198 | +$219 | 0.96 | -$29 | -$29 | 9 | -$31 | 8,239 (33 years) |
| SMH seat without the minute exit | 10 | +$25 | +$102 | 0.96 | -$78 | -$76 | 8 | +$12 | 62,681 (249 years) |
| TSLA seat without the minute exit | 10 | -$380 | -$270 | 0.95 | -$90 | -$81 | 9 | -$40 | 9,169 (36 years) |
| QQQ seat deciding hourly, pressure filter, no minute exit | 10 | +$4,192 | +$3,782 | 1.07 | +$707 | +$749 | 5 | +$87 | 512,243 (2,033 years) |
| QQQ seat as paid real-time data would trade it | 10 | +$3,989 | +$3,782 | 1.00 | +$207 | +$178 | 8 | n/a | n/a |
| TSLA VWAP band rule, a $5k seat | 10 | -$41 | new seat | n/a | -$41 | -$77 | 9 | +$542 | 929 (3.7 years) |
| IBS on four tech funds, $5k, held overnight | 10 | +$104 | new seat | n/a | +$104 | +$96 | 10 | +$152 | 1,528 (6.1 years) |
| QQQ hourly signal through TQQQ / SQQQ, a $10k cash account | 10 | +$596 | new seat | n/a | +$596 | +$580 | 5 | +$458 | 957 (3.8 years) |

The last two columns come from the same rules over May 2024 to Dec 4, 2026 (`shadow.py --history`, `results/shadow_reference.md`): what the backtest says the change is worth at the same risk, and how many trading days of that pace it takes to stand clear of luck. They set expectations; they are not part of the reading.

## The controls

The Dec 7 live rules on full-market prices, the same thing `results/tracking.md` compares the paper account with.

| Seat | Money | Days | Made | Made at harsh costs | Trades |
|---|---|---|---|---|---|
| QQQ | $60,000 | 10 | +$3,782 | +$3,578 | 7 |
| SPY | $5,000 | 10 | +$336 | +$287 | 14 |
| XLK | $5,000 | 10 | +$219 | +$203 | 9 |
| SMH | $5,000 | 10 | +$102 | +$92 | 9 |
| TSLA | $5,000 | 10 | -$270 | -$313 | 11 |

## Checks

- Rules frozen 2026-12-06, fingerprint e06187eb4850 (pinned in tests/test_shadow.py).
- Past days whose numbers changed since the last run: 0
- Problems this run: 0
