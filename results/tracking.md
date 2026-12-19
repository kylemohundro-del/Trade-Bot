# Paper vs backtest tracking

The paper test started 2026-12-07: day 10 of 40. The tables count from that day; the warm-up days before it are at the bottom.

Each row re-runs the backtest on the days the bot ran. Good tracking: correlation near 1, small gap per day, no missed days.

Dollar figures are daily returns times the seat's capital on that day. The last column is the whole gap per dollar bought or sold (1 bp = 0.01%): above zero means paper did better than the backtest. It mixes two things: what fills cost, and trades the free data feed added, removed or moved. The fill-cost table below shows the first one alone. The backtest's profit is gone if real fills run about 2.4 bp worse on every buy and sell for QQQ, about 5 bp for TSLA (cost stress tables in results/basket_summary.md and basket_megacaps_summary.md).

| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |
|---|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 10 | 384 | 330 | +5 | 0.97 | 0 | 2 | +1.0 |
| mom_qqq (QQQ) | 10 | 4,045 | 3,781 | +26 | 0.99 | 0 | 0 | +1.1 |
| mom_xlk (XLK) | 10 | 13 | 222 | -21 | 0.49 | 1 | 0 | -13.1 |
| mom_smh (SMH) | 10 | -51 | 101 | -15 | 0.30 | 1 | 0 | -19.3 |
| mom_tsla (TSLA) | 10 | -177 | -273 | +10 | 0.89 | 1 | 0 | +7.6 |

Biggest daily gaps:

- mom_shares 2026-12-15: paper -19.80 vs backtest -75.94
- mom_shares 2026-12-07: paper -5.54 vs backtest +18.48
- mom_shares 2026-12-17: paper +200.11 vs backtest +180.19
- mom_qqq 2026-12-17: paper +2,902.37 vs backtest +2,387.25
- mom_qqq 2026-12-10: paper +1,008.80 vs backtest +1,147.66
- mom_qqq 2026-12-14: paper -266.11 vs backtest -190.86
- mom_xlk 2026-12-17: paper +0.00 vs backtest +191.66
- mom_xlk 2026-12-10: paper +85.84 vs backtest +95.98
- mom_xlk 2026-12-11: paper -33.32 vs backtest -23.35
- mom_smh 2026-12-17: paper +0.00 vs backtest +137.26
- mom_smh 2026-12-09: paper -6.26 vs backtest -56.08
- mom_smh 2026-12-10: paper +8.93 vs backtest +36.00
- mom_tsla 2026-12-17: paper +0.00 vs backtest -61.46
- mom_tsla 2026-12-10: paper -36.37 vs backtest -61.37
- mom_tsla 2026-12-07: paper -17.28 vs backtest -32.60

## What the fills cost

Every order the shares seats sent since the test started, beside the price that triggered it. **Cost** above zero means the paper fill was worse than that price (bought higher or sold lower); below zero, better. "Price the bot saw" is its own free-feed price at that moment. "Full-market close" is that minute's close on the whole market, which is where the backtest fills: that column is the cost the backtest does not charge, and the backtest's QQQ profit is gone at about 2.4 bp on every buy and sell. Trades the data feed added or removed are not in this table (it has only orders the bot sent), so it is the fill cost alone. ± is two standard errors and needs three trading days. "Sent after" is the time from the close of the bar to the order reaching Alpaca, from Alpaca's own order records.

| Seat | Orders | Cost vs the price the bot saw, bp | Cost vs the full-market close, bp | Same in dollars | Sent after (middle order) | Filled after |
|---|---|---|---|---|---|---|
| mom_shares (SPY) | 30 | +0.0 ± 2.9 | -0.7 ± 2.2 | -$51.83 | 22s | 24s |
| mom_qqq (QQQ) | 16 | -0.3 ± 3.3 | -0.0 ± 3.9 | -$170.33 | 22s | 24s |
| mom_xlk (XLK) | 18 | +0.3 ± 1.9 | +1.1 ± 1.9 | +$14.13 | 25s | 26s |
| mom_smh (SMH) | 16 | -1.4 ± 7.8 | -3.3 ± 7.8 | -$22.96 | 24s | 26s |
| mom_tsla (TSLA) | 20 | -0.5 ± 6.4 | -1.6 ± 4.7 | -$17.38 | 20s | 22s |
| **All seats** | 100 | -0.5 (by dollars) | -0.8 (by dollars) | -$248.37 | 22s | 24s |

| Kind of order | Orders | Cost vs the price the bot saw, bp | Cost vs the full-market close, bp | Same in dollars | Sent after (middle order) | Filled after |
|---|---|---|---|---|---|---|
| entry at a half-hour decision | 50 | -0.8 ± 4.3 | -0.2 ± 4.7 | +$37.06 | 24s | 29s |
| exit at a half-hour decision | 16 | +0.6 ± 1.6 | +0.4 ± 1.6 | -$11.89 | 23s | 25s |
| minute exit (VWAP cross) | 19 | +0.0 ± 1.0 | +0.1 ± 1.4 | -$27.60 | 17s | 19s |
| 15:55 close-out | 15 | n/a | -5.8 ± 2.7 | -$245.93 | 2s | 14s |

Orders on 2026-12-18:

| Time | Seat | Order | Fill | Bot saw | Full-market close | Cost vs bot, bp | Cost vs full market, bp | Sent after |
|---|---|---|---|---|---|---|---|---|
| 10:00:15 | mom_tsla | buy 21 TSLA, entry at a half-hour decision | 389.2695 | 388.37 | 388.54 | +23.2 | +18.9 | 28s |
| 11:00:15 | mom_shares | buy 27 SPY, entry at a half-hour decision | 724.7900 | 724.62 | 724.60 | +2.3 | +2.6 | 28s |
| 11:30:15 | mom_qqq | buy 264 QQQ, entry at a half-hour decision | 674.1402 | 673.79 | 673.77 | +5.2 | +5.5 | 27s |
| 12:00:15 | mom_xlk | buy 67 XLK, entry at a half-hour decision | 167.5000 | 167.48 | 167.48 | +1.2 | +1.2 | 28s |
| 13:00:15 | mom_xlk | sell 67 XLK, exit at a half-hour decision | 167.1945 | 167.08 | 167.08 | -6.9 | -6.9 | 19s |
| 13:30:15 | mom_xlk | buy 67 XLK, entry at a half-hour decision | 167.6000 | 167.55 | 167.52 | +3.0 | +4.8 | 20s |
| 15:55:00 | mom_qqq | sell 264 QQQ, 15:55 close-out | 677.1049 | n/a | 676.98 | n/a | -1.8 | 22s |
| 15:55:00 | mom_shares | sell 27 SPY, 15:55 close-out | 727.2344 | n/a | 727.03 | n/a | -2.8 | 0s |
| 15:55:00 | mom_tsla | sell 21 TSLA, 15:55 close-out | 392.6200 | n/a | 391.61 | n/a | -25.8 | 65s |
| 15:55:00 | mom_xlk | sell 67 XLK, 15:55 close-out | 168.0700 | n/a | 168.01 | n/a | -3.6 | 48s |

## Decisions on 2026-12-18: bot / backtest

Bot values come from free real-time data at the moment it ran (a late run shows its clock time); backtest values come from full-market minute bars at the scheduled time. Close location is the QQQ entry filter (Studies 71/83). The backtest's value is rebuilt from the same mix of bars the bot uses (IEX for the newest 15 minutes, full market before that), so the two should agree; a **differs** there means the bot's real-time bars arrived late or changed afterwards.

| Time | Symbol | Price | Upper band | Lower band | VWAP | Target | Leverage | Close location |
|---|---|---|---|---|---|---|---|---|
| 10:00 | SPY | 718.13 / 718.10 | 721.56 / 721.56 | 714.51 / 714.51 | 717.62 / 717.43 | +0 / +0 | 4.00 / 4.00 | n/a |
| 10:30 | SPY | 721.60 / 721.60 | 721.63 / 721.63 | 714.43 / 714.43 | 718.18 / 718.17 | +0 / +0 | 4.00 / 4.00 | n/a |
| 11:00 | SPY | 724.62 / 724.60 | 722.66 / 722.66 | 713.41 / 713.41 | 719.59 / 719.86 | +1 / +1 | 4.00 / 4.00 | n/a |
| 11:30 | SPY | 726.10 / 726.12 | 722.92 / 722.92 | 713.15 / 713.15 | 720.53 / 720.66 | +1 / +1 | 4.00 / 4.00 | n/a |
| 12:00 | SPY | 727.31 / 727.34 | 722.82 / 722.82 | 713.25 / 713.25 | 721.31 / 723.24 | +1 / +1 | 4.00 / 4.00 | n/a |
| 12:30 | SPY | 727.99 / 727.98 | 723.56 / 723.56 | 712.52 / 712.52 | 723.63 / 723.87 | +1 / +1 | 4.00 / 4.00 | n/a |
| 13:00 | SPY | 725.72 / 725.70 | 724.32 / 724.32 | 711.76 / 711.76 | 723.68 / 724.00 | +1 / +1 | 4.00 / 4.00 | n/a |
| 13:30 | SPY | 726.23 / 726.24 | 724.10 / 724.10 | 711.98 / 711.98 | 723.73 / 724.08 | +1 / +1 | 4.00 / 4.00 | n/a |
| 14:00 | SPY | 726.77 / 726.80 | 724.36 / 724.36 | 711.72 / 711.72 | 723.84 / 724.20 | +1 / +1 | 4.00 / 4.00 | n/a |
| 14:30 | SPY | 726.14 / 726.14 | 724.46 / 724.46 | 711.62 / 711.62 | 724.01 / 724.34 | +1 / +1 | 4.00 / 4.00 | n/a |
| 15:00 | SPY | 727.30 / 727.37 | 724.48 / 724.48 | 711.60 / 711.60 | 724.14 / 724.47 | +1 / +1 | 4.00 / 4.00 | n/a |
| 15:30 | SPY | 726.55 / 726.56 | 725.21 / 725.21 | 710.87 / 710.87 | 724.28 / 724.60 | +1 / +1 | 4.00 / 4.00 | n/a |
| 10:00 | QQQ | 666.17 / 666.24 | 671.40 / 671.40 | 661.00 / 661.00 | 666.24 / 666.15 | +0 / +0 | 2.93 / 2.93 | 0.53 / 0.53 |
| 10:30 | QQQ | 669.34 / 669.42 | 670.97 / 670.97 | 661.43 / 661.43 | 666.50 / 666.36 | +0 / +0 | 2.93 / 2.93 | 0.58 / 0.58 |
| 11:00 | QQQ | 671.86 / 671.98 | 672.26 / 672.26 | 660.15 / 660.15 | 667.41 / 667.27 | +0 / +0 | 2.93 / 2.93 | 0.55 / 0.55 |
| 11:30 | QQQ | 673.79 / 673.77 | 672.50 / 672.50 | 659.90 / 659.90 | 668.15 / 668.15 | +1 / +1 | 2.93 / 2.93 | 0.57 / 0.57 |
| 12:00 | QQQ | 675.41 / 675.40 | 671.92 / 671.92 | 660.48 / 660.48 | 669.47 / 670.49 | +1 / +1 | 2.93 / 2.93 | 0.58 / 0.58 |
| 12:30 | QQQ | 676.36 / 676.36 | 673.02 / 673.02 | 659.39 / 659.39 | 671.19 / 671.14 | +1 / +1 | 2.93 / 2.93 | 0.50 / 0.50 |
| 13:00 | QQQ | 674.41 / 674.40 | 673.87 / 673.87 | 658.54 / 658.54 | 671.51 / 671.47 | +1 / +1 | 2.93 / 2.93 | 0.44 / 0.44 |
| 13:30 | QQQ | 675.84 / 675.83 | 673.62 / 673.62 | 658.79 / 658.79 | 671.62 / 671.62 | +1 / +1 | 2.93 / 2.93 | 0.54 / 0.54 |
| 14:00 | QQQ | 676.57 / 676.64 | 673.75 / 673.75 | 658.66 / 658.66 | 671.75 / 671.81 | +1 / +1 | 2.93 / 2.93 | 0.54 / 0.53 |
| 14:30 | QQQ | 676.09 / 676.05 | 673.24 / 673.24 | 659.17 / 659.17 | 672.06 / 672.02 | +1 / +1 | 2.93 / 2.93 | 0.43 / 0.43 |
| 15:00 | QQQ | 676.95 / 677.10 | 673.92 / 673.92 | 658.49 / 658.49 | 672.30 / 672.24 | +1 / +1 | 2.93 / 2.93 | 0.55 / 0.55 |
| 15:30 | QQQ | 676.23 / 676.24 | 674.31 / 674.31 | 658.10 / 658.10 | 672.52 / 672.57 | +1 / +1 | 2.93 / 2.93 | 0.50 / 0.50 |
| 10:00 | XLK | 164.73 / 164.86 | 166.68 / 166.68 | 163.88 / 163.88 | 165.19 / 165.31 | +0 / +0 | 2.22 / 2.22 | n/a |
| 10:30 | XLK | 165.78 / 165.79 | 166.53 / 166.53 | 164.02 / 164.02 | 165.26 / 165.25 | +0 / +0 | 2.22 / 2.22 | n/a |
| 11:00 | XLK | 166.46 / 166.48 | 166.95 / 166.95 | 163.61 / 163.61 | 165.36 / 165.36 | +0 / +0 | 2.22 / 2.22 | n/a |
| 11:30 | XLK | 166.90 / 166.86 | 167.03 / 167.03 | 163.53 / 163.53 | 165.54 / 165.54 | +0 / +0 | 2.22 / 2.22 | n/a |
| 12:00 | XLK | 167.48 / 167.48 | 166.83 / 166.83 | 163.73 / 163.73 | 165.73 / 165.74 | +1 / +1 | 2.22 / 2.22 | n/a |
| 12:30 | XLK | 167.88 / 167.89 | 167.18 / 167.18 | 163.38 / 163.38 | 166.03 / 165.96 | +1 / +1 | 2.22 / 2.22 | n/a |
| 13:00 | XLK | 167.08 / 167.08 | 167.41 / 167.41 | 163.15 / 163.15 | 166.09 / 166.07 | +0 / +0 | 2.22 / 2.22 | n/a |
| 13:30 | XLK | 167.55 / 167.52 | 167.28 / 167.28 | 163.28 / 163.28 | 166.13 / 166.13 | +1 / +1 | 2.22 / 2.22 | n/a |
| 14:00 | XLK | 167.79 / 167.85 | 167.27 / 167.27 | 163.29 / 163.29 | 166.20 / 166.19 | +1 / +1 | 2.22 / 2.22 | n/a |
| 14:30 | XLK | 167.75 / 167.74 | 167.14 / 167.14 | 163.42 / 163.42 | 166.26 / 166.28 | +1 / +1 | 2.22 / 2.22 | n/a |
| 15:00 | XLK | 168.04 / 168.06 | 167.38 / 167.38 | 163.18 / 163.18 | 166.36 / 166.36 | +1 / +1 | 2.22 / 2.22 | n/a |
| 15:30 | XLK | 167.78 / 167.76 | 167.44 / 167.44 | 163.12 / 163.12 | 166.49 / 166.49 | +1 / +1 | 2.22 / 2.22 | n/a |
| 10:00 | SMH | 457.31 / 457.59 | 472.77 / 472.77 | 457.09 / 457.09 | 460.30 / 460.11 | +0 / +0 | 1.39 / 1.39 | n/a |
| 10:30 | SMH | 457.92 / 457.82 | 473.13 / 473.13 | 456.73 / 456.73 | 458.05 / 458.01 | +0 / +0 | 1.39 / 1.39 | n/a |
| 11:00 | SMH | 460.88 / 460.76 | 474.37 / 474.37 | 455.51 / 455.51 | 458.35 / 458.42 | +0 / +0 | 1.39 / 1.39 | n/a |
| 11:30 | SMH | 462.19 / 462.12 | 474.86 / 474.86 | 455.03 / 455.03 | 458.86 / 459.03 | +0 / +0 | 1.39 / 1.39 | n/a |
| 12:00 | SMH | 466.05 / 466.11 | 474.07 / 474.07 | 455.80 / 455.80 | 459.65 / 459.75 | +0 / +0 | 1.39 / 1.39 | n/a |
| 12:30 | SMH | 467.89 / 468.13 | 474.74 / 474.74 | 455.14 / 455.14 | 460.62 / 460.83 | +0 / +0 | 1.39 / 1.39 | n/a |
| 13:00 | SMH | 466.24 / 466.27 | 475.25 / 475.25 | 454.64 / 454.64 | 461.59 / 461.61 | +0 / +0 | 1.39 / 1.39 | n/a |
| 13:30 | SMH | 468.80 / 468.50 | 474.84 / 474.84 | 455.04 / 455.04 | 462.03 / 462.05 | +0 / +0 | 1.39 / 1.39 | n/a |
| 14:00 | SMH | 469.77 / 469.75 | 474.76 / 474.76 | 455.12 / 455.12 | 462.44 / 462.51 | +0 / +0 | 1.39 / 1.39 | n/a |
| 14:30 | SMH | 468.67 / 468.57 | 474.08 / 474.08 | 455.79 / 455.79 | 462.85 / 462.87 | +0 / +0 | 1.39 / 1.39 | n/a |
| 15:00 | SMH | 469.70 / 469.75 | 475.20 / 475.20 | 454.69 / 454.69 | 463.05 / 463.09 | +0 / +0 | 1.39 / 1.39 | n/a |
| 15:30 | SMH | 468.71 / 468.63 | 474.80 / 474.80 | 455.08 / 455.08 | 463.61 / 463.61 | +0 / +0 | 1.39 / 1.39 | n/a |
| 10:00 | TSLA | 388.37 / 388.54 | 381.23 / 381.23 | 369.92 / 369.92 | 385.28 / 384.41 | +1 / +1 | 1.59 / 1.59 | n/a |
| 10:30 | TSLA | 388.49 / 388.62 | 380.75 / 380.75 | 370.40 / 370.40 | 385.49 / 385.27 | +1 / +1 | 1.59 / 1.59 | n/a |
| 11:00 | TSLA | 388.15 / 388.33 | 380.58 / 380.58 | 370.57 / 370.57 | 385.75 / 385.63 | +1 / +1 | 1.59 / 1.59 | n/a |
| 11:30 | TSLA | 390.69 / 390.83 | 381.04 / 381.04 | 370.11 / 370.11 | 386.53 / 386.41 | +1 / +1 | 1.59 / 1.59 | n/a |
| 12:00 | TSLA | 390.86 / 390.96 | 380.94 / 380.94 | 370.21 / 370.21 | 386.95 / 386.84 | +1 / +1 | 1.59 / 1.59 | n/a |
| 12:30 | TSLA | 391.73 / 391.69 | 380.64 / 380.64 | 370.52 / 370.52 | 387.59 / 387.30 | +1 / +1 | 1.59 / 1.59 | n/a |
| 13:00 | TSLA | 390.26 / 390.33 | 380.52 / 380.52 | 370.63 / 370.63 | 387.52 / 387.48 | +1 / +1 | 1.59 / 1.59 | n/a |
| 13:30 | TSLA | 389.36 / 389.38 | 380.86 / 380.86 | 370.29 / 370.29 | 387.60 / 387.57 | +1 / +1 | 1.59 / 1.59 | n/a |
| 14:00 | TSLA | 388.79 / 389.22 | 380.86 / 380.86 | 370.29 / 370.29 | 387.66 / 387.63 | +1 / +1 | 1.59 / 1.59 | n/a |
| 14:30 | TSLA | 388.98 / 389.00 | 380.67 / 380.67 | 370.48 / 370.48 | 387.73 / 387.71 | +1 / +1 | 1.59 / 1.59 | n/a |
| 15:00 | TSLA | 389.04 / 389.16 | 380.92 / 380.92 | 370.24 / 370.24 | 387.76 / 387.74 | +1 / +1 | 1.59 / 1.59 | n/a |
| 15:30 | TSLA | 389.39 / 389.34 | 381.30 / 381.30 | 369.85 / 369.85 | 387.81 / 387.78 | +1 / +1 | 1.59 / 1.59 | n/a |

## Options seats: paper fills vs real quotes

Real prices are the bid and ask at the decision minute (Databento); the bot's order goes in about 15 seconds later. Entry gap above zero means the paper account paid more than the real ask; exit gap below zero means it received less than the real bid. Gaps near zero mean paper fills are believable.

| Seat | Days | Trades bot / backtest | Avg r bot / backtest | Entry price vs real ask | Exit price vs real bid |
|---|---|---|---|---|---|
| mom_qqq_long_0dte (QQQ) | 10 | 4 / 5 | -0.072 / +0.531 | -0.3% | -3.4% |

| Time | Contract | Entry: bot / real ask | Exit: bot / real bid | r: bot / backtest | Note |
|---|---|---|---|---|---|
| 2026-12-09 10:00 | QQQ261209C00653000 | 3.95 / 3.97 | 3.43 / 3.45 | -0.13 / -0.19 |  |
| 2026-12-10 11:00 | QQQ261210P00641000 | 3.30 / 3.41 | 5.47 / 6.57 | +0.66 / +0.93 |  |
| 2026-12-11 11:00 | QQQ261211C00640000 | 2.82 / 2.78 | 0.74 / 0.73 | -0.74 / -0.74 |  |
| 2026-12-14 10:00 | QQQ261214C00647000 | 2.51 / 2.48 | 2.32 / 2.27 | -0.08 / +nan | not in backtest |
| 2026-12-17 10:00 | QQQ261217C00658000 | none / 2.21 | none | none / +2.79 | bot did not trade |
| 2026-12-18 12:00 | QQQ261218C00675000 | none / 1.80 | none | none / -0.13 | bot did not trade |

## Before the test started (warm-up days, not counted)

The days the bot ran before 2026-12-07, at the old sizes and rules.

| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |
|---|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 2 | -241 | -282 | +20 | n/a | 0 | 0 | +1.6 |
| mom_qqq (QQQ) | 2 | 26 | 25 | +1 | n/a | 0 | 0 | +0.1 |
| mom_xlk (XLK) | 2 | -12 | 5 | -8 | n/a | 0 | 0 | -1.9 |
| mom_smh (SMH) | 2 | 45 | 48 | -2 | n/a | 0 | 1 | -0.7 |
