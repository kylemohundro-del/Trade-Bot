# Zoo 4, intraday_d: 20 tests

Rules fixed before the run (top of research_zoo4.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE KRE (reference) | -0.49 | 0.59 | 0.12 | 2.24 |
| LIVE GDX (reference) | 0.21 | 0.48 | 0.08 | 2.00 |
| LIVE ARKK (reference) | 0.56 | 0.15 | -0.25 | 1.91 |
| LIVE XLY (reference) | 0.29 | 1.29 | 0.48 | 2.05 |
| LIVE XLI (reference) | -0.59 | 0.44 | -0.36 | 2.18 |
| 215 KRE + shock skip | -0.39 | 0.60 | 0.14 | 2.14 |
| 215 KRE + pressure | -0.41 | 0.67 | 0.24 | 1.95 |
| 215 KRE + pressure + shock skip | -0.34 | 0.68 | 0.26 | 1.87 |
| 215 KRE hourly + shock skip | -0.18 | 0.35 | 0.02 | 1.33 |
| 215 GDX + shock skip | 0.19 | 0.31 | -0.10 | 1.93 |
| 215 GDX + pressure | 0.30 | 0.44 | 0.08 | 1.76 |
| 215 GDX + pressure + shock skip | 0.26 | 0.22 | -0.14 | 1.70 |
| 215 GDX hourly + shock skip | 0.59 | 0.15 | -0.10 | 1.23 |
| 215 ARKK + shock skip | 0.65 | 0.03 | -0.37 | 1.81 |
| 215 ARKK + pressure | 0.78 | 0.19 | -0.19 | 1.61 |
| 215 ARKK + pressure + shock skip | 0.83 | 0.05 | -0.32 | 1.53 |
| 215 ARKK hourly + shock skip | 0.60 | 0.26 | 0.01 | 1.20 |
| 215 XLY + shock skip | 0.53 | 1.22 | 0.43 | 1.92 |
| 215 XLY + pressure | 0.31 | 1.27 | 0.55 | 1.78 |
| 215 XLY + pressure + shock skip | 0.56 | 1.08 | 0.37 | 1.66 |
| 215 XLY hourly + shock skip | 0.12 | 0.52 | 0.03 | 1.26 |
| 215 XLI + shock skip | -0.45 | 0.32 | -0.48 | 2.05 |
| 215 XLI + pressure | -0.34 | 0.51 | -0.24 | 1.87 |
| 215 XLI + pressure + shock skip | -0.15 | 0.44 | -0.29 | 1.75 |
| 215 XLI hourly + shock skip | -0.37 | -0.05 | -0.56 | 1.30 |
