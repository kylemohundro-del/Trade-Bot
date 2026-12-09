# Small moves, group F1: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 299 QQQ 15-min channel, stop orders, chand 0.5 | 3.97 | -4.95 | -2.61 | -6.54 |
| 299 QQQ 15-min channel, stop orders, chand 1 | 3.51 | -1.47 | -1.92 | -4.05 |
| 299 QQQ 30-min channel, stop orders, chand 0.5 | 3.96 | -4.58 | -2.38 | -6.44 |
| 299 QQQ 30-min channel, stop orders, chand 1 | 3.45 | -1.11 | -1.58 | -3.73 |
| 299 QQQ 60-min channel, stop orders, chand 0.5 | 3.88 | -4.01 | -2.59 | -6.73 |
| 299 QQQ 60-min channel, stop orders, chand 1 | 3.08 | -0.80 | -1.13 | -3.20 |
| 300 SPY 15-min channel, stop orders, chand 0.5 | 3.97 | -4.84 | -1.78 | -7.37 |
| 300 SPY 15-min channel, stop orders, chand 1 | 3.50 | -1.75 | -1.12 | -4.08 |
| 300 SPY 30-min channel, stop orders, chand 0.5 | 3.96 | -4.96 | -1.56 | -7.04 |
| 300 SPY 30-min channel, stop orders, chand 1 | 3.45 | -1.62 | -0.99 | -3.89 |
| 300 SPY 60-min channel, stop orders, chand 0.5 | 3.88 | -4.19 | -2.75 | -8.33 |
| 300 SPY 60-min channel, stop orders, chand 1 | 3.14 | -1.22 | -1.16 | -4.03 |
| 301 XLK 15-min channel, stop orders, chand 0.5 | 3.97 | -9.26 | -3.38 | -6.33 |
| 301 XLK 15-min channel, stop orders, chand 1 | 3.47 | -4.22 | -1.94 | -3.63 |
| 301 XLK 30-min channel, stop orders, chand 0.5 | 3.96 | -9.31 | -3.42 | -6.40 |
| 301 XLK 30-min channel, stop orders, chand 1 | 3.40 | -4.01 | -1.92 | -3.55 |
| 301 XLK 60-min channel, stop orders, chand 0.5 | 3.85 | -9.25 | -3.63 | -6.72 |
| 301 XLK 60-min channel, stop orders, chand 1 | 2.99 | -3.59 | -1.14 | -2.71 |
| 302 SMH 15-min channel, stop orders, chand 0.5 | 3.97 | -5.70 | -1.97 | -4.04 |
| 302 SMH 15-min channel, stop orders, chand 1 | 3.37 | -1.81 | -2.10 | -3.23 |
| 302 SMH 30-min channel, stop orders, chand 0.5 | 3.95 | -5.34 | -1.91 | -3.96 |
| 302 SMH 30-min channel, stop orders, chand 1 | 3.29 | -1.60 | -2.26 | -3.39 |
| 302 SMH 60-min channel, stop orders, chand 0.5 | 3.80 | -4.74 | -2.59 | -4.68 |
| 302 SMH 60-min channel, stop orders, chand 1 | 2.85 | -1.35 | -1.83 | -2.88 |
| 303 TSLA 15-min channel, stop orders, chand 0.5 | 3.99 | -2.17 | -2.90 | -7.17 |
| 303 TSLA 15-min channel, stop orders, chand 1 | 3.54 | -0.16 | -0.30 | -2.56 |
| 303 TSLA 30-min channel, stop orders, chand 0.5 | 3.98 | -1.43 | -2.91 | -7.15 |
| 303 TSLA 30-min channel, stop orders, chand 1 | 3.47 | 0.15 | -0.78 | -3.00 |
| 303 TSLA 60-min channel, stop orders, chand 0.5 | 3.88 | -0.44 | -2.44 | -6.43 |
| 303 TSLA 60-min channel, stop orders, chand 1 | 3.02 | 0.66 | -1.79 | -4.02 |
