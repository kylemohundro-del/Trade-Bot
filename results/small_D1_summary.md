# Small moves, group D1: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 279 QQQ opening range 1 min, stop orders, chand 1.0 | 1.00 | 0.31 | 0.36 | -0.79 |
| 279 QQQ opening range 1 min, stop orders, VWAP exit | 1.00 | 0.64 | 0.61 | -0.54 |
| 279 QQQ opening range 3 min, stop orders, chand 1.0 | 1.00 | 0.10 | 0.42 | -0.65 |
| 279 QQQ opening range 3 min, stop orders, VWAP exit | 1.00 | 0.63 | 0.67 | -0.40 |
| 279 QQQ opening range 5 min, stop orders, chand 1.0 | 1.00 | -0.28 | 0.24 | -0.86 |
| 279 QQQ opening range 5 min, stop orders, VWAP exit | 1.00 | 0.32 | 0.34 | -0.73 |
| 280 SPY opening range 1 min, stop orders, chand 1.0 | 1.00 | -0.49 | -0.09 | -1.79 |
| 280 SPY opening range 1 min, stop orders, VWAP exit | 1.00 | -0.19 | 0.65 | -0.74 |
| 280 SPY opening range 3 min, stop orders, chand 1.0 | 1.00 | -0.66 | 0.17 | -1.41 |
| 280 SPY opening range 3 min, stop orders, VWAP exit | 1.00 | -0.46 | 0.52 | -0.81 |
| 280 SPY opening range 5 min, stop orders, chand 1.0 | 1.00 | -0.72 | -0.06 | -1.66 |
| 280 SPY opening range 5 min, stop orders, VWAP exit | 1.00 | -0.47 | 0.14 | -1.19 |
| 281 XLK opening range 1 min, stop orders, chand 1.0 | 1.00 | -1.80 | 0.20 | -0.60 |
| 281 XLK opening range 1 min, stop orders, VWAP exit | 1.00 | -0.83 | -0.66 | -1.54 |
| 281 XLK opening range 3 min, stop orders, chand 1.0 | 1.00 | -1.46 | 0.20 | -0.59 |
| 281 XLK opening range 3 min, stop orders, VWAP exit | 1.00 | -0.89 | -0.29 | -1.08 |
| 281 XLK opening range 5 min, stop orders, chand 1.0 | 0.99 | -2.04 | 0.54 | -0.28 |
| 281 XLK opening range 5 min, stop orders, VWAP exit | 0.99 | -1.22 | -0.11 | -0.86 |
| 282 SMH opening range 1 min, stop orders, chand 1.0 | 1.00 | -0.26 | -1.31 | -1.91 |
| 282 SMH opening range 1 min, stop orders, VWAP exit | 1.00 | -0.94 | -0.41 | -0.96 |
| 282 SMH opening range 3 min, stop orders, chand 1.0 | 0.99 | -0.37 | -0.77 | -1.33 |
| 282 SMH opening range 3 min, stop orders, VWAP exit | 0.99 | -0.57 | -0.15 | -0.61 |
| 282 SMH opening range 5 min, stop orders, chand 1.0 | 0.99 | -0.27 | -0.24 | -0.81 |
| 282 SMH opening range 5 min, stop orders, VWAP exit | 0.99 | -0.23 | 0.18 | -0.27 |
| 283 TSLA opening range 1 min, stop orders, chand 1.0 | 1.00 | 0.13 | 0.22 | -0.82 |
| 283 TSLA opening range 1 min, stop orders, VWAP exit | 1.00 | 0.60 | 0.64 | -0.15 |
| 283 TSLA opening range 3 min, stop orders, chand 1.0 | 1.00 | 0.54 | 0.35 | -0.68 |
| 283 TSLA opening range 3 min, stop orders, VWAP exit | 1.00 | 0.92 | 1.33 | 0.66 |
| 283 TSLA opening range 5 min, stop orders, chand 1.0 | 0.99 | 0.58 | 0.21 | -0.85 |
| 283 TSLA opening range 5 min, stop orders, VWAP exit | 0.99 | 1.05 | 1.33 | 0.65 |
