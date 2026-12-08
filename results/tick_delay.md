# What the order delay costs: a check on trade-by-trade prices

2025-12-09 to 2026-12-07 (250 trading days). Every fill of the rule each seat went live with on Dec 7, at the bot's size. A realism check: no new trials, nothing in the bot changed.

## The answer

The saving from sending at 5 seconds is -$186 per 40 trading days, inside what luck explains (±$558). By the rule written before the run, the delay stays as it is.

The backtest fills at the close of the bar that triggered the order. The bot's order goes out about 20 seconds later at a half-hour decision, about 17 for a minute exit and about 3 for the 15:55 close-out. **Cost** is counted against us: above zero means waiting made the fill worse, below zero means waiting helped. 1 bp is 0.01% of the money traded. Every ± is two standard errors with each trading day as one observation: a number smaller than its ± could be luck. The half spread a market order pays is not included; it is the same at any delay.

| Seat | Fills | Cost today, bp a fill | Cost at 5 seconds, bp a fill | Cost today, $ per 40 days | Cost at 5 seconds, $ per 40 days | Faster orders save, $ per 40 days | ± |
|---|---|---|---|---|---|---|---|
| QQQ ($60,000) | 430 | -0.24 ± 0.50 | -0.17 ± 0.40 | -$327 | -$209 | -$118 | $482 |
| SPY ($5,000) | 570 | -0.19 ± 0.28 | -0.10 ± 0.22 | -$32 | -$18 | -$14 | $34 |
| XLK ($5,000) | 466 | -0.43 ± 0.57 | -0.30 ± 0.46 | -$44 | -$24 | -$20 | $49 |
| SMH ($5,000) | 444 | -0.88 ± 0.82 | -0.93 ± 0.58 | -$67 | -$65 | -$2 | $49 |
| TSLA ($5,000) | 515 | +0.64 ± 0.89 | +0.90 ± 0.67 | +$62 | +$93 | -$31 | $57 |
| **All seats** | 2,425 | -0.19 ± 0.41 | -0.09 ± 0.33 | -$409 | -$223 | **-$186** | $558 |

Money traded per 40 days at the bot's size: $20,544,060 (all seats, buys plus sells), so 1 bp on every fill is $2,054 per 40 days.

## Second by second

Cost in bp a fill at each delay. Decisions and minute exits; the 15:55 close-out is left out.

| Seat | Fills | 1s | 2s | 3s | 5s | 7s | 10s | 15s | 20s | 25s | 30s | 45s | 60s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QQQ | 355 | +0.25 ± 0.21 | +0.14 ± 0.28 | +0.08 ± 0.32 | +0.11 ± 0.37 | +0.17 ± 0.41 | +0.04 ± 0.41 | +0.12 ± 0.50 | -0.01 ± 0.55 | -0.07 ± 0.57 | +0.01 ± 0.56 | +0.04 ± 0.70 | -0.02 ± 0.79 |
| SPY | 495 | +0.10 ± 0.12 | +0.02 ± 0.15 | -0.04 ± 0.16 | -0.11 ± 0.21 | -0.03 ± 0.23 | -0.11 ± 0.24 | -0.17 ± 0.27 | -0.24 ± 0.30 | -0.29 ± 0.32 | -0.36 ± 0.34 | -0.39 ± 0.37 | -0.36 ± 0.42 |
| XLK | 397 | +0.27 ± 0.21 | +0.13 ± 0.32 | +0.07 ± 0.36 | +0.02 ± 0.42 | +0.03 ± 0.48 | -0.06 ± 0.47 | +0.03 ± 0.55 | -0.19 ± 0.61 | -0.42 ± 0.64 | -0.32 ± 0.61 | -0.47 ± 0.79 | -0.32 ± 0.82 |
| SMH | 381 | +0.26 ± 0.32 | +0.18 ± 0.41 | -0.11 ± 0.47 | -0.03 ± 0.54 | -0.20 ± 0.58 | +0.00 ± 0.63 | +0.20 ± 0.79 | -0.02 ± 0.86 | -0.03 ± 0.95 | -0.14 ± 0.98 | -0.18 ± 1.06 | +0.05 ± 1.10 |
| TSLA | 433 | +0.13 ± 0.21 | +0.19 ± 0.25 | -0.07 ± 0.36 | -0.15 ± 0.49 | -0.31 ± 0.58 | -0.26 ± 0.66 | -0.45 ± 0.82 | -0.42 ± 0.87 | -0.48 ± 0.94 | -0.60 ± 1.12 | -0.56 ± 1.38 | -0.28 ± 1.49 |
| All seats | 2,061 | +0.19 ± 0.14 | +0.13 ± 0.20 | -0.02 ± 0.23 | -0.04 ± 0.28 | -0.08 ± 0.32 | -0.08 ± 0.32 | -0.07 ± 0.37 | -0.19 ± 0.42 | -0.27 ± 0.47 | -0.30 ± 0.49 | -0.33 ± 0.57 | -0.20 ± 0.60 |

## QQQ by kind of order

| Order | Fills | 2s | 5s | 10s | 15s | 20s | 30s | 60s |
|---|---|---|---|---|---|---|---|---|
| decision entry | 215 | +0.38 ± 0.40 | +0.25 ± 0.54 | +0.14 ± 0.63 | +0.49 ± 0.76 | +0.34 ± 0.81 | +0.31 ± 0.81 | +0.13 ± 1.08 |
| decision exit | 50 | -0.34 ± 0.42 | +0.01 ± 0.48 | +0.10 ± 0.67 | -0.31 ± 0.70 | -0.10 ± 0.80 | +0.15 ± 0.95 | +0.33 ± 1.25 |
| minute exit | 90 | -0.16 ± 0.35 | -0.17 ± 0.49 | -0.20 ± 0.57 | -0.53 ± 0.72 | -0.81 ± 0.79 | -0.77 ± 0.92 | -0.55 ± 1.44 |
| close-out | 75 | -1.43 ± 1.39 | -1.31 ± 1.52 | -1.50 ± 1.93 | -1.43 ± 1.94 | -1.10 ± 1.92 | -1.06 ± 1.95 | -0.96 ± 2.14 |

## All seats by kind of order

| Order | Fills | 2s | 5s | 10s | 15s | 20s | 30s | 60s |
|---|---|---|---|---|---|---|---|---|
| decision entry | 1,213 | +0.26 ± 0.31 | -0.03 ± 0.45 | -0.17 ± 0.52 | -0.00 ± 0.61 | -0.14 ± 0.66 | -0.27 ± 0.73 | -0.39 ± 0.90 |
| decision exit | 279 | -0.17 ± 0.21 | -0.16 ± 0.36 | +0.17 ± 0.40 | -0.02 ± 0.47 | -0.02 ± 0.50 | +0.38 ± 0.63 | +0.69 ± 0.88 |
| minute exit | 569 | -0.01 ± 0.22 | +0.00 ± 0.29 | -0.03 ± 0.43 | -0.24 ± 0.52 | -0.37 ± 0.58 | -0.68 ± 0.72 | -0.23 ± 0.92 |
| close-out | 364 | -0.22 ± 1.52 | -0.25 ± 1.63 | -0.66 ± 2.04 | -0.76 ± 2.17 | -0.45 ± 2.14 | -0.45 ± 2.17 | -0.51 ± 2.35 |

"decision entry" and "decision exit": orders at a half-hour decision. "minute exit": the watcher closing a position the minute price crosses VWAP. "close-out": the 15:55 exit.

## Checks

- The closing price read from trades against the minute bar's close: median gap 0.07 bp, 0.1% of fills more than 5 bp apart.
- The 60-second move read from trades against the move to the next minute bar's close: correlation 0.996 over 2,425 fills, median gap 0.21 bp.
- Fills priced: 2,425 of 2,426. Median trades in a fill's window: 1,441. Price feed: sip.
- Problems: 0
