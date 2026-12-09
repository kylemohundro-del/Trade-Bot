# Small moves, group B1: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 259 QQQ wick 3 s1, exit half back | 7.34 | -6.14 | -3.83 | -5.72 |
| 259 QQQ wick 3 s1, exit 5 min | 6.63 | -5.00 | -2.37 | -5.37 |
| 259 QQQ wick 3 s1, exit run | 4.30 | -2.87 | -2.51 | -4.21 |
| 259 QQQ wick 5 s1, exit half back | 1.49 | -2.97 | -1.37 | -2.27 |
| 259 QQQ wick 5 s1, exit 5 min | 1.41 | -2.29 | -0.53 | -2.02 |
| 259 QQQ wick 5 s1, exit run | 0.97 | -1.02 | 0.18 | -0.88 |
| 260 SPY wick 3 s1, exit half back | 7.99 | -5.85 | -4.73 | -7.21 |
| 260 SPY wick 3 s1, exit 5 min | 7.18 | -4.44 | -3.03 | -7.04 |
| 260 SPY wick 3 s1, exit run | 4.63 | -3.00 | -2.93 | -5.33 |
| 260 SPY wick 5 s1, exit half back | 1.71 | -2.65 | -1.20 | -2.58 |
| 260 SPY wick 5 s1, exit 5 min | 1.61 | -2.15 | 0.26 | -2.04 |
| 260 SPY wick 5 s1, exit run | 1.12 | -1.10 | -0.01 | -1.31 |
| 261 XLK wick 3 s1, exit half back | 5.70 | -6.25 | -5.07 | -5.58 |
| 261 XLK wick 3 s1, exit 5 min | 5.29 | -5.96 | -3.49 | -5.10 |
| 261 XLK wick 3 s1, exit run | 3.62 | -4.61 | -2.58 | -3.80 |
| 261 XLK wick 5 s1, exit half back | 1.12 | -3.40 | -1.62 | -1.90 |
| 261 XLK wick 5 s1, exit 5 min | 1.07 | -3.19 | -1.48 | -2.03 |
| 261 XLK wick 5 s1, exit run | 0.79 | -2.41 | -0.30 | -0.54 |
| 262 SMH wick 3 s1, exit half back | 4.31 | -5.26 | -4.62 | -5.40 |
| 262 SMH wick 3 s1, exit 5 min | 4.07 | -4.88 | -3.53 | -4.65 |
| 262 SMH wick 3 s1, exit run | 2.70 | -3.05 | -1.97 | -3.16 |
| 262 SMH wick 5 s1, exit half back | 0.66 | -1.78 | -0.78 | -1.17 |
| 262 SMH wick 5 s1, exit 5 min | 0.64 | -2.00 | -1.04 | -1.30 |
| 262 SMH wick 5 s1, exit run | 0.49 | -1.18 | -0.91 | -0.67 |
| 263 TSLA wick 3 s1, exit half back | 6.65 | -3.21 | -2.98 | -5.77 |
| 263 TSLA wick 3 s1, exit 5 min | 6.01 | -2.92 | -2.60 | -5.83 |
| 263 TSLA wick 3 s1, exit run | 3.66 | -1.51 | -0.60 | -2.73 |
| 263 TSLA wick 5 s1, exit half back | 1.10 | -1.09 | -0.88 | -2.17 |
| 263 TSLA wick 5 s1, exit 5 min | 1.04 | -1.04 | -0.64 | -1.85 |
| 263 TSLA wick 5 s1, exit run | 0.73 | -0.51 | 0.53 | -0.51 |
