# Small moves, group C1: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 269 QQQ trim half at 1 sig, reload half a step lower | 1.31 | 1.37 | 1.14 | 0.19 |
| 269 QQQ trim half at 1 sig, once | 1.06 | 1.49 | 1.15 | 0.23 |
| 269 QQQ trim half at 2 sig, reload half a step lower | 1.05 | 1.59 | 1.19 | 0.37 |
| 269 QQQ trim half at 2 sig, once | 0.98 | 1.67 | 1.27 | 0.43 |
| 269 QQQ trim half at 3 sig, reload half a step lower | 0.96 | 1.68 | 1.38 | 0.59 |
| 269 QQQ trim half at 3 sig, once | 0.94 | 1.68 | 1.40 | 0.64 |
| 270 SPY trim half at 1 sig, reload half a step lower | 1.50 | 1.00 | 0.48 | -0.96 |
| 270 SPY trim half at 1 sig, once | 1.23 | 1.16 | 0.51 | -0.91 |
| 270 SPY trim half at 2 sig, reload half a step lower | 1.22 | 1.27 | 0.62 | -0.63 |
| 270 SPY trim half at 2 sig, once | 1.14 | 1.42 | 0.78 | -0.48 |
| 270 SPY trim half at 3 sig, reload half a step lower | 1.12 | 1.31 | 0.61 | -0.53 |
| 270 SPY trim half at 3 sig, once | 1.09 | 1.33 | 0.67 | -0.50 |
| 271 XLK trim half at 1 sig, reload half a step lower | 1.37 | -0.06 | 0.23 | -0.50 |
| 271 XLK trim half at 1 sig, once | 1.16 | 0.18 | 0.33 | -0.42 |
| 271 XLK trim half at 2 sig, reload half a step lower | 1.14 | 0.36 | 0.60 | -0.06 |
| 271 XLK trim half at 2 sig, once | 1.07 | 0.42 | 0.59 | -0.08 |
| 271 XLK trim half at 3 sig, reload half a step lower | 1.05 | 0.50 | 0.65 | 0.02 |
| 271 XLK trim half at 3 sig, once | 1.03 | 0.52 | 0.60 | -0.07 |
| 272 SMH trim half at 1 sig, reload half a step lower | 1.37 | -0.08 | -0.28 | -0.82 |
| 272 SMH trim half at 1 sig, once | 1.17 | 0.02 | -0.04 | -0.58 |
| 272 SMH trim half at 2 sig, reload half a step lower | 1.14 | 0.15 | 0.07 | -0.38 |
| 272 SMH trim half at 2 sig, once | 1.09 | 0.27 | 0.02 | -0.44 |
| 272 SMH trim half at 3 sig, reload half a step lower | 1.07 | 0.23 | 0.30 | -0.15 |
| 272 SMH trim half at 3 sig, once | 1.05 | 0.25 | 0.26 | -0.17 |
| 273 TSLA trim half at 1 sig, reload half a step lower | 1.46 | 1.34 | 1.25 | 0.18 |
| 273 TSLA trim half at 1 sig, once | 1.18 | 1.44 | 1.26 | 0.19 |
| 273 TSLA trim half at 2 sig, reload half a step lower | 1.17 | 1.51 | 1.24 | 0.19 |
| 273 TSLA trim half at 2 sig, once | 1.09 | 1.52 | 1.17 | 0.19 |
| 273 TSLA trim half at 3 sig, reload half a step lower | 1.07 | 1.47 | 1.10 | 0.17 |
| 273 TSLA trim half at 3 sig, once | 1.04 | 1.43 | 1.17 | 0.24 |
