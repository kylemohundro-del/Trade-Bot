# Small moves, group G1: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 309 QQQ straddle 10:00, chand 0.5 | 0.98 | -1.65 | 0.23 | -1.52 |
| 309 QQQ straddle 10:00, chand 1 | 0.98 | -0.64 | 0.67 | -0.50 |
| 309 SPY straddle 10:00, chand 0.5 | 0.96 | -1.65 | 0.21 | -2.24 |
| 309 SPY straddle 10:00, chand 1 | 0.96 | -0.47 | 1.18 | -0.42 |
| 309 TSLA straddle 10:00, chand 0.5 | 0.99 | -0.86 | -0.71 | -2.54 |
| 309 TSLA straddle 10:00, chand 1 | 0.99 | -0.07 | -0.89 | -2.23 |
| 310 QQQ straddle 11:30, chand 0.5 | 0.86 | -1.86 | -1.26 | -3.15 |
| 310 QQQ straddle 11:30, chand 1 | 0.86 | -1.20 | -1.28 | -2.56 |
| 310 SPY straddle 11:30, chand 0.5 | 0.86 | -1.50 | -1.55 | -4.36 |
| 310 SPY straddle 11:30, chand 1 | 0.86 | -1.02 | -1.46 | -3.26 |
| 310 TSLA straddle 11:30, chand 0.5 | 0.87 | -1.58 | -1.02 | -3.02 |
| 310 TSLA straddle 11:30, chand 1 | 0.87 | -0.81 | -0.85 | -2.08 |
| 311 QQQ straddle 14:00, chand 0.5 | 0.77 | -1.36 | -0.18 | -1.93 |
| 311 QQQ straddle 14:00, chand 1 | 0.77 | -0.74 | -0.25 | -1.52 |
| 311 SPY straddle 14:00, chand 0.5 | 0.79 | -1.19 | -0.09 | -2.63 |
| 311 SPY straddle 14:00, chand 1 | 0.79 | -0.71 | -0.34 | -2.15 |
| 311 TSLA straddle 14:00, chand 0.5 | 0.75 | -1.44 | -0.43 | -2.45 |
| 311 TSLA straddle 14:00, chand 1 | 0.75 | -0.78 | -0.83 | -2.19 |
| 312 QQQ straddle 15:00, chand 0.5 | 0.78 | -2.13 | -0.80 | -2.70 |
| 312 QQQ straddle 15:00, chand 1 | 0.78 | -1.60 | -0.86 | -2.31 |
| 312 SPY straddle 15:00, chand 0.5 | 0.80 | -1.97 | -1.25 | -3.97 |
| 312 SPY straddle 15:00, chand 1 | 0.80 | -1.57 | -1.00 | -3.02 |
| 312 TSLA straddle 15:00, chand 0.5 | 0.73 | -1.19 | -2.08 | -4.11 |
| 312 TSLA straddle 15:00, chand 1 | 0.73 | -0.40 | -1.39 | -2.93 |
| 313 QQQ wick 3 s1, exit half back | 1.27 | -3.61 | -1.14 | -2.77 |
| 313 QQQ wick 3 s1, exit run | 0.86 | -2.33 | -1.08 | -2.25 |
| 313 SPY wick 3 s1, exit half back | 1.47 | -3.04 | -2.49 | -4.17 |
| 313 SPY wick 3 s1, exit run | 0.96 | -1.20 | -1.43 | -2.75 |
| 313 TSLA wick 3 s1, exit half back | 1.06 | -1.44 | -1.68 | -3.00 |
| 313 TSLA wick 3 s1, exit run | 0.69 | -1.28 | -1.12 | -2.05 |
