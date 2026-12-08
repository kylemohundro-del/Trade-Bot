# What real orders cost, at the real bid and ask (Study 246)

2025-12-09 to 2026-12-07 (250 trading days). A realism check of rules on record: no new trials, nothing in the bot changed.

Each order is priced where a market order really fills: at the ask for a buy and the bid for a sell, at the moment the bot's order fills (27 seconds after the bar at a decision, 20 for a minute exit, 3 for the 15:55 close-out). **All-in cost** is that price against the backtest's fill, the last trade of the bar. The backtest already charges $0.0045 a share; **not charged** is what is left. Above zero means real orders cost more than the backtest says. 1 bp is 0.01%. ± is two standard errors, each trading day one observation.

## The live rules

| Seat | Fills | Half the bid-ask spread, bp (middle) | All-in cost, bp | The backtest charges, bp | Not charged, bp | Not charged, $ per 40 days | Reading |
|---|---|---|---|---|---|---|---|
| QQQ ($60,000) | 430 | 0.16 | -0.19 ± 0.54 | 0.07 | -0.25 ± 0.54 | -$321 | under 0.5 bp: the backtest's costs hold |
| SPY ($5,000) | 570 | 0.13 | -0.17 ± 0.29 | 0.06 | -0.23 ± 0.29 | -$39 |  |
| XLK ($5,000) | 466 | 0.51 | -0.09 ± 0.62 | 0.27 | -0.37 ± 0.62 | -$41 |  |
| SMH ($5,000) | 444 | 1.17 | +0.34 ± 0.93 | 0.09 | +0.25 ± 0.93 | +$29 |  |
| TSLA ($5,000) | 515 | 0.94 | +1.70 ± 0.95 | 0.11 | +1.58 ± 0.95 | +$143 |  |
| All seats | 2,425 | 0.39 | +0.33 ± 0.46 | 0.12 | +0.21 ± 0.46 | -$229 |  |

By kind of order, all seats, and QQQ alone:

| Order | Fills | All-in cost, bp | QQQ fills | QQQ all-in cost, bp | QQQ half spread, bp (middle) |
|---|---|---|---|---|---|
| decision entry | 1,213 | +0.34 ± 0.74 | 215 | +0.31 ± 0.81 | 0.17 |
| decision exit | 279 | +0.68 ± 0.58 | 50 | +0.13 ± 0.86 | 0.16 |
| minute exit | 569 | +0.26 ± 0.58 | 90 | -0.61 ± 0.79 | 0.17 |
| close-out | 364 | +0.15 ± 1.54 | 75 | -1.34 ± 1.45 | 0.14 |

## The TQQQ / SQQQ route

The rule on record charges $0.0045 a share plus 1 bp on every buy and sell (3 bp in its harsh row).

| Fund | Fills | Price (middle) | Half the bid-ask spread, bp (middle) | All-in cost, bp | The record charges, bp | The harsh row charges, bp | Reading |
|---|---|---|---|---|---|---|---|
| TQQQ | 167 | $67.44 | 0.77 | +0.80 ± 1.68 | 1.71 | 3.71 |  |
| SQQQ | 139 | $45.48 | 1.10 | -0.92 ± 2.98 | 1.92 | 3.92 |  |
| Both | 306 | $61.22 | 0.87 | +0.02 ± 1.64 | 1.81 | 3.81 | at or under the record's charge: the record holds |

By kind of order: entry -0.23 ± 2.44 bp (152); exit +2.04 ± 3.23 bp (84); close-out -1.88 ± 3.81 bp (70).

## Checks

- Fills priced: 2,425 of 2,425 for the live rules, 306 of 308 for the TQQQ / SQQQ route (the rest had no quote in the 30 seconds before their fill time, or no trade at the bar's close).
- Quotes with the ask below the bid are left out. Price feed: sip. Requests sent: 3,042.
- Problems: 0
