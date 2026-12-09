# Small moves, group B1: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 259 QQQ wick 3 s1, exit half back | 7.31 | -6.14 | -3.81 | -5.69 |
| 259 QQQ wick 3 s1, exit 5 min | 6.61 | -4.99 | -2.36 | -5.34 |
| 259 QQQ wick 3 s1, exit run | 4.29 | -2.84 | -2.45 | -4.19 |
| 259 QQQ wick 5 s1, exit half back | 1.48 | -2.97 | -1.38 | -2.28 |
| 259 QQQ wick 5 s1, exit 5 min | 1.40 | -2.27 | -0.56 | -2.03 |
| 259 QQQ wick 5 s1, exit run | 0.97 | -0.98 | 0.16 | -0.89 |
| 260 SPY wick 3 s1, exit half back | 7.98 | -5.83 | -4.70 | -7.17 |
| 260 SPY wick 3 s1, exit 5 min | 7.17 | -4.41 | -3.01 | -7.00 |
| 260 SPY wick 3 s1, exit run | 4.62 | -3.02 | -2.93 | -5.32 |
| 260 SPY wick 5 s1, exit half back | 1.71 | -2.62 | -1.22 | -2.58 |
| 260 SPY wick 5 s1, exit 5 min | 1.62 | -2.11 | 0.23 | -2.05 |
| 260 SPY wick 5 s1, exit run | 1.13 | -1.12 | -0.03 | -1.32 |
| 261 XLK wick 3 s1, exit half back | 5.68 | -6.25 | -5.05 | -5.56 |
| 261 XLK wick 3 s1, exit 5 min | 5.27 | -5.95 | -3.47 | -5.08 |
| 261 XLK wick 3 s1, exit run | 3.60 | -4.61 | -2.56 | -3.77 |
| 261 XLK wick 5 s1, exit half back | 1.12 | -3.40 | -1.62 | -1.89 |
| 261 XLK wick 5 s1, exit 5 min | 1.07 | -3.18 | -1.48 | -2.03 |
| 261 XLK wick 5 s1, exit run | 0.78 | -2.41 | -0.30 | -0.54 |
| 262 SMH wick 3 s1, exit half back | 4.31 | -5.26 | -4.62 | -5.39 |
| 262 SMH wick 3 s1, exit 5 min | 4.07 | -4.88 | -3.52 | -4.65 |
| 262 SMH wick 3 s1, exit run | 2.70 | -3.06 | -1.96 | -3.16 |
| 262 SMH wick 5 s1, exit half back | 0.66 | -1.80 | -0.78 | -1.16 |
| 262 SMH wick 5 s1, exit 5 min | 0.64 | -2.02 | -1.04 | -1.30 |
| 262 SMH wick 5 s1, exit run | 0.49 | -1.19 | -0.91 | -0.67 |
| 263 TSLA wick 3 s1, exit half back | 6.63 | -3.19 | -2.96 | -5.73 |
| 263 TSLA wick 3 s1, exit 5 min | 5.99 | -2.90 | -2.58 | -5.79 |
| 263 TSLA wick 3 s1, exit run | 3.65 | -1.50 | -0.59 | -2.71 |
| 263 TSLA wick 5 s1, exit half back | 1.09 | -1.09 | -0.88 | -2.16 |
| 263 TSLA wick 5 s1, exit 5 min | 1.04 | -1.04 | -0.63 | -1.84 |
| 263 TSLA wick 5 s1, exit run | 0.73 | -0.52 | 0.53 | -0.50 |
