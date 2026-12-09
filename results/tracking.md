# Paper vs backtest tracking

The paper test started 2026-12-07: day 3 of 40. The tables count from that day; the warm-up days before it are at the bottom.

Each row re-runs the backtest on the days the bot ran. Good tracking: correlation near 1, small gap per day, no missed days.

Dollar figures are daily returns times the seat's capital on that day. The last column is the whole gap per dollar bought or sold (1 bp = 0.01%): above zero means paper did better than the backtest. It mixes two things: what fills cost, and trades the free data feed added, removed or moved. The fill-cost table below shows the first one alone. The backtest's profit is gone if real fills run about 2.4 bp worse on every buy and sell for QQQ, about 5 bp for TSLA (cost stress tables in results/basket_summary.md and basket_megacaps_summary.md).

| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |
|---|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 3 | -39 | -8 | -10 | 0.84 | 0 | 1 | -3.3 |
| mom_qqq (QQQ) | 3 | -179 | -216 | +12 | 1.00 | 0 | 0 | +1.4 |
| mom_xlk (XLK) | 3 | -18 | -19 | +0 | 1.00 | 0 | 0 | +0.6 |
| mom_smh (SMH) | 3 | -31 | -59 | +10 | -0.22 | 0 | 0 | +10.1 |
| mom_tsla (TSLA) | 3 | -56 | -76 | +7 | 0.94 | 0 | 0 | +5.8 |

Biggest daily gaps:

- mom_shares 2026-12-07: paper -5.54 vs backtest +18.48
- mom_shares 2026-12-09: paper -33.22 vs backtest -26.53
- mom_qqq 2026-12-09: paper -179.30 vs backtest -215.95
- mom_xlk 2026-12-09: paper -17.87 vs backtest -18.76
- mom_smh 2026-12-09: paper -6.26 vs backtest -56.08
- mom_smh 2026-12-07: paper -24.29 vs backtest -2.99
- mom_tsla 2026-12-07: paper -17.28 vs backtest -32.60
- mom_tsla 2026-12-09: paper -38.41 vs backtest -42.99

## What the fills cost

Every order the shares seats sent since the test started, beside the price that triggered it. **Cost** above zero means the paper fill was worse than that price (bought higher or sold lower); below zero, better. "Price the bot saw" is its own free-feed price at that moment. "Full-market close" is that minute's close on the whole market, which is where the backtest fills: that column is the cost the backtest does not charge, and the backtest's QQQ profit is gone at about 2.4 bp on every buy and sell. Trades the data feed added or removed are not in this table (it has only orders the bot sent), so it is the fill cost alone. ± is two standard errors and needs three trading days. "Sent after" is the time from the close of the bar to the order reaching Alpaca, from Alpaca's own order records.

| Seat | Orders | Cost vs the price the bot saw, bp | Cost vs the full-market close, bp | Same in dollars | Sent after (middle order) | Filled after |
|---|---|---|---|---|---|---|
| mom_shares (SPY) | 6 | +0.0 | -0.1 | -$1.16 | 22s | 24s |
| mom_qqq (QQQ) | 2 | +0.1 | +1.5 | +$37.67 | 21s | 23s |
| mom_xlk (XLK) | 2 | -0.4 | -0.4 | -$0.63 | 24s | 25s |
| mom_smh (SMH) | 6 | -5.7 | -6.3 | -$18.07 | 19s | 25s |
| mom_tsla (TSLA) | 6 | -7.4 | -5.3 | -$19.74 | 19s | 21s |
| **All seats** | 22 | -0.9 (by dollars) | -0.0 (by dollars) | -$1.93 | 20s | 22s |

| Kind of order | Orders | Cost vs the price the bot saw, bp | Cost vs the full-market close, bp | Same in dollars | Sent after (middle order) | Filled after |
|---|---|---|---|---|---|---|
| entry at a half-hour decision | 11 | -6.9 | -7.1 | -$22.66 | 22s | 30s |
| exit at a half-hour decision | 3 | -0.4 | +0.5 | -$0.15 | 20s | 22s |
| minute exit (VWAP cross) | 7 | +0.9 | +1.0 | +$20.28 | 16s | 17s |
| 15:55 close-out | 1 | n/a | +1.1 | +$0.60 | 0s | 4s |

Orders on 2026-12-09:

| Time | Seat | Order | Fill | Bot saw | Full-market close | Cost vs bot, bp | Cost vs full market, bp | Sent after |
|---|---|---|---|---|---|---|---|---|
| 10:00:15 | mom_qqq | buy 194 QQQ, entry at a half-hour decision | 653.5342 | 653.43 | 653.43 | +1.6 | +1.6 | 25s |
| 10:00:15 | mom_shares | buy 22 SPY, entry at a half-hour decision | 726.8000 | 727.14 | 726.96 | -4.7 | -2.2 | 22s |
| 10:00:15 | mom_smh | buy 11 SMH, entry at a half-hour decision | 430.6500 | 430.12 | 430.23 | +12.3 | +9.8 | 36s |
| 10:00:15 | mom_xlk | buy 50 XLK, entry at a half-hour decision | 160.5474 | 160.48 | 160.49 | +4.2 | +3.6 | 31s |
| 10:22:15 | mom_shares | sell 22 SPY, minute exit (VWAP cross) | 725.2900 | 725.71 | 725.48 | +5.8 | +2.6 | 16s |
| 10:26:15 | mom_qqq | sell 194 QQQ, minute exit (VWAP cross) | 652.6100 | 652.52 | 652.70 | -1.4 | +1.4 | 16s |
| 10:28:15 | mom_xlk | sell 50 XLK, minute exit (VWAP cross) | 160.1900 | 160.11 | 160.12 | -5.0 | -4.4 | 16s |
| 11:50:15 | mom_smh | sell 11 SMH, minute exit (VWAP cross) | 430.4600 | 430.56 | 430.61 | +2.3 | +3.5 | 16s |
| 14:00:15 | mom_smh | buy 11 SMH, entry at a half-hour decision | 428.5291 | 431.29 | 431.29 | -64.0 | -64.0 | 21s |
| 14:01:15 | mom_smh | sell 11 SMH, minute exit (VWAP cross) | 428.1500 | 428.22 | 428.07 | +1.6 | -1.9 | 16s |
| 14:30:15 | mom_tsla | sell 15 TSLA, entry at a half-hour decision | 351.9500 | 351.73 | 351.75 | -6.3 | -5.5 | 19s |
| 15:00:15 | mom_tsla | buy 15 TSLA, exit at a half-hour decision | 353.4053 | 353.40 | 353.32 | +0.1 | +2.4 | 19s |
| 15:30:15 | mom_tsla | sell 15 TSLA, entry at a half-hour decision | 349.1693 | 348.95 | 348.95 | -6.3 | -6.3 | 19s |
| 15:55:00 | mom_tsla | buy 15 TSLA, 15:55 close-out | 350.2747 | n/a | 350.24 | n/a | +1.1 | 0s |

## Decisions on 2026-12-09: bot / backtest

Bot values come from free real-time data at the moment it ran (a late run shows its clock time); backtest values come from full-market minute bars at the scheduled time. Close location is the QQQ entry filter (Studies 71/83). The backtest's value is rebuilt from the same mix of bars the bot uses (IEX for the newest 15 minutes, full market before that), so the two should agree; a **differs** there means the bot's real-time bars arrived late or changed afterwards.

| Time | Symbol | Price | Upper band | Lower band | VWAP | Target | Leverage | Close location |
|---|---|---|---|---|---|---|---|---|
| 10:00 | SPY | 727.14 / 726.96 | 726.55 / 726.55 | 720.05 / 720.05 | 725.29 / 725.35 | +1 / +1 | 3.20 / 3.20 | n/a |
| 10:30 | SPY | 724.70 / 724.75 | 726.63 / 726.63 | 719.97 / 719.97 | 725.67 / 725.69 | +0 / +0 | 3.20 / 3.20 | n/a |
| 11:00 | SPY | 725.09 / 725.01 | 727.27 / 727.27 | 719.33 / 719.33 | 725.54 / 725.55 | +0 / +0 | 3.20 / 3.20 | n/a |
| 11:30 | SPY | 724.37 / 724.34 | 727.58 / 727.58 | 719.02 / 719.02 | 725.48 / 725.48 | +0 / +0 | 3.20 / 3.20 | n/a |
| 12:00 | SPY | 722.60 / 722.63 | 727.72 / 727.72 | 718.88 / 718.88 | 725.30 / 725.32 | +0 / +0 | 3.20 / 3.20 | n/a |
| 12:30 | SPY | 723.20 / 723.13 | 728.33 / 728.33 | 718.27 / 718.27 | 725.04 / 725.04 | +0 / +0 | 3.20 / 3.20 | n/a |
| 13:00 | SPY | 722.21 / 722.23 | 729.61 / 729.61 | 717.00 / 717.00 | 724.92 / 724.92 | +0 / +0 | 3.20 / 3.20 | n/a |
| 13:30 | SPY | 723.12 / 723.09 | 729.50 / 729.50 | 717.10 / 717.10 | 724.80 / 724.80 | +0 / +0 | 3.20 / 3.20 | n/a |
| 14:00 | SPY | 723.38 / 723.40 | 729.48 / 729.48 | 717.13 / 717.13 | 724.60 / 724.68 | +0 / +0 | 3.20 / 3.20 | n/a |
| 14:30 | SPY | 717.42 / 717.33 | 730.32 / 730.32 | 716.28 / 716.28 | 723.39 / 723.37 | +0 / +0 | 3.20 / 3.20 | n/a |
| 15:00 | SPY | 721.47 / 721.29 | 730.38 / 730.38 | 716.23 / 716.23 | 722.76 / 722.76 | +0 / +0 | 3.20 / 3.20 | n/a |
| 15:30 | SPY | 716.37 / 716.26 | 730.79 / 730.79 | 715.82 / 715.82 | 722.07 / 722.06 | +0 / +0 | 3.20 / 3.20 | n/a |
| 10:00 | QQQ | 653.43 / 653.43 | 652.34 / 652.34 | 644.01 / 644.01 | 651.61 / 651.45 | +1 / +1 | 2.10 / 2.10 | 0.68 / 0.68 |
| 10:30 | QQQ | 652.21 / 652.20 | 653.03 / 653.03 | 643.32 / 643.32 | 652.38 / 652.40 | +0 / +0 | 2.10 / 2.10 | 0.32 / 0.32 |
| 11:00 | QQQ | 653.32 / 653.30 | 654.19 / 654.19 | 642.17 / 642.17 | 652.51 / 652.54 | +0 / +0 | 2.10 / 2.10 | 0.45 / 0.45 |
| 11:30 | QQQ | 652.47 / 652.49 | 654.45 / 654.45 | 641.91 / 641.91 | 652.68 / 652.67 | +0 / +0 | 2.10 / 2.10 | 0.33 / 0.33 |
| 12:00 | QQQ | 650.26 / 650.14 | 654.76 / 654.76 | 641.60 / 641.60 | 652.53 / 652.59 | +0 / +0 | 2.10 / 2.10 | 0.38 / 0.38 |
| 12:30 | QQQ | 650.77 / 650.76 | 654.66 / 654.66 | 641.70 / 641.70 | 652.35 / 652.42 | +0 / +0 | 2.10 / 2.10 | 0.59 / 0.59 |
| 13:00 | QQQ | 649.95 / 649.95 | 656.36 / 656.36 | 640.01 / 640.01 | 652.26 / 652.30 | +0 / +0 | 2.10 / 2.10 | 0.47 / 0.47 |
| 13:30 | QQQ | 651.30 / 651.27 | 656.22 / 656.22 | 640.15 / 640.15 | 652.22 / 652.23 | +0 / +0 | 2.10 / 2.10 | 0.59 / 0.59 |
| 14:00 | QQQ | 651.80 / 651.85 | 656.52 / 656.52 | 639.85 / 639.85 | 652.18 / 652.19 | +0 / +0 | 2.10 / 2.10 | 0.65 / 0.65 |
| 14:30 | QQQ | 645.66 / 645.64 | 657.11 / 657.11 | 639.26 / 639.26 | 651.37 / 651.26 | +0 / +0 | 2.10 / 2.10 | 0.42 / 0.42 |
| 15:00 | QQQ | 650.18 / 650.06 | 657.77 / 657.77 | 638.61 / 638.61 | 650.83 / 650.76 | +0 / +0 | 2.10 / 2.10 | 0.50 / 0.50 |
| 15:30 | QQQ | 643.98 / 643.60 | 658.30 / 658.30 | 638.08 / 638.08 | 650.25 / 650.16 | +0 / +0 | 2.10 / 2.10 | 0.40 / 0.40 |
| 10:00 | XLK | 160.48 / 160.49 | 160.36 / 160.36 | 157.56 / 157.56 | 160.00 / 159.99 | +1 / +1 | 1.58 / 1.58 | n/a |
| 10:30 | XLK | 160.15 / 160.14 | 160.69 / 160.69 | 157.22 / 157.22 | 160.13 / 160.15 | +0 / +0 | 1.58 / 1.58 | n/a |
| 11:00 | XLK | 160.51 / 160.56 | 161.06 / 161.06 | 156.86 / 156.86 | 160.18 / 160.19 | +0 / +0 | 1.58 / 1.58 | n/a |
| 11:30 | XLK | 160.45 / 160.45 | 161.19 / 161.19 | 156.73 / 156.73 | 160.25 / 160.25 | +0 / +0 | 1.58 / 1.58 | n/a |
| 12:00 | XLK | 159.75 / 159.74 | 161.31 / 161.31 | 156.61 / 156.61 | 160.25 / 160.25 | +0 / +0 | 1.58 / 1.58 | n/a |
| 12:30 | XLK | 159.97 / 160.01 | 161.24 / 161.24 | 156.68 / 156.68 | 160.21 / 160.22 | +0 / +0 | 1.58 / 1.58 | n/a |
| 13:00 | XLK | 159.62 / 159.61 | 161.72 / 161.72 | 156.21 / 156.21 | 160.20 / 160.20 | +0 / +0 | 1.58 / 1.58 | n/a |
| 13:30 | XLK | 160.00 / 160.00 | 161.64 / 161.64 | 156.29 / 156.29 | 160.16 / 160.17 | +0 / +0 | 1.58 / 1.58 | n/a |
| 14:00 | XLK | 160.23 / 160.23 | 161.67 / 161.67 | 156.26 / 156.26 | 160.16 / 160.16 | +0 / +0 | 1.58 / 1.58 | n/a |
| 14:30 | XLK | 158.44 / 158.41 | 161.88 / 161.88 | 156.05 / 156.05 | 159.98 / 160.00 | +0 / +0 | 1.58 / 1.58 | n/a |
| 15:00 | XLK | 159.58 / 159.71 | 162.07 / 162.07 | 155.86 / 155.86 | 159.88 / 159.88 | +0 / +0 | 1.58 / 1.58 | n/a |
| 15:30 | XLK | 157.75 / 157.70 | 162.18 / 162.18 | 155.75 / 155.75 | 159.74 / 159.72 | +0 / +0 | 1.58 / 1.58 | n/a |
| 10:00 | SMH | 430.12 / 430.23 | 427.18 / 427.18 | 417.87 / 417.87 | 429.48 / 429.41 | +1 / +1 | 0.96 / 0.96 | n/a |
| 10:30 | SMH | 431.43 / 431.60 | 428.78 / 428.78 | 416.27 / 416.27 | 430.05 / 430.09 | +1 / +1 | 0.96 / 0.96 | n/a |
| 11:00 | SMH | 432.42 / 432.42 | 430.10 / 430.10 | 414.95 / 414.95 | 430.36 / 430.47 | +1 / +1 | 0.96 / 0.96 | n/a |
| 11:30 | SMH | 431.27 / 431.30 | 430.71 / 430.71 | 414.34 / 414.34 | 430.73 / 430.78 | +1 / +1 | 0.96 / 0.96 | n/a |
| 12:00 | SMH | 428.89 / 428.86 | 431.06 / 431.06 | 414.00 / 414.00 | 430.82 / 430.79 | +0 / +0 | 0.96 / 0.96 | n/a |
| 12:30 | SMH | 430.02 / 430.02 | 430.37 / 430.37 | 414.68 / 414.68 | 430.64 / 430.59 | +0 / +0 | 0.96 / 0.96 | n/a |
| 13:00 | SMH | 428.81 / 428.86 | 431.64 / 431.64 | 413.42 / 413.42 | 430.53 / 430.50 | +0 / +0 | 0.96 / 0.96 | n/a |
| 13:30 | SMH | 430.57 / 430.55 | 431.11 / 431.11 | 413.94 / 413.94 | 430.46 / 430.45 | +0 / +0 | 0.96 / 0.96 | n/a |
| 14:00 | SMH | 431.29 / 431.29 | 431.19 / 431.19 | 413.87 / 413.87 | 430.46 / 430.47 | +1 / +1 | 0.96 / 0.96 | n/a |
| 14:30 | SMH | 424.76 / 424.76 | 431.84 / 431.84 | 413.21 / 413.21 | 430.21 / 430.09 | +0 / +0 | 0.96 / 0.96 | n/a |
| 15:00 | SMH | 430.11 / 430.11 | 432.79 / 432.79 | 412.26 / 412.26 | 429.90 / 429.90 | +0 / +0 | 0.96 / 0.96 | n/a |
| 15:30 | SMH | 422.67 / 422.32 | 433.04 / 433.04 | 412.02 / 412.02 | 429.47 / 429.43 | +0 / +0 | 0.96 / 0.96 | n/a |
| 10:00 | TSLA | 357.22 / 357.27 | 369.06 / 369.06 | 354.66 / 354.66 | 359.21 / 359.24 | +0 / +0 | 1.14 / 1.14 | n/a |
| 10:30 | TSLA | 357.71 / 357.90 | 370.50 / 370.50 | 353.25 / 353.25 | 358.75 / 358.72 | +0 / +0 | 1.14 / 1.14 | n/a |
| 11:00 | TSLA | 357.54 / 357.50 | 370.34 / 370.34 | 353.40 / 353.40 | 358.52 / 358.50 | +0 / +0 | 1.14 / 1.14 | n/a |
| 11:30 | TSLA | 357.00 / 357.00 | 370.89 / 370.89 | 352.86 / 352.86 | 358.46 / 358.45 | +0 / +0 | 1.14 / 1.14 | n/a |
| 12:00 | TSLA | 354.79 / 354.82 | 371.45 / 371.45 | 352.31 / 352.31 | 357.99 / 357.93 | +0 / +0 | 1.14 / 1.14 | n/a |
| 12:30 | TSLA | 355.62 / 355.58 | 370.62 / 370.62 | 353.13 / 353.13 | 357.76 / 357.72 | +0 / +0 | 1.14 / 1.14 | n/a |
| 13:00 | TSLA | 355.38 / 355.37 | 370.41 / 370.41 | 353.33 / 353.33 | 357.58 / 357.57 | +0 / +0 | 1.14 / 1.14 | n/a |
| 13:30 | TSLA | 355.17 / 355.15 | 370.76 / 370.76 | 352.99 / 352.99 | 357.46 / 357.42 | +0 / +0 | 1.14 / 1.14 | n/a |
| 14:00 | TSLA | 355.26 / 355.25 | 370.61 / 370.61 | 353.14 / 353.14 | 357.34 / 357.32 | +0 / +0 | 1.14 / 1.14 | n/a |
| 14:30 | TSLA | 351.73 / 351.75 | 371.38 / 371.38 | 352.38 / 352.38 | 356.54 / 356.59 | -1 / -1 | 1.14 / 1.14 | n/a |
| 15:00 | TSLA | 353.40 / 353.32 | 371.43 / 371.43 | 352.33 / 352.33 | 356.30 / 356.28 | +0 / +0 | 1.14 / 1.14 | n/a |
| 15:30 | TSLA | 348.95 / 348.95 | 371.85 / 371.85 | 351.92 / 351.92 | 355.73 / 355.63 | -1 / -1 | 1.14 / 1.14 | n/a |

## Options seats: paper fills vs real quotes

Real prices are the bid and ask at the decision minute (Databento); the bot's order goes in about 15 seconds later. Entry gap above zero means the paper account paid more than the real ask; exit gap below zero means it received less than the real bid. Gaps near zero mean paper fills are believable.

| Seat | Days | Trades bot / backtest | Avg r bot / backtest | Entry price vs real ask | Exit price vs real bid |
|---|---|---|---|---|---|
| mom_qqq_long_0dte (QQQ) | 2 | 0 / 0 | n/a / n/a | n/a | n/a |

| Time | Contract | Entry: bot / real ask | Exit: bot / real bid | r: bot / backtest | Note |
|---|---|---|---|---|---|

## Before the test started (warm-up days, not counted)

The days the bot ran before 2026-12-07, at the old sizes and rules.

| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |
|---|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 2 | -241 | -282 | +20 | n/a | 0 | 0 | +1.6 |
| mom_qqq (QQQ) | 2 | 26 | 25 | +1 | n/a | 0 | 0 | +0.1 |
| mom_xlk (XLK) | 2 | -12 | 5 | -8 | n/a | 0 | 0 | -1.9 |
| mom_smh (SMH) | 2 | 45 | 48 | -2 | n/a | 0 | 1 | -0.7 |
