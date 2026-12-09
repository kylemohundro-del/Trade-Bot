# Small moves, group C2: 20 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 274 QQQ add half 0.25 sig above VWAP, sold at the high | 1.25 | 1.34 | 1.13 | 0.37 |
| 274 QQQ add half 0.25 sig above VWAP, held with the core | 1.13 | 1.39 | 1.17 | 0.52 |
| 274 QQQ add half 0.5 sig above VWAP, sold at the high | 1.44 | 1.37 | 1.09 | 0.30 |
| 274 QQQ add half 0.5 sig above VWAP, held with the core | 1.17 | 1.43 | 1.22 | 0.56 |
| 275 SPY add half 0.25 sig above VWAP, sold at the high | 1.52 | 1.01 | 0.45 | -0.79 |
| 275 SPY add half 0.25 sig above VWAP, held with the core | 1.35 | 1.04 | 0.41 | -0.73 |
| 275 SPY add half 0.5 sig above VWAP, sold at the high | 1.72 | 0.98 | 0.49 | -0.70 |
| 275 SPY add half 0.5 sig above VWAP, held with the core | 1.37 | 1.09 | 0.50 | -0.66 |
| 276 XLK add half 0.25 sig above VWAP, sold at the high | 1.37 | 0.05 | 0.48 | -0.15 |
| 276 XLK add half 0.25 sig above VWAP, held with the core | 1.26 | 0.15 | 0.54 | -0.05 |
| 276 XLK add half 0.5 sig above VWAP, sold at the high | 1.53 | -0.02 | 0.39 | -0.26 |
| 276 XLK add half 0.5 sig above VWAP, held with the core | 1.28 | 0.22 | 0.54 | 0.01 |
| 277 SMH add half 0.25 sig above VWAP, sold at the high | 1.47 | -0.11 | 0.02 | -0.49 |
| 277 SMH add half 0.25 sig above VWAP, held with the core | 1.31 | -0.04 | 0.16 | -0.27 |
| 277 SMH add half 0.5 sig above VWAP, sold at the high | 1.64 | -0.17 | 0.01 | -0.49 |
| 277 SMH add half 0.5 sig above VWAP, held with the core | 1.33 | 0.02 | 0.26 | -0.22 |
| 278 TSLA add half 0.25 sig above VWAP, sold at the high | 1.46 | 1.43 | 1.03 | -0.00 |
| 278 TSLA add half 0.25 sig above VWAP, held with the core | 1.28 | 1.43 | 0.97 | 0.05 |
| 278 TSLA add half 0.5 sig above VWAP, sold at the high | 1.63 | 1.37 | 0.95 | -0.07 |
| 278 TSLA add half 0.5 sig above VWAP, held with the core | 1.31 | 1.49 | 0.90 | 0.01 |
