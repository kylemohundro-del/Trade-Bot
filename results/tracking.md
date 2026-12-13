# Paper vs backtest tracking

The paper test started 2026-12-07: day 5 of 40. The tables count from that day; the warm-up days before it are at the bottom.

Each row re-runs the backtest on the days the bot ran. Good tracking: correlation near 1, small gap per day, no missed days.

Dollar figures are daily returns times the seat's capital on that day. The last column is the whole gap per dollar bought or sold (1 bp = 0.01%): above zero means paper did better than the backtest. It mixes two things: what fills cost, and trades the free data feed added, removed or moved. The fill-cost table below shows the first one alone. The backtest's profit is gone if real fills run about 2.4 bp worse on every buy and sell for QQQ, about 5 bp for TSLA (cost stress tables in results/basket_summary.md and basket_megacaps_summary.md).

| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |
|---|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 5 | 170 | 219 | -10 | 1.00 | 0 | 2 | -3.2 |
| mom_qqq (QQQ) | 5 | 626 | 741 | -23 | 1.00 | 0 | 0 | -1.2 |
| mom_xlk (XLK) | 5 | 35 | 54 | -4 | 0.99 | 0 | 0 | -3.2 |
| mom_smh (SMH) | 5 | -44 | -41 | -1 | 0.41 | 0 | 0 | -0.8 |
| mom_tsla (TSLA) | 5 | -92 | -137 | +9 | 0.95 | 0 | 0 | +10.0 |

Biggest daily gaps:

- mom_shares 2026-12-07: paper -5.54 vs backtest +18.48
- mom_shares 2026-12-10: paper +210.86 vs backtest +223.80
- mom_shares 2026-12-09: paper -33.22 vs backtest -26.53
- mom_qqq 2026-12-10: paper +1,008.80 vs backtest +1,147.66
- mom_qqq 2026-12-09: paper -179.30 vs backtest -215.95
- mom_qqq 2026-12-11: paper -203.53 vs backtest -190.60
- mom_xlk 2026-12-10: paper +85.84 vs backtest +95.98
- mom_xlk 2026-12-11: paper -33.32 vs backtest -23.35
- mom_xlk 2026-12-09: paper -17.87 vs backtest -18.76
- mom_smh 2026-12-09: paper -6.26 vs backtest -56.08
- mom_smh 2026-12-10: paper +8.93 vs backtest +36.00
- mom_smh 2026-12-07: paper -24.29 vs backtest -2.99
- mom_tsla 2026-12-10: paper -36.37 vs backtest -61.37
- mom_tsla 2026-12-07: paper -17.28 vs backtest -32.60
- mom_tsla 2026-12-09: paper -38.41 vs backtest -42.99

## What the fills cost

Every order the shares seats sent since the test started, beside the price that triggered it. **Cost** above zero means the paper fill was worse than that price (bought higher or sold lower); below zero, better. "Price the bot saw" is its own free-feed price at that moment. "Full-market close" is that minute's close on the whole market, which is where the backtest fills: that column is the cost the backtest does not charge, and the backtest's QQQ profit is gone at about 2.4 bp on every buy and sell. Trades the data feed added or removed are not in this table (it has only orders the bot sent), so it is the fill cost alone. ± is two standard errors and needs three trading days. "Sent after" is the time from the close of the bar to the order reaching Alpaca, from Alpaca's own order records.

| Seat | Orders | Cost vs the price the bot saw, bp | Cost vs the full-market close, bp | Same in dollars | Sent after (middle order) | Filled after |
|---|---|---|---|---|---|---|
| mom_shares (SPY) | 10 | +1.4 ± 2.6 | +1.5 ± 2.9 | +$24.02 | 22s | 24s |
| mom_qqq (QQQ) | 8 | -0.3 ± 1.8 | +1.9 ± 1.4 | +$191.75 | 22s | 23s |
| mom_xlk (XLK) | 8 | +0.8 ± 4.7 | +1.7 ± 3.8 | +$10.33 | 24s | 26s |
| mom_smh (SMH) | 10 | -2.5 ± 11.8 | -5.2 ± 10.9 | -$18.72 | 22s | 26s |
| mom_tsla (TSLA) | 8 | -9.4 ± 6.8 | -6.7 ± 7.0 | -$31.60 | 19s | 21s |
| **All seats** | 44 | -0.5 (by dollars) | +1.4 (by dollars) | +$175.79 | 22s | 24s |

| Kind of order | Orders | Cost vs the price the bot saw, bp | Cost vs the full-market close, bp | Same in dollars | Sent after (middle order) | Filled after |
|---|---|---|---|---|---|---|
| entry at a half-hour decision | 22 | -3.2 ± 6.5 | -3.2 ± 6.2 | +$41.95 | 22s | 27s |
| exit at a half-hour decision | 7 | -0.3 ± 1.3 | +1.6 ± 1.7 | +$28.19 | 23s | 26s |
| minute exit (VWAP cross) | 10 | +0.1 ± 1.4 | +0.8 ± 2.5 | -$0.39 | 17s | 18s |
| 15:55 close-out | 5 | n/a | -1.9 | +$106.04 | 1s | 4s |

Orders on 2026-12-11:

| Time | Seat | Order | Fill | Bot saw | Full-market close | Cost vs bot, bp | Cost vs full market, bp | Sent after |
|---|---|---|---|---|---|---|---|---|
| 11:00:15 | mom_qqq | buy 193 QQQ, entry at a half-hour decision | 640.4000 | 640.10 | 640.21 | +4.7 | +3.0 | 30s |
| 11:00:15 | mom_shares | buy 21 SPY, entry at a half-hour decision | 708.1105 | 707.96 | 707.96 | +2.1 | +2.1 | 22s |
| 11:30:15 | mom_smh | buy 11 SMH, entry at a half-hour decision | 427.2391 | 426.58 | 426.68 | +15.5 | +13.1 | 25s |
| 11:30:15 | mom_xlk | buy 49 XLK, entry at a half-hour decision | 156.9700 | 156.80 | 156.79 | +10.8 | +11.5 | 22s |
| 14:30:15 | mom_shares | sell 21 SPY, exit at a half-hour decision | 708.0000 | 708.08 | 708.10 | +1.1 | +1.4 | 25s |
| 15:00:15 | mom_xlk | sell 49 XLK, exit at a half-hour decision | 156.2900 | 156.31 | 156.32 | +1.3 | +1.9 | 25s |
| 15:15:15 | mom_qqq | sell 193 QQQ, minute exit (VWAP cross) | 639.3454 | 639.20 | 639.23 | -2.3 | -1.8 | 19s |
| 15:15:15 | mom_smh | sell 11 SMH, minute exit (VWAP cross) | 425.2100 | 425.11 | 425.04 | -2.4 | -4.0 | 23s |

## Decisions on 2026-12-11: bot / backtest

Bot values come from free real-time data at the moment it ran (a late run shows its clock time); backtest values come from full-market minute bars at the scheduled time. Close location is the QQQ entry filter (Studies 71/83). The backtest's value is rebuilt from the same mix of bars the bot uses (IEX for the newest 15 minutes, full market before that), so the two should agree; a **differs** there means the bot's real-time bars arrived late or changed afterwards.

| Time | Symbol | Price | Upper band | Lower band | VWAP | Target | Leverage | Close location |
|---|---|---|---|---|---|---|---|---|
| 10:00 | SPY | 702.37 / 702.40 | 706.04 / 706.04 | 700.26 / 700.26 | 703.76 / 703.84 | +0 / +0 | 3.05 / 3.05 | n/a |
| 10:30 | SPY | 705.41 / 705.33 | 705.47 / 705.47 | 700.83 / 700.83 | 703.88 / 703.86 | +0 / +0 | 3.05 / 3.05 | n/a |
| 11:00 | SPY | 707.96 / 707.96 | 706.11 / 706.11 | 700.19 / 700.19 | 704.90 / 704.75 | +1 / +1 | 3.05 / 3.05 | n/a |
| 11:30 | SPY | 710.03 / 709.99 | 706.25 / 706.25 | 700.05 / 700.05 | 705.68 / 705.41 | +1 / +1 | 3.05 / 3.05 | n/a |
| 12:00 | SPY | 709.28 / 709.31 | 706.01 / 706.01 | 700.29 / 700.29 | 706.09 / 706.12 | +1 / +1 | 3.05 / 3.05 | n/a |
| 12:30 | SPY | 708.70 / 708.72 | 707.09 / 707.09 | 699.22 / 699.22 | 706.48 / 706.44 | +1 / +1 | 3.05 / 3.05 | n/a |
| 13:00 | SPY | 709.69 / 709.72 | 708.04 / 708.04 | 698.26 / 698.26 | 706.80 / 706.69 | +1 / +1 | 3.05 / 3.05 | n/a |
| 13:30 | SPY | 709.38 / 709.41 | 708.15 / 708.15 | 698.15 / 698.15 | 706.84 / 706.86 | +1 / +1 | 3.05 / 3.05 | n/a |
| 14:00 | SPY | 709.38 / 709.38 | 708.09 / 708.09 | 698.22 / 698.22 | 707.19 / 707.22 | +1 / +1 | 3.05 / 3.05 | n/a |
| 14:30 | SPY | 708.08 / 708.10 | 709.03 / 709.03 | 697.27 / 697.27 | 707.33 / 707.32 | +0 / +0 | 3.05 / 3.05 | n/a |
| 15:00 | SPY | 707.35 / 707.30 | 708.67 / 708.67 | 697.64 / 697.64 | 707.38 / 707.37 | +0 / +0 | 3.05 / 3.05 | n/a |
| 15:30 | SPY | 705.47 / 705.49 | 709.35 / 709.35 | 696.95 / 696.95 | 707.24 / 707.24 | +0 / +0 | 3.05 / 3.05 | n/a |
| 10:00 | QQQ | 632.26 / 632.34 | 637.28 / 637.28 | 628.80 / 628.80 | 633.98 / 633.98 | +0 / +0 | 2.04 / 2.04 | 0.44 / 0.44 |
| 10:30 | QQQ | 636.99 / 637.05 | 636.85 / 636.85 | 629.22 / 629.22 | 634.51 / 634.38 | +1 / +1 | 2.04 / 2.04 | 0.45 / 0.45 |
| 11:00 | QQQ | 640.10 / 640.21 | 638.08 / 638.08 | 628.00 / 628.00 | 635.64 / 635.54 | +1 / +1 | 2.04 / 2.04 | 0.68 / 0.68 |
| 11:30 | QQQ | 643.57 / 643.54 | 638.11 / 638.11 | 627.97 / 627.97 | 636.60 / 636.72 | +1 / +1 | 2.04 / 2.04 | 0.45 / 0.45 |
| 12:00 | QQQ | 642.31 / 642.56 | 637.88 / 637.88 | 628.20 / 628.20 | 637.85 / 637.79 | +1 / +1 | 2.04 / 2.04 | 0.48 / 0.48 |
| 12:30 | QQQ | 642.29 / 642.23 | 638.31 / 638.31 | 627.77 / 627.77 | 638.29 / 638.23 | +1 / +1 | 2.04 / 2.04 | 0.44 / 0.44 |
| 13:00 | QQQ | 643.46 / 643.67 | 639.64 / 639.64 | 626.44 / 626.44 | 638.53 / 638.56 | +1 / +1 | 2.04 / 2.04 | 0.56 / 0.56 |
| 13:30 | QQQ | 643.17 / 643.23 | 639.79 / 639.79 | 626.29 / 626.29 | 638.75 / 638.82 | +1 / +1 | 2.04 / 2.04 | 0.60 / 0.60 |
| 14:00 | QQQ | 642.91 / 643.05 | 640.05 / 640.05 | 626.03 / 626.03 | 639.02 / 639.02 | +1 / +1 | 2.04 / 2.04 | 0.44 / 0.44 |
| 14:30 | QQQ | 641.76 / 641.79 | 640.33 / 640.33 | 625.76 / 625.76 | 639.25 / 639.26 | +1 / +1 | 2.04 / 2.04 | 0.52 / 0.52 |
| 15:00 | QQQ | 641.09 / 641.13 | 640.86 / 640.86 | 625.23 / 625.23 | 639.36 / 639.36 | +1 / +1 | 2.04 / 2.04 | 0.39 / 0.39 |
| 15:30 | QQQ | 639.04 / 639.08 | 641.23 / 641.23 | 624.86 / 624.86 | 639.39 / 639.40 | +0 / +0 | 2.04 / 2.04 | 0.47 / 0.47 |
| 10:00 | XLK | 153.59 / 153.60 | 155.29 / 155.29 | 153.18 / 153.18 | 154.16 / 154.18 | +0 / +0 | 1.53 / 1.53 | n/a |
| 10:30 | XLK | 154.86 / 154.84 | 155.35 / 155.35 | 153.12 / 153.12 | 154.22 / 154.23 | +0 / +0 | 1.53 / 1.53 | n/a |
| 11:00 | XLK | 155.65 / 155.70 | 155.78 / 155.78 | 152.69 / 152.69 | 154.36 / 154.39 | +0 / +0 | 1.53 / 1.53 | n/a |
| 11:30 | XLK | 156.80 / 156.79 | 155.83 / 155.83 | 152.64 / 152.64 | 154.62 / 154.60 | +1 / +1 | 1.53 / 1.53 | n/a |
| 12:00 | XLK | 156.43 / 156.53 | 155.77 / 155.77 | 152.70 / 152.70 | 154.79 / 154.79 | +1 / +1 | 1.53 / 1.53 | n/a |
| 12:30 | XLK | 156.47 / 156.46 | 155.87 / 155.87 | 152.60 / 152.60 | 154.96 / 155.00 | +1 / +1 | 1.53 / 1.53 | n/a |
| 13:00 | XLK | 156.88 / 156.94 | 156.22 / 156.22 | 152.25 / 152.25 | 155.12 / 155.12 | +1 / +1 | 1.53 / 1.53 | n/a |
| 13:30 | XLK | 156.88 / 156.89 | 156.22 / 156.22 | 152.25 / 152.25 | 155.22 / 155.23 | +1 / +1 | 1.53 / 1.53 | n/a |
| 14:00 | XLK | 156.83 / 156.83 | 156.28 / 156.28 | 152.19 / 152.19 | 155.33 / 155.33 | +1 / +1 | 1.53 / 1.53 | n/a |
| 14:30 | XLK | 156.62 / 156.59 | 156.35 / 156.35 | 152.13 / 152.13 | 155.41 / 155.42 | +1 / +1 | 1.53 / 1.53 | n/a |
| 15:00 | XLK | 156.31 / 156.32 | 156.53 / 156.53 | 151.94 / 151.94 | 155.47 / 155.49 | +0 / +0 | 1.53 / 1.53 | n/a |
| 15:30 | XLK | 155.77 / 155.71 | 156.58 / 156.58 | 151.90 / 151.90 | 155.51 / 155.51 | +0 / +0 | 1.53 / 1.53 | n/a |
| 10:00 | SMH | 413.38 / 413.54 | 421.85 / 421.85 | 408.88 / 408.88 | 416.31 / 416.21 | +0 / +0 | 0.94 / 0.94 | n/a |
| 10:30 | SMH | 420.04 / 420.00 | 422.95 / 422.95 | 407.78 / 407.78 | 416.93 / 416.95 | +0 / +0 | 0.94 / 0.94 | n/a |
| 11:00 | SMH | 421.92 / 422.04 | 424.39 / 424.39 | 406.35 / 406.35 | 418.46 / 418.07 | +0 / +0 | 0.94 / 0.94 | n/a |
| 11:30 | SMH | 426.58 / 426.68 | 424.49 / 424.49 | 406.26 / 406.26 | 419.29 / 419.78 | +1 / +1 | 0.94 / 0.94 | n/a |
| 12:00 | SMH | 426.05 / 426.26 | 424.22 / 424.22 | 406.52 / 406.52 | 421.48 / 421.45 | +1 / +1 | 0.94 / 0.94 | n/a |
| 12:30 | SMH | 426.43 / 426.44 | 424.01 / 424.01 | 406.73 / 406.73 | 422.38 / 422.49 | +1 / +1 | 0.94 / 0.94 | n/a |
| 13:00 | SMH | 428.41 / 428.43 | 424.86 / 424.86 | 405.88 / 405.88 | 422.98 / 423.14 | +1 / +1 | 0.94 / 0.94 | n/a |
| 13:30 | SMH | 429.25 / 429.03 | 424.67 / 424.67 | 406.07 / 406.07 | 423.72 / 423.87 | +1 / +1 | 0.94 / 0.94 | n/a |
| 14:00 | SMH | 428.58 / 428.76 | 424.75 / 424.75 | 406.00 / 406.00 | 424.31 / 424.38 | +1 / +1 | 0.94 / 0.94 | n/a |
| 14:30 | SMH | 428.31 / 428.13 | 424.91 / 424.91 | 405.84 / 405.84 | 424.89 / 424.73 | +1 / +1 | 0.94 / 0.94 | n/a |
| 15:00 | SMH | 427.16 / 427.26 | 425.91 / 425.91 | 404.84 / 404.84 | 425.03 / 425.06 | +1 / +1 | 0.94 / 0.94 | n/a |
| 15:30 | SMH | 424.70 / 424.71 | 425.46 / 425.46 | 405.29 / 405.29 | 425.13 / 425.14 | +0 / +0 | 0.94 / 0.94 | n/a |
| 10:00 | TSLA | 346.30 / 346.30 | 352.78 / 352.78 | 341.02 / 341.02 | 348.21 / 348.14 | +0 / +0 | 1.12 / 1.12 | n/a |
| 10:30 | TSLA | 346.18 / 346.37 | 353.21 / 353.21 | 340.59 / 340.59 | 347.49 / 347.41 | +0 / +0 | 1.12 / 1.12 | n/a |
| 11:00 | TSLA | 345.70 / 345.70 | 352.82 / 352.82 | 340.97 / 340.97 | 347.24 / 347.20 | +0 / +0 | 1.12 / 1.12 | n/a |
| 11:30 | TSLA | 347.63 / 347.60 | 353.47 / 353.47 | 340.32 / 340.32 | 346.90 / 346.96 | +0 / +0 | 1.12 / 1.12 | n/a |
| 12:00 | TSLA | 345.18 / 345.15 | 353.79 / 353.79 | 340.01 / 340.01 | 346.71 / 346.82 | +0 / +0 | 1.12 / 1.12 | n/a |
| 12:30 | TSLA | 345.87 / 345.85 | 353.37 / 353.37 | 340.43 / 340.43 | 346.82 / 346.82 | +0 / +0 | 1.12 / 1.12 | n/a |
| 13:00 | TSLA | 345.70 / 345.84 | 352.92 / 352.92 | 340.87 / 340.87 | 346.75 / 346.75 | +0 / +0 | 1.12 / 1.12 | n/a |
| 13:30 | TSLA | 347.19 / 347.19 | 353.44 / 353.44 | 340.35 / 340.35 | 346.74 / 346.73 | +0 / +0 | 1.12 / 1.12 | n/a |
| 14:00 | TSLA | 351.16 / 351.16 | 353.24 / 353.24 | 340.55 / 340.55 | 347.23 / 347.09 | +0 / +0 | 1.12 / 1.12 | n/a |
| 14:30 | TSLA | 350.77 / 350.73 | 354.14 / 354.14 | 339.66 / 339.66 | 347.46 / 347.43 | +0 / +0 | 1.12 / 1.12 | n/a |
| 15:00 | TSLA | 350.20 / 350.12 | 354.03 / 354.03 | 339.78 / 339.78 | 347.58 / 347.57 | +0 / +0 | 1.12 / 1.12 | n/a |
| 15:30 | TSLA | 348.86 / 348.88 | 354.64 / 354.64 | 339.16 / 339.16 | 347.68 / 347.67 | +0 / +0 | 1.12 / 1.12 | n/a |

## Options seats: paper fills vs real quotes

Real prices are the bid and ask at the decision minute (Databento); the bot's order goes in about 15 seconds later. Entry gap above zero means the paper account paid more than the real ask; exit gap below zero means it received less than the real bid. Gaps near zero mean paper fills are believable.

| Seat | Days | Trades bot / backtest | Avg r bot / backtest | Entry price vs real ask | Exit price vs real bid |
|---|---|---|---|---|---|
| mom_qqq_long_0dte (QQQ) | 5 | 3 / 3 | -0.071 / -0.001 | -0.8% | -5.3% |

| Time | Contract | Entry: bot / real ask | Exit: bot / real bid | r: bot / backtest | Note |
|---|---|---|---|---|---|
| 2026-12-09 10:00 | QQQ261209C00653000 | 3.95 / 3.97 | 3.43 / 3.45 | -0.13 / -0.19 |  |
| 2026-12-10 11:00 | QQQ261210P00641000 | 3.30 / 3.41 | 5.47 / 6.57 | +0.66 / +0.93 |  |
| 2026-12-11 11:00 | QQQ261211C00640000 | 2.82 / 2.78 | 0.74 / 0.73 | -0.74 / -0.74 |  |

## Before the test started (warm-up days, not counted)

The days the bot ran before 2026-12-07, at the old sizes and rules.

| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |
|---|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 2 | -241 | -282 | +20 | n/a | 0 | 0 | +1.6 |
| mom_qqq (QQQ) | 2 | 26 | 25 | +1 | n/a | 0 | 0 | +0.1 |
| mom_xlk (XLK) | 2 | -12 | 5 | -8 | n/a | 0 | 0 | -1.9 |
| mom_smh (SMH) | 2 | 45 | 48 | -2 | n/a | 0 | 1 | -0.7 |
