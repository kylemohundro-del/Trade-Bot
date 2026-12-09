# Small moves, group E2: 24 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 295 QQQ fitted reader over 5 min, forecast above 1 x cost, exit 5 min | 5.75 | -2.17 | -2.57 | -9.18 |
| 295 QQQ fitted reader over 5 min, forecast above 1 x cost, exit chand | 2.21 | -0.37 | -0.60 | -2.94 |
| 295 QQQ fitted reader over 5 min, forecast above 2 x cost, exit 5 min | 0.87 | -0.48 | -0.62 | -3.35 |
| 295 QQQ fitted reader over 5 min, forecast above 2 x cost, exit chand | 0.55 | 0.07 | -0.12 | -1.32 |
| 295 QQQ fitted reader over 5 min, forecast above 3 x cost, exit 5 min | 0.22 | -0.42 | 0.24 | -1.12 |
| 295 QQQ fitted reader over 5 min, forecast above 3 x cost, exit chand | 0.16 | 0.26 | 0.10 | -0.62 |
| 296 SPY fitted reader over 5 min, forecast above 1 x cost, exit 5 min | 5.16 | -2.00 | -2.59 | -9.28 |
| 296 SPY fitted reader over 5 min, forecast above 1 x cost, exit chand | 2.18 | -0.91 | -0.43 | -2.93 |
| 296 SPY fitted reader over 5 min, forecast above 2 x cost, exit 5 min | 0.78 | -0.45 | 0.40 | -2.37 |
| 296 SPY fitted reader over 5 min, forecast above 2 x cost, exit chand | 0.46 | -0.29 | -0.30 | -1.62 |
| 296 SPY fitted reader over 5 min, forecast above 3 x cost, exit 5 min | 0.20 | 0.30 | 0.11 | -0.96 |
| 296 SPY fitted reader over 5 min, forecast above 3 x cost, exit chand | 0.15 | 0.11 | 0.16 | -0.41 |
| 297 TSLA fitted reader over 5 min, forecast above 1 x cost, exit 5 min | 2.75 | -1.77 | -2.23 | -5.09 |
| 297 TSLA fitted reader over 5 min, forecast above 1 x cost, exit chand | 1.27 | -0.75 | -1.84 | -3.18 |
| 297 TSLA fitted reader over 5 min, forecast above 2 x cost, exit 5 min | 0.35 | -1.41 | -0.74 | -1.15 |
| 297 TSLA fitted reader over 5 min, forecast above 2 x cost, exit chand | 0.23 | -1.37 | 0.31 | -0.00 |
| 297 TSLA fitted reader over 5 min, forecast above 3 x cost, exit 5 min | 0.07 | 0.39 | -0.82 | -0.97 |
| 297 TSLA fitted reader over 5 min, forecast above 3 x cost, exit chand | 0.05 | 0.34 | -0.11 | -0.28 |
| 298 QQQ fitted reader over 15 min, forecast above 1 x cost, exit 15 min | 6.99 | -1.44 | -1.46 | -7.22 |
| 298 QQQ fitted reader over 15 min, forecast above 1 x cost, exit chand | 3.63 | -1.08 | -0.80 | -3.31 |
| 298 QQQ fitted reader over 15 min, forecast above 2 x cost, exit 15 min | 2.86 | -0.22 | -1.88 | -5.39 |
| 298 QQQ fitted reader over 15 min, forecast above 2 x cost, exit chand | 1.82 | -0.23 | -1.91 | -3.98 |
| 298 QQQ fitted reader over 15 min, forecast above 3 x cost, exit 15 min | 1.04 | -0.18 | -0.33 | -2.56 |
| 298 QQQ fitted reader over 15 min, forecast above 3 x cost, exit chand | 0.81 | 0.40 | -0.12 | -1.54 |
