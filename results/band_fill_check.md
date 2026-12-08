# The TSLA VWAP band rule at real fills (Study 247)

2023-05-03 to 2026-12-07 (903 trading days: 250 before May 2024, 653 since), a $5,000 seat at the bot's size. A realism check of the rule on record: no new trials, nothing in the bot changed.

The rule buys when the price is above VWAP by more than a normal 30-minute move, sells short when below by as much, gets out the minute the price is back across VWAP, and is flat at 15:55. The backtest fills at the close of the bar. A real order from the bot fills about 20 seconds later (3 seconds for the 15:55 close-out). **Cost** is counted against us: above zero means the real order did worse than the backtest. 1 bp is 0.01%. ± is two standard errors, each trading day one observation.

## First: does this script reproduce the rule on record?

On record: 1.63 before May 2024, 1.30 since, 0.45 since at 3 bp of extra cost a side. Here, from minute bars: 1.63 / 1.30 / 0.45. It matches.

## The rule at real fills

At the bot's size on the days covered. The backtest's own $0.0045 a share is charged in every row.

| Orders filled | Sharpe, pick-half days | $ per 40 days, pick-half days | Sharpe since May 2024 | $ per 40 days since May 2024 |
|---|---|---|---|---|
| at the bar's close (the backtest) | 1.38 | +$627 | 1.30 | +$541 |
| 20 seconds later, last trade (delay only) | 1.16 | +$530 | 0.99 | +$407 |
| 20 seconds later, worst print (a real order) | 0.57 | +$264 | 0.43 | +$178 |

## What an order costs

| Kind of order | Orders | Delay only, bp | A real order, bp | A real order, $ an order | Share that cost money |
|---|---|---|---|---|---|
| entry | 1,410 | +0.80 ± 0.66 | +2.78 ± 0.68 | +$3 | 55% |
| VWAP exit | 850 | +0.23 ± 0.75 | +1.81 ± 0.78 | +$2 | 53% |
| 15:55 close-out | 555 | +2.77 ± 1.34 | +5.36 ± 1.43 | +$5 | 64% |
| all | 2,815 | +1.02 ± 0.48 | +3.00 ± 0.51 | +$3 | 56% |

"Delay only" is the last trade 20 seconds after the bar (3 for the close-out) against the last trade at the bar's close. "A real order" pays the worst print of the next two seconds, so it includes crossing the spread.

By year, a real order, bp:

| Year | Orders | Entry | VWAP exit | 15:55 close-out | All |
|---|---|---|---|---|---|
| 2023 | 580 | +2.26 | +2.58 | +3.12 | +2.52 |
| 2024 | 743 | +2.56 | +1.00 | +4.54 | +2.50 |
| 2025 | 803 | +3.98 | +2.36 | +8.25 | +4.34 |
| 2026 | 689 | +2.06 | +1.39 | +4.74 | +2.37 |

## Checks

- Orders: 2,820 on the days asked for, 3.1 a day; priced 2,815; the rest keep the backtest's price. Middle number of prints in an order's 32 seconds: 1,318. Requests sent: 2,857.
- The price at the bar's close read from trades against the minute bar's close: median gap 0.38 bp.
- Problems: 0
