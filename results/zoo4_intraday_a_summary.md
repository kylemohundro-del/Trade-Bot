# Zoo 4, intraday_a: 20 tests

Rules fixed before the run (top of research_zoo4.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE SPY (reference) | 1.42 | 0.81 | -0.20 | 2.06 |
| LIVE QQQ (reference) | 1.68 | 1.39 | 0.71 | 1.96 |
| LIVE IWM (reference) | 0.21 | -0.09 | -0.72 | 2.24 |
| LIVE DIA (reference) | 0.34 | 0.60 | -0.47 | 2.04 |
| LIVE XLK (reference) | 0.99 | 0.97 | 0.39 | 1.96 |
| 215 SPY + shock skip | 1.47 | 0.96 | -0.03 | 1.88 |
| 215 SPY + pressure | 1.41 | 1.04 | 0.13 | 1.83 |
| 215 SPY + pressure + shock skip | 1.47 | 1.19 | 0.29 | 1.68 |
| 215 SPY hourly + shock skip | 1.17 | 0.86 | 0.24 | 1.21 |
| 215 QQQ + shock skip | 1.85 | 1.53 | 0.82 | 1.81 |
| 215 QQQ + pressure | 1.70 | 1.46 | 0.84 | 1.77 |
| 215 QQQ + pressure + shock skip | 1.85 | 1.61 | 0.95 | 1.64 |
| 215 QQQ hourly + shock skip | 1.71 | 1.63 | 1.19 | 1.19 |
| 215 IWM + shock skip | 0.46 | -0.17 | -0.79 | 2.14 |
| 215 IWM + pressure | 0.29 | -0.07 | -0.65 | 1.96 |
| 215 IWM + pressure + shock skip | 0.51 | -0.15 | -0.73 | 1.87 |
| 215 IWM hourly + shock skip | 0.56 | -0.16 | -0.58 | 1.35 |
| 215 DIA + shock skip | 0.45 | 0.59 | -0.47 | 1.90 |
| 215 DIA + pressure | 0.54 | 0.80 | -0.16 | 1.73 |
| 215 DIA + pressure + shock skip | 0.60 | 0.87 | -0.08 | 1.61 |
| 215 DIA hourly + shock skip | 0.26 | 0.05 | -0.65 | 1.24 |
| 215 XLK + shock skip | 1.12 | 1.26 | 0.64 | 1.82 |
| 215 XLK + pressure | 1.15 | 1.04 | 0.52 | 1.71 |
| 215 XLK + pressure + shock skip | 1.31 | 1.33 | 0.77 | 1.58 |
| 215 XLK hourly + shock skip | 1.14 | 1.50 | 1.11 | 1.18 |
