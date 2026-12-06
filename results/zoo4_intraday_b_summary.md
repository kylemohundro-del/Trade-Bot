# Zoo 4, intraday_b: 20 tests

Rules fixed before the run (top of research_zoo4.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE XLF (reference) | -1.29 | -0.59 | -1.53 | 2.08 |
| LIVE XLE (reference) | -0.73 | -0.56 | -1.25 | 2.12 |
| LIVE XLV (reference) | -0.33 | -1.32 | -2.33 | 2.22 |
| LIVE SMH (reference) | 1.12 | 0.72 | 0.31 | 2.00 |
| LIVE SOXX (reference) | 1.30 | 1.11 | 0.74 | 1.95 |
| 215 XLF + shock skip | -1.17 | -0.60 | -1.51 | 1.96 |
| 215 XLF + pressure | -1.19 | -0.34 | -1.15 | 1.77 |
| 215 XLF + pressure + shock skip | -1.06 | -0.34 | -1.14 | 1.67 |
| 215 XLF hourly + shock skip | -0.69 | -0.38 | -0.99 | 1.24 |
| 215 XLE + shock skip | -0.69 | -0.81 | -1.49 | 2.05 |
| 215 XLE + pressure | -0.74 | -0.79 | -1.43 | 1.91 |
| 215 XLE + pressure + shock skip | -0.74 | -1.05 | -1.68 | 1.85 |
| 215 XLE hourly + shock skip | -0.32 | -0.78 | -1.23 | 1.31 |
| 215 XLV + shock skip | -0.40 | -1.26 | -2.28 | 2.14 |
| 215 XLV + pressure | -0.26 | -0.96 | -1.89 | 1.90 |
| 215 XLV + pressure + shock skip | -0.33 | -0.88 | -1.82 | 1.83 |
| 215 XLV hourly + shock skip | -0.28 | -0.76 | -1.34 | 1.31 |
| 215 SMH + shock skip | 1.18 | 0.83 | 0.40 | 1.89 |
| 215 SMH + pressure | 1.04 | 0.81 | 0.43 | 1.76 |
| 215 SMH + pressure + shock skip | 1.10 | 0.92 | 0.52 | 1.65 |
| 215 SMH hourly + shock skip | 1.00 | 0.83 | 0.55 | 1.20 |
| 215 SOXX + shock skip | 1.36 | 1.31 | 0.94 | 1.82 |
| 215 SOXX + pressure | 1.07 | 1.25 | 0.91 | 1.66 |
| 215 SOXX + pressure + shock skip | 1.10 | 1.41 | 1.07 | 1.55 |
| 215 SOXX hourly + shock skip | 0.88 | 1.10 | 0.86 | 1.21 |
