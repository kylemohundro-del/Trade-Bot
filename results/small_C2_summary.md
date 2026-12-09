# Small moves, group C2: 20 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 274 QQQ add half 0.25 sig above VWAP, sold at the high | 1.25 | 1.38 | 1.20 | 0.44 |
| 274 QQQ add half 0.25 sig above VWAP, held with the core | 1.13 | 1.43 | 1.24 | 0.59 |
| 274 QQQ add half 0.5 sig above VWAP, sold at the high | 1.44 | 1.42 | 1.17 | 0.38 |
| 274 QQQ add half 0.5 sig above VWAP, held with the core | 1.17 | 1.47 | 1.30 | 0.64 |
| 275 SPY add half 0.25 sig above VWAP, sold at the high | 1.52 | 1.07 | 0.55 | -0.70 |
| 275 SPY add half 0.25 sig above VWAP, held with the core | 1.34 | 1.10 | 0.50 | -0.64 |
| 275 SPY add half 0.5 sig above VWAP, sold at the high | 1.72 | 1.04 | 0.59 | -0.61 |
| 275 SPY add half 0.5 sig above VWAP, held with the core | 1.36 | 1.14 | 0.60 | -0.57 |
| 276 XLK add half 0.25 sig above VWAP, sold at the high | 1.37 | 0.06 | 0.51 | -0.12 |
| 276 XLK add half 0.25 sig above VWAP, held with the core | 1.26 | 0.16 | 0.57 | -0.02 |
| 276 XLK add half 0.5 sig above VWAP, sold at the high | 1.53 | -0.01 | 0.42 | -0.23 |
| 276 XLK add half 0.5 sig above VWAP, held with the core | 1.28 | 0.23 | 0.57 | 0.03 |
| 277 SMH add half 0.25 sig above VWAP, sold at the high | 1.47 | -0.11 | 0.02 | -0.49 |
| 277 SMH add half 0.25 sig above VWAP, held with the core | 1.31 | -0.04 | 0.16 | -0.27 |
| 277 SMH add half 0.5 sig above VWAP, sold at the high | 1.64 | -0.17 | 0.01 | -0.49 |
| 277 SMH add half 0.5 sig above VWAP, held with the core | 1.33 | 0.02 | 0.26 | -0.22 |
| 278 TSLA add half 0.25 sig above VWAP, sold at the high | 1.46 | 1.43 | 1.06 | 0.02 |
| 278 TSLA add half 0.25 sig above VWAP, held with the core | 1.28 | 1.43 | 1.02 | 0.09 |
| 278 TSLA add half 0.5 sig above VWAP, sold at the high | 1.63 | 1.37 | 0.98 | -0.03 |
| 278 TSLA add half 0.5 sig above VWAP, held with the core | 1.31 | 1.49 | 0.94 | 0.05 |
