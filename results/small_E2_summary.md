# Small moves, group E2: 24 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 295 QQQ fitted reader over 5 min, forecast above 1 x cost, exit 5 min | 5.89 | -1.90 | -2.15 | -8.64 |
| 295 QQQ fitted reader over 5 min, forecast above 1 x cost, exit chand | 2.25 | -0.26 | -1.06 | -3.25 |
| 295 QQQ fitted reader over 5 min, forecast above 2 x cost, exit 5 min | 1.05 | -0.53 | -0.65 | -3.83 |
| 295 QQQ fitted reader over 5 min, forecast above 2 x cost, exit chand | 0.64 | -0.53 | -0.67 | -2.04 |
| 295 QQQ fitted reader over 5 min, forecast above 3 x cost, exit 5 min | 0.29 | -0.69 | -0.81 | -2.34 |
| 295 QQQ fitted reader over 5 min, forecast above 3 x cost, exit chand | 0.21 | -0.02 | -0.80 | -1.66 |
| 296 SPY fitted reader over 5 min, forecast above 1 x cost, exit 5 min | 5.40 | -1.70 | -2.23 | -8.45 |
| 296 SPY fitted reader over 5 min, forecast above 1 x cost, exit chand | 2.26 | -0.54 | -0.67 | -3.09 |
| 296 SPY fitted reader over 5 min, forecast above 2 x cost, exit 5 min | 0.94 | -0.35 | -1.14 | -3.50 |
| 296 SPY fitted reader over 5 min, forecast above 2 x cost, exit chand | 0.55 | -0.62 | -1.15 | -2.60 |
| 296 SPY fitted reader over 5 min, forecast above 3 x cost, exit 5 min | 0.26 | 0.09 | -0.97 | -2.18 |
| 296 SPY fitted reader over 5 min, forecast above 3 x cost, exit chand | 0.18 | 0.24 | -0.15 | -1.01 |
| 297 TSLA fitted reader over 5 min, forecast above 1 x cost, exit 5 min | 2.74 | -1.65 | -2.61 | -5.32 |
| 297 TSLA fitted reader over 5 min, forecast above 1 x cost, exit chand | 1.30 | -0.40 | -1.68 | -2.97 |
| 297 TSLA fitted reader over 5 min, forecast above 2 x cost, exit 5 min | 0.33 | -0.84 | -1.09 | -1.40 |
| 297 TSLA fitted reader over 5 min, forecast above 2 x cost, exit chand | 0.22 | -1.00 | -0.31 | -0.63 |
| 297 TSLA fitted reader over 5 min, forecast above 3 x cost, exit 5 min | 0.07 | 0.14 | -0.67 | -0.86 |
| 297 TSLA fitted reader over 5 min, forecast above 3 x cost, exit chand | 0.05 | -0.01 | -0.19 | -0.40 |
| 298 QQQ fitted reader over 15 min, forecast above 1 x cost, exit 15 min | 6.97 | -0.88 | -1.26 | -7.04 |
| 298 QQQ fitted reader over 15 min, forecast above 1 x cost, exit chand | 3.61 | -1.20 | -1.13 | -3.69 |
| 298 QQQ fitted reader over 15 min, forecast above 2 x cost, exit 15 min | 2.81 | -0.75 | -1.57 | -5.46 |
| 298 QQQ fitted reader over 15 min, forecast above 2 x cost, exit chand | 1.80 | -0.46 | -1.09 | -3.09 |
| 298 QQQ fitted reader over 15 min, forecast above 3 x cost, exit 15 min | 1.00 | -0.55 | -0.96 | -3.34 |
| 298 QQQ fitted reader over 15 min, forecast above 3 x cost, exit chand | 0.78 | -0.04 | -0.64 | -2.14 |
