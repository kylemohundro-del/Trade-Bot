# Zoo 6, freq_7: 92 tests

Rules fixed before the run (top of research_zoo6.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE KBE (reference) | -0.74 | 0.43 | -0.09 | 2.20 |
| LIVE XHB (reference) | 0.36 | 1.13 | 0.63 | 2.17 |
| LIVE ITB (reference) | 0.30 | 1.29 | 0.78 | 2.16 |
| LIVE IYR (reference) | -0.67 | -1.19 | -2.15 | 2.36 |
| 219 KBE every 5 min | -1.19 | 0.09 | -0.75 | 4.07 |
| 219 KBE every 5 min + pressure | -1.00 | 0.35 | -0.39 | 3.30 |
| 219 KBE every 10 min | -0.91 | 0.37 | -0.32 | 3.18 |
| 219 KBE every 10 min + pressure | -0.85 | 0.72 | 0.12 | 2.63 |
| 219 KBE every 15 min | -0.78 | 0.04 | -0.57 | 2.77 |
| 219 KBE every 15 min + pressure | -0.77 | 0.61 | 0.07 | 2.30 |
| 219 KBE every 20 min | -0.70 | 0.48 | -0.09 | 2.48 |
| 219 KBE every 20 min + pressure | -0.63 | 0.75 | 0.22 | 2.08 |
| 219 KBE every 45 min | -0.73 | 0.24 | -0.22 | 1.89 |
| 219 KBE every 45 min + pressure | -0.67 | 0.48 | 0.05 | 1.59 |
| 219 KBE every 60 min | -0.55 | 0.28 | -0.19 | 1.69 |
| 219 KBE every 60 min + pressure | -0.39 | 0.53 | 0.10 | 1.37 |
| 219 KBE every 90 min | -0.62 | 0.36 | -0.03 | 1.42 |
| 219 KBE every 90 min + pressure | -0.60 | 0.36 | 0.01 | 1.15 |
| 220 KBE no minute exit | -0.57 | 0.39 | -0.04 | 1.84 |
| 221 KBE shock skip 1.5x | -0.60 | 0.19 | -0.30 | 1.89 |
| 221 KBE shock skip 2.5x | -0.57 | 0.48 | -0.04 | 2.16 |
| 221 KBE shock skip 3x | -0.70 | 0.42 | -0.10 | 2.19 |
| 221 KBE hourly + pressure, no minute exit | -0.27 | 0.31 | -0.01 | 1.18 |
| 221 KBE pressure + 3-sigma30 target | -0.82 | 0.63 | 0.07 | 2.06 |
| 221 KBE pressure + skip after a 2% down day | -0.67 | 0.73 | 0.25 | 1.68 |
| 221 KBE pressure + VWAP exit only on heavy volume | -0.71 | 0.77 | 0.32 | 1.83 |
| 221 KBE pressure + 90-minute time stop | -0.87 | 0.73 | 0.22 | 1.99 |
| 219 XHB every 5 min | -0.18 | 0.97 | 0.15 | 4.02 |
| 219 XHB every 5 min + pressure | 0.02 | 0.95 | 0.28 | 3.23 |
| 219 XHB every 10 min | 0.09 | 1.09 | 0.42 | 3.13 |
| 219 XHB every 10 min + pressure | 0.35 | 1.22 | 0.65 | 2.56 |
| 219 XHB every 15 min | 0.28 | 0.92 | 0.31 | 2.72 |
| 219 XHB every 15 min + pressure | 0.41 | 1.00 | 0.47 | 2.26 |
| 219 XHB every 20 min | 0.39 | 1.08 | 0.53 | 2.44 |
| 219 XHB every 20 min + pressure | 0.54 | 1.21 | 0.74 | 2.01 |
| 219 XHB every 45 min | 0.33 | 0.90 | 0.44 | 1.89 |
| 219 XHB every 45 min + pressure | 0.50 | 1.00 | 0.60 | 1.55 |
| 219 XHB every 60 min | 0.63 | 1.17 | 0.73 | 1.66 |
| 219 XHB every 60 min + pressure | 0.69 | 1.26 | 0.88 | 1.33 |
| 219 XHB every 90 min | 0.65 | 1.18 | 0.78 | 1.43 |
| 219 XHB every 90 min + pressure | 0.57 | 1.08 | 0.74 | 1.12 |
| 220 XHB no minute exit | 0.46 | 0.82 | 0.43 | 1.80 |
| 221 XHB shock skip 1.5x | 0.52 | 0.96 | 0.50 | 1.84 |
| 221 XHB shock skip 2.5x | 0.39 | 1.08 | 0.58 | 2.13 |
| 221 XHB shock skip 3x | 0.34 | 1.11 | 0.61 | 2.15 |
| 221 XHB hourly + pressure, no minute exit | 0.67 | 0.98 | 0.68 | 1.15 |
| 221 XHB pressure + 3-sigma30 target | 0.27 | 1.11 | 0.60 | 1.99 |
| 221 XHB pressure + skip after a 2% down day | 0.39 | 1.58 | 1.18 | 1.65 |
| 221 XHB pressure + VWAP exit only on heavy volume | 0.40 | 1.16 | 0.74 | 1.78 |
| 221 XHB pressure + 90-minute time stop | 0.32 | 1.08 | 0.61 | 1.92 |
| 219 ITB every 5 min | -0.26 | 1.19 | 0.37 | 4.02 |
| 219 ITB every 5 min + pressure | -0.24 | 1.13 | 0.45 | 3.26 |
| 219 ITB every 10 min | 0.03 | 1.21 | 0.54 | 3.12 |
| 219 ITB every 10 min + pressure | 0.02 | 1.20 | 0.64 | 2.60 |
| 219 ITB every 15 min | 0.37 | 1.09 | 0.47 | 2.72 |
| 219 ITB every 15 min + pressure | 0.34 | 1.10 | 0.57 | 2.27 |
| 219 ITB every 20 min | 0.33 | 1.35 | 0.83 | 2.42 |
| 219 ITB every 20 min + pressure | 0.21 | 1.39 | 0.94 | 2.05 |
| 219 ITB every 45 min | 0.35 | 0.99 | 0.55 | 1.87 |
| 219 ITB every 45 min + pressure | 0.35 | 0.99 | 0.62 | 1.55 |
| 219 ITB every 60 min | 0.46 | 1.47 | 1.05 | 1.69 |
| 219 ITB every 60 min + pressure | 0.40 | 1.33 | 0.97 | 1.38 |
| 219 ITB every 90 min | 0.23 | 1.14 | 0.77 | 1.43 |
| 219 ITB every 90 min + pressure | 0.56 | 1.09 | 0.78 | 1.12 |
| 220 ITB no minute exit | 0.42 | 1.11 | 0.72 | 1.79 |
| 221 ITB shock skip 1.5x | 0.48 | 1.28 | 0.79 | 1.87 |
| 221 ITB shock skip 2.5x | 0.29 | 1.28 | 0.78 | 2.13 |
| 221 ITB shock skip 3x | 0.28 | 1.27 | 0.76 | 2.15 |
| 221 ITB hourly + pressure, no minute exit | 0.53 | 1.18 | 0.91 | 1.18 |
| 221 ITB pressure + 3-sigma30 target | 0.18 | 1.12 | 0.61 | 1.99 |
| 221 ITB pressure + skip after a 2% down day | 0.38 | 1.83 | 1.42 | 1.62 |
| 221 ITB pressure + VWAP exit only on heavy volume | 0.34 | 1.32 | 0.90 | 1.77 |
| 221 ITB pressure + 90-minute time stop | 0.26 | 1.22 | 0.75 | 1.91 |
| 219 IYR every 5 min | -1.05 | -1.37 | -2.92 | 4.48 |
| 219 IYR every 5 min + pressure | -0.89 | -1.50 | -2.80 | 3.61 |
| 219 IYR every 10 min | -0.77 | -1.25 | -2.48 | 3.45 |
| 219 IYR every 10 min + pressure | -0.74 | -1.28 | -2.36 | 2.85 |
| 219 IYR every 15 min | -0.51 | -1.09 | -2.27 | 2.97 |
| 219 IYR every 15 min + pressure | -0.39 | -1.23 | -2.29 | 2.51 |
| 219 IYR every 20 min | -0.57 | -1.08 | -2.15 | 2.61 |
| 219 IYR every 20 min + pressure | -0.49 | -1.08 | -2.02 | 2.22 |
| 219 IYR every 45 min | -0.55 | -1.53 | -2.42 | 2.04 |
| 219 IYR every 45 min + pressure | -0.54 | -1.22 | -2.00 | 1.73 |
| 219 IYR every 60 min | -0.34 | -1.33 | -2.17 | 1.79 |
| 219 IYR every 60 min + pressure | -0.34 | -0.78 | -1.52 | 1.46 |
| 219 IYR every 90 min | -0.50 | -1.32 | -2.06 | 1.52 |
| 219 IYR every 90 min + pressure | -0.38 | -1.03 | -1.69 | 1.22 |
| 220 IYR no minute exit | -0.46 | -1.12 | -1.87 | 1.93 |
| 221 IYR shock skip 1.5x | -0.70 | -1.33 | -2.26 | 2.01 |
| 221 IYR shock skip 2.5x | -0.61 | -1.32 | -2.27 | 2.32 |
| 221 IYR shock skip 3x | -0.61 | -1.32 | -2.28 | 2.34 |
| 221 IYR hourly + pressure, no minute exit | -0.14 | -0.14 | -0.68 | 1.25 |
| 221 IYR pressure + 3-sigma30 target | -0.71 | -0.78 | -1.73 | 2.18 |
| 221 IYR pressure + skip after a 2% down day | -0.36 | -1.14 | -2.02 | 1.90 |
| 221 IYR pressure + VWAP exit only on heavy volume | -0.54 | -1.09 | -1.92 | 1.96 |
| 221 IYR pressure + 90-minute time stop | -0.59 | -0.85 | -1.75 | 2.10 |
