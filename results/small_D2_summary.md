# Small moves, group D2: 34 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 284 QQQ first pullback 0.382, chand 1.0 | 0.29 | -1.86 | 0.27 | -0.07 |
| 284 QQQ first pullback 0.382, to 15:55 | 0.29 | -0.20 | -0.31 | -0.74 |
| 284 QQQ first pullback 0.5, chand 1.0 | 0.26 | -1.81 | 0.39 | -0.10 |
| 284 QQQ first pullback 0.5, to 15:55 | 0.26 | -0.38 | -0.29 | -0.51 |
| 284 QQQ first pullback 0.618, chand 1.0 | 0.24 | -1.57 | 0.07 | -0.53 |
| 284 QQQ first pullback 0.618, to 15:55 | 0.24 | -0.33 | -1.14 | -1.37 |
| 285 SPY first pullback 0.382, chand 1.0 | 0.24 | -0.73 | -1.30 | -2.16 |
| 285 SPY first pullback 0.382, to 15:55 | 0.24 | -0.03 | -0.81 | -1.19 |
| 285 SPY first pullback 0.5, chand 1.0 | 0.22 | -0.37 | -1.82 | -2.84 |
| 285 SPY first pullback 0.5, to 15:55 | 0.22 | 0.04 | -0.85 | -1.52 |
| 285 SPY first pullback 0.618, chand 1.0 | 0.20 | -0.41 | -1.68 | -2.30 |
| 285 SPY first pullback 0.618, to 15:55 | 0.20 | 0.07 | -0.81 | -1.19 |
| 286 TSLA first pullback 0.382, chand 1.0 | 0.42 | -0.35 | -1.91 | -2.33 |
| 286 TSLA first pullback 0.382, to 15:55 | 0.42 | 0.08 | -0.26 | -0.60 |
| 286 TSLA first pullback 0.5, chand 1.0 | 0.38 | -0.20 | -1.44 | -1.71 |
| 286 TSLA first pullback 0.5, to 15:55 | 0.38 | -0.21 | -0.16 | -0.47 |
| 286 TSLA first pullback 0.618, chand 1.0 | 0.34 | -0.18 | 0.05 | -0.51 |
| 286 TSLA first pullback 0.618, to 15:55 | 0.34 | -0.07 | -0.06 | -0.60 |
| 287 QQQ gap pullback 0.25, chand 1.0 | 0.24 | -0.39 | -0.57 | -1.24 |
| 287 QQQ gap pullback 0.25, to 15:55 | 0.24 | -0.35 | -0.31 | -0.42 |
| 287 QQQ gap pullback 0.5, chand 1.0 | 0.13 | -1.09 | -1.61 | -1.88 |
| 287 QQQ gap pullback 0.5, to 15:55 | 0.13 | -1.04 | -1.47 | -1.58 |
| 287 SPY gap pullback 0.25, chand 1.0 | 0.23 | -0.51 | -0.98 | -2.25 |
| 287 SPY gap pullback 0.25, to 15:55 | 0.23 | 0.08 | -0.45 | -0.82 |
| 287 SPY gap pullback 0.5, chand 1.0 | 0.13 | -0.08 | -0.03 | -0.83 |
| 287 SPY gap pullback 0.5, to 15:55 | 0.13 | -0.05 | -0.19 | -0.54 |
| 288 TSLA gap pullback 0.25, chand 1.0 | 0.20 | 0.21 | 0.22 | -0.17 |
| 288 TSLA gap pullback 0.25, to 15:55 | 0.20 | 0.25 | 0.00 | -0.20 |
| 288 TSLA gap pullback 0.5, chand 1.0 | 0.13 | -0.07 | -1.26 | -1.23 |
| 288 TSLA gap pullback 0.5, to 15:55 | 0.13 | -0.01 | -0.07 | -0.14 |
| 288 SMH gap pullback 0.25, chand 1.0 | 0.24 | -0.40 | -0.09 | -0.33 |
| 288 SMH gap pullback 0.25, to 15:55 | 0.24 | 0.05 | 0.32 | 0.19 |
| 288 SMH gap pullback 0.5, chand 1.0 | 0.15 | -0.50 | -1.54 | -1.66 |
| 288 SMH gap pullback 0.5, to 15:55 | 0.15 | -0.10 | 0.08 | 0.03 |
