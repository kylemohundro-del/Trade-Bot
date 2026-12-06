# Zoo 3, sizing_seats: 24 tests

Rules fixed before the run (top of research_zoo3.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE-Q (baseline) | 1.70 | 1.46 | 0.84 | 1.77 |
| LIVE SPY (baseline) | 1.42 | 0.81 | -0.20 | 2.06 |
| LIVE XLK (baseline) | 0.99 | 0.97 | 0.39 | 1.96 |
| LIVE SMH (baseline) | 1.12 | 0.72 | 0.31 | 2.00 |
| LIVE TSLA (baseline) | 1.70 | 1.24 | 0.43 | 1.98 |
| 202 size by pressure strength | 1.72 | 1.47 | 0.82 | 1.77 |
| 202 size by distance past the band | 1.62 | 1.31 | 0.75 | 1.77 |
| 202 size by time of day | 1.61 | 1.52 | 0.95 | 1.77 |
| 202 half size on noisy days | 1.72 | 1.41 | 0.70 | 1.77 |
| 202 half size in high volatility | 1.60 | 1.28 | 0.67 | 1.77 |
| 202 1.25x after a winning day | 1.61 | 1.37 | 0.76 | 1.77 |
| 202 1.5x midweek | 1.60 | 1.55 | 0.91 | 1.77 |
| 202 half size Mondays and Fridays | 1.52 | 1.58 | 0.94 | 1.77 |
| 202 1.25x with the 200-day trend | 1.72 | 1.48 | 0.80 | 1.77 |
| 202 1.25x with the gap | 1.75 | 1.51 | 0.84 | 1.77 |
| 203 SPY + pressure + shock skip | 1.47 | 1.19 | 0.29 | 1.68 |
| 203 SPY + 60-min pressure | 1.50 | 1.04 | 0.13 | 1.81 |
| 203 SPY + pressure since the open | 1.42 | 0.58 | -0.43 | 1.84 |
| 203 XLK + pressure + shock skip | 1.31 | 1.33 | 0.77 | 1.58 |
| 203 XLK + 60-min pressure | 1.10 | 1.08 | 0.53 | 1.69 |
| 203 XLK + pressure since the open | 1.02 | 1.11 | 0.57 | 1.70 |
| 203 SMH + pressure + shock skip | 1.10 | 0.92 | 0.52 | 1.65 |
| 203 SMH + 60-min pressure | 0.93 | 0.66 | 0.29 | 1.72 |
| 203 SMH + pressure since the open | 0.95 | 0.80 | 0.42 | 1.75 |
| 203 TSLA + pressure + shock skip | 1.76 | 1.41 | 0.66 | 1.72 |
| 203 TSLA + 60-min pressure | 1.71 | 1.44 | 0.68 | 1.79 |
| 203 TSLA + pressure since the open | 1.66 | 1.33 | 0.51 | 1.88 |
| 204 TQQQ hourly + pressure + shock skip | 1.08 | 1.29 | 1.00 | 1.60 |
| 204 TQQQ LIVE-Q + shock skip | 0.90 | 1.26 | 0.79 | 2.11 |
