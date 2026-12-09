# Small moves, group G2: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 314 QQQ wick 3 s1, exit half back | 0.50 | -2.71 | -1.33 | -2.19 |
| 314 QQQ wick 3 s1, exit 5 min | 0.45 | -1.74 | -1.48 | -1.86 |
| 314 SPY wick 3 s1, exit half back | 0.70 | -3.01 | -1.49 | -2.84 |
| 314 SPY wick 3 s1, exit 5 min | 0.62 | -2.17 | -1.43 | -2.49 |
| 314 TSLA wick 3 s1, exit half back | 0.31 | -0.96 | -0.88 | -1.34 |
| 314 TSLA wick 3 s1, exit 5 min | 0.29 | -0.49 | -0.67 | -1.44 |
| 315 QQQ half-hour marks, chand 0.5 | 11.00 | -6.52 | -2.71 | -9.75 |
| 315 QQQ half-hour marks, chand 1 | 7.96 | -3.35 | -1.92 | -5.86 |
| 315 SPY half-hour marks, chand 0.5 | 11.02 | -7.01 | -2.06 | -11.57 |
| 315 SPY half-hour marks, chand 1 | 8.08 | -3.58 | -1.41 | -6.73 |
| 315 TSLA half-hour marks, chand 0.5 | 11.32 | -3.94 | -4.30 | -12.06 |
| 315 TSLA half-hour marks, chand 1 | 8.26 | -1.22 | -2.78 | -6.95 |
| 316 QQQ lunch range breakout, chand 0.5 | 0.90 | -2.00 | -1.08 | -3.14 |
| 316 QQQ lunch range breakout, chand 1 | 0.90 | -0.28 | -0.91 | -2.28 |
| 316 SPY lunch range breakout, chand 0.5 | 0.92 | -2.25 | -1.75 | -4.79 |
| 316 SPY lunch range breakout, chand 1 | 0.92 | -0.97 | -0.92 | -2.68 |
| 316 TSLA lunch range breakout, chand 0.5 | 0.87 | -0.59 | -1.23 | -3.38 |
| 316 TSLA lunch range breakout, chand 1 | 0.87 | 0.68 | -0.50 | -1.74 |
| 317 QQQ first VWAP touch after 10:30, stop 0.5 sig | 0.36 | -0.22 | -0.04 | -0.60 |
| 317 QQQ first VWAP touch after 10:30, stop 1 sig | 0.36 | -0.09 | 0.91 | 0.54 |
| 317 SPY first VWAP touch after 10:30, stop 0.5 sig | 0.33 | 0.53 | 0.18 | -0.60 |
| 317 SPY first VWAP touch after 10:30, stop 1 sig | 0.33 | 0.20 | 0.16 | -0.44 |
| 317 TSLA first VWAP touch after 10:30, stop 0.5 sig | 0.39 | 0.33 | 0.01 | -0.47 |
| 317 TSLA first VWAP touch after 10:30, stop 1 sig | 0.39 | 0.50 | 0.17 | -0.21 |
| 318 QQQ first VWAP touch after 14:00, stop 0.5 sig | 0.23 | -0.26 | -1.67 | -2.21 |
| 318 QQQ first VWAP touch after 14:00, stop 1 sig | 0.23 | 0.26 | -1.62 | -2.01 |
| 318 SPY first VWAP touch after 14:00, stop 0.5 sig | 0.24 | -0.22 | 0.63 | -0.41 |
| 318 SPY first VWAP touch after 14:00, stop 1 sig | 0.24 | -0.29 | 0.14 | -0.74 |
| 318 TSLA first VWAP touch after 14:00, stop 0.5 sig | 0.21 | -0.23 | -1.96 | -2.76 |
| 318 TSLA first VWAP touch after 14:00, stop 1 sig | 0.21 | -0.04 | -1.12 | -1.66 |
