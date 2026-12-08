# Paper vs backtest tracking

The paper test started 2026-12-07: day 2 of 40. The tables count from that day; the warm-up days before it are at the bottom.

Each row re-runs the backtest on the days the bot ran. Good tracking: correlation near 1, small gap per day, no missed days.

Dollar figures are daily returns times the seat's capital on that day. The last column is the whole gap per dollar bought or sold (1 bp = 0.01%): above zero means paper did better than the backtest. It mixes two things: what fills cost, and trades the free data feed added, removed or moved. The fill-cost table below shows the first one alone. The backtest's profit is gone if real fills run about 2.4 bp worse on every buy and sell for QQQ, about 5 bp for TSLA (cost stress tables in results/basket_summary.md and basket_megacaps_summary.md).

| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |
|---|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 2 | -6 | 18 | -12 | n/a | 0 | 1 | -4.0 |
| mom_qqq (QQQ) | 2 | 0 | 0 | +0 | n/a | 0 | 0 | n/a |
| mom_xlk (XLK) | 2 | 0 | 0 | +0 | n/a | 0 | 0 | n/a |
| mom_smh (SMH) | 2 | -24 | -3 | -11 | n/a | 0 | 0 | -23.0 |
| mom_tsla (TSLA) | 2 | -17 | -33 | +8 | n/a | 0 | 0 | +11.8 |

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

## Decisions on 2026-12-08: bot / backtest

Bot values come from free real-time data at the moment it ran (a late run shows its clock time); backtest values come from full-market minute bars at the scheduled time. Close location is the QQQ entry filter (Studies 71/83). The backtest's value is rebuilt from the same mix of bars the bot uses (IEX for the newest 15 minutes, full market before that), so the two should agree; a **differs** there means the bot's real-time bars arrived late or changed afterwards.

| Time | Symbol | Price | Upper band | Lower band | VWAP | Target | Leverage | Close location |
|---|---|---|---|---|---|---|---|---|
| 10:00 | SPY | 722.98 / 722.86 | 725.02 / 725.02 | 718.82 / 718.82 | 723.89 / 723.98 | +0 / +0 | 3.18 / 3.18 | n/a |
| 10:30 | SPY | 722.38 / 722.40 | 725.14 / 725.14 | 718.71 / 718.71 | 723.38 / 723.43 | +0 / +0 | 3.18 / 3.18 | n/a |
| 11:00 | SPY | 720.04 / 719.98 | 725.97 / 725.97 | 717.88 / 717.88 | 722.55 / 722.64 | +0 / +0 | 3.18 / 3.18 | n/a |
| 11:30 | SPY | 720.20 / 720.29 | 726.30 / 726.30 | 717.55 / 717.55 | 722.24 / 722.17 | +0 / +0 | 3.18 / 3.18 | n/a |
| 12:00 | SPY | 721.81 / 721.81 | 726.58 / 726.58 | 717.27 / 717.27 | 722.00 / 722.02 | +0 / +0 | 3.18 / 3.18 | n/a |
| 12:30 | SPY | 721.93 / 721.95 | 727.04 / 727.04 | 716.81 / 716.81 | 722.04 / 722.04 | +0 / +0 | 3.18 / 3.18 | n/a |
| 13:00 | SPY | 723.61 / 723.59 | 728.44 / 728.44 | 715.42 / 715.42 | 722.13 / 722.13 | +0 / +0 | 3.18 / 3.18 | n/a |
| 13:30 | SPY | 723.40 / 723.39 | 728.22 / 728.22 | 715.63 / 715.63 | 722.22 / 722.21 | +0 / +0 | 3.18 / 3.18 | n/a |
| 14:00 | SPY | 723.67 / 723.67 | 728.34 / 728.34 | 715.51 / 715.51 | 722.30 / 722.31 | +0 / +0 | 3.18 / 3.18 | n/a |
| 14:30 | SPY | 724.26 / 724.30 | 729.13 / 729.13 | 714.72 / 714.72 | 722.47 / 722.49 | +0 / +0 | 3.18 / 3.18 | n/a |
| 15:00 | SPY | 724.65 / 724.58 | 729.32 / 729.32 | 714.54 / 714.54 | 722.65 / 722.64 | +0 / +0 | 3.18 / 3.18 | n/a |
| 15:30 | SPY | 724.86 / 724.85 | 729.63 / 729.63 | 714.23 / 714.23 | 722.79 / 722.84 | +0 / +0 | 3.18 / 3.18 | n/a |
| 10:00 | QQQ | 647.48 / 647.45 | 648.84 / 648.84 | 641.45 / 641.45 | 648.88 / 649.02 | +0 / +0 | 2.10 / 2.10 | 0.44 / 0.44 |
| 10:30 | QQQ | 646.92 / 646.75 | 649.86 / 649.86 | 640.44 / 640.44 | 648.32 / 648.25 | +0 / +0 | 2.10 / 2.10 | 0.47 / 0.47 |
| 11:00 | QQQ | 644.96 / 644.79 | 651.32 / 651.32 | 638.98 / 638.98 | 647.63 / 647.57 | +0 / +0 | 2.10 / 2.10 | 0.42 / 0.42 |
| 11:30 | QQQ | 644.96 / 644.93 | 651.55 / 651.55 | 638.74 / 638.74 | 647.15 / 647.12 | +0 / +0 | 2.10 / 2.10 | 0.48 / 0.48 |
| 12:00 | QQQ | 646.50 / 646.46 | 651.99 / 651.99 | 638.31 / 638.31 | 646.98 / 646.95 | +0 / +0 | 2.10 / 2.10 | 0.58 / 0.58 |
| 12:30 | QQQ | 647.04 / 647.01 | 651.62 / 651.62 | 638.67 / 638.67 | 646.94 / 646.94 | +0 / +0 | 2.10 / 2.10 | 0.60 / 0.60 |
| 13:00 | QQQ | 649.49 / 649.45 | 653.28 / 653.28 | 637.03 / 637.03 | 647.12 / 647.11 | +0 / +0 | 2.10 / 2.10 | 0.53 / 0.53 |
| 13:30 | QQQ | 648.38 / 648.36 | 653.03 / 653.03 | 637.27 / 637.27 | 647.22 / 647.23 | +0 / +0 | 2.10 / 2.10 | 0.54 / 0.54 |
| 14:00 | QQQ | 648.57 / 648.59 | 653.50 / 653.50 | 636.80 / 636.80 | 647.29 / 647.29 | +0 / +0 | 2.10 / 2.10 | 0.49 / 0.49 |
| 14:30 | QQQ | 649.24 / 649.27 | 654.03 / 654.03 | 636.27 / 636.27 | 647.39 / 647.42 | +0 / +0 | 2.10 / 2.10 | 0.63 / 0.63 |
| 15:00 | QQQ | 649.37 / 649.26 | 654.83 / 654.83 | 635.48 / 635.48 | 647.51 / 647.49 | +0 / +0 | 2.10 / 2.10 | 0.59 / 0.59 |
| 15:30 | QQQ | 650.00 / 649.99 | 655.22 / 655.22 | 635.09 / 635.09 | 647.69 / 647.71 | +0 / +0 | 2.10 / 2.10 | 0.53 / 0.53 |
| 10:00 | XLK | 159.05 / 158.99 | 159.15 / 159.15 | 156.41 / 156.41 | 159.46 / 159.33 | +0 / +0 | 1.59 / 1.59 | n/a |
| 10:30 | XLK | 158.58 / 158.54 | 159.63 / 159.63 | 155.94 / 155.94 | 159.13 / 159.14 | +0 / +0 | 1.59 / 1.59 | n/a |
| 11:00 | XLK | 158.07 / 158.07 | 160.08 / 160.08 | 155.49 / 155.49 | 158.87 / 158.88 | +0 / +0 | 1.59 / 1.59 | n/a |
| 11:30 | XLK | 158.02 / 158.05 | 160.20 / 160.20 | 155.38 / 155.38 | 158.78 / 158.77 | +0 / +0 | 1.59 / 1.59 | n/a |
| 12:00 | XLK | 158.79 / 158.68 | 160.34 / 160.34 | 155.24 / 155.24 | 158.74 / 158.74 | +0 / +0 | 1.59 / 1.59 | n/a |
| 12:30 | XLK | 158.82 / 158.83 | 160.19 / 160.19 | 155.38 / 155.38 | 158.74 / 158.74 | +0 / +0 | 1.59 / 1.59 | n/a |
| 13:00 | XLK | 159.59 / 159.60 | 160.65 / 160.65 | 154.92 / 154.92 | 158.78 / 158.78 | +0 / +0 | 1.59 / 1.59 | n/a |
| 13:30 | XLK | 159.12 / 159.10 | 160.55 / 160.55 | 155.02 / 155.02 | 158.81 / 158.82 | +0 / +0 | 1.59 / 1.59 | n/a |
| 14:00 | XLK | 158.99 / 159.02 | 160.63 / 160.63 | 154.94 / 154.94 | 158.86 / 158.86 | +0 / +0 | 1.59 / 1.59 | n/a |
| 14:30 | XLK | 159.39 / 159.35 | 160.81 / 160.81 | 154.77 / 154.77 | 158.89 / 158.89 | +0 / +0 | 1.59 / 1.59 | n/a |
| 15:00 | XLK | 159.24 / 159.17 | 161.05 / 161.05 | 154.53 / 154.53 | 158.90 / 158.91 | +0 / +0 | 1.59 / 1.59 | n/a |
| 15:30 | XLK | 159.50 / 159.49 | 161.12 / 161.12 | 154.46 / 154.46 | 158.95 / 158.95 | +0 / +0 | 1.59 / 1.59 | n/a |
| 10:00 | SMH | 423.59 / 423.32 | 431.88 / 431.88 | 419.26 / 419.26 | 427.26 / 427.18 | +0 / +0 | 0.96 / 0.96 | n/a |
| 10:30 | SMH | 422.92 / 422.88 | 433.84 / 433.84 | 417.33 / 417.33 | 426.14 / 426.05 | +0 / +0 | 0.96 / 0.96 | n/a |
| 11:00 | SMH | 420.58 / 420.62 | 435.33 / 435.33 | 415.85 / 415.85 | 425.11 / 425.15 | +0 / +0 | 0.96 / 0.96 | n/a |
| 11:30 | SMH | 420.31 / 420.43 | 435.77 / 435.77 | 415.41 / 415.41 | 424.15 / 424.11 | +0 / +0 | 0.96 / 0.96 | n/a |
| 12:00 | SMH | 421.64 / 421.51 | 436.35 / 436.35 | 414.84 / 414.84 | 423.77 / 423.74 | +0 / +0 | 0.96 / 0.96 | n/a |
| 12:30 | SMH | 422.01 / 422.05 | 435.42 / 435.42 | 415.76 / 415.76 | 423.40 / 423.48 | +0 / +0 | 0.96 / 0.96 | n/a |
| 13:00 | SMH | 424.06 / 424.06 | 437.00 / 437.00 | 414.19 / 414.19 | 423.44 / 423.43 | +0 / +0 | 0.96 / 0.96 | n/a |
| 13:30 | SMH | 422.07 / 421.98 | 436.18 / 436.18 | 415.01 / 415.01 | 423.46 / 423.44 | +0 / +0 | 0.96 / 0.96 | n/a |
| 14:00 | SMH | 423.38 / 423.38 | 436.51 / 436.51 | 414.68 / 414.68 | 423.43 / 423.43 | +0 / +0 | 0.96 / 0.96 | n/a |
| 14:30 | SMH | 423.74 / 423.78 | 437.23 / 437.23 | 413.97 / 413.97 | 423.50 / 423.52 | +0 / +0 | 0.96 / 0.96 | n/a |
| 15:00 | SMH | 422.38 / 422.20 | 438.22 / 438.22 | 412.99 / 412.99 | 423.44 / 423.44 | +0 / +0 | 0.96 / 0.96 | n/a |
| 15:30 | SMH | 423.26 / 423.29 | 438.44 / 438.44 | 412.76 / 412.76 | 423.44 / 423.45 | +0 / +0 | 0.96 / 0.96 | n/a |
| 10:00 | TSLA | 356.60 / 356.60 | 372.53 / 372.53 | 355.67 / 355.67 | 357.32 / 357.36 | +0 / +0 | 1.14 / 1.14 | n/a |
| 10:30 | TSLA | 358.14 / 357.96 | 374.10 / 374.10 | 354.14 / 354.14 | 357.38 / 357.41 | +0 / +0 | 1.14 / 1.14 | n/a |
| 11:00 | TSLA | 356.22 / 356.26 | 373.96 / 373.96 | 354.27 / 354.27 | 357.59 / 357.59 | +0 / +0 | 1.14 / 1.14 | n/a |
| 11:30 | TSLA | 356.57 / 356.62 | 374.47 / 374.47 | 353.77 / 353.77 | 357.46 / 357.46 | +0 / +0 | 1.14 / 1.14 | n/a |
| 12:00 | TSLA | 355.79 / 355.69 | 374.94 / 374.94 | 353.31 / 353.31 | 357.33 / 357.32 | +0 / +0 | 1.14 / 1.14 | n/a |
| 12:30 | TSLA | 356.20 / 356.20 | 374.10 / 374.10 | 354.13 / 354.13 | 357.26 / 357.26 | +0 / +0 | 1.14 / 1.14 | n/a |
| 13:00 | TSLA | 359.00 / 358.97 | 374.15 / 374.15 | 354.08 / 354.08 | 357.32 / 357.31 | +0 / +0 | 1.14 / 1.14 | n/a |
| 13:30 | TSLA | 357.89 / 357.79 | 374.38 / 374.38 | 353.86 / 353.86 | 357.36 / 357.36 | +0 / +0 | 1.14 / 1.14 | n/a |
| 14:00 | TSLA | 359.49 / 359.58 | 374.51 / 374.51 | 353.73 / 353.73 | 357.41 / 357.42 | +0 / +0 | 1.14 / 1.14 | n/a |
| 14:30 | TSLA | 360.77 / 360.84 | 375.17 / 375.17 | 353.09 / 353.09 | 357.70 / 357.74 | +0 / +0 | 1.14 / 1.14 | n/a |
| 15:00 | TSLA | 361.15 / 361.18 | 375.28 / 375.28 | 352.98 / 352.98 | 357.86 / 357.89 | +0 / +0 | 1.14 / 1.14 | n/a |
| 15:30 | TSLA | 365.40 / 365.37 | 375.39 / 375.39 | 352.87 / 352.87 | 358.67 / 358.70 | +0 / +0 | 1.14 / 1.14 | n/a |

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
