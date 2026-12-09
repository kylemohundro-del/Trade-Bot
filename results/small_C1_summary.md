# Small moves, group C1: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 269 QQQ trim half at 1 sig, reload half a step lower | 1.31 | 1.33 | 1.03 | 0.09 |
| 269 QQQ trim half at 1 sig, once | 1.06 | 1.45 | 1.05 | 0.14 |
| 269 QQQ trim half at 2 sig, reload half a step lower | 1.05 | 1.55 | 1.09 | 0.27 |
| 269 QQQ trim half at 2 sig, once | 0.98 | 1.63 | 1.17 | 0.34 |
| 269 QQQ trim half at 3 sig, reload half a step lower | 0.97 | 1.63 | 1.29 | 0.51 |
| 269 QQQ trim half at 3 sig, once | 0.94 | 1.64 | 1.30 | 0.55 |
| 270 SPY trim half at 1 sig, reload half a step lower | 1.50 | 0.93 | 0.38 | -1.07 |
| 270 SPY trim half at 1 sig, once | 1.23 | 1.11 | 0.40 | -1.02 |
| 270 SPY trim half at 2 sig, reload half a step lower | 1.22 | 1.21 | 0.50 | -0.75 |
| 270 SPY trim half at 2 sig, once | 1.14 | 1.37 | 0.66 | -0.60 |
| 270 SPY trim half at 3 sig, reload half a step lower | 1.12 | 1.24 | 0.50 | -0.64 |
| 270 SPY trim half at 3 sig, once | 1.09 | 1.28 | 0.55 | -0.62 |
| 271 XLK trim half at 1 sig, reload half a step lower | 1.37 | -0.08 | 0.18 | -0.54 |
| 271 XLK trim half at 1 sig, once | 1.16 | 0.16 | 0.28 | -0.46 |
| 271 XLK trim half at 2 sig, reload half a step lower | 1.14 | 0.34 | 0.55 | -0.10 |
| 271 XLK trim half at 2 sig, once | 1.07 | 0.41 | 0.54 | -0.12 |
| 271 XLK trim half at 3 sig, reload half a step lower | 1.06 | 0.48 | 0.61 | -0.02 |
| 271 XLK trim half at 3 sig, once | 1.03 | 0.51 | 0.56 | -0.11 |
| 272 SMH trim half at 1 sig, reload half a step lower | 1.37 | -0.08 | -0.28 | -0.82 |
| 272 SMH trim half at 1 sig, once | 1.17 | 0.01 | -0.04 | -0.58 |
| 272 SMH trim half at 2 sig, reload half a step lower | 1.14 | 0.15 | 0.07 | -0.38 |
| 272 SMH trim half at 2 sig, once | 1.09 | 0.26 | 0.02 | -0.44 |
| 272 SMH trim half at 3 sig, reload half a step lower | 1.07 | 0.23 | 0.30 | -0.15 |
| 272 SMH trim half at 3 sig, once | 1.05 | 0.24 | 0.26 | -0.17 |
| 273 TSLA trim half at 1 sig, reload half a step lower | 1.46 | 1.33 | 1.24 | 0.17 |
| 273 TSLA trim half at 1 sig, once | 1.18 | 1.43 | 1.23 | 0.17 |
| 273 TSLA trim half at 2 sig, reload half a step lower | 1.17 | 1.50 | 1.22 | 0.17 |
| 273 TSLA trim half at 2 sig, once | 1.09 | 1.52 | 1.15 | 0.17 |
| 273 TSLA trim half at 3 sig, reload half a step lower | 1.07 | 1.47 | 1.07 | 0.14 |
| 273 TSLA trim half at 3 sig, once | 1.04 | 1.43 | 1.14 | 0.21 |
