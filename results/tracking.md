# Paper vs backtest tracking

The paper test started 2026-12-07: day 1 of 40. The tables count from that day; the warm-up days before it are at the bottom.

Each row re-runs the backtest on the days the bot ran. Good tracking: correlation near 1, small gap per day, no missed days.

Dollar figures are daily returns times the seat's capital on that day. The last column is the whole gap per dollar bought or sold (1 bp = 0.01%): above zero means paper did better than the backtest. It mixes two things: what fills cost, and trades the free data feed added, removed or moved. The fill-cost table below shows the first one alone. The backtest's profit is gone if real fills run about 2.4 bp worse on every buy and sell for QQQ, about 5 bp for TSLA (cost stress tables in results/basket_summary.md and basket_megacaps_summary.md).

| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |
|---|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 1 | -6 | 18 | -24 | n/a | 0 | 1 | -4.0 |
| mom_qqq (QQQ) | 1 | 0 | 0 | +0 | n/a | 0 | 0 | n/a |
| mom_xlk (XLK) | 1 | 0 | 0 | +0 | n/a | 0 | 0 | n/a |
| mom_smh (SMH) | 1 | -24 | -3 | -21 | n/a | 0 | 0 | -23.0 |
| mom_tsla (TSLA) | 1 | -17 | -33 | +15 | n/a | 0 | 0 | +11.8 |

Biggest daily gaps:

- mom_shares 2026-12-07: paper -5.54 vs backtest +18.48
- mom_smh 2026-12-07: paper -24.29 vs backtest -2.99
- mom_tsla 2026-12-07: paper -17.28 vs backtest -32.60

## What the fills cost

Every order the shares seats sent since the test started, beside the price that triggered it. **Cost** above zero means the paper fill was worse than that price (bought higher or sold lower); below zero, better. "Price the bot saw" is its own free-feed price at that moment. "Full-market close" is that minute's close on the whole market, which is where the backtest fills: that column is the cost the backtest does not charge, and the backtest's QQQ profit is gone at about 2.4 bp on every buy and sell. Trades the data feed added or removed are not in this table (it has only orders the bot sent), so it is the fill cost alone. ± is two standard errors and needs three trading days. "Sent after" is the time from the close of the bar to the order reaching Alpaca, from Alpaca's own order records.

| Seat | Orders | Cost vs the price the bot saw, bp | Cost vs the full-market close, bp | Same in dollars | Sent after (middle order) | Filled after |
|---|---|---|---|---|---|---|
| mom_shares (SPY) | 4 | -0.2 | -0.3 | -$1.71 | 22s | 24s |
| mom_smh (SMH) | 2 | +6.9 | +7.5 | +$6.91 | 21s | 26s |
| mom_tsla (TSLA) | 2 | -12.3 | -11.9 | -$15.40 | 26s | 28s |
| **All seats** | 8 | -1.3 (by dollars) | -1.2 (by dollars) | -$10.20 | 22s | 24s |

| Kind of order | Orders | Cost vs the price the bot saw, bp | Cost vs the full-market close, bp | Same in dollars | Sent after (middle order) | Filled after |
|---|---|---|---|---|---|---|
| entry at a half-hour decision | 4 | -3.3 | -3.8 | -$10.26 | 23s | 29s |
| exit at a half-hour decision | 2 | -0.7 | -0.5 | -$1.43 | 22s | 24s |
| minute exit (VWAP cross) | 2 | +1.4 | +3.1 | +$1.48 | 17s | 20s |

Orders on 2026-12-07:

| Time | Seat | Order | Fill | Bot saw | Full-market close | Cost vs bot, bp | Cost vs full market, bp | Sent after |
|---|---|---|---|---|---|---|---|---|
| 10:00:15 | mom_smh | sell 11 SMH, entry at a half-hour decision | 419.5918 | 419.61 | 419.66 | +0.4 | +1.6 | 24s |
| 10:00:15 | mom_tsla | sell 18 TSLA, entry at a half-hour decision | 361.0400 | 360.53 | 360.44 | -14.1 | -16.5 | 34s |
| 10:02:15 | mom_smh | buy 11 SMH, minute exit (VWAP cross) | 421.8000 | 421.24 | 421.24 | +13.3 | +13.3 | 17s |
| 10:04:15 | mom_tsla | buy 18 TSLA, minute exit (VWAP cross) | 362.0000 | 362.38 | 362.26 | -10.5 | -7.2 | 17s |
| 11:30:15 | mom_shares | sell 21 SPY, entry at a half-hour decision | 720.4010 | 720.38 | 720.33 | -0.3 | -1.0 | 22s |
| 12:00:15 | mom_shares | buy 21 SPY, exit at a half-hour decision | 721.4471 | 721.49 | 721.49 | -0.6 | -0.5 | 23s |
| 12:30:15 | mom_shares | sell 21 SPY, entry at a half-hour decision | 719.9024 | 719.96 | 719.96 | +0.8 | +0.8 | 22s |
| 13:00:15 | mom_shares | buy 21 SPY, exit at a half-hour decision | 719.1200 | 719.18 | 719.15 | -0.8 | -0.4 | 20s |

## Decisions on 2026-12-07: bot / backtest

Bot values come from free real-time data at the moment it ran (a late run shows its clock time); backtest values come from full-market minute bars at the scheduled time. Close location is the QQQ entry filter (Studies 71/83). The backtest's value is rebuilt from the same mix of bars the bot uses (IEX for the newest 15 minutes, full market before that), so the two should agree; a **differs** there means the bot's real-time bars arrived late or changed afterwards.

| Time | Symbol | Price | Upper band | Lower band | VWAP | Target | Leverage | Close location |
|---|---|---|---|---|---|---|---|---|
| 10:00 | SPY | 723.50 / 723.47 | 730.48 / 730.48 | 722.45 / 722.45 | 723.65 / 723.66 | +0 / +0 | 3.11 / 3.11 | n/a |
| 10:30 | SPY | 723.69 / 723.78 | 730.79 / 730.79 | 722.14 / 722.14 | 723.65 / 723.66 | +0 / +0 | 3.11 / 3.11 | n/a |
| 11:00 | SPY | 721.70 / 721.56 | 731.28 / 731.28 | 721.65 / 721.65 | 723.39 / 723.41 | +0 / -1 **differs** | 3.11 / 3.11 | n/a |
| 11:30 | SPY | 720.38 / 720.33 | 731.53 / 731.53 | 721.40 / 721.40 | 723.02 / 723.09 | -1 / -1 | 3.11 / 3.11 | n/a |
| 12:00 | SPY | 721.49 / 721.49 | 731.98 / 731.98 | 720.96 / 720.96 | 722.72 / 722.74 | +0 / +0 | 3.11 / 3.11 | n/a |
| 12:30 | SPY | 719.96 / 719.96 | 732.47 / 732.47 | 720.47 / 720.47 | 722.64 / 722.61 | -1 / -1 | 3.11 / 3.11 | n/a |
| 13:00 | SPY | 719.18 / 719.15 | 733.86 / 733.86 | 719.09 / 719.09 | 722.34 / 722.31 | +0 / +0 | 3.11 / 3.11 | n/a |
| 13:30 | SPY | 720.73 / 720.73 | 733.92 / 733.92 | 719.02 / 719.02 | 722.10 / 722.07 | +0 / +0 | 3.11 / 3.11 | n/a |
| 14:00 | SPY | 719.60 / 719.60 | 733.87 / 733.87 | 719.07 / 719.07 | 721.95 / 721.98 | +0 / +0 | 3.11 / 3.11 | n/a |
| 14:30 | SPY | 719.60 / 719.60 | 734.78 / 734.78 | 718.17 / 718.17 | 721.88 / 721.85 | +0 / +0 | 3.11 / 3.11 | n/a |
| 15:00 | SPY | 718.94 / 719.02 | 734.89 / 734.89 | 718.06 / 718.06 | 721.65 / 721.63 | +0 / +0 | 3.11 / 3.11 | n/a |
| 15:30 | SPY | 719.87 / 719.89 | 735.36 / 735.36 | 717.59 / 717.59 | 721.49 / 721.49 | +0 / +0 | 3.11 / 3.11 | n/a |
| 10:00 | QQQ | 645.24 / 645.19 | 657.33 / 657.33 | 644.00 / 644.00 | 645.10 / 645.08 | +0 / +0 | 2.06 / 2.06 | 0.38 / 0.38 |
| 10:30 | QQQ | 646.43 / 646.45 | 658.70 / 658.70 | 642.65 / 642.65 | 645.60 / 645.68 | +0 / +0 | 2.06 / 2.06 | 0.50 / 0.50 |
| 11:00 | QQQ | 644.43 / 644.27 | 659.72 / 659.72 | 641.64 / 641.64 | 645.69 / 645.67 | +0 / +0 | 2.06 / 2.06 | 0.46 / 0.45 |
| 11:30 | QQQ | 642.66 / 642.68 | 659.79 / 659.79 | 641.57 / 641.57 | 645.46 / 645.44 | +0 / +0 | 2.06 / 2.06 | 0.53 / 0.53 |
| 12:00 | QQQ | 644.18 / 644.16 | 660.41 / 660.41 | 640.96 / 640.96 | 645.24 / 645.24 | +0 / +0 | 2.06 / 2.06 | 0.51 / 0.51 |
| 12:30 | QQQ | 642.58 / 642.58 | 660.15 / 660.15 | 641.22 / 641.22 | 645.15 / 645.14 | +0 / +0 | 2.06 / 2.06 | 0.57 / 0.57 |
| 13:00 | QQQ | 641.55 / 641.56 | 661.77 / 661.77 | 639.62 / 639.62 | 644.92 / 644.91 | +0 / +0 | 2.06 / 2.06 | 0.47 / 0.47 |
| 13:30 | QQQ | 643.43 / 643.38 | 661.79 / 661.79 | 639.59 / 639.59 | 644.78 / 644.78 | +0 / +0 | 2.06 / 2.06 | 0.57 / 0.57 |
| 14:00 | QQQ | 642.45 / 642.23 | 662.05 / 662.05 | 639.33 / 639.33 | 644.72 / 644.72 | +0 / +0 | 2.06 / 2.06 | 0.41 / 0.41 |
| 14:30 | QQQ | 642.52 / 642.48 | 662.68 / 662.68 | 638.71 / 638.71 | 644.64 / 644.64 | +0 / +0 | 2.06 / 2.06 | 0.60 / 0.60 |
| 15:00 | QQQ | 641.40 / 641.52 | 663.39 / 663.39 | 638.01 / 638.01 | 644.47 / 644.51 | +0 / +0 | 2.06 / 2.06 | 0.39 / 0.39 |
| 15:30 | QQQ | 643.01 / 643.05 | 664.05 / 664.05 | 637.36 / 637.36 | 644.41 / 644.41 | +0 / +0 | 2.06 / 2.06 | 0.70 / 0.70 |
| 10:00 | XLK | 157.17 / 157.22 | 161.58 / 161.58 | 157.04 / 157.04 | 157.21 / 157.17 | +0 / +0 | 1.57 / 1.57 | n/a |
| 10:30 | XLK | 157.79 / 157.74 | 162.19 / 162.19 | 156.45 / 156.45 | 157.45 / 157.44 | +0 / +0 | 1.57 / 1.57 | n/a |
| 11:00 | XLK | 156.98 / 156.95 | 162.50 / 162.50 | 156.14 / 156.14 | 157.44 / 157.43 | +0 / +0 | 1.57 / 1.57 | n/a |
| 11:30 | XLK | 156.46 / 156.43 | 162.60 / 162.60 | 156.04 / 156.04 | 157.36 / 157.35 | +0 / +0 | 1.57 / 1.57 | n/a |
| 12:00 | XLK | 156.78 / 156.76 | 162.74 / 162.74 | 155.91 / 155.91 | 157.27 / 157.26 | +0 / +0 | 1.57 / 1.57 | n/a |
| 12:30 | XLK | 156.53 / 156.44 | 162.63 / 162.63 | 156.01 / 156.01 | 157.23 / 157.23 | +0 / +0 | 1.57 / 1.57 | n/a |
| 13:00 | XLK | 156.23 / 156.20 | 163.09 / 163.09 | 155.56 / 155.56 | 157.15 / 157.16 | +0 / +0 | 1.57 / 1.57 | n/a |
| 13:30 | XLK | 156.84 / 156.79 | 163.07 / 163.07 | 155.58 / 155.58 | 157.13 / 157.13 | +0 / +0 | 1.57 / 1.57 | n/a |
| 14:00 | XLK | 156.60 / 156.58 | 163.10 / 163.10 | 155.55 / 155.55 | 157.11 / 157.11 | +0 / +0 | 1.57 / 1.57 | n/a |
| 14:30 | XLK | 156.52 / 156.52 | 163.29 / 163.29 | 155.36 / 155.36 | 157.10 / 157.09 | +0 / +0 | 1.57 / 1.57 | n/a |
| 15:00 | XLK | 156.19 / 156.20 | 163.51 / 163.51 | 155.15 / 155.15 | 157.04 / 157.03 | +0 / +0 | 1.57 / 1.57 | n/a |
| 15:30 | XLK | 156.72 / 156.73 | 163.67 / 163.67 | 155.00 / 155.00 | 156.99 / 157.00 | +0 / +0 | 1.57 / 1.57 | n/a |
| 10:00 | SMH | 419.61 / 419.66 | 444.80 / 444.80 | 419.86 / 419.86 | 419.79 / 419.76 | -1 / -1 | 0.96 / 0.96 | n/a |
| 10:30 | SMH | 423.95 / 423.88 | 447.42 / 447.42 | 417.33 / 417.33 | 420.62 / 420.80 | +0 / +0 | 0.96 / 0.96 | n/a |
| 11:00 | SMH | 423.83 / 423.15 | 448.64 / 448.64 | 416.17 / 416.17 | 421.25 / 421.35 | +0 / +0 | 0.96 / 0.96 | n/a |
| 11:30 | SMH | 420.36 / 420.33 | 448.92 / 448.92 | 415.89 / 415.89 | 421.47 / 421.47 | +0 / +0 | 0.96 / 0.96 | n/a |
| 12:00 | SMH | 423.01 / 422.51 | 449.65 / 449.65 | 415.20 / 415.20 | 421.49 / 421.52 | +0 / +0 | 0.96 / 0.96 | n/a |
| 12:30 | SMH | 421.79 / 421.80 | 448.76 / 448.76 | 416.05 / 416.05 | 421.63 / 421.65 | +0 / +0 | 0.96 / 0.96 | n/a |
| 13:00 | SMH | 420.61 / 420.61 | 450.33 / 450.33 | 414.54 / 414.54 | 421.61 / 421.61 | +0 / +0 | 0.96 / 0.96 | n/a |
| 13:30 | SMH | 423.16 / 423.09 | 449.81 / 449.81 | 415.04 / 415.04 | 421.65 / 421.65 | +0 / +0 | 0.96 / 0.96 | n/a |
| 14:00 | SMH | 422.45 / 422.31 | 449.94 / 449.94 | 414.92 / 414.92 | 421.76 / 421.77 | +0 / +0 | 0.96 / 0.96 | n/a |
| 14:30 | SMH | 422.20 / 422.25 | 450.67 / 450.67 | 414.22 / 414.22 | 421.84 / 421.84 | +0 / +0 | 0.96 / 0.96 | n/a |
| 15:00 | SMH | 420.93 / 420.88 | 451.57 / 451.57 | 413.35 / 413.35 | 421.83 / 421.84 | +0 / +0 | 0.96 / 0.96 | n/a |
| 15:30 | SMH | 422.61 / 422.82 | 452.17 / 452.17 | 412.77 / 412.77 | 421.89 / 421.89 | +0 / +0 | 0.96 / 0.96 | n/a |
| 10:00 | TSLA | 360.53 / 360.44 | 415.30 / 415.30 | 366.37 / 366.37 | 362.20 / 362.28 | -1 / -1 | 1.34 / 1.34 | n/a |
| 10:30 | TSLA | 366.15 / 366.20 | 417.56 / 417.56 | 364.32 / 364.32 | 362.48 / 362.50 | +0 / +0 | 1.34 / 1.34 | n/a |
| 11:00 | TSLA | 367.82 / 367.64 | 417.24 / 417.24 | 364.61 / 364.61 | 363.41 / 363.55 | +0 / +0 | 1.34 / 1.34 | n/a |
| 11:30 | TSLA | 366.60 / 366.60 | 417.73 / 417.73 | 364.17 / 364.17 | 363.88 / 363.89 | +0 / +0 | 1.34 / 1.34 | n/a |
| 12:00 | TSLA | 367.58 / 367.56 | 418.33 / 418.33 | 363.63 / 363.63 | 364.29 / 364.21 | +0 / +0 | 1.34 / 1.34 | n/a |
| 12:30 | TSLA | 366.12 / 366.25 | 417.51 / 417.51 | 364.37 / 364.37 | 364.36 / 364.35 | +0 / +0 | 1.34 / 1.34 | n/a |
| 13:00 | TSLA | 365.88 / 365.90 | 417.48 / 417.48 | 364.40 / 364.40 | 364.44 / 364.46 | +0 / +0 | 1.34 / 1.34 | n/a |
| 13:30 | TSLA | 366.10 / 366.10 | 417.82 / 417.82 | 364.09 / 364.09 | 364.55 / 364.54 | +0 / +0 | 1.34 / 1.34 | n/a |
| 14:00 | TSLA | 365.96 / 365.95 | 417.93 / 417.93 | 363.99 / 363.99 | 364.71 / 364.68 | +0 / +0 | 1.34 / 1.34 | n/a |
| 14:30 | TSLA | 366.20 / 366.17 | 418.81 / 418.81 | 363.19 / 363.19 | 364.76 / 364.76 | +0 / +0 | 1.34 / 1.34 | n/a |
| 15:00 | TSLA | 366.24 / 366.26 | 418.91 / 418.91 | 363.10 / 363.10 | 364.80 / 364.80 | +0 / +0 | 1.34 / 1.34 | n/a |
| 15:30 | TSLA | 370.16 / 370.20 | 419.33 / 419.33 | 362.73 / 362.73 | 365.09 / 365.10 | +0 / +0 | 1.34 / 1.34 | n/a |

## Options seats: paper fills vs real quotes

Real prices are the bid and ask at the decision minute (Databento); the bot's order goes in about 15 seconds later. Entry gap above zero means the paper account paid more than the real ask; exit gap below zero means it received less than the real bid. Gaps near zero mean paper fills are believable.

| Seat | Days | Trades bot / backtest | Avg r bot / backtest | Entry price vs real ask | Exit price vs real bid |
|---|---|---|---|---|---|
| mom_qqq_long_0dte (QQQ) | 1 | 0 / 0 | n/a / n/a | n/a | n/a |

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
