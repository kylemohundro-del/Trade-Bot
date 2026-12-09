# Small moves, group F2: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 304 TQQQ 15-min channel, stop orders, chand 1, long only | 3.15 | -0.93 | -2.88 | -3.56 |
| 304 TQQQ 30-min channel, stop orders, chand 1, long only | 2.76 | -0.86 | -2.43 | -3.06 |
| 304 TQQQ 60-min channel, stop orders, chand 1, long only | 1.91 | -0.43 | -1.79 | -2.32 |
| 304 SQQQ 15-min channel, stop orders, chand 1, long only | 3.35 | -8.52 | -7.53 | -8.11 |
| 304 SQQQ 30-min channel, stop orders, chand 1, long only | 2.87 | -7.62 | -7.46 | -8.02 |
| 304 SQQQ 60-min channel, stop orders, chand 1, long only | 1.95 | -6.39 | -5.81 | -6.30 |
| 305 QQQ 30-min channel + pressure, stop orders, chand 0.5 | 3.95 | -4.48 | -1.47 | -5.52 |
| 305 QQQ 30-min channel + pressure, stop orders, chand 1 | 3.38 | -1.25 | -1.65 | -3.75 |
| 305 SPY 30-min channel + pressure, stop orders, chand 0.5 | 3.95 | -4.69 | -1.42 | -6.89 |
| 305 SPY 30-min channel + pressure, stop orders, chand 1 | 3.40 | -1.56 | -0.90 | -3.70 |
| 305 TSLA 30-min channel + pressure, stop orders, chand 0.5 | 3.97 | -1.42 | -3.11 | -7.43 |
| 305 TSLA 30-min channel + pressure, stop orders, chand 1 | 3.42 | 0.29 | -1.46 | -3.70 |
| 306 QQQ 30-min channel in a squeeze, stop orders, chand 0.5 | 3.57 | -3.08 | -1.91 | -5.81 |
| 306 QQQ 30-min channel in a squeeze, stop orders, chand 1 | 2.41 | -1.21 | -1.18 | -3.00 |
| 306 SPY 30-min channel in a squeeze, stop orders, chand 0.5 | 3.55 | -3.44 | -1.44 | -6.87 |
| 306 SPY 30-min channel in a squeeze, stop orders, chand 1 | 2.44 | -1.52 | -0.72 | -3.21 |
| 306 TSLA 30-min channel in a squeeze, stop orders, chand 0.5 | 3.76 | -1.04 | -2.57 | -6.86 |
| 306 TSLA 30-min channel in a squeeze, stop orders, chand 1 | 2.51 | 0.13 | -2.14 | -4.13 |
| 307 QQQ day's high/low, stop orders, chand 0.5 | 1.91 | -3.16 | -1.94 | -4.64 |
| 307 QQQ day's high/low, stop orders, chand 1 | 1.72 | -0.52 | -0.20 | -1.70 |
| 307 SPY day's high/low, stop orders, chand 0.5 | 1.93 | -3.49 | -1.74 | -5.66 |
| 307 SPY day's high/low, stop orders, chand 1 | 1.78 | -0.77 | 0.14 | -1.91 |
| 307 TSLA day's high/low, stop orders, chand 0.5 | 1.75 | 0.38 | -1.98 | -4.76 |
| 307 TSLA day's high/low, stop orders, chand 1 | 1.54 | 1.80 | 0.04 | -1.40 |
| 308 QQQ first half hour's range, stop orders, chand 0.5 | 1.97 | -2.74 | -2.15 | -4.89 |
| 308 QQQ first half hour's range, stop orders, chand 1 | 1.87 | -0.73 | -0.23 | -1.76 |
| 308 SPY first half hour's range, stop orders, chand 0.5 | 1.98 | -2.96 | -0.92 | -4.68 |
| 308 SPY first half hour's range, stop orders, chand 1 | 1.91 | -0.79 | 0.05 | -2.01 |
| 308 TSLA first half hour's range, stop orders, chand 0.5 | 1.86 | -0.27 | -1.59 | -4.41 |
| 308 TSLA first half hour's range, stop orders, chand 1 | 1.77 | 1.06 | 0.05 | -1.43 |
