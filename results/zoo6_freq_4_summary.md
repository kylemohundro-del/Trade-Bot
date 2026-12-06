# Zoo 6, freq_4: 92 tests

Rules fixed before the run (top of research_zoo6.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE MDY (reference) | 0.52 | 0.23 | -0.51 | 2.12 |
| LIVE RSP (reference) | 0.48 | -0.16 | -1.25 | 2.21 |
| LIVE VTI (reference) | 1.02 | 0.38 | -0.61 | 2.06 |
| LIVE IJR (reference) | -0.01 | 0.23 | -0.44 | 2.24 |
| 219 MDY every 5 min | 0.34 | 0.33 | -0.94 | 4.02 |
| 219 MDY every 5 min + pressure | 0.35 | 0.54 | -0.49 | 3.15 |
| 219 MDY every 10 min | 0.60 | 0.50 | -0.49 | 3.06 |
| 219 MDY every 10 min + pressure | 0.48 | 0.57 | -0.25 | 2.48 |
| 219 MDY every 15 min | 0.46 | 0.10 | -0.81 | 2.69 |
| 219 MDY every 15 min + pressure | 0.35 | 0.02 | -0.75 | 2.18 |
| 219 MDY every 20 min | 0.41 | 0.69 | -0.10 | 2.37 |
| 219 MDY every 20 min + pressure | 0.38 | 0.56 | -0.13 | 1.95 |
| 219 MDY every 45 min | 0.10 | 0.25 | -0.41 | 1.83 |
| 219 MDY every 45 min + pressure | 0.05 | 0.15 | -0.43 | 1.47 |
| 219 MDY every 60 min | 0.37 | 0.61 | -0.01 | 1.61 |
| 219 MDY every 60 min + pressure | 0.24 | 0.31 | -0.22 | 1.27 |
| 219 MDY every 90 min | 0.27 | 0.49 | -0.05 | 1.37 |
| 219 MDY every 90 min + pressure | -0.07 | 0.11 | -0.36 | 1.04 |
| 220 MDY no minute exit | 0.41 | -0.20 | -0.80 | 1.84 |
| 221 MDY shock skip 1.5x | 0.56 | 0.46 | -0.24 | 1.76 |
| 221 MDY shock skip 2.5x | 0.61 | 0.22 | -0.51 | 2.07 |
| 221 MDY shock skip 3x | 0.57 | 0.30 | -0.43 | 2.10 |
| 221 MDY hourly + pressure, no minute exit | 0.34 | -0.26 | -0.68 | 1.12 |
| 221 MDY pressure + 3-sigma30 target | 0.39 | 0.31 | -0.49 | 1.90 |
| 221 MDY pressure + skip after a 2% down day | 0.31 | 0.46 | -0.18 | 1.64 |
| 221 MDY pressure + VWAP exit only on heavy volume | 0.16 | 0.15 | -0.47 | 1.72 |
| 221 MDY pressure + 90-minute time stop | 0.25 | 0.19 | -0.50 | 1.85 |
| 219 RSP every 5 min | -0.26 | -0.15 | -1.88 | 4.12 |
| 219 RSP every 5 min + pressure | -0.18 | 0.13 | -1.33 | 3.25 |
| 219 RSP every 10 min | 0.24 | -0.20 | -1.63 | 3.20 |
| 219 RSP every 10 min + pressure | 0.21 | 0.15 | -1.09 | 2.58 |
| 219 RSP every 15 min | 0.28 | -0.03 | -1.33 | 2.80 |
| 219 RSP every 15 min + pressure | 0.43 | 0.26 | -0.89 | 2.27 |
| 219 RSP every 20 min | 0.25 | -0.06 | -1.23 | 2.49 |
| 219 RSP every 20 min + pressure | 0.34 | 0.19 | -0.82 | 2.02 |
| 219 RSP every 45 min | 0.17 | -0.32 | -1.31 | 1.91 |
| 219 RSP every 45 min + pressure | 0.24 | -0.00 | -0.88 | 1.53 |
| 219 RSP every 60 min | 0.43 | -0.03 | -0.98 | 1.69 |
| 219 RSP every 60 min + pressure | 0.31 | 0.18 | -0.65 | 1.31 |
| 219 RSP every 90 min | 0.38 | -0.39 | -1.19 | 1.44 |
| 219 RSP every 90 min + pressure | 0.21 | 0.12 | -0.57 | 1.08 |
| 220 RSP no minute exit | 0.53 | -0.10 | -0.94 | 1.87 |
| 221 RSP shock skip 1.5x | 0.45 | -0.32 | -1.36 | 1.81 |
| 221 RSP shock skip 2.5x | 0.52 | -0.19 | -1.28 | 2.15 |
| 221 RSP shock skip 3x | 0.51 | -0.19 | -1.28 | 2.18 |
| 221 RSP hourly + pressure, no minute exit | 0.22 | -0.06 | -0.66 | 1.16 |
| 221 RSP pressure + 3-sigma30 target | 0.58 | 0.50 | -0.63 | 1.99 |
| 221 RSP pressure + skip after a 2% down day | 0.50 | 0.39 | -0.58 | 1.74 |
| 221 RSP pressure + VWAP exit only on heavy volume | 0.61 | 0.21 | -0.74 | 1.78 |
| 221 RSP pressure + 90-minute time stop | 0.56 | 0.36 | -0.68 | 1.90 |
| 219 VTI every 5 min | 0.60 | 0.18 | -1.48 | 3.91 |
| 219 VTI every 5 min + pressure | 0.64 | 0.06 | -1.38 | 3.25 |
| 219 VTI every 10 min | 0.89 | 0.28 | -1.03 | 2.99 |
| 219 VTI every 10 min + pressure | 0.91 | 0.25 | -0.88 | 2.52 |
| 219 VTI every 15 min | 0.84 | -0.04 | -1.21 | 2.60 |
| 219 VTI every 15 min + pressure | 0.77 | 0.05 | -0.97 | 2.23 |
| 219 VTI every 20 min | 0.82 | 0.15 | -0.89 | 2.30 |
| 219 VTI every 20 min + pressure | 0.84 | -0.05 | -0.97 | 1.97 |
| 219 VTI every 45 min | 0.91 | 0.13 | -0.81 | 1.76 |
| 219 VTI every 45 min + pressure | 0.94 | 0.54 | -0.30 | 1.47 |
| 219 VTI every 60 min | 0.85 | 0.41 | -0.42 | 1.56 |
| 219 VTI every 60 min + pressure | 0.81 | 0.27 | -0.45 | 1.30 |
| 219 VTI every 90 min | 0.72 | 0.42 | -0.36 | 1.34 |
| 219 VTI every 90 min + pressure | 0.73 | 0.63 | -0.02 | 1.06 |
| 220 VTI no minute exit | 0.95 | 0.27 | -0.56 | 1.79 |
| 221 VTI shock skip 1.5x | 1.21 | 0.64 | -0.24 | 1.65 |
| 221 VTI shock skip 2.5x | 1.12 | 0.40 | -0.59 | 1.97 |
| 221 VTI shock skip 3x | 1.02 | 0.34 | -0.65 | 2.01 |
| 221 VTI hourly + pressure, no minute exit | 0.80 | 0.24 | -0.33 | 1.13 |
| 221 VTI pressure + 3-sigma30 target | 1.12 | 0.29 | -0.75 | 1.96 |
| 221 VTI pressure + skip after a 2% down day | 1.09 | 0.57 | -0.29 | 1.68 |
| 221 VTI pressure + VWAP exit only on heavy volume | 1.03 | 0.33 | -0.52 | 1.74 |
| 221 VTI pressure + 90-minute time stop | 1.05 | 0.43 | -0.49 | 1.84 |
| 219 IJR every 5 min | -0.65 | 0.54 | -0.53 | 4.19 |
| 219 IJR every 5 min + pressure | -0.57 | 0.38 | -0.56 | 3.43 |
| 219 IJR every 10 min | -0.31 | 0.52 | -0.36 | 3.23 |
| 219 IJR every 10 min + pressure | -0.13 | 0.49 | -0.29 | 2.68 |
| 219 IJR every 15 min | -0.15 | 0.15 | -0.65 | 2.80 |
| 219 IJR every 15 min + pressure | -0.14 | 0.23 | -0.49 | 2.36 |
| 219 IJR every 20 min | 0.02 | 0.41 | -0.32 | 2.49 |
| 219 IJR every 20 min + pressure | -0.06 | 0.66 | 0.00 | 2.13 |
| 219 IJR every 45 min | -0.19 | 0.00 | -0.62 | 1.94 |
| 219 IJR every 45 min + pressure | -0.26 | 0.14 | -0.42 | 1.62 |
| 219 IJR every 60 min | 0.08 | 0.39 | -0.20 | 1.74 |
| 219 IJR every 60 min + pressure | 0.09 | 0.71 | 0.19 | 1.42 |
| 219 IJR every 90 min | -0.09 | 0.21 | -0.33 | 1.48 |
| 219 IJR every 90 min + pressure | -0.28 | 0.41 | -0.04 | 1.16 |
| 220 IJR no minute exit | 0.12 | -0.21 | -0.74 | 1.90 |
| 221 IJR shock skip 1.5x | 0.29 | 0.36 | -0.26 | 1.89 |
| 221 IJR shock skip 2.5x | 0.03 | 0.19 | -0.48 | 2.21 |
| 221 IJR shock skip 3x | 0.03 | 0.24 | -0.43 | 2.22 |
| 221 IJR hourly + pressure, no minute exit | 0.26 | 0.14 | -0.27 | 1.23 |
| 221 IJR pressure + 3-sigma30 target | 0.04 | 0.27 | -0.45 | 2.10 |
| 221 IJR pressure + skip after a 2% down day | 0.15 | 0.34 | -0.29 | 1.79 |
| 221 IJR pressure + VWAP exit only on heavy volume | 0.04 | 0.46 | -0.12 | 1.86 |
| 221 IJR pressure + 90-minute time stop | -0.05 | 0.38 | -0.27 | 2.01 |
