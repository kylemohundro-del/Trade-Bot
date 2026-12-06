# Zoo 3, regimes: 25 tests

Rules fixed before the run (top of research_zoo3.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE-Q (baseline) | 1.70 | 1.46 | 0.84 | 1.77 |
| 192 skip Mondays | 1.57 | 1.43 | 0.89 | 1.44 |
| 192 skip Fridays | 1.26 | 1.48 | 0.84 | 1.41 |
| 192 skip monthly option expiry | 1.67 | 1.36 | 0.74 | 1.69 |
| 192 skip quarterly expiry | 1.68 | 1.49 | 0.87 | 1.74 |
| 192 skip last trading day of month | 1.72 | 1.39 | 0.78 | 1.69 |
| 192 skip first trading day of month | 1.65 | 1.55 | 0.94 | 1.68 |
| 192 skip early-close days | 1.68 | 1.46 | 0.84 | 1.77 |
| 192 only high volatility | 1.05 | 1.23 | 0.87 | 0.82 |
| 192 only low volatility | 1.35 | 0.87 | 0.37 | 0.87 |
| 192 only above 200-day | 1.42 | 1.16 | 0.50 | 1.35 |
| 192 only below 200-day | 1.14 | 0.94 | 0.87 | 0.30 |
| 192 skip after a 2% up day | 1.65 | 1.35 | 0.73 | 1.68 |
| 192 skip after a 2% down day | 1.74 | 1.65 | 1.05 | 1.63 |
| 192 only small gaps | 1.09 | 1.26 | 0.81 | 1.17 |
| 192 only large gaps | 1.32 | 0.73 | 0.27 | 0.60 |
| 192 skip December | 1.71 | 1.42 | 0.82 | 1.63 |
| 192 skip July and August | 1.47 | 1.48 | 0.95 | 1.47 |
| 192 only when SPY and QQQ trends agree | 1.45 | 1.15 | 0.54 | 1.57 |
| 192 skip after a 3% fall in 3 days | 1.86 | 1.37 | 0.72 | 1.61 |
| 192 only days the 10:00 decision gave a side | 1.21 | 1.19 | 0.73 | 0.87 |
| 192 skip after the seat lost a sigma30 | 1.43 | 0.59 | -0.05 | 1.39 |
| 192 Tuesday to Thursday only | 1.09 | 1.46 | 0.93 | 1.08 |
| 192 skip Thanksgiving and Christmas weeks | 1.60 | 1.42 | 0.80 | 1.70 |
| 192 only after a below-average range | 1.43 | 1.12 | 0.68 | 0.92 |
| 192 only after an above-average range | 1.00 | 0.94 | 0.50 | 0.85 |
