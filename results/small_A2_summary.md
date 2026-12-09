# Small moves, group A2: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 254 QQQ exit by limit at the close, 1 min | 0.88 | 1.12 | 0.83 | 0.32 |
| 254 QQQ exit by limit at the close, 3 min | 0.88 | 1.10 | 0.86 | 0.35 |
| 254 QQQ exit by limit at the close, 5 min | 0.88 | 1.08 | 0.85 | 0.36 |
| 254 QQQ exit by limit at the VWAP, 1 min | 0.88 | 1.43 | 1.13 | 0.53 |
| 254 QQQ exit by limit at the VWAP, 3 min | 0.88 | 1.41 | 1.16 | 0.55 |
| 254 QQQ exit by limit at the VWAP, 5 min | 0.88 | 1.36 | 1.15 | 0.53 |
| 255 SPY exit by limit at the close, 1 min | 1.03 | 0.66 | 0.13 | -0.71 |
| 255 SPY exit by limit at the close, 3 min | 1.03 | 0.67 | 0.12 | -0.72 |
| 255 SPY exit by limit at the close, 5 min | 1.03 | 0.62 | 0.12 | -0.71 |
| 255 SPY exit by limit at the VWAP, 1 min | 1.03 | 0.98 | 0.47 | -0.51 |
| 255 SPY exit by limit at the VWAP, 3 min | 1.03 | 1.00 | 0.43 | -0.57 |
| 255 SPY exit by limit at the VWAP, 5 min | 1.03 | 0.98 | 0.43 | -0.57 |
| 256 XLK exit by limit at the close, 1 min | 0.98 | 0.03 | 0.16 | -0.33 |
| 256 XLK exit by limit at the close, 3 min | 0.98 | 0.03 | 0.14 | -0.33 |
| 256 XLK exit by limit at the close, 5 min | 0.98 | 0.02 | 0.16 | -0.30 |
| 256 XLK exit by limit at the VWAP, 1 min | 0.98 | 0.30 | 0.45 | -0.09 |
| 256 XLK exit by limit at the VWAP, 3 min | 0.98 | 0.29 | 0.41 | -0.16 |
| 256 XLK exit by limit at the VWAP, 5 min | 0.98 | 0.27 | 0.40 | -0.18 |
| 257 SMH exit by limit at the close, 1 min | 1.00 | -0.12 | -0.09 | -0.44 |
| 257 SMH exit by limit at the close, 3 min | 1.00 | -0.14 | -0.11 | -0.43 |
| 257 SMH exit by limit at the close, 5 min | 1.00 | -0.16 | -0.12 | -0.44 |
| 257 SMH exit by limit at the VWAP, 1 min | 1.00 | 0.14 | 0.14 | -0.24 |
| 257 SMH exit by limit at the VWAP, 3 min | 1.00 | 0.12 | 0.13 | -0.24 |
| 257 SMH exit by limit at the VWAP, 5 min | 1.00 | 0.10 | 0.09 | -0.27 |
| 258 TSLA exit by limit at the close, 1 min | 0.99 | 1.04 | 0.56 | -0.14 |
| 258 TSLA exit by limit at the close, 3 min | 0.99 | 1.03 | 0.60 | -0.11 |
| 258 TSLA exit by limit at the close, 5 min | 0.99 | 1.04 | 0.66 | -0.02 |
| 258 TSLA exit by limit at the VWAP, 1 min | 0.99 | 1.34 | 0.83 | 0.06 |
| 258 TSLA exit by limit at the VWAP, 3 min | 0.99 | 1.33 | 0.85 | 0.04 |
| 258 TSLA exit by limit at the VWAP, 5 min | 0.99 | 1.32 | 0.88 | 0.10 |
