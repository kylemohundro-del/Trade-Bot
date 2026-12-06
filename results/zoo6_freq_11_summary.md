# Zoo 6, freq_11: 115 tests

Rules fixed before the run (top of research_zoo6.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE HYG (reference) | -1.17 | -1.70 | -4.63 | 2.28 |
| LIVE LQD (reference) | -0.66 | -0.59 | -2.87 | 2.04 |
| LIVE SLV (reference) | -1.94 | 0.14 | -0.30 | 1.96 |
| LIVE USO (reference) | -0.89 | -1.29 | -1.89 | 2.11 |
| LIVE TQQQ (reference) | 1.62 | 1.16 | 0.93 | 1.94 |
| 219 HYG every 5 min | -2.61 | -3.45 | -7.25 | 4.42 |
| 219 HYG every 5 min + pressure | -2.14 | -2.96 | -6.42 | 3.44 |
| 219 HYG every 10 min | -2.02 | -2.83 | -6.35 | 3.40 |
| 219 HYG every 10 min + pressure | -1.61 | -2.53 | -5.68 | 2.72 |
| 219 HYG every 15 min | -1.84 | -2.52 | -5.65 | 2.93 |
| 219 HYG every 15 min + pressure | -1.52 | -2.48 | -5.23 | 2.37 |
| 219 HYG every 20 min | -1.40 | -2.46 | -5.73 | 2.60 |
| 219 HYG every 20 min + pressure | -1.17 | -2.22 | -5.19 | 2.13 |
| 219 HYG every 45 min | -0.86 | -1.82 | -4.69 | 1.92 |
| 219 HYG every 45 min + pressure | -0.67 | -1.43 | -3.98 | 1.53 |
| 219 HYG every 60 min | -0.74 | -2.15 | -5.11 | 1.72 |
| 219 HYG every 60 min + pressure | -0.54 | -2.19 | -4.68 | 1.34 |
| 219 HYG every 90 min | -0.69 | -1.08 | -3.63 | 1.42 |
| 219 HYG every 90 min + pressure | -0.60 | -1.28 | -3.61 | 1.10 |
| 220 HYG no minute exit | -0.81 | -1.10 | -3.63 | 1.85 |
| 221 HYG shock skip 1.5x | -1.00 | -2.48 | -5.40 | 1.93 |
| 221 HYG shock skip 2.5x | -1.09 | -2.26 | -5.40 | 2.21 |
| 221 HYG shock skip 3x | -1.12 | -2.30 | -5.47 | 2.25 |
| 221 HYG hourly + pressure, no minute exit | -0.10 | -1.66 | -3.88 | 1.14 |
| 221 HYG pressure + 3-sigma30 target | -0.64 | -1.95 | -4.85 | 1.99 |
| 221 HYG pressure + skip after a 2% down day | -0.83 | -1.88 | -4.49 | 1.86 |
| 221 HYG pressure + VWAP exit only on heavy volume | -0.79 | -1.75 | -4.33 | 1.82 |
| 221 HYG pressure + 90-minute time stop | -1.03 | -1.99 | -4.70 | 1.95 |
| 219 LQD every 5 min | -1.44 | -1.77 | -5.31 | 3.86 |
| 219 LQD every 5 min + pressure | -1.28 | -1.83 | -4.95 | 3.05 |
| 219 LQD every 10 min | -0.98 | -1.38 | -4.38 | 2.99 |
| 219 LQD every 10 min + pressure | -0.87 | -1.25 | -3.97 | 2.42 |
| 219 LQD every 15 min | -0.88 | -1.09 | -3.84 | 2.60 |
| 219 LQD every 15 min + pressure | -0.84 | -0.82 | -3.28 | 2.12 |
| 219 LQD every 20 min | -0.67 | -1.25 | -3.75 | 2.29 |
| 219 LQD every 20 min + pressure | -0.58 | -0.71 | -2.98 | 1.87 |
| 219 LQD every 45 min | -0.43 | -0.59 | -2.63 | 1.75 |
| 219 LQD every 45 min + pressure | -0.61 | -0.52 | -2.39 | 1.39 |
| 219 LQD every 60 min | -0.38 | -0.88 | -2.93 | 1.54 |
| 219 LQD every 60 min + pressure | -0.50 | -0.56 | -2.46 | 1.19 |
| 219 LQD every 90 min | -0.49 | -0.44 | -2.13 | 1.31 |
| 219 LQD every 90 min + pressure | -0.70 | -0.39 | -2.00 | 0.98 |
| 220 LQD no minute exit | -0.49 | -0.31 | -2.18 | 1.71 |
| 221 LQD shock skip 1.5x | -0.90 | -0.74 | -2.93 | 1.76 |
| 221 LQD shock skip 2.5x | -0.85 | -0.83 | -3.15 | 1.98 |
| 221 LQD shock skip 3x | -0.87 | -0.81 | -3.15 | 2.01 |
| 221 LQD hourly + pressure, no minute exit | -0.04 | -0.11 | -1.51 | 1.04 |
| 221 LQD pressure + 3-sigma30 target | -0.50 | -0.21 | -2.53 | 1.78 |
| 221 LQD pressure + skip after a 2% down day | -0.67 | -0.38 | -2.55 | 1.67 |
| 221 LQD pressure + VWAP exit only on heavy volume | -0.52 | -0.32 | -2.45 | 1.63 |
| 221 LQD pressure + 90-minute time stop | -0.53 | -0.46 | -2.78 | 1.76 |
| 219 SLV every 5 min | -3.67 | 0.04 | -0.70 | 3.83 |
| 219 SLV every 5 min + pressure | -3.09 | 0.28 | -0.34 | 2.96 |
| 219 SLV every 10 min | -2.73 | 0.26 | -0.34 | 2.89 |
| 219 SLV every 10 min + pressure | -2.21 | 0.55 | 0.04 | 2.30 |
| 219 SLV every 15 min | -2.42 | 0.08 | -0.46 | 2.49 |
| 219 SLV every 15 min + pressure | -1.97 | 0.22 | -0.25 | 2.01 |
| 219 SLV every 20 min | -2.29 | 0.28 | -0.20 | 2.23 |
| 219 SLV every 20 min + pressure | -1.88 | 0.56 | 0.13 | 1.79 |
| 219 SLV every 45 min | -1.82 | -0.24 | -0.64 | 1.69 |
| 219 SLV every 45 min + pressure | -1.62 | -0.17 | -0.52 | 1.36 |
| 219 SLV every 60 min | -1.70 | 0.05 | -0.33 | 1.50 |
| 219 SLV every 60 min + pressure | -1.37 | 0.05 | -0.33 | 1.16 |
| 219 SLV every 90 min | -1.76 | 0.03 | -0.29 | 1.27 |
| 219 SLV every 90 min + pressure | -1.38 | 0.00 | -0.27 | 0.95 |
| 220 SLV no minute exit | -1.42 | 0.07 | -0.28 | 1.63 |
| 221 SLV shock skip 1.5x | -1.79 | 0.02 | -0.43 | 1.68 |
| 221 SLV shock skip 2.5x | -1.86 | -0.01 | -0.50 | 1.92 |
| 221 SLV shock skip 3x | -1.90 | 0.22 | -0.22 | 1.94 |
| 221 SLV hourly + pressure, no minute exit | -0.74 | 0.27 | -0.02 | 0.99 |
| 221 SLV pressure + 3-sigma30 target | -1.80 | 0.26 | -0.20 | 1.72 |
| 221 SLV pressure + skip after a 2% down day | -1.49 | 0.42 | 0.06 | 1.47 |
| 221 SLV pressure + VWAP exit only on heavy volume | -1.49 | 0.12 | -0.26 | 1.57 |
| 221 SLV pressure + 90-minute time stop | -1.83 | 0.15 | -0.26 | 1.71 |
| 219 USO every 5 min | -1.87 | -1.71 | -2.71 | 4.05 |
| 219 USO every 5 min + pressure | -1.30 | -1.83 | -2.72 | 3.25 |
| 219 USO every 10 min | -1.19 | -1.53 | -2.35 | 3.11 |
| 219 USO every 10 min + pressure | -0.79 | -1.61 | -2.34 | 2.54 |
| 219 USO every 15 min | -1.20 | -1.44 | -2.18 | 2.72 |
| 219 USO every 15 min + pressure | -0.92 | -1.15 | -1.82 | 2.24 |
| 219 USO every 20 min | -0.81 | -1.20 | -1.88 | 2.38 |
| 219 USO every 20 min + pressure | -0.51 | -1.14 | -1.75 | 1.95 |
| 219 USO every 45 min | -0.67 | -0.94 | -1.48 | 1.81 |
| 219 USO every 45 min + pressure | -0.32 | -1.08 | -1.58 | 1.47 |
| 219 USO every 60 min | -0.66 | -1.12 | -1.62 | 1.61 |
| 219 USO every 60 min + pressure | -0.71 | -1.03 | -1.48 | 1.26 |
| 219 USO every 90 min | -0.41 | -1.21 | -1.66 | 1.36 |
| 219 USO every 90 min + pressure | -0.18 | -1.58 | -1.99 | 1.05 |
| 220 USO no minute exit | -0.43 | -1.13 | -1.59 | 1.79 |
| 221 USO shock skip 1.5x | -0.75 | -0.67 | -1.24 | 1.82 |
| 221 USO shock skip 2.5x | -0.89 | -1.27 | -1.87 | 2.08 |
| 221 USO shock skip 3x | -0.88 | -1.23 | -1.83 | 2.09 |
| 221 USO hourly + pressure, no minute exit | -0.19 | -0.87 | -1.19 | 1.09 |
| 221 USO pressure + 3-sigma30 target | -0.59 | -1.38 | -1.98 | 1.90 |
| 221 USO pressure + skip after a 2% down day | -0.34 | -0.96 | -1.49 | 1.45 |
| 221 USO pressure + VWAP exit only on heavy volume | -0.46 | -1.30 | -1.84 | 1.72 |
| 221 USO pressure + 90-minute time stop | -0.63 | -1.41 | -2.00 | 1.85 |
| 219 TQQQ every 5 min | 1.05 | 0.78 | 0.42 | 3.69 |
| 219 TQQQ every 5 min + pressure | 1.05 | 0.90 | 0.59 | 3.21 |
| 219 TQQQ every 10 min | 1.34 | 0.74 | 0.45 | 2.82 |
| 219 TQQQ every 10 min + pressure | 1.31 | 0.97 | 0.71 | 2.53 |
| 219 TQQQ every 15 min | 1.56 | 0.82 | 0.57 | 2.44 |
| 219 TQQQ every 15 min + pressure | 1.47 | 0.82 | 0.59 | 2.22 |
| 219 TQQQ every 20 min | 1.24 | 0.90 | 0.67 | 2.20 |
| 219 TQQQ every 20 min + pressure | 1.24 | 0.97 | 0.76 | 2.02 |
| 219 TQQQ every 45 min | 1.45 | 1.24 | 1.03 | 1.67 |
| 219 TQQQ every 45 min + pressure | 1.32 | 1.15 | 0.96 | 1.51 |
| 219 TQQQ every 60 min | 1.61 | 1.40 | 1.22 | 1.47 |
| 219 TQQQ every 60 min + pressure | 1.70 | 1.23 | 1.07 | 1.30 |
| 219 TQQQ every 90 min | 1.49 | 1.42 | 1.23 | 1.30 |
| 219 TQQQ every 90 min + pressure | 1.48 | 1.29 | 1.13 | 1.13 |
| 220 TQQQ no minute exit | 1.48 | 1.08 | 0.90 | 1.70 |
| 221 TQQQ shock skip 1.5x | 1.82 | 1.48 | 1.26 | 1.58 |
| 221 TQQQ shock skip 2.5x | 1.69 | 1.10 | 0.87 | 1.87 |
| 221 TQQQ shock skip 3x | 1.70 | 1.17 | 0.95 | 1.90 |
| 221 TQQQ hourly + pressure, no minute exit | 1.61 | 1.28 | 1.15 | 1.15 |
| 221 TQQQ pressure + 3-sigma30 target | 1.73 | 1.66 | 1.42 | 2.00 |
| 221 TQQQ pressure + skip after a 2% down day | 1.40 | 1.43 | 1.24 | 1.32 |
| 221 TQQQ pressure + VWAP exit only on heavy volume | 1.60 | 1.33 | 1.13 | 1.77 |
| 221 TQQQ pressure + 90-minute time stop | 1.59 | 1.29 | 1.08 | 1.87 |
