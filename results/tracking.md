# Paper vs backtest tracking

The paper test started 2026-12-07: day 6 of 40. The tables count from that day; the warm-up days before it are at the bottom.

Each row re-runs the backtest on the days the bot ran. Good tracking: correlation near 1, small gap per day, no missed days.

Dollar figures are daily returns times the seat's capital on that day. The last column is the whole gap per dollar bought or sold (1 bp = 0.01%): above zero means paper did better than the backtest. It mixes two things: what fills cost, and trades the free data feed added, removed or moved. The fill-cost table below shows the first one alone. The backtest's profit is gone if real fills run about 2.4 bp worse on every buy and sell for QQQ, about 5 bp for TSLA (cost stress tables in results/basket_summary.md and basket_megacaps_summary.md).

| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |
|---|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 6 | 114 | 153 | -6 | 0.99 | 0 | 2 | -1.5 |
| mom_qqq (QQQ) | 6 | 360 | 550 | -32 | 1.00 | 0 | 0 | -1.2 |
| mom_xlk (XLK) | 6 | 2 | 25 | -4 | 0.99 | 0 | 0 | -2.0 |
| mom_smh (SMH) | 6 | -75 | -50 | -4 | 0.34 | 0 | 0 | -4.0 |
| mom_tsla (TSLA) | 6 | -143 | -179 | +6 | 0.87 | 0 | 0 | +4.4 |

Biggest daily gaps:

- mom_shares 2026-12-07: paper -5.54 vs backtest +18.48
- mom_shares 2026-12-10: paper +210.86 vs backtest +223.80
- mom_shares 2026-12-14: paper -55.35 vs backtest -65.37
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
| mom_shares (SPY) | 16 | +2.3 ± 2.5 | +1.5 ± 1.7 | +$38.45 | 22s | 24s |
| mom_qqq (QQQ) | 12 | +0.6 ± 1.9 | +1.8 ± 1.0 | +$275.82 | 22s | 24s |
| mom_xlk (XLK) | 14 | +0.6 ± 2.4 | +1.7 ± 2.0 | +$19.12 | 25s | 26s |
| mom_smh (SMH) | 14 | -1.1 ± 8.6 | -2.8 ± 9.1 | -$12.13 | 24s | 29s |
| mom_tsla (TSLA) | 14 | -4.2 ± 7.8 | -3.0 ± 6.4 | -$23.89 | 19s | 21s |
| **All seats** | 70 | +0.6 (by dollars) | +1.4 (by dollars) | +$297.38 | 22s | 24s |

| Kind of order | Orders | Cost vs the price the bot saw, bp | Cost vs the full-market close, bp | Same in dollars | Sent after (middle order) | Filled after |
|---|---|---|---|---|---|---|
| entry at a half-hour decision | 35 | -0.9 ± 5.6 | -0.2 ± 6.4 | +$241.35 | 22s | 29s |
| exit at a half-hour decision | 11 | +0.4 ± 1.4 | +0.7 ± 1.8 | -$13.80 | 23s | 26s |
| minute exit (VWAP cross) | 18 | +0.3 ± 0.8 | +0.3 ± 1.4 | -$19.16 | 16s | 18s |
| 15:55 close-out | 6 | n/a | -3.3 ± 3.5 | +$89.00 | 1s | 4s |

Orders on 2026-12-14:

| Time | Seat | Order | Fill | Bot saw | Full-market close | Cost vs bot, bp | Cost vs full market, bp | Sent after |
|---|---|---|---|---|---|---|---|---|
| 10:00:15 | mom_qqq | buy 222 QQQ, entry at a half-hour decision | 647.1729 | 647.01 | 647.00 | +2.5 | +2.7 | 27s |
| 10:00:15 | mom_xlk | buy 57 XLK, entry at a half-hour decision | 157.9800 | 158.04 | 157.99 | -3.8 | -0.6 | 44s |
| 10:01:15 | mom_xlk | sell 57 XLK, minute exit (VWAP cross) | 158.0200 | 157.97 | 158.06 | -3.2 | +2.5 | 20s |
| 10:14:15 | mom_qqq | sell 222 QQQ, minute exit (VWAP cross) | 647.1100 | 647.11 | 647.03 | -0.0 | -1.2 | 16s |
| 10:30:15 | mom_shares | buy 24 SPY, entry at a half-hour decision | 710.3896 | 710.13 | 710.16 | +3.7 | +3.2 | 21s |
| 10:30:15 | mom_smh | buy 12 SMH, entry at a half-hour decision | 432.7500 | 432.47 | 432.37 | +6.5 | +8.8 | 34s |
| 10:30:15 | mom_xlk | buy 57 XLK, entry at a half-hour decision | 158.5193 | 158.54 | 158.46 | -1.3 | +3.7 | 31s |
| 10:34:15 | mom_shares | sell 24 SPY, minute exit (VWAP cross) | 709.5171 | 709.55 | 709.47 | +0.5 | -0.7 | 17s |
| 10:34:15 | mom_smh | sell 12 SMH, minute exit (VWAP cross) | 431.1900 | 431.11 | 431.09 | -1.9 | -2.2 | 24s |
| 10:34:15 | mom_xlk | sell 57 XLK, minute exit (VWAP cross) | 158.0563 | 158.17 | 158.02 | +7.2 | -2.3 | 19s |
| 12:30:15 | mom_qqq | sell 222 QQQ, entry at a half-hour decision | 634.6891 | 635.26 | 635.19 | +9.0 | +7.9 | 25s |
| 12:30:15 | mom_shares | sell 24 SPY, entry at a half-hour decision | 699.4500 | 699.98 | 699.93 | +7.6 | +6.9 | 22s |
| 12:30:15 | mom_smh | sell 12 SMH, entry at a half-hour decision | 418.8900 | 418.82 | 419.27 | -1.7 | +9.1 | 41s |
| 12:30:15 | mom_xlk | sell 57 XLK, entry at a half-hour decision | 154.3488 | 154.44 | 154.51 | +5.9 | +10.4 | 33s |
| 13:00:15 | mom_qqq | buy 222 QQQ, exit at a half-hour decision | 635.8249 | 636.02 | 636.04 | -3.1 | -3.4 | 21s |
| 13:00:15 | mom_smh | buy 12 SMH, exit at a half-hour decision | 419.9100 | 419.69 | 420.02 | +5.2 | -2.7 | 28s |
| 13:00:15 | mom_xlk | buy 57 XLK, exit at a half-hour decision | 154.5000 | 154.54 | 154.56 | -2.6 | -3.9 | 25s |
| 13:30:15 | mom_shares | buy 24 SPY, exit at a half-hour decision | 702.3700 | 701.89 | 701.93 | +6.8 | +6.3 | 21s |
| 14:00:15 | mom_tsla | buy 17 TSLA, entry at a half-hour decision | 365.9100 | 365.78 | 365.80 | +3.6 | +3.0 | 20s |
| 14:12:15 | mom_tsla | sell 17 TSLA, minute exit (VWAP cross) | 364.9700 | 364.81 | 364.79 | -4.4 | -4.9 | 16s |
| 14:30:15 | mom_tsla | buy 17 TSLA, entry at a half-hour decision | 364.8500 | 364.90 | 364.95 | -1.4 | -2.7 | 21s |
| 14:31:15 | mom_tsla | sell 17 TSLA, minute exit (VWAP cross) | 364.6500 | 364.69 | 364.75 | +1.1 | +2.6 | 16s |
| 15:00:15 | mom_tsla | buy 17 TSLA, entry at a half-hour decision | 366.5900 | 366.34 | 366.21 | +6.8 | +10.4 | 22s |
| 15:11:15 | mom_tsla | sell 17 TSLA, minute exit (VWAP cross) | 364.7129 | 364.88 | 364.86 | +4.6 | +4.0 | 16s |
| 15:30:15 | mom_shares | sell 24 SPY, entry at a half-hour decision | 700.5662 | 700.67 | 700.77 | +1.5 | +3.0 | 22s |
| 15:55:00 | mom_shares | buy 24 SPY, 15:55 close-out | 699.0800 | n/a | 699.79 | n/a | -10.1 | 1s |

## Decisions on 2026-12-14: bot / backtest

Bot values come from free real-time data at the moment it ran (a late run shows its clock time); backtest values come from full-market minute bars at the scheduled time. Close location is the QQQ entry filter (Studies 71/83). The backtest's value is rebuilt from the same mix of bars the bot uses (IEX for the newest 15 minutes, full market before that), so the two should agree; a **differs** there means the bot's real-time bars arrived late or changed afterwards.

| Time | Symbol | Price | Upper band | Lower band | VWAP | Target | Leverage | Close location |
|---|---|---|---|---|---|---|---|---|
| 10:00 | SPY | 709.47 / 709.30 | 709.97 / 709.97 | 702.96 / 702.96 | 709.69 / 709.65 | +0 / +0 | 3.52 / 3.52 | n/a |
| 10:30 | SPY | 710.13 / 710.16 | 709.57 / 709.57 | 703.36 / 703.36 | 709.86 / 709.85 | +1 / +1 | 3.52 / 3.52 | n/a |
| 11:00 | SPY | 708.28 / 708.27 | 710.21 / 710.21 | 702.72 / 702.72 | 709.63 / 709.62 | +0 / +0 | 3.52 / 3.52 | n/a |
| 11:30 | SPY | 707.43 / 707.43 | 710.34 / 710.34 | 702.58 / 702.58 | 709.36 / 709.38 | +0 / +0 | 3.52 / 3.52 | n/a |
| 12:00 | SPY | 703.50 / 703.44 | 709.95 / 709.95 | 702.98 / 702.98 | 708.23 / 708.08 | +0 / +0 | 3.52 / 3.52 | n/a |
| 12:30 | SPY | 699.98 / 699.93 | 710.75 / 710.75 | 702.18 / 702.18 | 707.26 / 707.05 | -1 / -1 | 3.52 / 3.52 | n/a |
| 13:00 | SPY | 700.60 / 700.60 | 711.81 / 711.81 | 701.13 / 701.13 | 706.35 / 706.31 | -1 / -1 | 3.52 / 3.52 | n/a |
| 13:30 | SPY | 701.89 / 701.93 | 711.82 / 711.82 | 701.12 / 701.12 | 705.78 / 705.83 | +0 / +0 | 3.52 / 3.52 | n/a |
| 14:00 | SPY | 703.02 / 703.01 | 711.85 / 711.85 | 701.08 / 701.08 | 705.61 / 705.33 | +0 / +0 | 3.52 / 3.52 | n/a |
| 14:30 | SPY | 701.78 / 701.78 | 712.23 / 712.23 | 700.70 / 700.70 | 705.08 / 705.13 | +0 / +0 | 3.52 / 3.52 | n/a |
| 15:00 | SPY | 702.07 / 702.11 | 711.82 / 711.82 | 701.11 / 701.11 | 704.97 / 704.98 | +0 / +0 | 3.52 / 3.52 | n/a |
| 15:30 | SPY | 700.67 / 700.77 | 712.22 / 712.22 | 700.71 / 700.71 | 704.64 / 704.65 | -1 / +0 **differs** | 3.52 / 3.52 | n/a |
| 10:00 | QQQ | 647.01 / 647.00 | 645.15 / 645.15 | 636.83 / 636.83 | 646.97 / 647.15 | +1 / +0 **differs** | 2.38 / 2.38 | 0.64 / 0.64 |
| 10:30 | QQQ | 647.85 / 647.90 | 644.59 / 644.59 | 637.38 / 637.38 | 647.47 / 647.43 | +1 / +1 | 2.38 / 2.38 | 0.42 / 0.42 |
| 11:00 | QQQ | 645.50 / 645.49 | 645.82 / 645.82 | 636.15 / 636.15 | 647.30 / 647.22 | +0 / +0 | 2.38 / 2.38 | 0.48 / 0.48 |
| 11:30 | QQQ | 644.55 / 644.52 | 645.88 / 645.88 | 636.09 / 636.09 | 646.82 / 646.89 | +0 / +0 | 2.38 / 2.38 | 0.51 / 0.51 |
| 12:00 | QQQ | 639.70 / 639.69 | 645.45 / 645.45 | 636.52 / 636.52 | 645.91 / 645.69 | +0 / +0 | 2.38 / 2.38 | 0.46 / 0.46 |
| 12:30 | QQQ | 635.26 / 635.19 | 645.62 / 645.62 | 636.36 / 636.36 | 643.64 / 644.16 | -1 / -1 | 2.38 / 2.38 | 0.43 / 0.43 |
| 13:00 | QQQ | 636.02 / 636.04 | 647.12 / 647.12 | 634.86 / 634.86 | 643.17 / 643.33 | +0 / +0 | 2.38 / 2.38 | 0.45 / 0.45 |
| 13:30 | QQQ | 637.55 / 637.49 | 647.17 / 647.17 | 634.81 / 634.81 | 642.89 / 642.92 | +0 / +0 | 2.38 / 2.38 | 0.59 / 0.59 |
| 14:00 | QQQ | 638.60 / 638.54 | 647.52 / 647.52 | 634.46 / 634.46 | 642.56 / 642.54 | +0 / +0 | 2.38 / 2.38 | 0.66 / 0.66 |
| 14:30 | QQQ | 637.04 / 637.05 | 647.20 / 647.20 | 634.78 / 634.78 | 642.28 / 642.28 | +0 / +0 | 2.38 / 2.38 | 0.61 / 0.61 |
| 15:00 | QQQ | 637.33 / 637.45 | 647.72 / 647.72 | 634.26 / 634.26 | 642.10 / 641.92 | +0 / +0 | 2.38 / 2.38 | 0.53 / 0.53 |
| 15:30 | QQQ | 636.26 / 636.35 | 647.72 / 647.72 | 634.26 / 634.26 | 641.63 / 641.63 | +0 / +0 | 2.38 / 2.38 | 0.53 / 0.53 |
| 10:00 | XLK | 158.04 / 157.99 | 157.18 / 157.18 | 154.98 / 154.98 | 158.00 / 158.11 | +1 / +0 **differs** | 1.78 / 1.78 | n/a |
| 10:30 | XLK | 158.54 / 158.46 | 157.04 / 157.04 | 155.12 / 155.12 | 158.22 / 158.21 | +1 / +1 | 1.78 / 1.78 | n/a |
| 11:00 | XLK | 157.63 / 157.62 | 157.46 / 157.46 | 154.69 / 154.69 | 158.17 / 158.17 | +0 / +0 | 1.78 / 1.78 | n/a |
| 11:30 | XLK | 157.25 / 157.24 | 157.53 / 157.53 | 154.63 / 154.63 | 158.11 / 158.10 | +0 / +0 | 1.78 / 1.78 | n/a |
| 12:00 | XLK | 155.79 / 155.80 | 157.41 / 157.41 | 154.75 / 154.75 | 157.74 / 157.80 | +0 / +0 | 1.78 / 1.78 | n/a |
| 12:30 | XLK | 154.44 / 154.51 | 157.44 / 157.44 | 154.71 / 154.71 | 157.48 / 157.48 | -1 / -1 | 1.78 / 1.78 | n/a |
| 13:00 | XLK | 154.54 / 154.56 | 157.85 / 157.85 | 154.30 / 154.30 | 156.98 / 157.18 | +0 / +0 | 1.78 / 1.78 | n/a |
| 13:30 | XLK | 154.88 / 154.91 | 157.83 / 157.83 | 154.33 / 154.33 | 157.01 / 157.01 | +0 / +0 | 1.78 / 1.78 | n/a |
| 14:00 | XLK | 155.24 / 155.27 | 157.92 / 157.92 | 154.24 / 154.24 | 156.93 / 156.92 | +0 / +0 | 1.78 / 1.78 | n/a |
| 14:30 | XLK | 154.71 / 154.81 | 157.82 / 157.82 | 154.33 / 154.33 | 156.85 / 156.82 | +0 / +0 | 1.78 / 1.78 | n/a |
| 15:00 | XLK | 154.93 / 154.91 | 157.99 / 157.99 | 154.17 / 154.17 | 156.75 / 156.73 | +0 / +0 | 1.78 / 1.78 | n/a |
| 15:30 | XLK | 154.44 / 154.49 | 157.93 / 157.93 | 154.22 / 154.22 | 156.62 / 156.59 | +0 / +0 | 1.78 / 1.78 | n/a |
| 10:00 | SMH | 430.99 / 430.96 | 432.18 / 432.18 | 420.94 / 420.94 | 432.63 / 431.64 | +0 / +0 | 1.05 / 1.05 | n/a |
| 10:30 | SMH | 432.47 / 432.37 | 432.42 / 432.42 | 420.70 / 420.70 | 432.14 / 432.20 | +1 / +0 **differs** | 1.05 / 1.05 | n/a |
| 11:00 | SMH | 430.26 / 430.25 | 433.77 / 433.77 | 419.36 / 419.36 | 432.07 / 432.04 | +0 / +0 | 1.05 / 1.05 | n/a |
| 11:30 | SMH | 429.43 / 429.54 | 433.96 / 433.96 | 419.16 / 419.16 | 431.72 / 431.68 | +0 / +0 | 1.05 / 1.05 | n/a |
| 12:00 | SMH | 423.62 / 423.88 | 433.52 / 433.52 | 419.60 / 419.60 | 430.33 / 429.76 | +0 / +0 | 1.05 / 1.05 | n/a |
| 12:30 | SMH | 418.82 / 419.27 | 433.05 / 433.05 | 420.07 / 420.07 | 428.23 / 427.71 | -1 / -1 | 1.05 / 1.05 | n/a |
| 13:00 | SMH | 419.69 / 420.02 | 434.16 / 434.16 | 418.97 / 418.97 | 426.73 / 426.39 | +0 / +0 | 1.05 / 1.05 | n/a |
| 13:30 | SMH | 422.20 / 422.24 | 434.01 / 434.01 | 419.12 / 419.12 | 425.79 / 425.59 | +0 / +0 | 1.05 / 1.05 | n/a |
| 14:00 | SMH | 423.24 / 423.24 | 434.20 / 434.20 | 418.92 / 418.92 | 425.40 / 425.35 | +0 / +0 | 1.05 / 1.05 | n/a |
| 14:30 | SMH | 421.75 / 422.12 | 433.78 / 433.78 | 419.35 / 419.35 | 425.16 / 425.10 | +0 / +0 | 1.05 / 1.05 | n/a |
| 15:00 | SMH | 423.16 / 423.14 | 434.74 / 434.74 | 418.39 / 418.39 | 424.92 / 424.89 | +0 / +0 | 1.05 / 1.05 | n/a |
| 15:30 | SMH | 421.41 / 421.42 | 433.89 / 433.89 | 419.23 / 419.23 | 424.65 / 424.61 | +0 / +0 | 1.05 / 1.05 | n/a |
| 10:00 | TSLA | 363.38 / 363.49 | 362.18 / 362.18 | 344.23 / 344.23 | 365.74 / 365.80 | +0 / +0 | 1.22 / 1.22 | n/a |
| 10:30 | TSLA | 364.75 / 364.82 | 362.38 / 362.38 | 344.03 / 344.03 | 365.49 / 365.48 | +0 / +0 | 1.22 / 1.22 | n/a |
| 11:00 | TSLA | 364.96 / 365.09 | 361.98 / 361.98 | 344.42 / 344.42 | 365.40 / 365.39 | +0 / +0 | 1.22 / 1.22 | n/a |
| 11:30 | TSLA | 363.85 / 363.82 | 362.38 / 362.38 | 344.03 / 344.03 | 365.33 / 365.32 | +0 / +0 | 1.22 / 1.22 | n/a |
| 12:00 | TSLA | 362.75 / 362.81 | 362.46 / 362.46 | 343.96 / 343.96 | 365.07 / 365.05 | +0 / +0 | 1.22 / 1.22 | n/a |
| 12:30 | TSLA | 362.16 / 362.14 | 361.76 / 361.76 | 344.64 / 344.64 | 364.86 / 364.85 | +0 / +0 | 1.22 / 1.22 | n/a |
| 13:00 | TSLA | 362.17 / 362.29 | 361.32 / 361.32 | 345.07 / 345.07 | 364.74 / 364.72 | +0 / +0 | 1.22 / 1.22 | n/a |
| 13:30 | TSLA | 363.35 / 363.37 | 361.83 / 361.83 | 344.58 / 344.58 | 364.64 / 364.63 | +0 / +0 | 1.22 / 1.22 | n/a |
| 14:00 | TSLA | 365.78 / 365.80 | 361.89 / 361.89 | 344.51 / 344.51 | 364.81 / 364.84 | +1 / +1 | 1.22 / 1.22 | n/a |
| 14:30 | TSLA | 364.90 / 364.95 | 362.56 / 362.56 | 343.86 / 343.86 | 364.86 / 364.86 | +1 / +1 | 1.22 / 1.22 | n/a |
| 15:00 | TSLA | 366.34 / 366.21 | 362.42 / 362.42 | 344.00 / 344.00 | 364.93 / 364.92 | +1 / +1 | 1.22 / 1.22 | n/a |
| 15:30 | TSLA | 363.90 / 364.15 | 362.83 / 362.83 | 343.60 / 343.60 | 364.90 / 364.89 | +0 / +0 | 1.22 / 1.22 | n/a |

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
