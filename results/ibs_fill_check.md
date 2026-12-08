# The IBS tech-fund lead at real 15:55 fills (Study 248)

2016-01-04 to 2026-12-07. Every buy and sell of the rule on record: QQQ, SMH, XLK, SOXX, buy at 15:55 when the price is in the bottom 20% of the day's range so far, sell at 15:55 the next day. A realism check: no new trials, nothing in the bot changed.

The backtest fills both orders at the last trade before 15:55:00. Prices jump in the first second after it, when Nasdaq starts publishing its closing-auction imbalance. **Cost** is the price a few seconds later against the backtest's price: above zero means a real order does worse than the backtest (buys higher or sells lower). 1 bp is 0.01%. ± is two standard errors, each trading day one observation.

## First: does this script reproduce the lead on record?

On record: 1.10 before May 2024, 1.02 since, 0.88 since at harsh costs. Here, from minute bars: 1.10 / 1.01 / 0.88. It matches.

## The lead at real fills

| Orders filled | Sharpe before May 2024 | Sharpe since | Sharpe since, harsh costs |
|---|---|---|---|
| at the bar's close (the backtest) | 1.10 | 1.01 | 0.88 |
| 3 seconds after 15:55:00 | 1.10 | 1.07 | 0.94 |
| 27 seconds after 15:55:00 | 1.06 | 1.10 | 0.97 |

3 seconds is how the bot sends its 15:55 close-out today; 27 seconds is how long an order at a decision took on Dec 7. The rule's own costs (2 bp a buy or sell, 5 bp harsh) are charged in every row, as on record.

## What an order costs, from 2018-10-29

Cost in bp at each delay after 15:55:00.

| Order | Orders | 1s | 3s | 5s | 10s | 20s | 30s | 60s |
|---|---|---|---|---|---|---|---|---|
| buy | 1,588 | -1.24 ± 0.62 | -1.00 ± 0.75 | -1.00 ± 0.82 | -0.59 ± 0.99 | -0.69 ± 1.07 | -0.72 ± 1.11 | -0.44 ± 1.23 |
| sell, the next day | 1,595 | -0.20 ± 0.52 | -0.13 ± 0.61 | -0.04 ± 0.67 | -0.12 ± 0.78 | +0.14 ± 0.84 | +0.07 ± 0.90 | -0.03 ± 1.00 |
| both | 3,183 | -0.72 ± 0.35 | -0.56 ± 0.41 | -0.52 ± 0.45 | -0.36 ± 0.52 | -0.27 ± 0.56 | -0.32 ± 0.59 | -0.23 ± 0.65 |

By fund, 3 seconds after 15:55:00:

| Fund | Buys | Cost of a buy, bp | Sells | Cost of a sell, bp | A round trip, bp |
|---|---|---|---|---|---|
| QQQ | 389 | -0.26 ± 0.62 | 391 | +0.12 ± 0.48 | -0.14 |
| SMH | 404 | -1.30 ± 0.95 | 406 | -0.22 ± 0.81 | -1.53 |
| XLK | 393 | -0.68 ± 0.70 | 395 | +0.19 ± 0.59 | -0.49 |
| SOXX | 402 | -1.73 ± 1.00 | 403 | -0.57 ± 0.82 | -2.29 |
| All four | 1,588 | -1.00 ± 0.75 | 1,595 | -0.13 ± 0.61 | -1.13 |

Before 2018-10-29, when the cutoff was not at 15:55 (no jump expected): a buy cost +0.35 ± 0.31 bp and a sell -0.15 ± 0.26 bp at 3 seconds (830 orders).

## Year by year

Cost of a round trip (a buy plus the sell) at 3 seconds, bp, and the number of buys.

| Year | Buys | Cost of a buy | Cost of a sell | Round trip |
|---|---|---|---|---|
| 2016 | 151 | +0.09 | -0.02 | +0.07 |
| 2017 | 112 | +0.48 | -0.25 | +0.24 |
| 2018 | 186 | +0.17 | -0.09 | +0.07 |
| 2019 | 144 | +0.12 | -0.51 | -0.39 |
| 2020 | 215 | +1.73 | -0.06 | +1.67 |
| 2021 | 211 | -0.34 | +0.38 | +0.04 |
| 2022 | 259 | +1.30 | -0.59 | +0.72 |
| 2023 | 218 | -2.00 | -0.37 | -2.36 |
| 2024 | 186 | -0.54 | -0.68 | -1.22 |
| 2025 | 149 | -5.10 | -0.36 | -5.47 |
| 2026 | 173 | -5.21 | +1.17 | -4.03 |

## Checks

- The 15:55:00 price read from trades against the minute bar's close (after splits): median gap 0.00 bp, 0.5% of orders more than 5 bp apart.
- The 60-second move read from trades against the move to the next minute bar's close: correlation 0.994 over 4,013 orders.
- Orders priced: 4,013 of 4,150; the rest keep the backtest's price. Price feed: sip.
- Problems: 0
