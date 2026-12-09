# Small moves, group A2: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 254 QQQ exit by limit at the close, 1 min | 0.89 | 1.10 | 0.76 | 0.25 |
| 254 QQQ exit by limit at the close, 3 min | 0.89 | 1.09 | 0.78 | 0.28 |
| 254 QQQ exit by limit at the close, 5 min | 0.89 | 1.07 | 0.78 | 0.29 |
| 254 QQQ exit by limit at the VWAP, 1 min | 0.89 | 1.40 | 1.06 | 0.46 |
| 254 QQQ exit by limit at the VWAP, 3 min | 0.89 | 1.38 | 1.08 | 0.47 |
| 254 QQQ exit by limit at the VWAP, 5 min | 0.89 | 1.33 | 1.08 | 0.46 |
| 255 SPY exit by limit at the close, 1 min | 1.03 | 0.61 | 0.04 | -0.81 |
| 255 SPY exit by limit at the close, 3 min | 1.03 | 0.61 | 0.03 | -0.81 |
| 255 SPY exit by limit at the close, 5 min | 1.03 | 0.57 | 0.02 | -0.80 |
| 255 SPY exit by limit at the VWAP, 1 min | 1.03 | 0.93 | 0.37 | -0.61 |
| 255 SPY exit by limit at the VWAP, 3 min | 1.03 | 0.95 | 0.33 | -0.66 |
| 255 SPY exit by limit at the VWAP, 5 min | 1.03 | 0.93 | 0.33 | -0.66 |
| 256 XLK exit by limit at the close, 1 min | 0.98 | 0.02 | 0.13 | -0.35 |
| 256 XLK exit by limit at the close, 3 min | 0.98 | 0.02 | 0.11 | -0.36 |
| 256 XLK exit by limit at the close, 5 min | 0.98 | 0.01 | 0.13 | -0.33 |
| 256 XLK exit by limit at the VWAP, 1 min | 0.98 | 0.29 | 0.42 | -0.12 |
| 256 XLK exit by limit at the VWAP, 3 min | 0.98 | 0.28 | 0.38 | -0.18 |
| 256 XLK exit by limit at the VWAP, 5 min | 0.98 | 0.26 | 0.37 | -0.20 |
| 257 SMH exit by limit at the close, 1 min | 1.00 | -0.12 | -0.09 | -0.44 |
| 257 SMH exit by limit at the close, 3 min | 1.00 | -0.14 | -0.11 | -0.43 |
| 257 SMH exit by limit at the close, 5 min | 1.00 | -0.16 | -0.12 | -0.44 |
| 257 SMH exit by limit at the VWAP, 1 min | 1.00 | 0.14 | 0.14 | -0.24 |
| 257 SMH exit by limit at the VWAP, 3 min | 1.00 | 0.12 | 0.13 | -0.24 |
| 257 SMH exit by limit at the VWAP, 5 min | 1.00 | 0.10 | 0.09 | -0.27 |
| 258 TSLA exit by limit at the close, 1 min | 0.99 | 1.03 | 0.53 | -0.17 |
| 258 TSLA exit by limit at the close, 3 min | 0.99 | 1.03 | 0.57 | -0.13 |
| 258 TSLA exit by limit at the close, 5 min | 0.99 | 1.04 | 0.63 | -0.05 |
| 258 TSLA exit by limit at the VWAP, 1 min | 0.99 | 1.34 | 0.81 | 0.03 |
| 258 TSLA exit by limit at the VWAP, 3 min | 0.99 | 1.32 | 0.83 | 0.02 |
| 258 TSLA exit by limit at the VWAP, 5 min | 0.99 | 1.32 | 0.85 | 0.07 |
