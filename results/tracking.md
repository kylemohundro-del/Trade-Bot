# Paper vs backtest tracking

The paper test started 2026-12-07: day 8 of 40. The tables count from that day; the warm-up days before it are at the bottom.

Each row re-runs the backtest on the days the bot ran. Good tracking: correlation near 1, small gap per day, no missed days.

Dollar figures are daily returns times the seat's capital on that day. The last column is the whole gap per dollar bought or sold (1 bp = 0.01%): above zero means paper did better than the backtest. It mixes two things: what fills cost, and trades the free data feed added, removed or moved. The fill-cost table below shows the first one alone. The backtest's profit is gone if real fills run about 2.4 bp worse on every buy and sell for QQQ, about 5 bp for TSLA (cost stress tables in results/basket_summary.md and basket_megacaps_summary.md).

| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |
|---|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 8 | 118 | 82 | +4 | 0.97 | 0 | 2 | +0.8 |
| mom_qqq (QQQ) | 8 | 360 | 550 | -24 | 1.00 | 0 | 0 | -1.2 |
| mom_xlk (XLK) | 8 | 2 | 25 | -3 | 0.99 | 0 | 0 | -2.0 |
| mom_smh (SMH) | 8 | -51 | -36 | -2 | 0.44 | 0 | 0 | -1.8 |
| mom_tsla (TSLA) | 8 | -247 | -274 | +3 | 0.94 | 0 | 0 | +2.4 |

Biggest daily gaps:

- mom_shares 2026-12-15: paper -19.80 vs backtest -75.94
- mom_shares 2026-12-07: paper -5.54 vs backtest +18.48
- mom_shares 2026-12-16: paper +23.13 vs backtest +5.19
- mom_qqq 2026-12-10: paper +1,008.80 vs backtest +1,147.66
- mom_qqq 2026-12-14: paper -266.11 vs backtest -190.86
- mom_qqq 2026-12-09: paper -179.30 vs backtest -215.95
- mom_xlk 2026-12-10: paper +85.84 vs backtest +95.98
- mom_xlk 2026-12-11: paper -33.32 vs backtest -23.35
- mom_xlk 2026-12-14: paper -32.73 vs backtest -28.78
- mom_smh 2026-12-09: paper -6.26 vs backtest -56.08
- mom_smh 2026-12-10: paper +8.93 vs backtest +36.00
- mom_smh 2026-12-14: paper -30.96 vs backtest -9.00
- mom_tsla 2026-12-10: paper -36.37 vs backtest -61.37
- mom_tsla 2026-12-07: paper -17.28 vs backtest -32.60
- mom_tsla 2026-12-16: paper -103.89 vs backtest -94.64

## What the fills cost

Every order the shares seats sent since the test started, beside the price that triggered it. **Cost** above zero means the paper fill was worse than that price (bought higher or sold lower); below zero, better. "Price the bot saw" is its own free-feed price at that moment. "Full-market close" is that minute's close on the whole market, which is where the backtest fills: that column is the cost the backtest does not charge, and the backtest's QQQ profit is gone at about 2.4 bp on every buy and sell. Trades the data feed added or removed are not in this table (it has only orders the bot sent), so it is the fill cost alone. ± is two standard errors and needs three trading days. "Sent after" is the time from the close of the bar to the order reaching Alpaca, from Alpaca's own order records.

| Seat | Orders | Cost vs the price the bot saw, bp | Cost vs the full-market close, bp | Same in dollars | Sent after (middle order) | Filled after |
|---|---|---|---|---|---|---|
| mom_shares (SPY) | 26 | +0.3 ± 3.2 | -0.5 ± 2.6 | -$33.89 | 22s | 24s |
| mom_qqq (QQQ) | 12 | +0.6 ± 1.9 | +1.8 ± 1.0 | +$275.82 | 22s | 24s |
| mom_xlk (XLK) | 14 | +0.6 ± 2.4 | +1.7 ± 2.0 | +$19.12 | 25s | 26s |
| mom_smh (SMH) | 16 | -1.4 ± 7.8 | -3.3 ± 7.8 | -$22.96 | 24s | 26s |
| mom_tsla (TSLA) | 18 | -1.9 ± 6.5 | -1.4 ± 5.2 | -$11.60 | 20s | 22s |
| **All seats** | 86 | +0.4 (by dollars) | +1.0 (by dollars) | +$226.50 | 22s | 24s |

| Kind of order | Orders | Cost vs the price the bot saw, bp | Cost vs the full-market close, bp | Same in dollars | Sent after (middle order) | Filled after |
|---|---|---|---|---|---|---|
| entry at a half-hour decision | 43 | -1.2 ± 4.6 | -0.5 ± 5.2 | +$198.79 | 22s | 27s |
| exit at a half-hour decision | 15 | +1.1 ± 1.3 | +0.9 ± 1.4 | -$4.22 | 23s | 26s |
| minute exit (VWAP cross) | 19 | +0.0 ± 1.0 | +0.1 ± 1.4 | -$27.60 | 17s | 19s |
| 15:55 close-out | 9 | n/a | -4.5 ± 3.1 | +$59.53 | 1s | 4s |

Orders on 2026-12-16:

| Time | Seat | Order | Fill | Bot saw | Full-market close | Cost vs bot, bp | Cost vs full market, bp | Sent after |
|---|---|---|---|---|---|---|---|---|
| 11:30:15 | mom_tsla | sell 20 TSLA, entry at a half-hour decision | 359.9400 | 360.41 | 360.41 | +13.0 | +13.0 | 22s |
| 12:00:15 | mom_tsla | buy 20 TSLA, exit at a half-hour decision | 363.3390 | 363.01 | 363.19 | +9.1 | +4.1 | 20s |
| 12:30:15 | mom_tsla | sell 20 TSLA, entry at a half-hour decision | 361.6945 | 361.80 | 361.75 | +2.9 | +1.5 | 21s |
| 13:30:15 | mom_tsla | buy 20 TSLA, exit at a half-hour decision | 363.4900 | 363.59 | 363.55 | -2.8 | -1.7 | 21s |
| 14:00:15 | mom_shares | buy 28 SPY, entry at a half-hour decision | 697.1939 | 697.47 | 697.47 | -4.0 | -4.0 | 22s |
| 15:30:15 | mom_smh | buy 19 SMH, entry at a half-hour decision | 434.5000 | 434.74 | 434.64 | -5.5 | -3.3 | 22s |
| 15:55:00 | mom_shares | sell 28 SPY, 15:55 close-out | 698.0200 | n/a | 697.66 | n/a | -5.2 | 1s |
| 15:55:00 | mom_smh | sell 19 SMH, 15:55 close-out | 435.7700 | n/a | 435.35 | n/a | -9.8 | 11s |

## Decisions on 2026-12-16: bot / backtest

Bot values come from free real-time data at the moment it ran (a late run shows its clock time); backtest values come from full-market minute bars at the scheduled time. Close location is the QQQ entry filter (Studies 71/83). The backtest's value is rebuilt from the same mix of bars the bot uses (IEX for the newest 15 minutes, full market before that), so the two should agree; a **differs** there means the bot's real-time bars arrived late or changed afterwards.

| Time | Symbol | Price | Upper band | Lower band | VWAP | Target | Leverage | Close location |
|---|---|---|---|---|---|---|---|---|
| 10:00 | SPY | 689.20 / 689.21 | 694.09 / 694.09 | 686.36 / 686.36 | 690.61 / 690.67 | +0 / +0 | 4.00 / 4.00 | n/a |
| 10:30 | SPY | 691.23 / 691.00 | 694.30 / 694.30 | 686.14 / 686.14 | 690.82 / 690.82 | +0 / +0 | 4.00 / 4.00 | n/a |
| 11:00 | SPY | 690.06 / 690.10 | 695.04 / 695.04 | 685.41 / 685.41 | 690.72 / 690.71 | +0 / +0 | 4.00 / 4.00 | n/a |
| 11:30 | SPY | 688.72 / 688.70 | 694.97 / 694.97 | 685.48 / 685.48 | 690.41 / 690.41 | +0 / +0 | 4.00 / 4.00 | n/a |
| 12:00 | SPY | 692.12 / 692.23 | 694.86 / 694.86 | 685.59 / 685.59 | 690.57 / 690.60 | +0 / +0 | 4.00 / 4.00 | n/a |
| 12:30 | SPY | 692.03 / 691.95 | 695.78 / 695.78 | 684.67 / 684.67 | 690.83 / 690.97 | +0 / +0 | 4.00 / 4.00 | n/a |
| 13:00 | SPY | 693.61 / 693.58 | 696.72 / 696.72 | 683.73 / 683.73 | 691.16 / 691.13 | +0 / +0 | 4.00 / 4.00 | n/a |
| 13:30 | SPY | 692.79 / 692.81 | 696.75 / 696.75 | 683.71 / 683.71 | 691.25 / 691.23 | +0 / +0 | 4.00 / 4.00 | n/a |
| 14:00 | SPY | 697.47 / 697.47 | 696.75 / 696.75 | 683.71 / 683.71 | 691.71 / 691.73 | +1 / +1 | 4.00 / 4.00 | n/a |
| 14:30 | SPY | 697.41 / 697.42 | 697.11 / 697.11 | 683.35 / 683.35 | 692.18 / 692.19 | +1 / +1 | 4.00 / 4.00 | n/a |
| 15:00 | SPY | 697.66 / 697.68 | 696.82 / 696.82 | 683.64 / 683.64 | 692.48 / 692.51 | +1 / +1 | 4.00 / 4.00 | n/a |
| 15:30 | SPY | 698.11 / 698.11 | 697.50 / 697.50 | 682.96 / 682.96 | 693.03 / 692.96 | +1 / +1 | 4.00 / 4.00 | n/a |
| 10:00 | QQQ | 631.76 / 631.39 | 638.95 / 638.95 | 622.83 / 622.83 | 633.15 / 633.63 | +0 / +0 | 3.50 / 3.50 | 0.38 / 0.38 |
| 10:30 | QQQ | 633.58 / 633.41 | 638.74 / 638.74 | 623.04 / 623.04 | 634.35 / 634.29 | +0 / +0 | 3.50 / 3.50 | 0.66 / 0.66 |
| 11:00 | QQQ | 631.50 / 631.65 | 639.59 / 639.59 | 622.20 / 622.20 | 633.94 / 633.96 | +0 / +0 | 3.50 / 3.50 | 0.46 / 0.46 |
| 11:30 | QQQ | 628.92 / 629.00 | 639.31 / 639.31 | 622.47 / 622.47 | 633.22 / 633.11 | +0 / +0 | 3.50 / 3.50 | 0.53 / 0.53 |
| 12:00 | QQQ | 632.74 / 633.04 | 638.79 / 638.79 | 622.99 / 622.99 | 632.88 / 632.88 | +0 / +0 | 3.50 / 3.50 | 0.58 / 0.58 |
| 12:30 | QQQ | 632.10 / 632.02 | 639.75 / 639.75 | 622.05 / 622.05 | 632.92 / 632.93 | +0 / +0 | 3.50 / 3.50 | 0.52 / 0.52 |
| 13:00 | QQQ | 634.33 / 634.18 | 641.23 / 641.23 | 620.59 / 620.59 | 633.00 / 632.99 | +0 / +0 | 3.50 / 3.50 | 0.59 / 0.59 |
| 13:30 | QQQ | 633.76 / 633.58 | 641.17 / 641.17 | 620.64 / 620.64 | 633.05 / 633.05 | +0 / +0 | 3.50 / 3.50 | 0.42 / 0.42 |
| 14:00 | QQQ | 639.66 / 639.64 | 641.27 / 641.27 | 620.54 / 620.54 | 633.62 / 633.73 | +0 / +0 | 3.50 / 3.50 | 0.59 / 0.59 |
| 14:30 | QQQ | 639.85 / 639.83 | 641.15 / 641.15 | 620.66 / 620.66 | 634.18 / 634.10 | +0 / +0 | 3.50 / 3.50 | 0.55 / 0.55 |
| 15:00 | QQQ | 640.23 / 640.32 | 641.41 / 641.41 | 620.41 / 620.41 | 634.34 / 634.33 | +0 / +0 | 3.50 / 3.50 | 0.57 / 0.57 |
| 15:30 | QQQ | 641.56 / 641.61 | 641.69 / 641.69 | 620.13 / 620.13 | 634.82 / 634.71 | +0 / +0 | 3.50 / 3.50 | 0.57 / 0.57 |
| 10:00 | XLK | 154.35 / 154.30 | 156.69 / 156.69 | 150.87 / 150.87 | 155.12 / 155.17 | +0 / +0 | 2.76 / 2.76 | n/a |
| 10:30 | XLK | 154.72 / 154.65 | 156.57 / 156.57 | 150.99 / 150.99 | 155.10 / 155.06 | +0 / +0 | 2.76 / 2.76 | n/a |
| 11:00 | XLK | 153.94 / 153.98 | 156.82 / 156.82 | 150.74 / 150.74 | 154.95 / 154.86 | +0 / +0 | 2.76 / 2.76 | n/a |
| 11:30 | XLK | 153.26 / 153.32 | 156.76 / 156.76 | 150.80 / 150.80 | 154.53 / 154.47 | +0 / +0 | 2.76 / 2.76 | n/a |
| 12:00 | XLK | 154.43 / 154.50 | 156.58 / 156.58 | 150.97 / 150.97 | 154.44 / 154.43 | +0 / +0 | 2.76 / 2.76 | n/a |
| 12:30 | XLK | 154.17 / 154.12 | 156.84 / 156.84 | 150.72 / 150.72 | 154.45 / 154.46 | +0 / +0 | 2.76 / 2.76 | n/a |
| 13:00 | XLK | 154.84 / 154.85 | 157.24 / 157.24 | 150.33 / 150.33 | 154.47 / 154.47 | +0 / +0 | 2.76 / 2.76 | n/a |
| 13:30 | XLK | 154.71 / 154.71 | 157.18 / 157.18 | 150.39 / 150.39 | 154.49 / 154.49 | +0 / +0 | 2.76 / 2.76 | n/a |
| 14:00 | XLK | 156.39 / 156.41 | 157.20 / 157.20 | 150.36 / 150.36 | 154.65 / 154.64 | +0 / +0 | 2.76 / 2.76 | n/a |
| 14:30 | XLK | 156.60 / 156.59 | 157.17 / 157.17 | 150.40 / 150.40 | 154.72 / 154.73 | +0 / +0 | 2.76 / 2.76 | n/a |
| 15:00 | XLK | 156.76 / 156.83 | 157.27 / 157.27 | 150.30 / 150.30 | 154.83 / 154.82 | +0 / +0 | 2.76 / 2.76 | n/a |
| 15:30 | XLK | 157.25 / 157.25 | 157.30 / 157.30 | 150.27 / 150.27 | 154.98 / 154.99 | +0 / +0 | 2.76 / 2.76 | n/a |
| 10:00 | SMH | 425.20 / 425.06 | 431.53 / 431.53 | 405.17 / 405.17 | 427.30 / 427.15 | +0 / +0 | 1.71 / 1.71 | n/a |
| 10:30 | SMH | 426.55 / 426.24 | 431.74 / 431.74 | 404.96 / 404.96 | 427.34 / 427.27 | +0 / +0 | 1.71 / 1.71 | n/a |
| 11:00 | SMH | 423.84 / 423.83 | 432.47 / 432.47 | 404.26 / 404.26 | 426.92 / 426.87 | +0 / +0 | 1.71 / 1.71 | n/a |
| 11:30 | SMH | 419.67 / 419.80 | 432.32 / 432.32 | 404.41 / 404.41 | 425.60 / 425.57 | +0 / +0 | 1.71 / 1.71 | n/a |
| 12:00 | SMH | 423.39 / 423.64 | 431.74 / 431.74 | 404.97 / 404.97 | 425.23 / 425.20 | +0 / +0 | 1.71 / 1.71 | n/a |
| 12:30 | SMH | 422.94 / 422.76 | 432.04 / 432.04 | 404.67 / 404.67 | 425.14 / 425.12 | +0 / +0 | 1.71 / 1.71 | n/a |
| 13:00 | SMH | 424.40 / 424.64 | 433.09 / 433.09 | 403.67 / 403.67 | 425.08 / 425.07 | +0 / +0 | 1.71 / 1.71 | n/a |
| 13:30 | SMH | 424.98 / 424.92 | 432.78 / 432.78 | 403.97 / 403.97 | 425.04 / 425.03 | +0 / +0 | 1.71 / 1.71 | n/a |
| 14:00 | SMH | 430.72 / 430.88 | 432.82 / 432.82 | 403.92 / 403.92 | 425.70 / 425.52 | +0 / +0 | 1.71 / 1.71 | n/a |
| 14:30 | SMH | 431.34 / 431.37 | 432.56 / 432.56 | 404.18 / 404.18 | 425.96 / 426.02 | +0 / +0 | 1.71 / 1.71 | n/a |
| 15:00 | SMH | 431.72 / 432.08 | 433.26 / 433.26 | 403.50 / 403.50 | 426.29 / 426.32 | +0 / +0 | 1.71 / 1.71 | n/a |
| 15:30 | SMH | 434.74 / 434.64 | 432.68 / 432.68 | 404.06 / 404.06 | 426.96 / 427.10 | +1 / +1 | 1.71 / 1.71 | n/a |
| 10:00 | TSLA | 362.70 / 362.86 | 375.98 / 375.98 | 361.81 / 361.81 | 365.53 / 365.47 | +0 / +0 | 1.53 / 1.53 | n/a |
| 10:30 | TSLA | 363.69 / 363.69 | 376.15 / 376.15 | 361.64 / 361.64 | 365.26 / 365.25 | +0 / +0 | 1.53 / 1.53 | n/a |
| 11:00 | TSLA | 363.45 / 363.54 | 376.23 / 376.23 | 361.57 / 361.57 | 365.00 / 365.00 | +0 / +0 | 1.53 / 1.53 | n/a |
| 11:30 | TSLA | 360.41 / 360.41 | 376.23 / 376.23 | 361.56 / 361.56 | 364.24 / 364.22 | -1 / -1 | 1.53 / 1.53 | n/a |
| 12:00 | TSLA | 363.01 / 363.19 | 376.30 / 376.30 | 361.49 / 361.49 | 363.97 / 363.96 | +0 / +0 | 1.53 / 1.53 | n/a |
| 12:30 | TSLA | 361.80 / 361.75 | 375.96 / 375.96 | 361.83 / 361.83 | 363.89 / 363.88 | -1 / -1 | 1.53 / 1.53 | n/a |
| 13:00 | TSLA | 362.06 / 362.05 | 375.64 / 375.64 | 362.15 / 362.15 | 363.77 / 363.77 | -1 / -1 | 1.53 / 1.53 | n/a |
| 13:30 | TSLA | 363.59 / 363.55 | 376.47 / 376.47 | 361.32 / 361.32 | 363.71 / 363.71 | +0 / +0 | 1.53 / 1.53 | n/a |
| 14:00 | TSLA | 367.84 / 367.81 | 376.80 / 376.80 | 361.00 / 361.00 | 364.09 / 364.03 | +0 / +0 | 1.53 / 1.53 | n/a |
| 14:30 | TSLA | 367.61 / 367.61 | 377.23 / 377.23 | 360.58 / 360.58 | 364.31 / 364.32 | +0 / +0 | 1.53 / 1.53 | n/a |
| 15:00 | TSLA | 366.82 / 366.90 | 377.17 / 377.17 | 360.64 / 360.64 | 364.44 / 364.45 | +0 / +0 | 1.53 / 1.53 | n/a |
| 15:30 | TSLA | 367.04 / 367.04 | 377.42 / 377.42 | 360.38 / 360.38 | 364.69 / 364.69 | +0 / +0 | 1.53 / 1.53 | n/a |

## Options seats: paper fills vs real quotes

Real prices are the bid and ask at the decision minute (Databento); the bot's order goes in about 15 seconds later. Entry gap above zero means the paper account paid more than the real ask; exit gap below zero means it received less than the real bid. Gaps near zero mean paper fills are believable.

| Seat | Days | Trades bot / backtest | Avg r bot / backtest | Entry price vs real ask | Exit price vs real bid |
|---|---|---|---|---|---|
| mom_qqq_long_0dte (QQQ) | 7 | 4 / 3 | -0.072 / -0.001 | -0.3% | -3.4% |

| Time | Contract | Entry: bot / real ask | Exit: bot / real bid | r: bot / backtest | Note |
|---|---|---|---|---|---|
| 2026-12-09 10:00 | QQQ261209C00653000 | 3.95 / 3.97 | 3.43 / 3.45 | -0.13 / -0.19 |  |
| 2026-12-10 11:00 | QQQ261210P00641000 | 3.30 / 3.41 | 5.47 / 6.57 | +0.66 / +0.93 |  |
| 2026-12-11 11:00 | QQQ261211C00640000 | 2.82 / 2.78 | 0.74 / 0.73 | -0.74 / -0.74 |  |
| 2026-12-14 10:00 | QQQ261214C00647000 | 2.51 / 2.48 | 2.32 / 2.27 | -0.08 / +nan | not in backtest |

## Before the test started (warm-up days, not counted)

The days the bot ran before 2026-12-07, at the old sizes and rules.

| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |
|---|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 2 | -241 | -282 | +20 | n/a | 0 | 0 | +1.6 |
| mom_qqq (QQQ) | 2 | 26 | 25 | +1 | n/a | 0 | 0 | +0.1 |
| mom_xlk (XLK) | 2 | -12 | 5 | -8 | n/a | 0 | 0 | -1.9 |
| mom_smh (SMH) | 2 | 45 | 48 | -2 | n/a | 0 | 1 | -0.7 |
