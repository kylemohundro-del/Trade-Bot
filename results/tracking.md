# Paper vs backtest tracking

The paper test started 2026-12-07: day 4 of 40. The tables count from that day; the warm-up days before it are at the bottom.

Each row re-runs the backtest on the days the bot ran. Good tracking: correlation near 1, small gap per day, no missed days.

Dollar figures are daily returns times the seat's capital on that day. The last column is the whole gap per dollar bought or sold (1 bp = 0.01%): above zero means paper did better than the backtest. It mixes two things: what fills cost, and trades the free data feed added, removed or moved. The fill-cost table below shows the first one alone. The backtest's profit is gone if real fills run about 2.4 bp worse on every buy and sell for QQQ, about 5 bp for TSLA (cost stress tables in results/basket_summary.md and basket_megacaps_summary.md).

| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |
|---|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 4 | 172 | 216 | -11 | 1.00 | 0 | 1 | -3.5 |
| mom_qqq (QQQ) | 4 | 830 | 932 | -26 | 1.00 | 0 | 0 | -1.4 |
| mom_xlk (XLK) | 4 | 68 | 77 | -2 | 1.00 | 0 | 0 | -2.0 |
| mom_smh (SMH) | 4 | -22 | -23 | +0 | 0.39 | 0 | 0 | +0.4 |
| mom_tsla (TSLA) | 4 | -92 | -137 | +11 | 0.93 | 0 | 0 | +10.0 |

Biggest daily gaps:

- mom_shares 2026-12-07: paper -5.54 vs backtest +18.48
- mom_shares 2026-12-10: paper +210.86 vs backtest +223.80
- mom_shares 2026-12-09: paper -33.22 vs backtest -26.53
- mom_qqq 2026-12-10: paper +1,008.80 vs backtest +1,147.66
- mom_qqq 2026-12-09: paper -179.30 vs backtest -215.95
- mom_xlk 2026-12-10: paper +85.84 vs backtest +95.98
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
| mom_shares (SPY) | 8 | +1.3 ± 3.6 | +1.5 ± 3.8 | +$18.76 | 22s | 24s |
| mom_qqq (QQQ) | 6 | -0.9 | +2.4 | +$177.35 | 22s | 23s |
| mom_xlk (XLK) | 6 | -1.3 | +0.0 | +$0.04 | 24s | 26s |
| mom_smh (SMH) | 8 | -5.1 ± 12.8 | -7.7 ± 11.7 | -$23.00 | 19s | 25s |
| mom_tsla (TSLA) | 8 | -9.4 ± 6.8 | -6.7 ± 7.0 | -$31.60 | 19s | 21s |
| **All seats** | 36 | -1.2 (by dollars) | +1.4 (by dollars) | +$141.56 | 21s | 23s |

| Kind of order | Orders | Cost vs the price the bot saw, bp | Cost vs the full-market close, bp | Same in dollars | Sent after (middle order) | Filled after |
|---|---|---|---|---|---|---|
| entry at a half-hour decision | 18 | -5.8 ± 3.8 | -5.6 ± 4.1 | -$12.85 | 22s | 26s |
| exit at a half-hour decision | 5 | -0.9 ± 0.9 | +1.5 ± 2.5 | +$24.62 | 23s | 24s |
| minute exit (VWAP cross) | 8 | +0.8 ± 0.5 | +1.7 ± 2.8 | +$23.76 | 16s | 17s |
| 15:55 close-out | 5 | n/a | -1.9 | +$106.04 | 1s | 4s |

Orders on 2026-12-10:

| Time | Seat | Order | Fill | Bot saw | Full-market close | Cost vs bot, bp | Cost vs full market, bp | Sent after |
|---|---|---|---|---|---|---|---|---|
| 10:00:15 | mom_tsla | buy 15 TSLA, entry at a half-hour decision | 358.8780 | 359.90 | 359.90 | -28.4 | -28.4 | 24s |
| 10:07:15 | mom_tsla | sell 15 TSLA, minute exit (VWAP cross) | 356.4533 | 356.45 | 356.69 | -0.1 | +6.5 | 17s |
| 10:30:15 | mom_shares | sell 22 SPY, entry at a half-hour decision | 713.9245 | 714.58 | 714.57 | +9.2 | +9.0 | 22s |
| 11:00:15 | mom_qqq | sell 194 QQQ, entry at a half-hour decision | 641.4900 | 641.15 | 641.11 | -5.3 | -5.9 | 22s |
| 11:00:15 | mom_xlk | sell 49 XLK, entry at a half-hour decision | 157.1900 | 157.13 | 157.13 | -3.8 | -3.8 | 24s |
| 11:30:15 | mom_qqq | buy 194 QQQ, exit at a half-hour decision | 642.3100 | 642.47 | 642.20 | -2.5 | +1.7 | 23s |
| 11:30:15 | mom_xlk | buy 49 XLK, exit at a half-hour decision | 157.5100 | 157.52 | 157.44 | -0.6 | +4.4 | 24s |
| 12:00:15 | mom_qqq | sell 194 QQQ, entry at a half-hour decision | 639.9200 | 640.11 | 640.37 | +3.0 | +7.0 | 22s |
| 12:00:15 | mom_xlk | sell 45 XLK, entry at a half-hour decision | 156.8059 | 156.79 | 156.82 | -1.0 | +0.9 | n/a |
| 13:30:15 | mom_smh | sell 5 SMH, entry at a half-hour decision | 416.9982 | 416.93 | 416.93 | -1.6 | -1.6 | n/a |
| 15:55:00 | mom_qqq | buy 194 QQQ, 15:55 close-out | 633.9000 | n/a | 633.36 | n/a | +8.5 | 12s |
| 15:55:00 | mom_shares | buy 22 SPY, 15:55 close-out | 704.3400 | n/a | 704.08 | n/a | +3.7 | 1s |
| 15:55:00 | mom_smh | buy 5 SMH, 15:55 close-out | 415.2120 | n/a | 416.13 | n/a | -22.1 | n/a |
| 15:55:00 | mom_xlk | buy 45 XLK, 15:55 close-out | 154.5500 | n/a | 154.56 | n/a | -0.6 | n/a |

## Decisions on 2026-12-10: bot / backtest

Bot values come from free real-time data at the moment it ran (a late run shows its clock time); backtest values come from full-market minute bars at the scheduled time. Close location is the QQQ entry filter (Studies 71/83). The backtest's value is rebuilt from the same mix of bars the bot uses (IEX for the newest 15 minutes, full market before that), so the two should agree; a **differs** there means the bot's real-time bars arrived late or changed afterwards.

| Time | Symbol | Price | Upper band | Lower band | VWAP | Target | Leverage | Close location |
|---|---|---|---|---|---|---|---|---|
| 10:00 | SPY | 721.89 / 722.03 | 727.13 / 727.13 | 715.49 / 715.49 | 722.46 / 722.43 | +0 / +0 | 3.20 / 3.20 | n/a |
| 10:30 | SPY | 714.58 / 714.57 | 726.98 / 726.98 | 715.64 / 715.64 | 720.42 / 720.03 | -1 / -1 | 3.20 / 3.20 | n/a |
| 11:00 | SPY | 711.64 / 711.63 | 727.54 / 727.54 | 715.08 / 715.08 | 718.51 / 718.43 | -1 / -1 | 3.20 / 3.20 | n/a |
| 11:30 | SPY | 711.91 / 711.85 | 727.67 / 727.67 | 714.95 / 714.95 | 717.40 / 717.32 | -1 / -1 | 3.20 / 3.20 | n/a |
| 12:00 | SPY | 710.72 / 710.66 | 727.74 / 727.74 | 714.89 / 714.89 | 715.91 / 715.61 | -1 / -1 | 3.20 / 3.20 | n/a |
| 12:30 | SPY | 709.20 / 709.21 | 728.65 / 728.65 | 713.98 / 713.98 | 715.20 / 715.05 | -1 / -1 | 3.20 / 3.20 | n/a |
| 13:00 | SPY | 707.35 / 707.34 | 729.74 / 729.74 | 712.91 / 712.91 | 714.55 / 714.53 | -1 / -1 | 3.20 / 3.20 | n/a |
| 13:30 | SPY | 705.87 / 705.79 | 729.74 / 729.74 | 712.90 / 712.90 | 713.80 / 713.79 | -1 / -1 | 3.20 / 3.20 | n/a |
| 14:00 | SPY | 706.37 / 706.25 | 729.81 / 729.81 | 712.84 / 712.84 | 713.02 / 713.07 | -1 / -1 | 3.20 / 3.20 | n/a |
| 14:30 | SPY | 706.69 / 706.69 | 730.77 / 730.77 | 711.88 / 711.88 | 712.63 / 712.56 | -1 / -1 | 3.20 / 3.20 | n/a |
| 15:00 | SPY | 705.38 / 705.38 | 730.50 / 730.50 | 712.16 / 712.16 | 712.18 / 712.07 | -1 / -1 | 3.20 / 3.20 | n/a |
| 15:30 | SPY | 704.65 / 704.65 | 731.24 / 731.24 | 711.42 / 711.42 | 711.44 / 711.39 | -1 / -1 | 3.20 / 3.20 | n/a |
| 10:00 | QQQ | 653.93 / 655.00 | 657.02 / 657.02 | 643.57 / 643.57 | 654.02 / 654.11 | +0 / +0 | 2.10 / 2.10 | 0.50 / 0.50 |
| 10:30 | QQQ | 644.85 / 644.78 | 657.54 / 657.54 | 643.05 / 643.05 | 651.24 / 651.43 | +0 / +0 | 2.10 / 2.10 | 0.40 / 0.40 |
| 11:00 | QQQ | 641.15 / 641.11 | 658.68 / 658.68 | 641.92 / 641.92 | 649.63 / 649.72 | -1 / -1 | 2.10 / 2.10 | 0.45 / 0.45 |
| 11:30 | QQQ | 642.47 / 642.20 | 658.69 / 658.69 | 641.91 / 641.91 | 648.58 / 648.53 | +0 / +0 | 2.10 / 2.10 | 0.47 / 0.47 |
| 12:00 | QQQ | 640.11 / 640.37 | 658.88 / 658.88 | 641.72 / 641.72 | 647.63 / 647.49 | -1 / -1 | 2.10 / 2.10 | 0.48 / 0.48 |
| 12:30 | QQQ | 639.47 / 639.44 | 659.13 / 659.13 | 641.48 / 641.48 | 647.01 / 647.06 | -1 / -1 | 2.10 / 2.10 | 0.50 / 0.50 |
| 13:00 | QQQ | 637.24 / 637.29 | 660.67 / 660.67 | 639.95 / 639.95 | 646.35 / 646.48 | -1 / -1 | 2.10 / 2.10 | 0.35 / 0.35 |
| 13:30 | QQQ | 634.94 / 634.93 | 660.67 / 660.67 | 639.95 / 639.95 | 645.45 / 645.49 | -1 / -1 | 2.10 / 2.10 | 0.54 / 0.54 |
| 14:00 | QQQ | 635.42 / 635.14 | 661.10 / 661.10 | 639.53 / 639.53 | 644.38 / 644.48 | -1 / -1 | 2.10 / 2.10 | 0.49 / 0.49 |
| 14:30 | QQQ | 635.76 / 635.72 | 661.33 / 661.33 | 639.30 / 639.30 | 643.74 / 643.76 | -1 / -1 | 2.10 / 2.10 | 0.50 / 0.50 |
| 15:00 | QQQ | 634.66 / 634.58 | 662.06 / 662.06 | 638.58 / 638.58 | 643.24 / 643.30 | -1 / -1 | 2.10 / 2.10 | 0.56 / 0.56 |
| 15:30 | QQQ | 634.21 / 634.38 | 662.53 / 662.53 | 638.11 / 638.11 | 642.79 / 642.81 | -1 / -1 | 2.10 / 2.10 | 0.37 / 0.37 |
| 10:00 | XLK | 161.31 / 161.35 | 161.71 / 161.71 | 157.87 / 157.87 | 161.08 / 161.10 | +0 / +0 | 1.58 / 1.58 | n/a |
| 10:30 | XLK | 158.39 / 158.30 | 161.99 / 161.99 | 157.59 / 157.59 | 160.20 / 160.29 | +0 / +0 | 1.58 / 1.58 | n/a |
| 11:00 | XLK | 157.13 / 157.13 | 162.39 / 162.39 | 157.20 / 157.20 | 159.85 / 159.83 | -1 / -1 | 1.58 / 1.58 | n/a |
| 11:30 | XLK | 157.52 / 157.44 | 162.44 / 162.44 | 157.15 / 157.15 | 159.47 / 159.49 | +0 / +0 | 1.58 / 1.58 | n/a |
| 12:00 | XLK | 156.79 / 156.82 | 162.50 / 162.50 | 157.09 / 157.09 | 159.16 / 159.16 | -1 / -1 | 1.58 / 1.58 | n/a |
| 12:30 | XLK | 156.60 / 156.59 | 162.56 / 162.56 | 157.03 / 157.03 | 158.97 / 158.97 | -1 / -1 | 1.58 / 1.58 | n/a |
| 13:00 | XLK | 155.91 / 155.93 | 162.95 / 162.95 | 156.64 / 156.64 | 158.53 / 158.63 | -1 / -1 | 1.58 / 1.58 | n/a |
| 13:30 | XLK | 155.22 / 155.20 | 162.91 / 162.91 | 156.68 / 156.68 | 158.14 / 158.14 | -1 / -1 | 1.58 / 1.58 | n/a |
| 14:00 | XLK | 155.23 / 155.20 | 163.00 / 163.00 | 156.59 / 156.59 | 157.85 / 157.84 | -1 / -1 | 1.58 / 1.58 | n/a |
| 14:30 | XLK | 155.32 / 155.36 | 163.06 / 163.06 | 156.54 / 156.54 | 157.71 / 157.68 | -1 / -1 | 1.58 / 1.58 | n/a |
| 15:00 | XLK | 155.18 / 155.17 | 163.31 / 163.31 | 156.29 / 156.29 | 157.51 / 157.53 | -1 / -1 | 1.58 / 1.58 | n/a |
| 15:30 | XLK | 155.06 / 155.06 | 163.37 / 163.37 | 156.23 / 156.23 | 157.35 / 157.36 | -1 / -1 | 1.58 / 1.58 | n/a |
| 10:00 | SMH | 436.46 / 436.15 | 440.49 / 440.49 | 423.62 / 423.62 | 434.77 / 435.01 | +0 / +0 | 0.95 / 0.95 | n/a |
| 10:30 | SMH | 425.89 / 425.07 | 442.13 / 442.13 | 422.01 / 422.01 | 432.62 / 432.49 | +0 / +0 | 0.95 / 0.95 | n/a |
| 11:00 | SMH | 421.27 / 420.98 | 443.48 / 443.48 | 420.69 / 420.69 | 430.97 / 430.68 | +0 / +0 | 0.95 / 0.95 | n/a |
| 11:30 | SMH | 423.52 / 423.27 | 443.70 / 443.70 | 420.46 / 420.46 | 429.15 / 429.04 | +0 / +0 | 0.95 / 0.95 | n/a |
| 12:00 | SMH | 421.31 / 421.40 | 443.89 / 443.89 | 420.28 / 420.28 | 427.85 / 428.10 | +0 / +0 | 0.95 / 0.95 | n/a |
| 12:30 | SMH | 421.48 / 421.46 | 443.65 / 443.65 | 420.51 / 420.51 | 427.73 / 427.69 | +0 / +0 | 0.95 / 0.95 | n/a |
| 13:00 | SMH | 419.60 / 419.46 | 444.62 / 444.62 | 419.57 / 419.57 | 427.35 / 427.23 | +0 / -1 **differs** | 0.95 / 0.95 | n/a |
| 13:30 | SMH | 416.93 / 416.93 | 444.19 / 444.19 | 419.98 / 419.98 | 425.47 / 426.02 | -1 / -1 | 0.95 / 0.95 | n/a |
| 14:00 | SMH | 417.14 / 417.14 | 444.41 / 444.41 | 419.77 / 419.77 | 424.78 / 424.76 | -1 / -1 | 0.95 / 0.95 | n/a |
| 14:30 | SMH | 418.20 / 418.25 | 444.54 / 444.54 | 419.64 / 419.64 | 424.04 / 424.07 | -1 / -1 | 0.95 / 0.95 | n/a |
| 15:00 | SMH | 417.59 / 417.62 | 445.81 / 445.81 | 418.40 / 418.40 | 423.74 / 423.71 | -1 / -1 | 0.95 / 0.95 | n/a |
| 15:30 | SMH | 418.24 / 418.25 | 445.47 / 445.47 | 418.73 / 418.73 | 423.23 / 423.17 | -1 / -1 | 0.95 / 0.95 | n/a |
| 10:00 | TSLA | 359.90 / 359.90 | 353.86 / 353.86 | 344.51 / 344.51 | 356.12 / 356.22 | +1 / +1 | 1.12 / 1.12 | n/a |
| 10:30 | TSLA | 354.69 / 354.59 | 355.00 / 355.00 | 343.38 / 343.38 | 356.25 / 356.25 | +0 / +0 | 1.12 / 1.12 | n/a |
| 11:00 | TSLA | 351.32 / 351.39 | 354.84 / 354.84 | 343.54 / 343.54 | 355.74 / 355.71 | +0 / +0 | 1.12 / 1.12 | n/a |
| 11:30 | TSLA | 352.37 / 352.17 | 355.37 / 355.37 | 343.01 / 343.01 | 355.30 / 355.35 | +0 / +0 | 1.12 / 1.12 | n/a |
| 12:00 | TSLA | 351.18 / 351.25 | 356.11 / 356.11 | 342.27 / 342.27 | 354.88 / 354.94 | +0 / +0 | 1.12 / 1.12 | n/a |
| 12:30 | TSLA | 350.44 / 350.39 | 355.50 / 355.50 | 342.88 / 342.88 | 354.57 / 354.65 | +0 / +0 | 1.12 / 1.12 | n/a |
| 13:00 | TSLA | 349.85 / 349.94 | 355.26 / 355.26 | 343.12 / 343.12 | 354.41 / 354.40 | +0 / +0 | 1.12 / 1.12 | n/a |
| 13:30 | TSLA | 347.95 / 347.92 | 355.66 / 355.66 | 342.72 / 342.72 | 354.11 / 354.08 | +0 / +0 | 1.12 / 1.12 | n/a |
| 14:00 | TSLA | 346.88 / 346.88 | 355.48 / 355.48 | 342.90 / 342.90 | 353.52 / 353.54 | +0 / +0 | 1.12 / 1.12 | n/a |
| 14:30 | TSLA | 346.87 / 346.87 | 356.35 / 356.35 | 342.03 / 342.03 | 353.18 / 353.15 | +0 / +0 | 1.12 / 1.12 | n/a |
| 15:00 | TSLA | 346.23 / 346.22 | 356.31 / 356.31 | 342.07 / 342.07 | 352.87 / 352.84 | +0 / +0 | 1.12 / 1.12 | n/a |
| 15:30 | TSLA | 346.03 / 346.12 | 356.98 / 356.98 | 341.40 / 341.40 | 352.52 / 352.52 | +0 / +0 | 1.12 / 1.12 | n/a |

## Options seats: paper fills vs real quotes

Real prices are the bid and ask at the decision minute (Databento); the bot's order goes in about 15 seconds later. Entry gap above zero means the paper account paid more than the real ask; exit gap below zero means it received less than the real bid. Gaps near zero mean paper fills are believable.

| Seat | Days | Trades bot / backtest | Avg r bot / backtest | Entry price vs real ask | Exit price vs real bid |
|---|---|---|---|---|---|
| mom_qqq_long_0dte (QQQ) | 3 | 1 / 1 | -0.132 / -0.192 | -0.5% | -0.6% |

| Time | Contract | Entry: bot / real ask | Exit: bot / real bid | r: bot / backtest | Note |
|---|---|---|---|---|---|
| 2026-12-09 10:00 | QQQ261209C00653000 | 3.95 / 3.97 | 3.43 / 3.45 | -0.13 / -0.19 |  |

## Before the test started (warm-up days, not counted)

The days the bot ran before 2026-12-07, at the old sizes and rules.

| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |
|---|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 2 | -241 | -282 | +20 | n/a | 0 | 0 | +1.6 |
| mom_qqq (QQQ) | 2 | 26 | 25 | +1 | n/a | 0 | 0 | +0.1 |
| mom_xlk (XLK) | 2 | -12 | 5 | -8 | n/a | 0 | 0 | -1.9 |
| mom_smh (SMH) | 2 | 45 | 48 | -2 | n/a | 0 | 1 | -0.7 |
