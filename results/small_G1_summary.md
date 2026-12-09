# Small moves, group G1: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 309 QQQ straddle 10:00, chand 0.5 | 0.98 | -1.63 | 0.27 | -1.47 |
| 309 QQQ straddle 10:00, chand 1 | 0.98 | -0.62 | 0.62 | -0.54 |
| 309 SPY straddle 10:00, chand 0.5 | 0.96 | -1.63 | 0.07 | -2.39 |
| 309 SPY straddle 10:00, chand 1 | 0.96 | -0.45 | 1.00 | -0.61 |
| 309 TSLA straddle 10:00, chand 0.5 | 0.99 | -0.85 | -0.64 | -2.46 |
| 309 TSLA straddle 10:00, chand 1 | 0.99 | -0.06 | -0.80 | -2.14 |
| 310 QQQ straddle 11:30, chand 0.5 | 0.86 | -1.85 | -1.25 | -3.14 |
| 310 QQQ straddle 11:30, chand 1 | 0.86 | -1.18 | -1.27 | -2.55 |
| 310 SPY straddle 11:30, chand 0.5 | 0.86 | -1.55 | -1.51 | -4.30 |
| 310 SPY straddle 11:30, chand 1 | 0.86 | -1.04 | -1.44 | -3.23 |
| 310 TSLA straddle 11:30, chand 0.5 | 0.87 | -1.57 | -0.95 | -2.96 |
| 310 TSLA straddle 11:30, chand 1 | 0.87 | -0.83 | -0.81 | -2.04 |
| 311 QQQ straddle 14:00, chand 0.5 | 0.77 | -1.33 | -0.19 | -1.94 |
| 311 QQQ straddle 14:00, chand 1 | 0.77 | -0.73 | -0.26 | -1.53 |
| 311 SPY straddle 14:00, chand 0.5 | 0.79 | -1.18 | -0.07 | -2.62 |
| 311 SPY straddle 14:00, chand 1 | 0.79 | -0.70 | -0.33 | -2.14 |
| 311 TSLA straddle 14:00, chand 0.5 | 0.75 | -1.44 | -0.43 | -2.46 |
| 311 TSLA straddle 14:00, chand 1 | 0.75 | -0.79 | -0.83 | -2.20 |
| 312 QQQ straddle 15:00, chand 0.5 | 0.78 | -2.13 | -0.81 | -2.72 |
| 312 QQQ straddle 15:00, chand 1 | 0.78 | -1.61 | -0.87 | -2.33 |
| 312 SPY straddle 15:00, chand 0.5 | 0.81 | -1.97 | -1.26 | -3.99 |
| 312 SPY straddle 15:00, chand 1 | 0.81 | -1.56 | -1.00 | -3.03 |
| 312 TSLA straddle 15:00, chand 0.5 | 0.73 | -1.19 | -2.09 | -4.13 |
| 312 TSLA straddle 15:00, chand 1 | 0.73 | -0.40 | -1.39 | -2.94 |
| 313 QQQ wick 3 s1, exit half back | 1.27 | -3.58 | -1.13 | -2.76 |
| 313 QQQ wick 3 s1, exit run | 0.86 | -2.32 | -1.11 | -2.24 |
| 313 SPY wick 3 s1, exit half back | 1.46 | -3.03 | -2.52 | -4.19 |
| 313 SPY wick 3 s1, exit run | 0.95 | -1.16 | -1.41 | -2.73 |
| 313 TSLA wick 3 s1, exit half back | 1.06 | -1.44 | -1.71 | -3.04 |
| 313 TSLA wick 3 s1, exit run | 0.69 | -1.27 | -1.14 | -2.08 |
