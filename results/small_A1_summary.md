# Small moves, group A1: 30 tests

Rules fixed before the run (top of research_small.py). Split at 2024-05-01. Fills: market orders 27 seconds late and paying half the measured bid-ask spread; limit orders only when a bar trades through them; stop orders one cent worse than the worse of the stop and the bar's open. Harsh: 1 bp more on market and stop orders (3 bp TSLA) and limits filled only when traded through by that much.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| LIVE QQQ at market, 27 s late (reference) | 0.88 | 1.57 | 1.25 | 0.61 |
| LIVE SPY at market, 27 s late (reference) | 1.03 | 1.23 | 0.62 | -0.39 |
| LIVE XLK at market, 27 s late (reference) | 0.98 | 0.49 | 0.64 | 0.07 |
| LIVE SMH at market, 27 s late (reference) | 1.00 | 0.29 | 0.19 | -0.22 |
| LIVE TSLA at market, 27 s late (reference) | 0.99 | 1.47 | 1.04 | 0.22 |
| 249 QQQ limit 0 s1 better, 5 min, then market | 0.87 | 0.80 | 0.58 | 0.10 |
| 249 QQQ limit 0 s1 better, 15 min, then skip | 0.76 | 0.59 | 0.33 | -0.07 |
| 249 QQQ limit 0.5 s1 better, 10 min, then market | 0.87 | 1.10 | 0.95 | 0.38 |
| 249 QQQ limit 0.5 s1 better, 10 min, then skip | 0.64 | 0.61 | 0.75 | 0.06 |
| 249 QQQ limit 1 s1 better, 5 min, then market | 0.87 | 1.24 | 0.94 | 0.34 |
| 249 QQQ limit 1 s1 better, 15 min, then skip | 0.57 | 0.52 | 0.82 | 0.26 |
| 250 SPY limit 0 s1 better, 5 min, then market | 1.00 | 0.43 | -0.14 | -0.89 |
| 250 SPY limit 0 s1 better, 15 min, then skip | 0.88 | 0.37 | -0.76 | -1.49 |
| 250 SPY limit 0.5 s1 better, 10 min, then market | 1.00 | 0.73 | 0.30 | -0.55 |
| 250 SPY limit 0.5 s1 better, 10 min, then skip | 0.74 | 0.50 | -0.58 | -1.41 |
| 250 SPY limit 1 s1 better, 5 min, then market | 1.00 | 0.88 | 0.41 | -0.57 |
| 250 SPY limit 1 s1 better, 15 min, then skip | 0.67 | 0.63 | -0.14 | -0.93 |
| 251 XLK limit 0 s1 better, 5 min, then market | 0.95 | -0.33 | -0.12 | -0.53 |
| 251 XLK limit 0 s1 better, 15 min, then skip | 0.81 | -0.36 | -0.91 | -1.27 |
| 251 XLK limit 0.5 s1 better, 10 min, then market | 0.95 | -0.05 | 0.25 | -0.18 |
| 251 XLK limit 0.5 s1 better, 10 min, then skip | 0.66 | -0.31 | -0.76 | -1.21 |
| 251 XLK limit 1 s1 better, 5 min, then market | 0.94 | 0.07 | 0.37 | -0.11 |
| 251 XLK limit 1 s1 better, 15 min, then skip | 0.59 | -0.19 | -0.28 | -0.74 |
| 252 SMH limit 0 s1 better, 5 min, then market | 0.98 | -0.40 | -0.64 | -0.98 |
| 252 SMH limit 0 s1 better, 15 min, then skip | 0.83 | -0.58 | -0.95 | -1.31 |
| 252 SMH limit 0.5 s1 better, 10 min, then market | 0.97 | -0.23 | -0.27 | -0.58 |
| 252 SMH limit 0.5 s1 better, 10 min, then skip | 0.67 | -0.30 | -0.61 | -0.93 |
| 252 SMH limit 1 s1 better, 5 min, then market | 0.96 | -0.03 | -0.13 | -0.49 |
| 252 SMH limit 1 s1 better, 15 min, then skip | 0.59 | -0.11 | -0.64 | -0.89 |
| 253 TSLA limit 0 s1 better, 5 min, then market | 0.96 | 0.75 | 0.38 | -0.23 |
| 253 TSLA limit 0 s1 better, 15 min, then skip | 0.86 | 0.51 | 0.33 | -0.20 |
| 253 TSLA limit 0.5 s1 better, 10 min, then market | 0.96 | 1.09 | 0.77 | 0.14 |
| 253 TSLA limit 0.5 s1 better, 10 min, then skip | 0.74 | 0.63 | 0.38 | -0.17 |
| 253 TSLA limit 1 s1 better, 5 min, then market | 0.96 | 1.18 | 1.03 | 0.25 |
| 253 TSLA limit 1 s1 better, 15 min, then skip | 0.67 | 0.92 | 0.81 | 0.26 |
