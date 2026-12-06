# Zoo 6, freq_9: 69 tests

Rules fixed before the run (top of research_zoo6.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE TAN (reference) | -0.03 | -0.57 | -0.96 | 2.11 |
| LIVE JETS (reference) | -0.93 | -0.70 | -1.20 | 2.04 |
| LIVE VWO (reference) | -1.05 | -0.10 | -0.95 | 1.94 |
| 219 TAN every 5 min | -0.89 | -1.38 | -1.98 | 3.88 |
| 219 TAN every 5 min + pressure | -0.64 | -0.97 | -1.46 | 2.92 |
| 219 TAN every 10 min | -0.33 | -0.98 | -1.48 | 3.02 |
| 219 TAN every 10 min + pressure | -0.27 | -0.89 | -1.31 | 2.36 |
| 219 TAN every 15 min | -0.15 | -0.96 | -1.41 | 2.65 |
| 219 TAN every 15 min + pressure | -0.12 | -0.68 | -1.06 | 2.09 |
| 219 TAN every 20 min | 0.04 | -0.70 | -1.12 | 2.37 |
| 219 TAN every 20 min + pressure | 0.05 | -0.93 | -1.28 | 1.90 |
| 219 TAN every 45 min | 0.14 | -0.58 | -0.92 | 1.84 |
| 219 TAN every 45 min + pressure | 0.26 | -0.92 | -1.22 | 1.44 |
| 219 TAN every 60 min | 0.19 | -0.24 | -0.57 | 1.64 |
| 219 TAN every 60 min + pressure | 0.29 | -1.01 | -1.30 | 1.27 |
| 219 TAN every 90 min | 0.46 | -0.56 | -0.86 | 1.42 |
| 219 TAN every 90 min + pressure | 0.54 | -1.30 | -1.59 | 1.03 |
| 220 TAN no minute exit | 0.27 | -0.35 | -0.65 | 1.75 |
| 221 TAN shock skip 1.5x | -0.05 | -0.83 | -1.20 | 1.84 |
| 221 TAN shock skip 2.5x | -0.03 | -0.75 | -1.14 | 2.09 |
| 221 TAN shock skip 3x | -0.04 | -0.79 | -1.19 | 2.10 |
| 221 TAN hourly + pressure, no minute exit | 0.37 | -0.49 | -0.70 | 1.08 |
| 221 TAN pressure + 3-sigma30 target | -0.08 | -1.20 | -1.63 | 1.85 |
| 221 TAN pressure + skip after a 2% down day | 0.02 | -1.17 | -1.49 | 1.41 |
| 221 TAN pressure + VWAP exit only on heavy volume | 0.14 | -0.68 | -1.00 | 1.66 |
| 221 TAN pressure + 90-minute time stop | -0.11 | -1.02 | -1.40 | 1.82 |
| 219 JETS every 5 min | -1.53 | -1.40 | -2.20 | 3.48 |
| 219 JETS every 5 min + pressure | -1.15 | -1.01 | -1.72 | 2.48 |
| 219 JETS every 10 min | -1.21 | -0.94 | -1.59 | 2.82 |
| 219 JETS every 10 min + pressure | -1.02 | -0.79 | -1.38 | 2.06 |
| 219 JETS every 15 min | -1.12 | -1.06 | -1.68 | 2.52 |
| 219 JETS every 15 min + pressure | -0.85 | -0.66 | -1.22 | 1.83 |
| 219 JETS every 20 min | -0.95 | -0.68 | -1.22 | 2.28 |
| 219 JETS every 20 min + pressure | -0.71 | -0.68 | -1.19 | 1.68 |
| 219 JETS every 45 min | -0.82 | -0.49 | -0.94 | 1.79 |
| 219 JETS every 45 min + pressure | -0.64 | -0.29 | -0.71 | 1.28 |
| 219 JETS every 60 min | -0.92 | -0.60 | -1.04 | 1.62 |
| 219 JETS every 60 min + pressure | -0.77 | -0.33 | -0.71 | 1.13 |
| 219 JETS every 90 min | -0.40 | -0.43 | -0.82 | 1.37 |
| 219 JETS every 90 min + pressure | -0.42 | -0.12 | -0.47 | 0.93 |
| 220 JETS no minute exit | -0.74 | -0.70 | -1.08 | 1.73 |
| 221 JETS shock skip 1.5x | -1.02 | -0.95 | -1.43 | 1.76 |
| 221 JETS shock skip 2.5x | -0.87 | -0.65 | -1.14 | 2.01 |
| 221 JETS shock skip 3x | -0.93 | -0.69 | -1.18 | 2.02 |
| 221 JETS hourly + pressure, no minute exit | -0.48 | -1.02 | -1.30 | 0.98 |
| 221 JETS pressure + 3-sigma30 target | -0.65 | -0.53 | -1.04 | 1.64 |
| 221 JETS pressure + skip after a 2% down day | -0.74 | -0.56 | -0.99 | 1.33 |
| 221 JETS pressure + VWAP exit only on heavy volume | -0.74 | -0.31 | -0.74 | 1.49 |
| 221 JETS pressure + 90-minute time stop | -0.88 | -0.45 | -0.93 | 1.60 |
| 219 VWO every 5 min | -2.24 | -0.76 | -2.19 | 3.69 |
| 219 VWO every 5 min + pressure | -1.95 | -0.41 | -1.61 | 2.96 |
| 219 VWO every 10 min | -1.63 | -0.30 | -1.45 | 2.83 |
| 219 VWO every 10 min + pressure | -1.56 | 0.09 | -0.88 | 2.35 |
| 219 VWO every 15 min | -1.33 | -0.23 | -1.25 | 2.43 |
| 219 VWO every 15 min + pressure | -1.24 | 0.17 | -0.72 | 2.03 |
| 219 VWO every 20 min | -1.10 | 0.05 | -0.91 | 2.16 |
| 219 VWO every 20 min + pressure | -1.10 | 0.30 | -0.55 | 1.82 |
| 219 VWO every 45 min | -1.10 | -0.38 | -1.30 | 1.68 |
| 219 VWO every 45 min + pressure | -1.02 | -0.17 | -1.04 | 1.38 |
| 219 VWO every 60 min | -1.07 | 0.05 | -0.68 | 1.49 |
| 219 VWO every 60 min + pressure | -0.99 | 0.35 | -0.28 | 1.22 |
| 219 VWO every 90 min | -1.01 | -0.39 | -1.26 | 1.28 |
| 219 VWO every 90 min + pressure | -0.99 | 0.24 | -0.53 | 1.00 |
| 220 VWO no minute exit | -0.94 | 0.02 | -0.68 | 1.65 |
| 221 VWO shock skip 1.5x | -0.95 | -0.73 | -1.68 | 1.65 |
| 221 VWO shock skip 2.5x | -1.09 | -0.25 | -1.10 | 1.90 |
| 221 VWO shock skip 3x | -1.13 | -0.23 | -1.08 | 1.92 |
| 221 VWO hourly + pressure, no minute exit | -0.71 | 0.34 | -0.18 | 1.06 |
| 221 VWO pressure + 3-sigma30 target | -1.02 | 0.14 | -0.82 | 1.72 |
| 221 VWO pressure + skip after a 2% down day | -0.96 | 0.22 | -0.53 | 1.55 |
| 221 VWO pressure + VWAP exit only on heavy volume | -0.96 | 0.30 | -0.43 | 1.61 |
| 221 VWO pressure + 90-minute time stop | -1.11 | 0.09 | -0.72 | 1.74 |
