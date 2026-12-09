# Small moves, group A1: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| LIVE QQQ at market, 27 s late (reference) | 0.89 | 1.53 | 1.17 | 0.54 |
| LIVE SPY at market, 27 s late (reference) | 1.03 | 1.18 | 0.53 | -0.48 |
| LIVE XLK at market, 27 s late (reference) | 0.98 | 0.48 | 0.60 | 0.04 |
| LIVE SMH at market, 27 s late (reference) | 1.00 | 0.29 | 0.20 | -0.22 |
| LIVE TSLA at market, 27 s late (reference) | 0.99 | 1.47 | 1.02 | 0.20 |
| 249 QQQ limit 0 s1 better, 5 min, then market | 0.87 | 0.76 | 0.51 | 0.03 |
| 249 QQQ limit 0 s1 better, 15 min, then skip | 0.76 | 0.55 | 0.24 | -0.14 |
| 249 QQQ limit 0.5 s1 better, 10 min, then market | 0.87 | 1.06 | 0.88 | 0.31 |
| 249 QQQ limit 0.5 s1 better, 10 min, then skip | 0.64 | 0.56 | 0.67 | -0.02 |
| 249 QQQ limit 1 s1 better, 5 min, then market | 0.87 | 1.20 | 0.86 | 0.27 |
| 249 QQQ limit 1 s1 better, 15 min, then skip | 0.58 | 0.48 | 0.73 | 0.20 |
| 250 SPY limit 0 s1 better, 5 min, then market | 1.01 | 0.38 | -0.22 | -0.97 |
| 250 SPY limit 0 s1 better, 15 min, then skip | 0.88 | 0.32 | -0.79 | -1.53 |
| 250 SPY limit 0.5 s1 better, 10 min, then market | 1.00 | 0.68 | 0.23 | -0.62 |
| 250 SPY limit 0.5 s1 better, 10 min, then skip | 0.74 | 0.43 | -0.62 | -1.45 |
| 250 SPY limit 1 s1 better, 5 min, then market | 1.00 | 0.82 | 0.33 | -0.64 |
| 250 SPY limit 1 s1 better, 15 min, then skip | 0.67 | 0.56 | -0.18 | -0.94 |
| 251 XLK limit 0 s1 better, 5 min, then market | 0.95 | -0.34 | -0.16 | -0.56 |
| 251 XLK limit 0 s1 better, 15 min, then skip | 0.81 | -0.36 | -0.96 | -1.32 |
| 251 XLK limit 0.5 s1 better, 10 min, then market | 0.95 | -0.05 | 0.22 | -0.21 |
| 251 XLK limit 0.5 s1 better, 10 min, then skip | 0.66 | -0.30 | -0.82 | -1.27 |
| 251 XLK limit 1 s1 better, 5 min, then market | 0.94 | 0.06 | 0.33 | -0.14 |
| 251 XLK limit 1 s1 better, 15 min, then skip | 0.59 | -0.19 | -0.34 | -0.80 |
| 252 SMH limit 0 s1 better, 5 min, then market | 0.98 | -0.39 | -0.64 | -0.98 |
| 252 SMH limit 0 s1 better, 15 min, then skip | 0.83 | -0.58 | -0.95 | -1.31 |
| 252 SMH limit 0.5 s1 better, 10 min, then market | 0.97 | -0.23 | -0.27 | -0.58 |
| 252 SMH limit 0.5 s1 better, 10 min, then skip | 0.67 | -0.30 | -0.61 | -0.93 |
| 252 SMH limit 1 s1 better, 5 min, then market | 0.96 | -0.02 | -0.13 | -0.49 |
| 252 SMH limit 1 s1 better, 15 min, then skip | 0.59 | -0.11 | -0.64 | -0.89 |
| 253 TSLA limit 0 s1 better, 5 min, then market | 0.96 | 0.75 | 0.35 | -0.26 |
| 253 TSLA limit 0 s1 better, 15 min, then skip | 0.86 | 0.51 | 0.30 | -0.23 |
| 253 TSLA limit 0.5 s1 better, 10 min, then market | 0.96 | 1.10 | 0.73 | 0.10 |
| 253 TSLA limit 0.5 s1 better, 10 min, then skip | 0.74 | 0.63 | 0.33 | -0.23 |
| 253 TSLA limit 1 s1 better, 5 min, then market | 0.96 | 1.18 | 1.00 | 0.21 |
| 253 TSLA limit 1 s1 better, 15 min, then skip | 0.67 | 0.92 | 0.75 | 0.20 |
