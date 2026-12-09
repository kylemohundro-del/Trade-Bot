# Small moves, group F1: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 299 QQQ 15-min channel, stop orders, chand 0.5 | 3.97 | -4.95 | -2.65 | -6.59 |
| 299 QQQ 15-min channel, stop orders, chand 1 | 3.50 | -1.46 | -1.86 | -4.00 |
| 299 QQQ 30-min channel, stop orders, chand 0.5 | 3.96 | -4.58 | -2.36 | -6.44 |
| 299 QQQ 30-min channel, stop orders, chand 1 | 3.44 | -1.07 | -1.50 | -3.64 |
| 299 QQQ 60-min channel, stop orders, chand 0.5 | 3.87 | -4.03 | -2.55 | -6.68 |
| 299 QQQ 60-min channel, stop orders, chand 1 | 3.07 | -0.79 | -1.06 | -3.12 |
| 300 SPY 15-min channel, stop orders, chand 0.5 | 3.97 | -4.88 | -1.76 | -7.34 |
| 300 SPY 15-min channel, stop orders, chand 1 | 3.49 | -1.76 | -1.01 | -3.97 |
| 300 SPY 30-min channel, stop orders, chand 0.5 | 3.96 | -5.01 | -1.51 | -7.00 |
| 300 SPY 30-min channel, stop orders, chand 1 | 3.45 | -1.61 | -0.88 | -3.77 |
| 300 SPY 60-min channel, stop orders, chand 0.5 | 3.88 | -4.20 | -2.69 | -8.28 |
| 300 SPY 60-min channel, stop orders, chand 1 | 3.13 | -1.23 | -1.07 | -3.94 |
| 301 XLK 15-min channel, stop orders, chand 0.5 | 3.97 | -9.27 | -3.41 | -6.36 |
| 301 XLK 15-min channel, stop orders, chand 1 | 3.46 | -4.18 | -1.94 | -3.64 |
| 301 XLK 30-min channel, stop orders, chand 0.5 | 3.95 | -9.30 | -3.47 | -6.45 |
| 301 XLK 30-min channel, stop orders, chand 1 | 3.40 | -3.96 | -1.93 | -3.56 |
| 301 XLK 60-min channel, stop orders, chand 0.5 | 3.85 | -9.28 | -3.66 | -6.74 |
| 301 XLK 60-min channel, stop orders, chand 1 | 2.99 | -3.57 | -1.13 | -2.69 |
| 302 SMH 15-min channel, stop orders, chand 0.5 | 3.97 | -5.70 | -1.97 | -4.04 |
| 302 SMH 15-min channel, stop orders, chand 1 | 3.37 | -1.80 | -2.09 | -3.22 |
| 302 SMH 30-min channel, stop orders, chand 0.5 | 3.95 | -5.33 | -1.90 | -3.95 |
| 302 SMH 30-min channel, stop orders, chand 1 | 3.29 | -1.59 | -2.24 | -3.37 |
| 302 SMH 60-min channel, stop orders, chand 0.5 | 3.80 | -4.73 | -2.59 | -4.68 |
| 302 SMH 60-min channel, stop orders, chand 1 | 2.84 | -1.34 | -1.81 | -2.86 |
| 303 TSLA 15-min channel, stop orders, chand 0.5 | 3.99 | -2.18 | -2.90 | -7.17 |
| 303 TSLA 15-min channel, stop orders, chand 1 | 3.54 | -0.17 | -0.27 | -2.52 |
| 303 TSLA 30-min channel, stop orders, chand 0.5 | 3.98 | -1.45 | -2.95 | -7.19 |
| 303 TSLA 30-min channel, stop orders, chand 1 | 3.47 | 0.15 | -0.75 | -2.97 |
| 303 TSLA 60-min channel, stop orders, chand 0.5 | 3.88 | -0.46 | -2.41 | -6.39 |
| 303 TSLA 60-min channel, stop orders, chand 1 | 3.02 | 0.64 | -1.73 | -3.96 |
