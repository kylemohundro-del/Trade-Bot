# Small moves, group E1: 34 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 289 QQQ catches up with SPY, z 1.5, exit 5 min | 0.77 | -0.91 | -0.53 | -1.62 |
| 289 QQQ catches up with SPY, z 1.5, exit chand | 0.63 | -0.67 | -0.15 | -0.95 |
| 289 QQQ catches up with SPY, z 2, exit 5 min | 0.28 | -0.39 | 0.76 | 0.29 |
| 289 QQQ catches up with SPY, z 2, exit chand | 0.25 | -0.46 | 0.61 | 0.28 |
| 289 QQQ catches up with SPY, z 2.5, exit 5 min | 0.13 | -0.36 | 0.26 | 0.13 |
| 289 QQQ catches up with SPY, z 2.5, exit chand | 0.12 | -0.61 | 0.45 | 0.32 |
| 290 QQQ catches up with megacaps, z 1.5, exit 5 min | 1.16 | -1.43 | -2.14 | -4.10 |
| 290 QQQ catches up with megacaps, z 1.5, exit chand | 0.93 | -1.27 | -1.43 | -2.91 |
| 290 QQQ catches up with megacaps, z 2, exit 5 min | 0.46 | -1.07 | -1.47 | -2.57 |
| 290 QQQ catches up with megacaps, z 2, exit chand | 0.41 | -0.66 | -1.20 | -2.14 |
| 290 QQQ catches up with megacaps, z 2.5, exit 5 min | 0.20 | -0.62 | -0.99 | -1.89 |
| 290 QQQ catches up with megacaps, z 2.5, exit chand | 0.19 | -0.43 | 0.25 | -0.56 |
| 291 QQQ catches up with SMH, z 1.5, exit 5 min | 1.54 | -1.15 | 0.54 | -1.18 |
| 291 QQQ catches up with SMH, z 1.5, exit chand | 1.17 | -0.71 | -0.04 | -1.24 |
| 291 QQQ catches up with SMH, z 2, exit 5 min | 0.59 | -1.14 | -0.04 | -0.88 |
| 291 QQQ catches up with SMH, z 2, exit chand | 0.51 | -1.13 | -0.33 | -0.96 |
| 291 QQQ catches up with SMH, z 2.5, exit 5 min | 0.26 | -0.25 | -1.00 | -1.46 |
| 291 QQQ catches up with SMH, z 2.5, exit chand | 0.24 | -0.28 | -0.92 | -1.39 |
| 292 TSLA catches up with QQQ, z 2, exit 5 min | 3.24 | -2.27 | -1.63 | -4.70 |
| 292 TSLA catches up with QQQ, z 2, exit chand | 1.99 | -0.68 | 0.35 | -1.01 |
| 292 SMH catches up with QQQ, z 2, exit 5 min | 0.59 | -2.11 | -1.28 | -1.76 |
| 292 SMH catches up with QQQ, z 2, exit chand | 0.45 | -1.27 | -0.25 | -0.58 |
| 292 XLK catches up with QQQ, z 2, exit 5 min | 0.06 | -0.58 | -0.35 | -0.69 |
| 292 XLK catches up with QQQ, z 2, exit chand | 0.06 | -0.69 | 0.62 | 0.36 |
| 293 QQQ breadth thrust 4 of 5, exit 30 min | 4.44 | -1.05 | -0.29 | -3.13 |
| 293 QQQ breadth thrust 4 of 5, exit chand | 3.24 | -1.11 | -1.66 | -3.75 |
| 293 QQQ breadth thrust 5 of 5, exit 30 min | 2.85 | -1.01 | -0.10 | -2.25 |
| 293 QQQ breadth thrust 5 of 5, exit chand | 2.32 | -1.15 | -1.10 | -2.95 |
| 293 SPY breadth thrust 4 of 5, exit chand | 3.28 | -0.92 | -1.16 | -4.10 |
| 293 SPY breadth thrust 5 of 5, exit chand | 2.33 | -0.79 | -0.91 | -3.53 |
| 294 QQQ fade a 30-min extreme SMH and XLK do not confirm, exit 15 min | 4.24 | -1.86 | -0.42 | -4.83 |
| 294 QQQ fade a 30-min extreme SMH and XLK do not confirm, exit chand | 2.66 | -1.62 | -0.86 | -2.94 |
| 294 QQQ fade a 60-min extreme SMH and XLK do not confirm, exit 15 min | 3.14 | -1.38 | -0.49 | -4.50 |
| 294 QQQ fade a 60-min extreme SMH and XLK do not confirm, exit chand | 2.01 | -1.54 | -0.50 | -2.24 |
