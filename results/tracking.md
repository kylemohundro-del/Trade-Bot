# Paper vs backtest tracking

The paper test started 2026-12-07: day 7 of 40. The tables count from that day; the warm-up days before it are at the bottom.

Each row re-runs the backtest on the days the bot ran. Good tracking: correlation near 1, small gap per day, no missed days.

Dollar figures are daily returns times the seat's capital on that day. The last column is the whole gap per dollar bought or sold (1 bp = 0.01%): above zero means paper did better than the backtest. It mixes two things: what fills cost, and trades the free data feed added, removed or moved. The fill-cost table below shows the first one alone. The backtest's profit is gone if real fills run about 2.4 bp worse on every buy and sell for QQQ, about 5 bp for TSLA (cost stress tables in results/basket_summary.md and basket_megacaps_summary.md).

| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days | Gap, bp of traded value |
|---|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 7 | 114 | 153 | -6 | 0.99 | 0 | 2 | -1.5 |
| mom_qqq (QQQ) | 7 | 360 | 550 | -27 | 1.00 | 0 | 0 | -1.2 |
| mom_xlk (XLK) | 7 | 2 | 25 | -3 | 0.99 | 0 | 0 | -2.0 |
| mom_smh (SMH) | 7 | -75 | -50 | -4 | 0.36 | 0 | 0 | -4.0 |
| mom_tsla (TSLA) | 7 | -143 | -179 | +5 | 0.90 | 0 | 0 | +4.4 |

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

## Decisions on 2026-12-15: bot / backtest

Bot values come from free real-time data at the moment it ran (a late run shows its clock time); backtest values come from full-market minute bars at the scheduled time. Close location is the QQQ entry filter (Studies 71/83). The backtest's value is rebuilt from the same mix of bars the bot uses (IEX for the newest 15 minutes, full market before that), so the two should agree; a **differs** there means the bot's real-time bars arrived late or changed afterwards.

| Time | Symbol | Price | Upper band | Lower band | VWAP | Target | Leverage | Close location |
|---|---|---|---|---|---|---|---|---|
| 10:00 | SPY | 697.69 / 697.69 | 703.43 / 703.43 | 695.16 / 695.16 | 699.79 / 699.84 | +0 / +0 | 4.00 / 4.00 | n/a |
| 10:30 | SPY | 695.45 / 695.56 | 703.20 / 703.20 | 695.39 / 695.39 | 697.98 / 698.08 | +0 / +0 | 4.00 / 4.00 | n/a |
| 10:00 | QQQ | 633.71 / 633.63 | 640.80 / 640.80 | 628.35 / 628.35 | 636.18 / 636.56 | +0 / +0 | 3.38 / 3.38 | 0.39 / 0.39 |
| 10:30 | QQQ | 632.92 / 632.92 | 640.74 / 640.74 | 628.41 / 628.41 | 634.85 / 634.87 | +0 / +0 | 3.38 / 3.38 | 0.44 / 0.44 |
| 10:00 | XLK | 153.33 / 153.28 | 155.44 / 155.44 | 152.12 / 152.12 | 154.08 / 154.13 | +0 / +0 | 2.59 / 2.59 | n/a |
| 10:30 | XLK | 153.23 / 153.22 | 155.46 / 155.46 | 152.09 / 152.09 | 153.75 / 153.76 | +0 / +0 | 2.59 / 2.59 | n/a |
| 10:00 | SMH | 415.75 / 415.65 | 421.88 / 421.88 | 409.94 / 409.94 | 419.28 / 419.06 | +0 / +0 | 1.51 / 1.51 | n/a |
| 10:30 | SMH | 414.75 / 414.83 | 422.65 / 422.65 | 409.18 / 409.18 | 417.37 / 417.26 | +0 / +0 | 1.51 / 1.51 | n/a |
| 10:00 | TSLA | 375.25 / 375.30 | 380.63 / 380.63 | 357.80 / 357.80 | 375.79 / 375.85 | +0 / +0 | 1.54 / 1.54 | n/a |
| 10:30 | TSLA | 370.42 / 370.91 | 380.60 / 380.60 | 357.83 / 357.83 | 375.01 / 375.17 | +0 / +0 | 1.54 / 1.54 | n/a |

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
