# Paper vs backtest tracking

The paper test started 2026-12-07: day 9 of 40. The tables count from that day; the warm-up days before it are at the bottom.

Each row re-runs the backtest on the days the bot ran. Good tracking: correlation near 1, small gap per day, no missed days.

Dollar figures are daily returns times the seat's capital on that day. The last column is the whole gap per dollar bought or sold (1 bp = 0.01%): above zero means paper did better than the backtest. It mixes two things: what fills cost, and trades the free data feed added, removed or moved. The fill-cost table below shows the first one alone. The backtest's profit is gone if real fills run about 2.4 bp worse on every buy and sell for QQQ, about 5 bp for TSLA (cost stress tables in results/basket_summary.md and basket_megacaps_summary.md).

| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |
|---|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 9 | 318 | 263 | +6 | 0.97 | 0 | 2 | +1.1 |
| mom_qqq (QQQ) | 9 | 3,262 | 2,937 | +36 | 0.99 | 0 | 0 | +1.6 |
| mom_xlk (XLK) | 9 | 2 | 217 | -24 | 0.50 | 1 | 0 | -18.8 |
| mom_smh (SMH) | 9 | -51 | 101 | -17 | 0.31 | 1 | 0 | -19.3 |
| mom_tsla (TSLA) | 9 | -247 | -335 | +10 | 0.79 | 1 | 0 | +7.9 |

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
| mom_shares (SPY) | 28 | -0.1 ± 3.1 | -0.8 ± 2.4 | -$51.44 | 22s | 24s |
| mom_qqq (QQQ) | 14 | -0.8 ± 3.6 | -0.3 ± 4.6 | -$235.09 | 22s | 24s |
| mom_xlk (XLK) | 14 | +0.6 ± 2.4 | +1.7 ± 2.0 | +$19.12 | 25s | 26s |
| mom_smh (SMH) | 16 | -1.4 ± 7.8 | -3.3 ± 7.8 | -$22.96 | 24s | 26s |
| mom_tsla (TSLA) | 18 | -1.9 ± 6.5 | -1.4 ± 5.2 | -$11.60 | 20s | 22s |
| **All seats** | 90 | -1.1 (by dollars) | -1.1 (by dollars) | -$301.97 | 22s | 24s |

| Kind of order | Orders | Cost vs the price the bot saw, bp | Cost vs the full-market close, bp | Same in dollars | Sent after (middle order) | Filled after |
|---|---|---|---|---|---|---|
| entry at a half-hour decision | 45 | -1.6 ± 4.5 | -0.9 ± 5.1 | -$87.93 | 24s | 27s |
| exit at a half-hour decision | 15 | +1.1 ± 1.3 | +0.9 ± 1.4 | -$4.22 | 23s | 26s |
| minute exit (VWAP cross) | 19 | +0.0 ± 1.0 | +0.1 ± 1.4 | -$27.60 | 17s | 19s |
| 15:55 close-out | 11 | n/a | -4.9 ± 2.7 | -$182.21 | 1s | 5s |

Orders on 2026-12-17:

| Time | Seat | Order | Fill | Bot saw | Full-market close | Cost vs bot, bp | Cost vs full market, bp | Sent after |
|---|---|---|---|---|---|---|---|---|
| 10:00:15 | mom_qqq | buy 308 QQQ, entry at a half-hour decision | 656.6296 | 657.64 | 657.52 | -15.4 | -13.5 | 45s |
| 10:00:15 | mom_shares | buy 28 SPY, entry at a half-hour decision | 710.3250 | 710.90 | 710.82 | -8.1 | -7.0 | 31s |
| 15:55:00 | mom_qqq | sell 308 QQQ, 15:55 close-out | 666.0529 | n/a | 665.28 | n/a | -11.6 | 19s |
| 15:55:00 | mom_shares | sell 28 SPY, 15:55 close-out | 717.4718 | n/a | 717.34 | n/a | -1.8 | 1s |

## Decisions on 2026-12-17: bot / backtest

Bot values come from free real-time data at the moment it ran (a late run shows its clock time); backtest values come from full-market minute bars at the scheduled time. Close location is the QQQ entry filter (Studies 71/83). The backtest's value is rebuilt from the same mix of bars the bot uses (IEX for the newest 15 minutes, full market before that), so the two should agree; a **differs** there means the bot's real-time bars arrived late or changed afterwards.

| Time | Symbol | Price | Upper band | Lower band | VWAP | Target | Leverage | Close location |
|---|---|---|---|---|---|---|---|---|
| 10:00 | SPY | 710.90 / 710.82 | 707.31 / 707.31 | 693.74 / 693.74 | 708.23 / 708.08 | +1 / +1 | 4.00 / 4.00 | n/a |
| 10:30 | SPY | 711.92 / 711.90 | 707.10 / 707.10 | 693.95 / 693.95 | 709.79 / 709.55 | +1 / +1 | 4.00 / 4.00 | n/a |
| 11:00 | SPY | 712.17 / 712.19 | 707.94 / 707.94 | 693.11 / 693.11 | 709.96 / 710.07 | +1 / +1 | 4.00 / 4.00 | n/a |
| 11:30 | SPY | 714.43 / 714.45 | 708.02 / 708.02 | 693.03 / 693.03 | 710.85 / 710.78 | +1 / +1 | 4.00 / 4.00 | n/a |
| 12:00 | SPY | 715.72 / 715.65 | 707.84 / 707.84 | 693.22 / 693.22 | 711.47 / 711.45 | +1 / +1 | 4.00 / 4.00 | n/a |
| 12:30 | SPY | 715.35 / 715.42 | 708.61 / 708.61 | 692.45 / 692.45 | 711.98 / 711.94 | +1 / +1 | 4.00 / 4.00 | n/a |
| 13:00 | SPY | 716.62 / 716.65 | 709.40 / 709.40 | 691.68 / 691.68 | 712.36 / 712.37 | +1 / +1 | 4.00 / 4.00 | n/a |
| 13:30 | SPY | 717.59 / 717.67 | 709.07 / 709.07 | 692.00 / 692.00 | 712.73 / 712.70 | +1 / +1 | 4.00 / 4.00 | n/a |
| 14:00 | SPY | 717.10 / 717.09 | 709.37 / 709.37 | 691.70 / 691.70 | 712.90 / 712.95 | +1 / +1 | 4.00 / 4.00 | n/a |
| 14:30 | SPY | 716.33 / 716.23 | 709.58 / 709.58 | 691.50 / 691.50 | 713.26 / 713.26 | +1 / +1 | 4.00 / 4.00 | n/a |
| 15:00 | SPY | 718.21 / 718.17 | 709.46 / 709.46 | 691.61 / 691.61 | 713.45 / 713.52 | +1 / +1 | 4.00 / 4.00 | n/a |
| 15:30 | SPY | 718.53 / 718.58 | 710.19 / 710.19 | 690.90 / 690.90 | 713.89 / 713.89 | +1 / +1 | 4.00 / 4.00 | n/a |
| 10:00 | QQQ | 657.64 / 657.52 | 654.54 / 654.54 | 635.04 / 635.04 | 654.75 / 654.65 | +1 / +1 | 3.35 / 3.35 | 0.60 / 0.60 |
| 10:30 | QQQ | 658.63 / 658.61 | 653.76 / 653.76 | 635.81 / 635.81 | 656.77 / 656.38 | +1 / +1 | 3.35 / 3.35 | 0.44 / 0.44 |
| 11:00 | QQQ | 658.97 / 659.08 | 654.75 / 654.75 | 634.83 / 634.83 | 656.91 / 656.95 | +1 / +1 | 3.35 / 3.35 | 0.57 / 0.57 |
| 11:30 | QQQ | 662.20 / 662.20 | 654.74 / 654.74 | 634.85 / 634.85 | 657.67 / 657.64 | +1 / +1 | 3.35 / 3.35 | 0.79 / 0.79 |
| 12:00 | QQQ | 663.25 / 663.17 | 654.11 / 654.11 | 635.47 / 635.47 | 658.27 / 658.44 | +1 / +1 | 3.35 / 3.35 | 0.48 / 0.48 |
| 12:30 | QQQ | 662.95 / 663.07 | 655.23 / 655.23 | 634.37 / 634.37 | 659.07 / 659.07 | +1 / +1 | 3.35 / 3.35 | 0.54 / 0.54 |
| 13:00 | QQQ | 664.38 / 664.36 | 656.24 / 656.24 | 633.37 / 633.37 | 659.48 / 659.51 | +1 / +1 | 3.35 / 3.35 | 0.61 / 0.61 |
| 13:30 | QQQ | 665.30 / 665.38 | 655.84 / 655.84 | 633.77 / 633.77 | 660.00 / 660.15 | +1 / +1 | 3.35 / 3.35 | 0.51 / 0.51 |
| 14:00 | QQQ | 665.05 / 665.02 | 656.00 / 656.00 | 633.60 / 633.60 | 660.43 / 660.46 | +1 / +1 | 3.35 / 3.35 | 0.51 / 0.51 |
| 14:30 | QQQ | 663.51 / 663.50 | 655.65 / 655.65 | 633.95 / 633.95 | 660.73 / 660.67 | +1 / +1 | 3.35 / 3.35 | 0.55 / 0.55 |
| 15:00 | QQQ | 666.04 / 665.99 | 656.11 / 656.11 | 633.50 / 633.50 | 661.06 / 660.99 | +1 / +1 | 3.35 / 3.35 | 0.63 / 0.63 |
| 15:30 | QQQ | 666.42 / 666.45 | 656.50 / 656.50 | 633.11 / 633.11 | 661.33 / 661.38 | +1 / +1 | 3.35 / 3.35 | 0.68 / 0.68 |
| 10:00 | XLK | 162.29 / 162.30 | 161.87 / 161.87 | 155.32 / 155.32 | 161.68 / 161.68 | +1 / +1 | 2.58 / 2.58 | n/a |
| 10:30 | XLK | 162.53 / 162.57 | 161.64 / 161.64 | 155.54 / 155.54 | 162.02 / 162.00 | +1 / +1 | 2.58 / 2.58 | n/a |
| 11:00 | XLK | 162.86 / 162.86 | 161.96 / 161.96 | 155.23 / 155.23 | 162.12 / 162.11 | +1 / +1 | 2.58 / 2.58 | n/a |
| 11:30 | XLK | 163.80 / 163.82 | 161.95 / 161.95 | 155.24 / 155.24 | 162.35 / 162.32 | +1 / +1 | 2.58 / 2.58 | n/a |
| 12:00 | XLK | 164.05 / 164.05 | 161.72 / 161.72 | 155.46 / 155.46 | 162.56 / 162.56 | +1 / +1 | 2.58 / 2.58 | n/a |
| 12:30 | XLK | 163.86 / 163.94 | 162.06 / 162.06 | 155.14 / 155.14 | 162.82 / 162.79 | +1 / +1 | 2.58 / 2.58 | n/a |
| 13:00 | XLK | 164.42 / 164.46 | 162.33 / 162.33 | 154.87 / 154.87 | 162.91 / 162.92 | +1 / +1 | 2.58 / 2.58 | n/a |
| 13:30 | XLK | 164.87 / 164.87 | 162.16 / 162.16 | 155.04 / 155.04 | 163.04 / 163.06 | +1 / +1 | 2.58 / 2.58 | n/a |
| 14:00 | XLK | 164.74 / 164.72 | 162.14 / 162.14 | 155.06 / 155.06 | 163.17 / 163.19 | +1 / +1 | 2.58 / 2.58 | n/a |
| 14:30 | XLK | 164.50 / 164.48 | 162.05 / 162.05 | 155.15 / 155.15 | 163.27 / 163.28 | +1 / +1 | 2.58 / 2.58 | n/a |
| 15:00 | XLK | 165.17 / 165.15 | 162.22 / 162.22 | 154.98 / 154.98 | 163.39 / 163.42 | +1 / +1 | 2.58 / 2.58 | n/a |
| 15:30 | XLK | 165.22 / 165.27 | 162.28 / 162.28 | 154.92 / 154.92 | 163.57 / 163.57 | +1 / +1 | 2.58 / 2.58 | n/a |
| 10:00 | SMH | 456.27 / 456.28 | 452.55 / 452.55 | 427.30 / 427.30 | 454.15 / 454.16 | +1 / +1 | 1.57 / 1.57 | n/a |
| 10:30 | SMH | 457.42 / 457.55 | 452.58 / 452.58 | 427.27 / 427.27 | 455.46 / 455.61 | +1 / +1 | 1.57 / 1.57 | n/a |
| 11:00 | SMH | 458.08 / 458.26 | 453.50 / 453.50 | 426.39 / 426.39 | 455.88 / 455.99 | +1 / +1 | 1.57 / 1.57 | n/a |
| 11:30 | SMH | 461.47 / 461.45 | 453.57 / 453.57 | 426.32 / 426.32 | 456.74 / 457.10 | +1 / +1 | 1.57 / 1.57 | n/a |
| 12:00 | SMH | 461.73 / 461.65 | 452.78 / 452.78 | 427.09 / 427.09 | 457.54 / 457.64 | +1 / +1 | 1.57 / 1.57 | n/a |
| 12:30 | SMH | 461.19 / 461.25 | 453.43 / 453.43 | 426.46 / 426.46 | 458.05 / 458.06 | +1 / +1 | 1.57 / 1.57 | n/a |
| 13:00 | SMH | 463.38 / 463.38 | 453.99 / 453.99 | 425.92 / 425.92 | 458.30 / 458.37 | +1 / +1 | 1.57 / 1.57 | n/a |
| 13:30 | SMH | 465.02 / 465.10 | 453.19 / 453.19 | 426.68 / 426.68 | 458.74 / 458.75 | +1 / +1 | 1.57 / 1.57 | n/a |
| 14:00 | SMH | 463.92 / 463.91 | 453.21 / 453.21 | 426.66 / 426.66 | 459.10 / 459.18 | +1 / +1 | 1.57 / 1.57 | n/a |
| 14:30 | SMH | 462.73 / 462.74 | 452.68 / 452.68 | 427.18 / 427.18 | 459.41 / 459.43 | +1 / +1 | 1.57 / 1.57 | n/a |
| 15:00 | SMH | 464.80 / 464.90 | 453.62 / 453.62 | 426.27 / 426.27 | 459.65 / 459.70 | +1 / +1 | 1.57 / 1.57 | n/a |
| 15:30 | SMH | 465.71 / 465.83 | 453.20 / 453.20 | 426.68 / 426.68 | 460.35 / 460.35 | +1 / +1 | 1.57 / 1.57 | n/a |
| 10:00 | TSLA | 380.40 / 380.15 | 377.75 / 377.75 | 358.82 / 358.82 | 375.84 / 376.10 | +1 / +1 | 1.54 / 1.54 | n/a |
| 10:30 | TSLA | 378.44 / 378.61 | 377.77 / 377.77 | 358.80 / 358.80 | 377.03 / 377.06 | +1 / +1 | 1.54 / 1.54 | n/a |
| 11:00 | TSLA | 375.24 / 375.28 | 377.87 / 377.87 | 358.70 / 358.70 | 376.99 / 376.99 | +0 / +0 | 1.54 / 1.54 | n/a |
| 11:30 | TSLA | 376.83 / 376.93 | 378.19 / 378.19 | 358.39 / 358.39 | 376.91 / 376.91 | +0 / +0 | 1.54 / 1.54 | n/a |
| 12:00 | TSLA | 377.63 / 377.61 | 378.15 / 378.15 | 358.43 / 358.43 | 377.04 / 377.02 | +0 / +0 | 1.54 / 1.54 | n/a |
| 12:30 | TSLA | 375.84 / 375.87 | 377.96 / 377.96 | 358.61 / 358.61 | 376.96 / 376.98 | +0 / +0 | 1.54 / 1.54 | n/a |
| 13:00 | TSLA | 376.93 / 376.85 | 377.85 / 377.85 | 358.72 / 358.72 | 376.97 / 376.96 | +0 / +0 | 1.54 / 1.54 | n/a |
| 13:30 | TSLA | 377.14 / 377.23 | 378.11 / 378.11 | 358.46 / 358.46 | 376.96 / 376.96 | +0 / +0 | 1.54 / 1.54 | n/a |
| 14:00 | TSLA | 376.86 / 376.86 | 378.04 / 378.04 | 358.53 / 358.53 | 376.96 / 376.95 | +0 / +0 | 1.54 / 1.54 | n/a |
| 14:30 | TSLA | 373.02 / 373.00 | 378.18 / 378.18 | 358.40 / 358.40 | 376.79 / 376.77 | +0 / +0 | 1.54 / 1.54 | n/a |
| 15:00 | TSLA | 374.86 / 374.81 | 378.27 / 378.27 | 358.31 / 358.31 | 376.53 / 376.52 | +0 / +0 | 1.54 / 1.54 | n/a |
| 15:30 | TSLA | 376.47 / 376.48 | 378.53 / 378.53 | 358.06 / 358.06 | 376.51 / 376.50 | +0 / +0 | 1.54 / 1.54 | n/a |

## Options seats: paper fills vs real quotes

Real prices are the bid and ask at the decision minute (Databento); the bot's order goes in about 15 seconds later. Entry gap above zero means the paper account paid more than the real ask; exit gap below zero means it received less than the real bid. Gaps near zero mean paper fills are believable.

| Seat | Days | Trades bot / backtest | Avg r bot / backtest | Entry price vs real ask | Exit price vs real bid |
|---|---|---|---|---|---|
| mom_qqq_long_0dte (QQQ) | 8 | 4 / 3 | -0.072 / -0.001 | -0.3% | -3.4% |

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
