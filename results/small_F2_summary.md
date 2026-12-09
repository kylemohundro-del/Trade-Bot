# Small moves, group F2: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 304 TQQQ 15-min channel, stop orders, chand 1, long only | 3.15 | -0.93 | -2.88 | -3.56 |
| 304 TQQQ 30-min channel, stop orders, chand 1, long only | 2.76 | -0.86 | -2.43 | -3.06 |
| 304 TQQQ 60-min channel, stop orders, chand 1, long only | 1.91 | -0.43 | -1.79 | -2.32 |
| 304 SQQQ 15-min channel, stop orders, chand 1, long only | 3.35 | -8.52 | -7.56 | -8.13 |
| 304 SQQQ 30-min channel, stop orders, chand 1, long only | 2.87 | -7.62 | -7.49 | -8.05 |
| 304 SQQQ 60-min channel, stop orders, chand 1, long only | 1.95 | -6.39 | -5.80 | -6.29 |
| 305 QQQ 30-min channel + pressure, stop orders, chand 0.5 | 3.95 | -4.49 | -1.47 | -5.54 |
| 305 QQQ 30-min channel + pressure, stop orders, chand 1 | 3.37 | -1.22 | -1.57 | -3.67 |
| 305 SPY 30-min channel + pressure, stop orders, chand 0.5 | 3.95 | -4.73 | -1.39 | -6.86 |
| 305 SPY 30-min channel + pressure, stop orders, chand 1 | 3.39 | -1.55 | -0.80 | -3.59 |
| 305 TSLA 30-min channel + pressure, stop orders, chand 0.5 | 3.97 | -1.44 | -3.10 | -7.42 |
| 305 TSLA 30-min channel + pressure, stop orders, chand 1 | 3.41 | 0.28 | -1.42 | -3.65 |
| 306 QQQ 30-min channel in a squeeze, stop orders, chand 0.5 | 3.57 | -3.10 | -1.92 | -5.83 |
| 306 QQQ 30-min channel in a squeeze, stop orders, chand 1 | 2.40 | -1.19 | -1.16 | -2.98 |
| 306 SPY 30-min channel in a squeeze, stop orders, chand 0.5 | 3.55 | -3.51 | -1.41 | -6.86 |
| 306 SPY 30-min channel in a squeeze, stop orders, chand 1 | 2.43 | -1.56 | -0.61 | -3.10 |
| 306 TSLA 30-min channel in a squeeze, stop orders, chand 0.5 | 3.76 | -1.06 | -2.52 | -6.81 |
| 306 TSLA 30-min channel in a squeeze, stop orders, chand 1 | 2.51 | 0.12 | -2.06 | -4.04 |
| 307 QQQ day's high/low, stop orders, chand 0.5 | 1.91 | -3.16 | -1.96 | -4.67 |
| 307 QQQ day's high/low, stop orders, chand 1 | 1.72 | -0.49 | -0.10 | -1.60 |
| 307 SPY day's high/low, stop orders, chand 0.5 | 1.93 | -3.51 | -1.66 | -5.58 |
| 307 SPY day's high/low, stop orders, chand 1 | 1.77 | -0.77 | 0.28 | -1.77 |
| 307 TSLA day's high/low, stop orders, chand 0.5 | 1.75 | 0.38 | -2.02 | -4.81 |
| 307 TSLA day's high/low, stop orders, chand 1 | 1.54 | 1.79 | 0.05 | -1.39 |
| 308 QQQ first half hour's range, stop orders, chand 0.5 | 1.97 | -2.76 | -2.12 | -4.87 |
| 308 QQQ first half hour's range, stop orders, chand 1 | 1.87 | -0.71 | -0.13 | -1.67 |
| 308 SPY first half hour's range, stop orders, chand 0.5 | 1.98 | -2.99 | -0.86 | -4.62 |
| 308 SPY first half hour's range, stop orders, chand 1 | 1.90 | -0.78 | 0.17 | -1.89 |
| 308 TSLA first half hour's range, stop orders, chand 0.5 | 1.86 | -0.27 | -1.66 | -4.48 |
| 308 TSLA first half hour's range, stop orders, chand 1 | 1.77 | 1.07 | 0.06 | -1.42 |
