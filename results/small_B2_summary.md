# Small moves, group B2: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 264 TQQQ wick 3 s1, exit half back | 7.42 | -5.94 | -4.86 | -4.93 |
| 264 TQQQ wick 3 s1, exit 5 min | 6.72 | -5.02 | -3.71 | -4.19 |
| 264 TQQQ wick 3 s1, exit run | 4.35 | -2.84 | -3.50 | -3.80 |
| 264 TQQQ wick 5 s1, exit half back | 1.55 | -3.02 | -2.23 | -2.34 |
| 264 TQQQ wick 5 s1, exit 5 min | 1.46 | -2.31 | -1.04 | -1.33 |
| 264 TQQQ wick 5 s1, exit run | 0.99 | -1.16 | -0.63 | -0.77 |
| 265 SQQQ wick 3 s1, exit half back | 5.61 | -6.75 | -5.65 | -5.67 |
| 265 SQQQ wick 3 s1, exit 5 min | 5.27 | -6.31 | -5.08 | -5.25 |
| 265 SQQQ wick 3 s1, exit run | 3.76 | -5.72 | -5.32 | -5.44 |
| 265 SQQQ wick 5 s1, exit half back | 1.11 | -4.21 | -2.69 | -2.71 |
| 265 SQQQ wick 5 s1, exit 5 min | 1.06 | -3.68 | -2.49 | -2.57 |
| 265 SQQQ wick 5 s1, exit run | 0.79 | -2.50 | -1.69 | -1.77 |
| 266 QQQ wick 3 s1, exit half back | 4.66 | -6.38 | -3.29 | -5.64 |
| 266 QQQ wick 3 s1, exit run | 2.86 | -2.05 | -1.85 | -3.75 |
| 266 SPY wick 3 s1, exit half back | 5.00 | -5.74 | -4.02 | -6.75 |
| 266 SPY wick 3 s1, exit run | 3.04 | -2.25 | -2.38 | -4.96 |
| 266 TSLA wick 3 s1, exit half back | 4.01 | -2.72 | -2.89 | -5.07 |
| 266 TSLA wick 3 s1, exit run | 2.34 | -1.17 | -0.13 | -1.97 |
| 267 QQQ wick 2 s1, exit run | 2.69 | -2.72 | -1.00 | -2.49 |
| 267 QQQ wick 3 s1, exit run | 1.12 | -1.55 | 0.11 | -0.97 |
| 267 SPY wick 2 s1, exit run | 2.96 | -2.57 | -1.09 | -4.70 |
| 267 SPY wick 3 s1, exit run | 1.25 | -1.58 | -1.07 | -2.55 |
| 267 TSLA wick 2 s1, exit run | 2.72 | -0.42 | -0.17 | -2.26 |
| 267 TSLA wick 3 s1, exit run | 1.03 | -0.43 | 0.29 | -0.69 |
| 268 QQQ wick 5 s1, exit half back | 0.45 | -2.31 | -0.81 | -1.74 |
| 268 QQQ wick 8 s1, exit half back | 0.07 | -0.57 | 0.35 | 0.53 |
| 268 SPY wick 5 s1, exit half back | 0.31 | -1.29 | -1.18 | -2.40 |
| 268 SPY wick 8 s1, exit half back | 0.04 | -0.56 | 0.23 | -0.19 |
| 268 TSLA wick 5 s1, exit half back | 0.96 | -1.60 | -1.29 | -2.43 |
| 268 TSLA wick 8 s1, exit half back | 0.16 | -0.67 | -0.82 | -0.89 |
