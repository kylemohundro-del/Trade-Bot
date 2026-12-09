# Small moves, group G2: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| 314 QQQ wick 3 s1, exit half back | 0.50 | -2.70 | -1.33 | -2.17 |
| 314 QQQ wick 3 s1, exit 5 min | 0.45 | -1.73 | -1.47 | -1.85 |
| 314 SPY wick 3 s1, exit half back | 0.69 | -3.00 | -1.48 | -2.82 |
| 314 SPY wick 3 s1, exit 5 min | 0.62 | -2.16 | -1.42 | -2.48 |
| 314 TSLA wick 3 s1, exit half back | 0.31 | -0.96 | -0.87 | -1.33 |
| 314 TSLA wick 3 s1, exit 5 min | 0.29 | -0.49 | -0.67 | -1.44 |
| 315 QQQ half-hour marks, chand 0.5 | 10.98 | -6.55 | -2.72 | -9.77 |
| 315 QQQ half-hour marks, chand 1 | 7.95 | -3.35 | -1.84 | -5.78 |
| 315 SPY half-hour marks, chand 0.5 | 11.01 | -7.06 | -2.04 | -11.56 |
| 315 SPY half-hour marks, chand 1 | 8.07 | -3.61 | -1.31 | -6.62 |
| 315 TSLA half-hour marks, chand 0.5 | 11.31 | -3.97 | -4.25 | -11.99 |
| 315 TSLA half-hour marks, chand 1 | 8.25 | -1.24 | -2.76 | -6.92 |
| 316 QQQ lunch range breakout, chand 0.5 | 0.90 | -2.01 | -1.08 | -3.14 |
| 316 QQQ lunch range breakout, chand 1 | 0.90 | -0.29 | -0.91 | -2.27 |
| 316 SPY lunch range breakout, chand 0.5 | 0.92 | -2.28 | -1.75 | -4.77 |
| 316 SPY lunch range breakout, chand 1 | 0.92 | -0.99 | -0.93 | -2.69 |
| 316 TSLA lunch range breakout, chand 0.5 | 0.86 | -0.59 | -1.23 | -3.37 |
| 316 TSLA lunch range breakout, chand 1 | 0.86 | 0.68 | -0.50 | -1.73 |
| 317 QQQ first VWAP touch after 10:30, stop 0.5 sig | 0.36 | -0.18 | -0.04 | -0.59 |
| 317 QQQ first VWAP touch after 10:30, stop 1 sig | 0.36 | -0.07 | 0.91 | 0.54 |
| 317 SPY first VWAP touch after 10:30, stop 0.5 sig | 0.33 | 0.57 | 0.16 | -0.61 |
| 317 SPY first VWAP touch after 10:30, stop 1 sig | 0.33 | 0.23 | 0.16 | -0.45 |
| 317 TSLA first VWAP touch after 10:30, stop 0.5 sig | 0.39 | 0.33 | 0.02 | -0.46 |
| 317 TSLA first VWAP touch after 10:30, stop 1 sig | 0.39 | 0.49 | 0.14 | -0.23 |
| 318 QQQ first VWAP touch after 14:00, stop 0.5 sig | 0.23 | -0.25 | -1.66 | -2.20 |
| 318 QQQ first VWAP touch after 14:00, stop 1 sig | 0.23 | 0.27 | -1.61 | -2.00 |
| 318 SPY first VWAP touch after 14:00, stop 0.5 sig | 0.24 | -0.22 | 0.59 | -0.45 |
| 318 SPY first VWAP touch after 14:00, stop 1 sig | 0.24 | -0.29 | 0.09 | -0.80 |
| 318 TSLA first VWAP touch after 14:00, stop 0.5 sig | 0.21 | -0.23 | -1.95 | -2.75 |
| 318 TSLA first VWAP touch after 14:00, stop 1 sig | 0.21 | -0.04 | -1.12 | -1.65 |
