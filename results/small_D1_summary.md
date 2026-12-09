# Small moves, group D1: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 279 QQQ opening range 1 min, stop orders, chand 1.0 | 1.00 | 0.30 | 0.44 | -0.72 |
| 279 QQQ opening range 1 min, stop orders, VWAP exit | 1.00 | 0.64 | 0.59 | -0.56 |
| 279 QQQ opening range 3 min, stop orders, chand 1.0 | 1.00 | 0.10 | 0.54 | -0.53 |
| 279 QQQ opening range 3 min, stop orders, VWAP exit | 1.00 | 0.61 | 0.70 | -0.36 |
| 279 QQQ opening range 5 min, stop orders, chand 1.0 | 1.00 | -0.24 | 0.35 | -0.75 |
| 279 QQQ opening range 5 min, stop orders, VWAP exit | 1.00 | 0.30 | 0.37 | -0.70 |
| 280 SPY opening range 1 min, stop orders, chand 1.0 | 1.00 | -0.50 | 0.15 | -1.52 |
| 280 SPY opening range 1 min, stop orders, VWAP exit | 1.00 | -0.20 | 0.78 | -0.60 |
| 280 SPY opening range 3 min, stop orders, chand 1.0 | 1.00 | -0.67 | 0.37 | -1.20 |
| 280 SPY opening range 3 min, stop orders, VWAP exit | 1.00 | -0.47 | 0.62 | -0.71 |
| 280 SPY opening range 5 min, stop orders, chand 1.0 | 1.00 | -0.72 | 0.12 | -1.46 |
| 280 SPY opening range 5 min, stop orders, VWAP exit | 1.00 | -0.49 | 0.25 | -1.09 |
| 281 XLK opening range 1 min, stop orders, chand 1.0 | 1.00 | -1.78 | 0.23 | -0.56 |
| 281 XLK opening range 1 min, stop orders, VWAP exit | 1.00 | -0.82 | -0.60 | -1.47 |
| 281 XLK opening range 3 min, stop orders, chand 1.0 | 1.00 | -1.45 | 0.23 | -0.56 |
| 281 XLK opening range 3 min, stop orders, VWAP exit | 1.00 | -0.90 | -0.22 | -1.01 |
| 281 XLK opening range 5 min, stop orders, chand 1.0 | 0.99 | -2.05 | 0.58 | -0.24 |
| 281 XLK opening range 5 min, stop orders, VWAP exit | 0.99 | -1.23 | -0.04 | -0.80 |
| 282 SMH opening range 1 min, stop orders, chand 1.0 | 1.00 | -0.26 | -1.30 | -1.90 |
| 282 SMH opening range 1 min, stop orders, VWAP exit | 1.00 | -0.93 | -0.40 | -0.95 |
| 282 SMH opening range 3 min, stop orders, chand 1.0 | 0.99 | -0.37 | -0.77 | -1.33 |
| 282 SMH opening range 3 min, stop orders, VWAP exit | 0.99 | -0.58 | -0.14 | -0.61 |
| 282 SMH opening range 5 min, stop orders, chand 1.0 | 0.99 | -0.28 | -0.25 | -0.82 |
| 282 SMH opening range 5 min, stop orders, VWAP exit | 0.99 | -0.24 | 0.18 | -0.27 |
| 283 TSLA opening range 1 min, stop orders, chand 1.0 | 1.00 | 0.12 | 0.29 | -0.75 |
| 283 TSLA opening range 1 min, stop orders, VWAP exit | 1.00 | 0.58 | 0.68 | -0.12 |
| 283 TSLA opening range 3 min, stop orders, chand 1.0 | 1.00 | 0.54 | 0.37 | -0.66 |
| 283 TSLA opening range 3 min, stop orders, VWAP exit | 1.00 | 0.91 | 1.34 | 0.67 |
| 283 TSLA opening range 5 min, stop orders, chand 1.0 | 0.99 | 0.59 | 0.19 | -0.87 |
| 283 TSLA opening range 5 min, stop orders, VWAP exit | 0.99 | 1.04 | 1.31 | 0.63 |
