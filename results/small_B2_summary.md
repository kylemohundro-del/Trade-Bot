# Small moves, group B2: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 264 TQQQ wick 3 s1, exit half back | 7.42 | -5.94 | -4.86 | -4.93 |
| 264 TQQQ wick 3 s1, exit 5 min | 6.72 | -5.02 | -3.71 | -4.19 |
| 264 TQQQ wick 3 s1, exit run | 4.34 | -2.84 | -3.50 | -3.80 |
| 264 TQQQ wick 5 s1, exit half back | 1.55 | -3.02 | -2.23 | -2.34 |
| 264 TQQQ wick 5 s1, exit 5 min | 1.46 | -2.31 | -1.04 | -1.33 |
| 264 TQQQ wick 5 s1, exit run | 0.99 | -1.16 | -0.63 | -0.77 |
| 265 SQQQ wick 3 s1, exit half back | 5.60 | -6.75 | -5.64 | -5.66 |
| 265 SQQQ wick 3 s1, exit 5 min | 5.27 | -6.31 | -5.07 | -5.25 |
| 265 SQQQ wick 3 s1, exit run | 3.76 | -5.72 | -5.31 | -5.43 |
| 265 SQQQ wick 5 s1, exit half back | 1.11 | -4.21 | -2.68 | -2.70 |
| 265 SQQQ wick 5 s1, exit 5 min | 1.06 | -3.68 | -2.49 | -2.57 |
| 265 SQQQ wick 5 s1, exit run | 0.79 | -2.50 | -1.69 | -1.77 |
| 266 QQQ wick 3 s1, exit half back | 4.64 | -6.37 | -3.27 | -5.61 |
| 266 QQQ wick 3 s1, exit run | 2.85 | -2.05 | -1.79 | -3.73 |
| 266 SPY wick 3 s1, exit half back | 4.98 | -5.72 | -3.99 | -6.71 |
| 266 SPY wick 3 s1, exit run | 3.03 | -2.27 | -2.38 | -4.96 |
| 266 TSLA wick 3 s1, exit half back | 4.00 | -2.70 | -2.86 | -5.04 |
| 266 TSLA wick 3 s1, exit run | 2.34 | -1.16 | -0.12 | -1.95 |
| 267 QQQ wick 2 s1, exit run | 2.68 | -2.73 | -0.93 | -2.45 |
| 267 QQQ wick 3 s1, exit run | 1.12 | -1.53 | 0.09 | -0.98 |
| 267 SPY wick 2 s1, exit run | 2.95 | -2.60 | -1.10 | -4.69 |
| 267 SPY wick 3 s1, exit run | 1.25 | -1.55 | -1.08 | -2.55 |
| 267 TSLA wick 2 s1, exit run | 2.72 | -0.42 | -0.19 | -2.27 |
| 267 TSLA wick 3 s1, exit run | 1.03 | -0.44 | 0.29 | -0.69 |
| 268 QQQ wick 5 s1, exit half back | 0.44 | -2.33 | -0.81 | -1.73 |
| 268 QQQ wick 8 s1, exit half back | 0.07 | -0.60 | 0.35 | 0.53 |
| 268 SPY wick 5 s1, exit half back | 0.31 | -1.29 | -1.17 | -2.39 |
| 268 SPY wick 8 s1, exit half back | 0.04 | -0.59 | 0.23 | -0.19 |
| 268 TSLA wick 5 s1, exit half back | 0.96 | -1.62 | -1.28 | -2.42 |
| 268 TSLA wick 8 s1, exit half back | 0.16 | -0.66 | -0.82 | -0.89 |
