# Zoo 6, freq_3: 115 tests

Rules fixed before the run (top of research_zoo6.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE KRE (reference) | -0.49 | 0.59 | 0.12 | 2.24 |
| LIVE GDX (reference) | 0.21 | 0.48 | 0.08 | 2.00 |
| LIVE ARKK (reference) | 0.56 | 0.15 | -0.25 | 1.91 |
| LIVE XLY (reference) | 0.29 | 1.29 | 0.48 | 2.05 |
| LIVE XLI (reference) | -0.59 | 0.44 | -0.36 | 2.18 |
| 219 KRE every 5 min | -0.93 | 0.17 | -0.64 | 4.20 |
| 219 KRE every 5 min + pressure | -0.64 | 0.37 | -0.32 | 3.43 |
| 219 KRE every 10 min | -0.69 | 0.33 | -0.32 | 3.24 |
| 219 KRE every 10 min + pressure | -0.59 | 0.50 | -0.07 | 2.74 |
| 219 KRE every 15 min | -0.50 | 0.30 | -0.27 | 2.84 |
| 219 KRE every 15 min + pressure | -0.41 | 0.40 | -0.13 | 2.44 |
| 219 KRE every 20 min | -0.48 | 0.64 | 0.11 | 2.52 |
| 219 KRE every 20 min + pressure | -0.31 | 0.80 | 0.33 | 2.17 |
| 219 KRE every 45 min | -0.59 | 0.58 | 0.16 | 1.92 |
| 219 KRE every 45 min + pressure | -0.45 | 0.53 | 0.16 | 1.62 |
| 219 KRE every 60 min | -0.34 | 0.49 | 0.07 | 1.71 |
| 219 KRE every 60 min + pressure | -0.18 | 0.69 | 0.31 | 1.44 |
| 219 KRE every 90 min | -0.32 | 0.92 | 0.56 | 1.44 |
| 219 KRE every 90 min + pressure | -0.27 | 0.65 | 0.36 | 1.19 |
| 220 KRE no minute exit | -0.41 | 0.56 | 0.17 | 1.84 |
| 221 KRE shock skip 1.5x | -0.42 | 0.45 | -0.02 | 1.96 |
| 221 KRE shock skip 2.5x | -0.35 | 0.62 | 0.16 | 2.19 |
| 221 KRE shock skip 3x | -0.44 | 0.58 | 0.12 | 2.22 |
| 221 KRE hourly + pressure, no minute exit | -0.05 | 0.45 | 0.14 | 1.22 |
| 221 KRE pressure + 3-sigma30 target | -0.49 | 0.33 | -0.22 | 2.15 |
| 221 KRE pressure + skip after a 2% down day | -0.35 | 0.68 | 0.23 | 1.75 |
| 221 KRE pressure + VWAP exit only on heavy volume | -0.47 | 0.69 | 0.27 | 1.90 |
| 221 KRE pressure + 90-minute time stop | -0.45 | 0.67 | 0.19 | 2.07 |
| 219 GDX every 5 min | -0.58 | 0.07 | -0.59 | 3.75 |
| 219 GDX every 5 min + pressure | -0.44 | 0.12 | -0.46 | 3.13 |
| 219 GDX every 10 min | -0.11 | 0.35 | -0.18 | 2.91 |
| 219 GDX every 10 min + pressure | 0.04 | 0.52 | 0.05 | 2.48 |
| 219 GDX every 15 min | -0.03 | 0.29 | -0.19 | 2.53 |
| 219 GDX every 15 min + pressure | 0.02 | 0.26 | -0.15 | 2.18 |
| 219 GDX every 20 min | -0.16 | -0.04 | -0.49 | 2.29 |
| 219 GDX every 20 min + pressure | 0.02 | 0.03 | -0.37 | 1.97 |
| 219 GDX every 45 min | 0.19 | 0.17 | -0.19 | 1.77 |
| 219 GDX every 45 min + pressure | 0.37 | 0.17 | -0.14 | 1.51 |
| 219 GDX every 60 min | 0.28 | 0.29 | -0.04 | 1.56 |
| 219 GDX every 60 min + pressure | 0.35 | 0.37 | 0.07 | 1.33 |
| 219 GDX every 90 min | 0.12 | 0.34 | 0.05 | 1.33 |
| 219 GDX every 90 min + pressure | 0.33 | 0.27 | 0.02 | 1.11 |
| 220 GDX no minute exit | 0.35 | 0.68 | 0.38 | 1.67 |
| 221 GDX shock skip 1.5x | 0.02 | 0.20 | -0.20 | 1.75 |
| 221 GDX shock skip 2.5x | 0.16 | 0.38 | -0.04 | 1.97 |
| 221 GDX shock skip 3x | 0.17 | 0.34 | -0.08 | 1.99 |
| 221 GDX hourly + pressure, no minute exit | 0.61 | 0.45 | 0.24 | 1.14 |
| 221 GDX pressure + 3-sigma30 target | 0.16 | 0.28 | -0.13 | 1.91 |
| 221 GDX pressure + skip after a 2% down day | 0.20 | 0.44 | 0.12 | 1.52 |
| 221 GDX pressure + VWAP exit only on heavy volume | 0.37 | 0.36 | 0.02 | 1.72 |
| 221 GDX pressure + 90-minute time stop | 0.21 | 0.39 | 0.01 | 1.87 |
| 219 ARKK every 5 min | -0.12 | 0.04 | -0.63 | 3.50 |
| 219 ARKK every 5 min + pressure | 0.22 | 0.24 | -0.36 | 2.80 |
| 219 ARKK every 10 min | 0.25 | 0.13 | -0.41 | 2.75 |
| 219 ARKK every 10 min + pressure | 0.63 | 0.34 | -0.15 | 2.23 |
| 219 ARKK every 15 min | 0.44 | 0.18 | -0.29 | 2.36 |
| 219 ARKK every 15 min + pressure | 0.83 | 0.27 | -0.17 | 1.96 |
| 219 ARKK every 20 min | 0.48 | 0.73 | 0.29 | 2.12 |
| 219 ARKK every 20 min + pressure | 0.83 | 0.88 | 0.47 | 1.75 |
| 219 ARKK every 45 min | 0.52 | 0.44 | 0.07 | 1.67 |
| 219 ARKK every 45 min + pressure | 0.63 | 0.87 | 0.53 | 1.35 |
| 219 ARKK every 60 min | 0.41 | 0.44 | 0.10 | 1.50 |
| 219 ARKK every 60 min + pressure | 0.70 | 0.59 | 0.26 | 1.21 |
| 219 ARKK every 90 min | 0.48 | 0.76 | 0.44 | 1.30 |
| 219 ARKK every 90 min + pressure | 0.42 | 0.80 | 0.50 | 0.99 |
| 220 ARKK no minute exit | 0.58 | 0.13 | -0.19 | 1.66 |
| 221 ARKK shock skip 1.5x | 0.69 | -0.28 | -0.66 | 1.62 |
| 221 ARKK shock skip 2.5x | 0.67 | 0.20 | -0.20 | 1.87 |
| 221 ARKK shock skip 3x | 0.64 | 0.18 | -0.22 | 1.89 |
| 221 ARKK hourly + pressure, no minute exit | 0.67 | 0.53 | 0.29 | 1.05 |
| 221 ARKK pressure + 3-sigma30 target | 0.89 | 0.23 | -0.19 | 1.76 |
| 221 ARKK pressure + skip after a 2% down day | 0.98 | 0.56 | 0.21 | 1.28 |
| 221 ARKK pressure + VWAP exit only on heavy volume | 0.83 | 0.21 | -0.15 | 1.57 |
| 221 ARKK pressure + 90-minute time stop | 0.56 | 0.06 | -0.35 | 1.72 |
| 219 XLY every 5 min | -0.42 | 0.52 | -0.80 | 3.95 |
| 219 XLY every 5 min + pressure | -0.28 | 0.59 | -0.55 | 3.26 |
| 219 XLY every 10 min | -0.17 | 0.90 | -0.14 | 3.04 |
| 219 XLY every 10 min + pressure | -0.20 | 0.99 | 0.07 | 2.57 |
| 219 XLY every 15 min | 0.09 | 0.95 | -0.01 | 2.59 |
| 219 XLY every 15 min + pressure | 0.12 | 1.05 | 0.20 | 2.21 |
| 219 XLY every 20 min | -0.05 | 1.29 | 0.46 | 2.34 |
| 219 XLY every 20 min + pressure | -0.05 | 1.31 | 0.56 | 2.02 |
| 219 XLY every 45 min | 0.20 | 1.00 | 0.28 | 1.77 |
| 219 XLY every 45 min + pressure | 0.19 | 0.96 | 0.30 | 1.50 |
| 219 XLY every 60 min | 0.15 | 1.37 | 0.68 | 1.59 |
| 219 XLY every 60 min + pressure | 0.15 | 1.37 | 0.74 | 1.32 |
| 219 XLY every 90 min | 0.42 | 1.23 | 0.62 | 1.34 |
| 219 XLY every 90 min + pressure | 0.24 | 1.14 | 0.60 | 1.07 |
| 220 XLY no minute exit | 0.23 | 0.89 | 0.24 | 1.76 |
| 221 XLY shock skip 1.5x | 0.40 | 1.31 | 0.56 | 1.72 |
| 221 XLY shock skip 2.5x | 0.42 | 1.14 | 0.33 | 2.00 |
| 221 XLY shock skip 3x | 0.38 | 1.28 | 0.47 | 2.03 |
| 221 XLY hourly + pressure, no minute exit | -0.14 | 0.44 | -0.05 | 1.17 |
| 221 XLY pressure + 3-sigma30 target | 0.39 | 1.36 | 0.54 | 1.94 |
| 221 XLY pressure + skip after a 2% down day | 0.47 | 1.46 | 0.74 | 1.66 |
| 221 XLY pressure + VWAP exit only on heavy volume | 0.28 | 1.22 | 0.52 | 1.74 |
| 221 XLY pressure + 90-minute time stop | 0.27 | 1.06 | 0.28 | 1.87 |
| 219 XLI every 5 min | -1.07 | -0.31 | -1.68 | 4.09 |
| 219 XLI every 5 min + pressure | -0.98 | -0.16 | -1.35 | 3.33 |
| 219 XLI every 10 min | -0.76 | 0.13 | -0.94 | 3.16 |
| 219 XLI every 10 min + pressure | -0.73 | 0.28 | -0.67 | 2.66 |
| 219 XLI every 15 min | -0.61 | -0.01 | -0.97 | 2.72 |
| 219 XLI every 15 min + pressure | -0.50 | 0.07 | -0.81 | 2.33 |
| 219 XLI every 20 min | -0.78 | 0.73 | -0.13 | 2.43 |
| 219 XLI every 20 min + pressure | -0.61 | 0.92 | 0.15 | 2.08 |
| 219 XLI every 45 min | -0.65 | 0.23 | -0.50 | 1.89 |
| 219 XLI every 45 min + pressure | -0.52 | 0.52 | -0.16 | 1.58 |
| 219 XLI every 60 min | -0.53 | 0.39 | -0.32 | 1.66 |
| 219 XLI every 60 min + pressure | -0.22 | 0.57 | -0.06 | 1.35 |
| 219 XLI every 90 min | -0.48 | 0.25 | -0.40 | 1.41 |
| 219 XLI every 90 min + pressure | -0.30 | 0.44 | -0.14 | 1.12 |
| 220 XLI no minute exit | -0.45 | 0.09 | -0.55 | 1.83 |
| 221 XLI shock skip 1.5x | -0.57 | -0.29 | -1.13 | 1.82 |
| 221 XLI shock skip 2.5x | -0.47 | 0.56 | -0.23 | 2.12 |
| 221 XLI shock skip 3x | -0.54 | 0.45 | -0.35 | 2.16 |
| 221 XLI hourly + pressure, no minute exit | -0.14 | 0.18 | -0.29 | 1.17 |
| 221 XLI pressure + 3-sigma30 target | -0.47 | 0.48 | -0.38 | 2.05 |
| 221 XLI pressure + skip after a 2% down day | -0.38 | 0.60 | -0.14 | 1.78 |
| 221 XLI pressure + VWAP exit only on heavy volume | -0.34 | 0.45 | -0.25 | 1.82 |
| 221 XLI pressure + 90-minute time stop | -0.43 | 0.33 | -0.48 | 1.98 |
