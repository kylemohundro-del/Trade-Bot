# Zoo 6, redo_funds_b: 69 tests

Rules fixed before the run (top of research_zoo6.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE ICLN (reference) | -3.30 | -2.35 | -2.98 | 1.95 |
| LIVE VNQ (reference) | -0.60 | -1.79 | -2.80 | 2.37 |
| LIVE EWU (reference) | -1.80 | -1.17 | -2.49 | 1.92 |
| 219 ICLN every 5 min | -4.92 | -3.62 | -3.61 | 3.60 |
| 219 ICLN every 5 min + pressure | -3.81 | -3.37 | -4.13 | 2.63 |
| 219 ICLN every 10 min | -4.28 | -3.30 | -4.08 | 2.85 |
| 219 ICLN every 10 min + pressure | -3.30 | -2.72 | -3.40 | 2.12 |
| 219 ICLN every 15 min | -3.84 | -3.00 | -3.66 | 2.46 |
| 219 ICLN every 15 min + pressure | -3.04 | -2.77 | -3.40 | 1.89 |
| 219 ICLN every 20 min | -3.45 | -2.67 | -3.36 | 2.19 |
| 219 ICLN every 20 min + pressure | -2.64 | -2.05 | -2.62 | 1.66 |
| 219 ICLN every 45 min | -2.94 | -2.00 | -2.58 | 1.69 |
| 219 ICLN every 45 min + pressure | -2.19 | -1.67 | -2.17 | 1.26 |
| 219 ICLN every 60 min | -2.65 | -1.57 | -2.10 | 1.50 |
| 219 ICLN every 60 min + pressure | -1.93 | -1.53 | -1.98 | 1.07 |
| 219 ICLN every 90 min | -2.21 | -1.34 | -1.83 | 1.28 |
| 219 ICLN every 90 min + pressure | -1.75 | -1.01 | -1.43 | 0.90 |
| 220 ICLN no minute exit | -2.85 | -1.57 | -2.06 | 1.68 |
| 221 ICLN shock skip 1.5x | -3.02 | -1.96 | -2.54 | 1.67 |
| 221 ICLN shock skip 2.5x | -3.25 | -2.40 | -3.01 | 1.92 |
| 221 ICLN shock skip 3x | -3.30 | -2.38 | -2.98 | 1.94 |
| 221 ICLN hourly + pressure, no minute exit | -1.36 | -1.37 | -1.73 | 0.94 |
| 221 ICLN pressure + 3-sigma30 target | -2.80 | -2.65 | -3.29 | 1.61 |
| 221 ICLN pressure + skip after a 2% down day | -2.30 | -2.03 | -2.54 | 1.36 |
| 221 ICLN pressure + VWAP exit only on heavy volume | -2.49 | -1.92 | -2.45 | 1.47 |
| 221 ICLN pressure + 90-minute time stop | -2.83 | -2.09 | -2.67 | 1.62 |
| 219 VNQ every 5 min | -0.97 | -2.05 | -3.51 | 4.45 |
| 219 VNQ every 5 min + pressure | -0.85 | -2.07 | -3.38 | 3.63 |
| 219 VNQ every 10 min | -0.72 | -2.15 | -3.35 | 3.45 |
| 219 VNQ every 10 min + pressure | -0.63 | -2.19 | -3.30 | 2.88 |
| 219 VNQ every 15 min | -0.53 | -1.82 | -2.95 | 2.98 |
| 219 VNQ every 15 min + pressure | -0.53 | -1.77 | -2.81 | 2.51 |
| 219 VNQ every 20 min | -0.51 | -1.81 | -2.81 | 2.64 |
| 219 VNQ every 20 min + pressure | -0.42 | -1.44 | -2.41 | 2.23 |
| 219 VNQ every 45 min | -0.40 | -1.90 | -2.78 | 2.03 |
| 219 VNQ every 45 min + pressure | -0.31 | -1.60 | -2.40 | 1.70 |
| 219 VNQ every 60 min | -0.47 | -1.87 | -2.76 | 1.81 |
| 219 VNQ every 60 min + pressure | -0.59 | -1.47 | -2.29 | 1.51 |
| 219 VNQ every 90 min | -0.43 | -1.70 | -2.46 | 1.52 |
| 219 VNQ every 90 min + pressure | -0.34 | -1.43 | -2.08 | 1.22 |
| 220 VNQ no minute exit | -0.36 | -1.67 | -2.41 | 1.93 |
| 221 VNQ shock skip 1.5x | -0.61 | -1.82 | -2.79 | 2.00 |
| 221 VNQ shock skip 2.5x | -0.56 | -1.92 | -2.93 | 2.34 |
| 221 VNQ shock skip 3x | -0.53 | -1.92 | -2.93 | 2.35 |
| 221 VNQ hourly + pressure, no minute exit | -0.29 | -0.63 | -1.17 | 1.28 |
| 221 VNQ pressure + 3-sigma30 target | -0.59 | -1.56 | -2.60 | 2.23 |
| 221 VNQ pressure + skip after a 2% down day | -0.35 | -1.52 | -2.46 | 1.92 |
| 221 VNQ pressure + VWAP exit only on heavy volume | -0.55 | -1.53 | -2.43 | 1.98 |
| 221 VNQ pressure + 90-minute time stop | -0.65 | -1.64 | -2.63 | 2.14 |
| 219 EWU every 5 min | -3.66 | -2.38 | -4.34 | 3.73 |
| 219 EWU every 5 min + pressure | -3.10 | -1.90 | -3.71 | 2.85 |
| 219 EWU every 10 min | -2.57 | -1.75 | -3.47 | 2.84 |
| 219 EWU every 10 min + pressure | -2.24 | -1.50 | -3.08 | 2.20 |
| 219 EWU every 15 min | -2.43 | -1.79 | -3.35 | 2.47 |
| 219 EWU every 15 min + pressure | -2.19 | -1.58 | -3.00 | 1.96 |
| 219 EWU every 20 min | -1.97 | -1.05 | -2.48 | 2.16 |
| 219 EWU every 20 min + pressure | -1.81 | -0.92 | -2.28 | 1.72 |
| 219 EWU every 45 min | -1.80 | -1.39 | -2.55 | 1.64 |
| 219 EWU every 45 min + pressure | -1.79 | -1.73 | -2.78 | 1.28 |
| 219 EWU every 60 min | -1.63 | -1.05 | -2.24 | 1.47 |
| 219 EWU every 60 min + pressure | -1.55 | -0.96 | -2.07 | 1.11 |
| 219 EWU every 90 min | -1.69 | -1.26 | -2.25 | 1.25 |
| 219 EWU every 90 min + pressure | -1.67 | -1.31 | -2.17 | 0.89 |
| 220 EWU no minute exit | -1.56 | -0.62 | -1.59 | 1.63 |
| 221 EWU shock skip 1.5x | -2.00 | -1.01 | -2.27 | 1.61 |
| 221 EWU shock skip 2.5x | -1.72 | -1.12 | -2.44 | 1.88 |
| 221 EWU shock skip 3x | -1.75 | -1.23 | -2.56 | 1.90 |
| 221 EWU hourly + pressure, no minute exit | -1.24 | -0.75 | -1.52 | 0.98 |
| 221 EWU pressure + 3-sigma30 target | -1.91 | -1.00 | -2.35 | 1.61 |
| 221 EWU pressure + skip after a 2% down day | -1.92 | -1.06 | -2.26 | 1.47 |
| 221 EWU pressure + VWAP exit only on heavy volume | -1.79 | -0.89 | -2.04 | 1.50 |
| 221 EWU pressure + 90-minute time stop | -1.89 | -1.19 | -2.43 | 1.62 |
