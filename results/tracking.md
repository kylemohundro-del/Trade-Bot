# Paper vs backtest tracking

The paper test started 2026-12-07: day 7 of 40. The tables count from that day; the warm-up days before it are at the bottom.

Each row re-runs the backtest on the days the bot ran. Good tracking: correlation near 1, small gap per day, no missed days.

Dollar figures are daily returns times the seat's capital on that day. The last column is the whole gap per dollar bought or sold (1 bp = 0.01%): above zero means paper did better than the backtest. It mixes two things: what fills cost, and trades the free data feed added, removed or moved. The fill-cost table below shows the first one alone. The backtest's profit is gone if real fills run about 2.4 bp worse on every buy and sell for QQQ, about 5 bp for TSLA (cost stress tables in results/basket_summary.md and basket_megacaps_summary.md).

| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |
|---|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 7 | 95 | 77 | +2 | 0.97 | 0 | 2 | +0.4 |
| mom_qqq (QQQ) | 7 | 360 | 550 | -27 | 1.00 | 0 | 0 | -1.2 |
| mom_xlk (XLK) | 7 | 2 | 25 | -3 | 0.99 | 0 | 0 | -2.0 |
| mom_smh (SMH) | 7 | -75 | -50 | -4 | 0.36 | 0 | 0 | -4.0 |
| mom_tsla (TSLA) | 7 | -143 | -179 | +5 | 0.90 | 0 | 0 | +4.4 |

Biggest daily gaps:

- mom_shares 2026-12-15: paper -19.80 vs backtest -75.94
- mom_shares 2026-12-07: paper -5.54 vs backtest +18.48
- mom_shares 2026-12-10: paper +210.86 vs backtest +223.80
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
- mom_tsla 2026-12-14: paper -51.29 vs backtest -42.30

## What the fills cost

Every order the shares seats sent since the test started, beside the price that triggered it. **Cost** above zero means the paper fill was worse than that price (bought higher or sold lower); below zero, better. "Price the bot saw" is its own free-feed price at that moment. "Full-market close" is that minute's close on the whole market, which is where the backtest fills: that column is the cost the backtest does not charge, and the backtest's QQQ profit is gone at about 2.4 bp on every buy and sell. Trades the data feed added or removed are not in this table (it has only orders the bot sent), so it is the fill cost alone. ± is two standard errors and needs three trading days. "Sent after" is the time from the close of the bar to the order reaching Alpaca, from Alpaca's own order records.

| Seat | Orders | Cost vs the price the bot saw, bp | Cost vs the full-market close, bp | Same in dollars | Sent after (middle order) | Filled after |
|---|---|---|---|---|---|---|
| mom_shares (SPY) | 24 | +0.5 ± 3.4 | -0.2 ± 2.9 | -$16.08 | 22s | 24s |
| mom_qqq (QQQ) | 12 | +0.6 ± 1.9 | +1.8 ± 1.0 | +$275.82 | 22s | 24s |
| mom_xlk (XLK) | 14 | +0.6 ± 2.4 | +1.7 ± 2.0 | +$19.12 | 25s | 26s |
| mom_smh (SMH) | 14 | -1.1 ± 8.6 | -2.8 ± 9.1 | -$12.13 | 24s | 29s |
| mom_tsla (TSLA) | 14 | -4.2 ± 7.8 | -3.0 ± 6.4 | -$23.89 | 19s | 21s |
| **All seats** | 78 | +0.3 (by dollars) | +1.1 (by dollars) | +$242.85 | 22s | 24s |

| Kind of order | Orders | Cost vs the price the bot saw, bp | Cost vs the full-market close, bp | Same in dollars | Sent after (middle order) | Filled after |
|---|---|---|---|---|---|---|
| entry at a half-hour decision | 39 | -1.4 ± 5.1 | -0.7 ± 5.9 | +$198.76 | 24s | 29s |
| exit at a half-hour decision | 13 | +0.8 ± 1.3 | +0.9 ± 1.6 | -$6.00 | 24s | 26s |
| minute exit (VWAP cross) | 19 | +0.0 ± 1.0 | +0.1 ± 1.4 | -$27.60 | 17s | 19s |
| 15:55 close-out | 7 | n/a | -3.6 ± 3.1 | +$77.69 | 1s | 4s |

Orders on 2026-12-15:

| Time | Seat | Order | Fill | Bot saw | Full-market close | Cost vs bot, bp | Cost vs full market, bp | Sent after |
|---|---|---|---|---|---|---|---|---|
| 11:00:15 | mom_shares | sell 28 SPY, entry at a half-hour decision | 694.3286 | 693.48 | 693.53 | -12.2 | -11.5 | 24s |
| 11:30:15 | mom_shares | buy 28 SPY, exit at a half-hour decision | 695.9400 | 695.55 | 695.59 | +5.6 | +5.0 | 25s |
| 12:00:15 | mom_shares | sell 28 SPY, entry at a half-hour decision | 694.9539 | 694.64 | 694.68 | -4.5 | -3.9 | 24s |
| 13:08:15 | mom_shares | buy 28 SPY, minute exit (VWAP cross) | 695.6236 | 695.95 | 695.92 | -4.7 | -4.3 | 18s |
| 13:30:15 | mom_shares | sell 28 SPY, entry at a half-hour decision | 692.8782 | 692.75 | 692.80 | -1.9 | -1.1 | 25s |
| 14:30:15 | mom_shares | buy 28 SPY, exit at a half-hour decision | 693.6586 | 693.64 | 693.73 | +0.3 | -1.0 | 26s |
| 15:30:15 | mom_shares | sell 28 SPY, entry at a half-hour decision | 692.6204 | 692.25 | 692.25 | -5.4 | -5.4 | 28s |
| 15:55:00 | mom_shares | buy 28 SPY, 15:55 close-out | 690.2661 | n/a | 690.67 | n/a | -5.8 | 2s |

## Decisions on 2026-12-15: bot / backtest

Bot values come from free real-time data at the moment it ran (a late run shows its clock time); backtest values come from full-market minute bars at the scheduled time. Close location is the QQQ entry filter (Studies 71/83). The backtest's value is rebuilt from the same mix of bars the bot uses (IEX for the newest 15 minutes, full market before that), so the two should agree; a **differs** there means the bot's real-time bars arrived late or changed afterwards.

| Time | Symbol | Price | Upper band | Lower band | VWAP | Target | Leverage | Close location |
|---|---|---|---|---|---|---|---|---|
| 10:00 | SPY | 697.69 / 697.69 | 703.43 / 703.43 | 695.16 / 695.16 | 699.79 / 699.84 | +0 / +0 | 4.00 / 4.00 | n/a |
| 10:30 | SPY | 695.45 / 695.48 | 703.20 / 703.20 | 695.39 / 695.39 | 697.98 / 698.02 | +0 / +0 | 4.00 / 4.00 | n/a |
| 11:00 | SPY | 693.48 / 693.53 | 703.82 / 703.82 | 694.77 / 694.77 | 697.39 / 697.28 | -1 / -1 | 4.00 / 4.00 | n/a |
| 11:30 | SPY | 695.55 / 695.59 | 703.90 / 703.90 | 694.70 / 694.70 | 696.93 / 696.92 | +0 / +0 | 4.00 / 4.00 | n/a |
| 12:00 | SPY | 694.64 / 694.68 | 703.75 / 703.75 | 694.84 / 694.84 | 696.57 / 696.58 | -1 / -1 | 4.00 / 4.00 | n/a |
| 12:30 | SPY | 692.96 / 692.96 | 704.74 / 704.74 | 693.86 / 693.86 | 696.31 / 696.23 | -1 / -1 | 4.00 / 4.00 | n/a |
| 13:00 | SPY | 692.42 / 692.36 | 705.69 / 705.69 | 692.91 / 692.91 | 695.92 / 695.87 | -1 / -1 | 4.00 / 4.00 | n/a |
| 13:30 | SPY | 692.75 / 692.80 | 705.72 / 705.72 | 692.89 / 692.89 | 695.62 / 695.61 | -1 / -1 | 4.00 / 4.00 | n/a |
| 14:00 | SPY | 691.69 / 691.63 | 705.50 / 705.50 | 693.10 / 693.10 | 695.34 / 695.00 | -1 / -1 | 4.00 / 4.00 | n/a |
| 14:30 | SPY | 693.64 / 693.73 | 706.13 / 706.13 | 692.47 / 692.47 | 694.76 / 694.75 | +0 / +0 | 4.00 / 4.00 | n/a |
| 15:00 | SPY | 693.21 / 693.22 | 705.63 / 705.63 | 692.97 / 692.97 | 694.64 / 694.64 | +0 / +0 | 4.00 / 4.00 | n/a |
| 15:30 | SPY | 692.25 / 692.25 | 706.24 / 706.24 | 692.37 / 692.37 | 694.50 / 694.51 | -1 / -1 | 4.00 / 4.00 | n/a |
| 10:00 | QQQ | 633.71 / 633.63 | 640.80 / 640.80 | 628.35 / 628.35 | 636.18 / 636.56 | +0 / +0 | 3.38 / 3.38 | 0.39 / 0.39 |
| 10:30 | QQQ | 632.92 / 633.00 | 640.74 / 640.74 | 628.41 / 628.41 | 634.85 / 634.83 | +0 / +0 | 3.38 / 3.38 | 0.44 / 0.44 |
| 11:00 | QQQ | 631.17 / 631.31 | 641.56 / 641.56 | 627.59 / 627.59 | 634.37 / 634.30 | +0 / +0 | 3.38 / 3.38 | 0.51 / 0.51 |
| 11:30 | QQQ | 634.77 / 634.59 | 641.57 / 641.57 | 627.58 / 627.58 | 634.29 / 634.29 | +0 / +0 | 3.38 / 3.38 | 0.56 / 0.56 |
| 12:00 | QQQ | 633.98 / 634.17 | 641.03 / 641.03 | 628.12 / 628.12 | 634.25 / 634.26 | +0 / +0 | 3.38 / 3.38 | 0.47 / 0.47 |
| 12:30 | QQQ | 632.63 / 632.67 | 641.47 / 641.47 | 627.68 / 627.68 | 634.17 / 634.19 | +0 / +0 | 3.38 / 3.38 | 0.47 / 0.47 |
| 13:00 | QQQ | 632.07 / 632.04 | 642.85 / 642.85 | 626.32 / 626.32 | 634.08 / 634.04 | +0 / +0 | 3.38 / 3.38 | 0.45 / 0.45 |
| 13:30 | QQQ | 632.03 / 632.20 | 642.87 / 642.87 | 626.30 / 626.30 | 634.02 / 634.00 | +0 / +0 | 3.38 / 3.38 | 0.53 / 0.53 |
| 14:00 | QQQ | 630.10 / 630.27 | 642.95 / 642.95 | 626.22 / 626.22 | 633.75 / 633.71 | +0 / +0 | 3.38 / 3.38 | 0.38 / 0.38 |
| 14:30 | QQQ | 632.70 / 632.82 | 642.90 / 642.90 | 626.27 / 626.27 | 633.43 / 633.42 | +0 / +0 | 3.38 / 3.38 | 0.59 / 0.59 |
| 15:00 | QQQ | 631.75 / 631.83 | 643.31 / 643.31 | 625.86 / 625.86 | 633.35 / 633.28 | +0 / +0 | 3.38 / 3.38 | 0.40 / 0.40 |
| 15:30 | QQQ | 630.87 / 630.88 | 643.57 / 643.57 | 625.60 / 625.60 | 633.21 / 633.18 | +0 / +0 | 3.38 / 3.38 | 0.51 / 0.51 |
| 10:00 | XLK | 153.33 / 153.28 | 155.44 / 155.44 | 152.12 / 152.12 | 154.08 / 154.13 | +0 / +0 | 2.59 / 2.59 | n/a |
| 10:30 | XLK | 153.23 / 153.25 | 155.46 / 155.46 | 152.09 / 152.09 | 153.75 / 153.75 | +0 / +0 | 2.59 / 2.59 | n/a |
| 11:00 | XLK | 152.86 / 152.87 | 155.73 / 155.73 | 151.83 / 151.83 | 153.61 / 153.62 | +0 / +0 | 2.59 / 2.59 | n/a |
| 11:30 | XLK | 153.96 / 153.92 | 155.75 / 155.75 | 151.81 / 151.81 | 153.63 / 153.64 | +0 / +0 | 2.59 / 2.59 | n/a |
| 12:00 | XLK | 153.84 / 153.90 | 155.57 / 155.57 | 151.99 / 151.99 | 153.67 / 153.68 | +0 / +0 | 2.59 / 2.59 | n/a |
| 12:30 | XLK | 153.56 / 153.55 | 155.68 / 155.68 | 151.88 / 151.88 | 153.67 / 153.68 | +0 / +0 | 2.59 / 2.59 | n/a |
| 13:00 | XLK | 153.38 / 153.38 | 156.06 / 156.06 | 151.50 / 151.50 | 153.65 / 153.65 | +0 / +0 | 2.59 / 2.59 | n/a |
| 13:30 | XLK | 153.54 / 153.58 | 156.02 / 156.02 | 151.54 / 151.54 | 153.67 / 153.67 | +0 / +0 | 2.59 / 2.59 | n/a |
| 14:00 | XLK | 152.89 / 152.90 | 156.04 / 156.04 | 151.53 / 151.53 | 153.61 / 153.63 | +0 / +0 | 2.59 / 2.59 | n/a |
| 14:30 | XLK | 153.59 / 153.63 | 156.02 / 156.02 | 151.54 / 151.54 | 153.61 / 153.61 | +0 / +0 | 2.59 / 2.59 | n/a |
| 15:00 | XLK | 153.34 / 153.38 | 156.17 / 156.17 | 151.40 / 151.40 | 153.61 / 153.61 | +0 / +0 | 2.59 / 2.59 | n/a |
| 15:30 | XLK | 153.15 / 153.15 | 156.19 / 156.19 | 151.37 / 151.37 | 153.60 / 153.60 | +0 / +0 | 2.59 / 2.59 | n/a |
| 10:00 | SMH | 415.75 / 415.65 | 421.88 / 421.88 | 409.94 / 409.94 | 419.28 / 419.06 | +0 / +0 | 1.51 / 1.51 | n/a |
| 10:30 | SMH | 414.75 / 414.82 | 422.65 / 422.65 | 409.18 / 409.18 | 417.37 / 417.21 | +0 / +0 | 1.51 / 1.51 | n/a |
| 11:00 | SMH | 413.38 / 413.37 | 423.51 / 423.51 | 408.32 / 408.32 | 416.49 / 416.45 | +0 / +0 | 1.51 / 1.51 | n/a |
| 11:30 | SMH | 416.50 / 416.46 | 423.64 / 423.64 | 408.19 / 408.19 | 416.44 / 416.46 | +0 / +0 | 1.51 / 1.51 | n/a |
| 12:00 | SMH | 417.12 / 417.28 | 423.08 / 423.08 | 408.74 / 408.74 | 416.46 / 416.46 | +0 / +0 | 1.51 / 1.51 | n/a |
| 12:30 | SMH | 415.90 / 415.84 | 422.87 / 422.87 | 408.95 / 408.95 | 416.48 / 416.48 | +0 / +0 | 1.51 / 1.51 | n/a |
| 13:00 | SMH | 415.57 / 415.62 | 423.82 / 423.82 | 408.01 / 408.01 | 416.39 / 416.39 | +0 / +0 | 1.51 / 1.51 | n/a |
| 13:30 | SMH | 415.85 / 416.15 | 423.53 / 423.53 | 408.30 / 408.30 | 416.51 / 416.51 | +0 / +0 | 1.51 / 1.51 | n/a |
| 14:00 | SMH | 413.62 / 413.86 | 423.48 / 423.48 | 408.34 / 408.34 | 416.43 / 416.39 | +0 / +0 | 1.51 / 1.51 | n/a |
| 14:30 | SMH | 416.02 / 416.18 | 423.28 / 423.28 | 408.55 / 408.55 | 416.37 / 416.36 | +0 / +0 | 1.51 / 1.51 | n/a |
| 15:00 | SMH | 414.71 / 414.85 | 424.08 / 424.08 | 407.75 / 407.75 | 416.33 / 416.32 | +0 / +0 | 1.51 / 1.51 | n/a |
| 15:30 | SMH | 413.99 / 414.09 | 423.55 / 423.55 | 408.28 / 408.28 | 416.28 / 416.24 | +0 / +0 | 1.51 / 1.51 | n/a |
| 10:00 | TSLA | 375.25 / 375.30 | 380.63 / 380.63 | 357.80 / 357.80 | 375.79 / 375.85 | +0 / +0 | 1.54 / 1.54 | n/a |
| 10:30 | TSLA | 370.42 / 370.42 | 380.60 / 380.60 | 357.83 / 357.83 | 375.01 / 374.99 | +0 / +0 | 1.54 / 1.54 | n/a |
| 11:00 | TSLA | 367.45 / 367.39 | 380.33 / 380.33 | 358.09 / 358.09 | 374.35 / 374.08 | +0 / +0 | 1.54 / 1.54 | n/a |
| 11:30 | TSLA | 369.42 / 369.22 | 380.61 / 380.61 | 357.82 / 357.82 | 373.56 / 373.50 | +0 / +0 | 1.54 / 1.54 | n/a |
| 12:00 | TSLA | 369.21 / 369.44 | 380.66 / 380.66 | 357.77 / 357.77 | 373.06 / 373.15 | +0 / +0 | 1.54 / 1.54 | n/a |
| 12:30 | TSLA | 369.35 / 369.35 | 379.92 / 379.92 | 358.48 / 358.48 | 373.01 / 372.96 | +0 / +0 | 1.54 / 1.54 | n/a |
| 13:00 | TSLA | 368.48 / 368.70 | 379.61 / 379.61 | 358.79 / 358.79 | 372.80 / 372.80 | +0 / +0 | 1.54 / 1.54 | n/a |
| 13:30 | TSLA | 366.49 / 366.52 | 380.22 / 380.22 | 358.20 / 358.20 | 372.56 / 372.52 | +0 / +0 | 1.54 / 1.54 | n/a |
| 14:00 | TSLA | 366.13 / 366.09 | 380.57 / 380.57 | 357.86 / 357.86 | 372.25 / 372.23 | +0 / +0 | 1.54 / 1.54 | n/a |
| 14:30 | TSLA | 367.22 / 367.34 | 381.11 / 381.11 | 357.34 / 357.34 | 372.03 / 372.00 | +0 / +0 | 1.54 / 1.54 | n/a |
| 15:00 | TSLA | 367.30 / 367.30 | 381.11 / 381.11 | 357.34 / 357.34 | 371.86 / 371.84 | +0 / +0 | 1.54 / 1.54 | n/a |
| 15:30 | TSLA | 367.25 / 367.24 | 381.30 / 381.30 | 357.16 / 357.16 | 371.59 / 371.66 | +0 / +0 | 1.54 / 1.54 | n/a |

## Options seats: paper fills vs real quotes

Real prices are the bid and ask at the decision minute (Databento); the bot's order goes in about 15 seconds later. Entry gap above zero means the paper account paid more than the real ask; exit gap below zero means it received less than the real bid. Gaps near zero mean paper fills are believable.

| Seat | Days | Trades bot / backtest | Avg r bot / backtest | Entry price vs real ask | Exit price vs real bid |
|---|---|---|---|---|---|
| mom_qqq_long_0dte (QQQ) | 6 | 4 / 3 | -0.072 / -0.001 | -0.3% | -3.4% |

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
