# Small moves, group E1: 34 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 289 QQQ catches up with SPY, z 1.5, exit 5 min | 0.76 | -0.89 | -0.52 | -1.60 |
| 289 QQQ catches up with SPY, z 1.5, exit chand | 0.62 | -0.66 | -0.15 | -0.95 |
| 289 QQQ catches up with SPY, z 2, exit 5 min | 0.27 | -0.37 | 0.80 | 0.33 |
| 289 QQQ catches up with SPY, z 2, exit chand | 0.24 | -0.42 | 0.61 | 0.28 |
| 289 QQQ catches up with SPY, z 2.5, exit 5 min | 0.12 | -0.32 | 0.26 | 0.13 |
| 289 QQQ catches up with SPY, z 2.5, exit chand | 0.11 | -0.57 | 0.46 | 0.32 |
| 290 QQQ catches up with megacaps, z 1.5, exit 5 min | 1.16 | -1.41 | -2.14 | -4.11 |
| 290 QQQ catches up with megacaps, z 1.5, exit chand | 0.93 | -1.26 | -1.43 | -2.92 |
| 290 QQQ catches up with megacaps, z 2, exit 5 min | 0.46 | -1.07 | -1.48 | -2.59 |
| 290 QQQ catches up with megacaps, z 2, exit chand | 0.41 | -0.63 | -1.20 | -2.15 |
| 290 QQQ catches up with megacaps, z 2.5, exit 5 min | 0.21 | -0.62 | -1.00 | -1.90 |
| 290 QQQ catches up with megacaps, z 2.5, exit chand | 0.19 | -0.42 | 0.25 | -0.57 |
| 291 QQQ catches up with SMH, z 1.5, exit 5 min | 1.53 | -1.14 | 0.54 | -1.18 |
| 291 QQQ catches up with SMH, z 1.5, exit chand | 1.17 | -0.72 | -0.04 | -1.24 |
| 291 QQQ catches up with SMH, z 2, exit 5 min | 0.59 | -1.14 | -0.04 | -0.88 |
| 291 QQQ catches up with SMH, z 2, exit chand | 0.51 | -1.12 | -0.33 | -0.96 |
| 291 QQQ catches up with SMH, z 2.5, exit 5 min | 0.26 | -0.25 | -1.00 | -1.46 |
| 291 QQQ catches up with SMH, z 2.5, exit chand | 0.24 | -0.27 | -0.92 | -1.39 |
| 292 TSLA catches up with QQQ, z 2, exit 5 min | 3.24 | -2.28 | -1.64 | -4.73 |
| 292 TSLA catches up with QQQ, z 2, exit chand | 2.00 | -0.68 | 0.36 | -1.00 |
| 292 SMH catches up with QQQ, z 2, exit 5 min | 0.59 | -2.20 | -1.28 | -1.76 |
| 292 SMH catches up with QQQ, z 2, exit chand | 0.45 | -1.26 | -0.25 | -0.59 |
| 292 XLK catches up with QQQ, z 2, exit 5 min | 0.06 | -0.56 | -0.33 | -0.66 |
| 292 XLK catches up with QQQ, z 2, exit chand | 0.05 | -0.72 | 0.72 | 0.47 |
| 293 QQQ breadth thrust 4 of 5, exit 30 min | 4.44 | -1.05 | -0.29 | -3.13 |
| 293 QQQ breadth thrust 4 of 5, exit chand | 3.24 | -1.10 | -1.68 | -3.78 |
| 293 QQQ breadth thrust 5 of 5, exit 30 min | 2.86 | -1.00 | -0.09 | -2.24 |
| 293 QQQ breadth thrust 5 of 5, exit chand | 2.32 | -1.15 | -1.13 | -2.97 |
| 293 SPY breadth thrust 4 of 5, exit chand | 3.28 | -0.92 | -1.19 | -4.13 |
| 293 SPY breadth thrust 5 of 5, exit chand | 2.33 | -0.79 | -0.94 | -3.56 |
| 294 QQQ fade a 30-min extreme SMH and XLK do not confirm, exit 15 min | 4.24 | -1.87 | -0.46 | -4.88 |
| 294 QQQ fade a 30-min extreme SMH and XLK do not confirm, exit chand | 2.66 | -1.64 | -0.91 | -3.00 |
| 294 QQQ fade a 60-min extreme SMH and XLK do not confirm, exit 15 min | 3.14 | -1.37 | -0.47 | -4.48 |
| 294 QQQ fade a 60-min extreme SMH and XLK do not confirm, exit chand | 2.01 | -1.57 | -0.48 | -2.23 |
