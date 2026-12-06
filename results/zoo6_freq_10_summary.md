# Zoo 6, freq_10: 92 tests

Rules fixed before the run (top of research_zoo6.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE FXI (reference) | -1.44 | -0.49 | -1.16 | 1.75 |
| LIVE EWJ (reference) | -1.26 | 0.09 | -0.71 | 1.82 |
| LIVE EWZ (reference) | -0.53 | 0.62 | 0.04 | 2.20 |
| LIVE EWG (reference) | -1.43 | -0.46 | -1.49 | 1.88 |
| 219 FXI every 5 min | -2.01 | -1.27 | -2.39 | 3.33 |
| 219 FXI every 5 min + pressure | -1.81 | -1.00 | -1.94 | 2.67 |
| 219 FXI every 10 min | -1.68 | -0.80 | -1.73 | 2.57 |
| 219 FXI every 10 min + pressure | -1.60 | -0.69 | -1.50 | 2.12 |
| 219 FXI every 15 min | -1.58 | -0.68 | -1.48 | 2.22 |
| 219 FXI every 15 min + pressure | -1.49 | -0.59 | -1.32 | 1.85 |
| 219 FXI every 20 min | -1.34 | -0.44 | -1.23 | 1.98 |
| 219 FXI every 20 min + pressure | -1.40 | -0.49 | -1.22 | 1.69 |
| 219 FXI every 45 min | -1.32 | -1.38 | -2.14 | 1.54 |
| 219 FXI every 45 min + pressure | -1.35 | -1.29 | -2.01 | 1.29 |
| 219 FXI every 60 min | -1.49 | -0.53 | -1.10 | 1.36 |
| 219 FXI every 60 min + pressure | -1.36 | -0.17 | -0.69 | 1.10 |
| 219 FXI every 90 min | -1.33 | -1.06 | -1.76 | 1.19 |
| 219 FXI every 90 min + pressure | -1.18 | -0.89 | -1.52 | 0.94 |
| 220 FXI no minute exit | -1.11 | -0.59 | -1.16 | 1.49 |
| 221 FXI shock skip 1.5x | -1.55 | -1.18 | -1.97 | 1.51 |
| 221 FXI shock skip 2.5x | -1.44 | -0.48 | -1.14 | 1.71 |
| 221 FXI shock skip 3x | -1.45 | -0.50 | -1.16 | 1.73 |
| 221 FXI hourly + pressure, no minute exit | -1.04 | -0.07 | -0.49 | 0.96 |
| 221 FXI pressure + 3-sigma30 target | -1.33 | -0.72 | -1.53 | 1.54 |
| 221 FXI pressure + skip after a 2% down day | -1.52 | -0.42 | -1.01 | 1.35 |
| 221 FXI pressure + VWAP exit only on heavy volume | -1.41 | -0.56 | -1.17 | 1.47 |
| 221 FXI pressure + 90-minute time stop | -1.64 | -0.59 | -1.24 | 1.58 |
| 219 EWJ every 5 min | -2.57 | -0.38 | -1.76 | 3.57 |
| 219 EWJ every 5 min + pressure | -2.13 | -0.04 | -1.22 | 2.82 |
| 219 EWJ every 10 min | -1.95 | -0.12 | -1.17 | 2.72 |
| 219 EWJ every 10 min + pressure | -1.75 | 0.17 | -0.74 | 2.21 |
| 219 EWJ every 15 min | -1.55 | -0.13 | -1.11 | 2.34 |
| 219 EWJ every 15 min + pressure | -1.27 | -0.05 | -0.91 | 1.91 |
| 219 EWJ every 20 min | -1.59 | -0.00 | -0.84 | 2.09 |
| 219 EWJ every 20 min + pressure | -1.50 | 0.27 | -0.46 | 1.72 |
| 219 EWJ every 45 min | -1.22 | 0.26 | -0.47 | 1.57 |
| 219 EWJ every 45 min + pressure | -0.83 | 0.51 | -0.14 | 1.25 |
| 219 EWJ every 60 min | -0.97 | 0.30 | -0.36 | 1.38 |
| 219 EWJ every 60 min + pressure | -1.06 | 0.60 | 0.03 | 1.09 |
| 219 EWJ every 90 min | -0.86 | 0.51 | -0.12 | 1.17 |
| 219 EWJ every 90 min + pressure | -0.64 | 0.77 | 0.25 | 0.87 |
| 220 EWJ no minute exit | -0.82 | 0.09 | -0.57 | 1.55 |
| 221 EWJ shock skip 1.5x | -1.40 | -0.08 | -0.84 | 1.49 |
| 221 EWJ shock skip 2.5x | -1.15 | 0.11 | -0.71 | 1.75 |
| 221 EWJ shock skip 3x | -1.17 | 0.06 | -0.76 | 1.78 |
| 221 EWJ hourly + pressure, no minute exit | -0.65 | 0.47 | 0.01 | 0.96 |
| 221 EWJ pressure + 3-sigma30 target | -1.21 | 0.27 | -0.48 | 1.57 |
| 221 EWJ pressure + skip after a 2% down day | -1.00 | 0.45 | -0.23 | 1.43 |
| 221 EWJ pressure + VWAP exit only on heavy volume | -0.97 | 0.24 | -0.44 | 1.45 |
| 221 EWJ pressure + 90-minute time stop | -1.18 | -0.00 | -0.74 | 1.58 |
| 219 EWZ every 5 min | -1.12 | 0.03 | -0.89 | 4.12 |
| 219 EWZ every 5 min + pressure | -0.92 | 0.19 | -0.58 | 3.28 |
| 219 EWZ every 10 min | -0.78 | 0.29 | -0.46 | 3.19 |
| 219 EWZ every 10 min + pressure | -0.66 | 0.30 | -0.35 | 2.63 |
| 219 EWZ every 15 min | -0.60 | 0.65 | -0.02 | 2.75 |
| 219 EWZ every 15 min + pressure | -0.69 | 0.75 | 0.17 | 2.28 |
| 219 EWZ every 20 min | -0.56 | 0.51 | -0.10 | 2.46 |
| 219 EWZ every 20 min + pressure | -0.57 | 0.57 | 0.02 | 2.05 |
| 219 EWZ every 45 min | -0.17 | 0.55 | -0.02 | 1.86 |
| 219 EWZ every 45 min + pressure | -0.34 | 0.67 | 0.18 | 1.52 |
| 219 EWZ every 60 min | -0.02 | 0.64 | 0.15 | 1.65 |
| 219 EWZ every 60 min + pressure | -0.23 | 0.67 | 0.26 | 1.32 |
| 219 EWZ every 90 min | -0.12 | 0.61 | 0.12 | 1.42 |
| 219 EWZ every 90 min + pressure | -0.33 | 0.72 | 0.32 | 1.09 |
| 220 EWZ no minute exit | -0.26 | 0.73 | 0.29 | 1.83 |
| 221 EWZ shock skip 1.5x | -0.34 | 0.66 | 0.14 | 1.91 |
| 221 EWZ shock skip 2.5x | -0.56 | 0.60 | 0.03 | 2.17 |
| 221 EWZ shock skip 3x | -0.54 | 0.61 | 0.04 | 2.19 |
| 221 EWZ hourly + pressure, no minute exit | 0.03 | 0.65 | 0.34 | 1.14 |
| 221 EWZ pressure + 3-sigma30 target | -0.54 | 0.53 | -0.08 | 1.99 |
| 221 EWZ pressure + skip after a 2% down day | -0.31 | 0.55 | 0.06 | 1.64 |
| 221 EWZ pressure + VWAP exit only on heavy volume | -0.65 | 0.60 | 0.11 | 1.82 |
| 221 EWZ pressure + 90-minute time stop | -0.72 | 0.55 | 0.01 | 1.94 |
| 219 EWG every 5 min | -3.12 | -1.73 | -3.30 | 3.69 |
| 219 EWG every 5 min + pressure | -2.59 | -1.16 | -2.47 | 2.78 |
| 219 EWG every 10 min | -2.35 | -1.26 | -2.59 | 2.79 |
| 219 EWG every 10 min + pressure | -2.11 | -0.98 | -2.07 | 2.15 |
| 219 EWG every 15 min | -2.07 | -1.21 | -2.45 | 2.43 |
| 219 EWG every 15 min + pressure | -1.84 | -0.98 | -2.01 | 1.89 |
| 219 EWG every 20 min | -1.71 | -0.99 | -2.05 | 2.14 |
| 219 EWG every 20 min + pressure | -1.41 | -0.66 | -1.57 | 1.65 |
| 219 EWG every 45 min | -1.19 | -0.80 | -1.80 | 1.61 |
| 219 EWG every 45 min + pressure | -1.01 | -0.55 | -1.42 | 1.22 |
| 219 EWG every 60 min | -1.27 | 0.05 | -0.91 | 1.45 |
| 219 EWG every 60 min + pressure | -0.89 | 0.21 | -0.64 | 1.06 |
| 219 EWG every 90 min | -1.32 | -0.57 | -1.39 | 1.23 |
| 219 EWG every 90 min + pressure | -0.89 | -0.29 | -1.00 | 0.86 |
| 220 EWG no minute exit | -0.91 | -0.28 | -1.12 | 1.60 |
| 221 EWG shock skip 1.5x | -1.41 | -0.80 | -1.84 | 1.58 |
| 221 EWG shock skip 2.5x | -1.28 | -0.64 | -1.70 | 1.83 |
| 221 EWG shock skip 3x | -1.41 | -0.43 | -1.46 | 1.86 |
| 221 EWG hourly + pressure, no minute exit | -0.32 | 0.15 | -0.49 | 0.94 |
| 221 EWG pressure + 3-sigma30 target | -1.41 | 0.04 | -0.93 | 1.53 |
| 221 EWG pressure + skip after a 2% down day | -1.39 | 0.17 | -0.70 | 1.38 |
| 221 EWG pressure + VWAP exit only on heavy volume | -1.26 | -0.02 | -0.87 | 1.44 |
| 221 EWG pressure + 90-minute time stop | -1.34 | 0.11 | -0.83 | 1.55 |
