# Small moves, group D2: 34 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 284 QQQ first pullback 0.382, chand 1.0 | 0.29 | -1.88 | 0.33 | -0.01 |
| 284 QQQ first pullback 0.382, to 15:55 | 0.29 | -0.22 | -0.19 | -0.61 |
| 284 QQQ first pullback 0.5, chand 1.0 | 0.26 | -1.83 | 0.46 | -0.03 |
| 284 QQQ first pullback 0.5, to 15:55 | 0.26 | -0.40 | -0.16 | -0.37 |
| 284 QQQ first pullback 0.618, chand 1.0 | 0.24 | -1.60 | 0.16 | -0.43 |
| 284 QQQ first pullback 0.618, to 15:55 | 0.24 | -0.35 | -1.06 | -1.29 |
| 285 SPY first pullback 0.382, chand 1.0 | 0.24 | -0.76 | -1.31 | -2.16 |
| 285 SPY first pullback 0.382, to 15:55 | 0.24 | -0.06 | -0.70 | -1.08 |
| 285 SPY first pullback 0.5, chand 1.0 | 0.22 | -0.39 | -1.81 | -2.83 |
| 285 SPY first pullback 0.5, to 15:55 | 0.22 | 0.02 | -0.73 | -1.51 |
| 285 SPY first pullback 0.618, chand 1.0 | 0.20 | -0.42 | -1.67 | -2.29 |
| 285 SPY first pullback 0.618, to 15:55 | 0.20 | 0.05 | -0.80 | -1.18 |
| 286 TSLA first pullback 0.382, chand 1.0 | 0.42 | -0.35 | -1.97 | -2.39 |
| 286 TSLA first pullback 0.382, to 15:55 | 0.42 | 0.07 | -0.31 | -0.64 |
| 286 TSLA first pullback 0.5, chand 1.0 | 0.38 | -0.22 | -1.50 | -1.76 |
| 286 TSLA first pullback 0.5, to 15:55 | 0.38 | -0.21 | -0.21 | -0.52 |
| 286 TSLA first pullback 0.618, chand 1.0 | 0.34 | -0.20 | -0.02 | -0.58 |
| 286 TSLA first pullback 0.618, to 15:55 | 0.34 | -0.08 | -0.10 | -0.65 |
| 287 QQQ gap pullback 0.25, chand 1.0 | 0.24 | -0.38 | -0.62 | -1.29 |
| 287 QQQ gap pullback 0.25, to 15:55 | 0.24 | -0.31 | -0.28 | -0.39 |
| 287 QQQ gap pullback 0.5, chand 1.0 | 0.13 | -0.94 | -1.64 | -1.91 |
| 287 QQQ gap pullback 0.5, to 15:55 | 0.13 | -0.93 | -1.38 | -1.49 |
| 287 SPY gap pullback 0.25, chand 1.0 | 0.23 | -0.49 | -1.03 | -2.29 |
| 287 SPY gap pullback 0.25, to 15:55 | 0.23 | 0.08 | -0.41 | -0.78 |
| 287 SPY gap pullback 0.5, chand 1.0 | 0.13 | -0.02 | 0.14 | -0.63 |
| 287 SPY gap pullback 0.5, to 15:55 | 0.13 | -0.06 | -0.12 | -0.45 |
| 288 TSLA gap pullback 0.25, chand 1.0 | 0.20 | 0.19 | 0.32 | -0.06 |
| 288 TSLA gap pullback 0.25, to 15:55 | 0.20 | 0.28 | 0.05 | -0.15 |
| 288 TSLA gap pullback 0.5, chand 1.0 | 0.13 | -0.04 | -0.94 | -0.93 |
| 288 TSLA gap pullback 0.5, to 15:55 | 0.13 | 0.03 | 0.02 | -0.06 |
| 288 SMH gap pullback 0.25, chand 1.0 | 0.24 | -0.40 | -0.09 | -0.33 |
| 288 SMH gap pullback 0.25, to 15:55 | 0.24 | 0.05 | 0.32 | 0.19 |
| 288 SMH gap pullback 0.5, chand 1.0 | 0.15 | -0.50 | -1.53 | -1.66 |
| 288 SMH gap pullback 0.5, to 15:55 | 0.15 | -0.10 | 0.08 | 0.03 |
