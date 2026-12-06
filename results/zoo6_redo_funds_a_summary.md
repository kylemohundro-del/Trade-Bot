# Zoo 6, redo_funds_a: 69 tests

Rules fixed before the run (top of research_zoo6.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE IWB (reference) | 1.10 | 0.66 | -0.32 | 2.05 |
| LIVE IWO (reference) | 0.63 | -0.63 | -1.29 | 2.27 |
| LIVE XRT (reference) | -0.22 | -0.08 | -0.74 | 2.25 |
| 219 IWB every 5 min | 0.67 | 0.48 | -1.16 | 3.91 |
| 219 IWB every 5 min + pressure | 0.69 | 0.34 | -1.01 | 3.00 |
| 219 IWB every 10 min | 0.98 | 0.60 | -0.69 | 2.98 |
| 219 IWB every 10 min + pressure | 0.76 | 0.48 | -0.59 | 2.37 |
| 219 IWB every 15 min | 0.87 | 0.36 | -0.78 | 2.59 |
| 219 IWB every 15 min + pressure | 0.72 | 0.33 | -0.63 | 2.08 |
| 219 IWB every 20 min | 0.98 | 0.55 | -0.49 | 2.33 |
| 219 IWB every 20 min + pressure | 0.89 | 0.59 | -0.28 | 1.83 |
| 219 IWB every 45 min | 1.08 | 0.53 | -0.38 | 1.76 |
| 219 IWB every 45 min + pressure | 1.14 | 0.58 | -0.22 | 1.36 |
| 219 IWB every 60 min | 1.02 | 1.01 | 0.19 | 1.57 |
| 219 IWB every 60 min + pressure | 0.57 | 0.85 | 0.16 | 1.18 |
| 219 IWB every 90 min | 0.91 | 0.85 | 0.07 | 1.34 |
| 219 IWB every 90 min + pressure | 1.06 | 0.75 | 0.14 | 0.93 |
| 220 IWB no minute exit | 0.93 | 0.30 | -0.53 | 1.78 |
| 221 IWB shock skip 1.5x | 1.24 | 0.88 | 0.03 | 1.64 |
| 221 IWB shock skip 2.5x | 1.18 | 0.71 | -0.27 | 1.97 |
| 221 IWB shock skip 3x | 1.10 | 0.66 | -0.32 | 2.01 |
| 221 IWB hourly + pressure, no minute exit | 0.54 | 0.53 | -0.01 | 1.04 |
| 221 IWB pressure + 3-sigma30 target | 1.02 | 0.85 | -0.19 | 1.79 |
| 221 IWB pressure + skip after a 2% down day | 0.99 | 0.85 | 0.03 | 1.55 |
| 221 IWB pressure + VWAP exit only on heavy volume | 0.91 | 0.74 | -0.07 | 1.59 |
| 221 IWB pressure + 90-minute time stop | 0.95 | 0.80 | -0.10 | 1.70 |
| 219 IWO every 5 min | 0.01 | 0.06 | -1.00 | 4.27 |
| 219 IWO every 5 min + pressure | 0.06 | -0.34 | -1.20 | 3.22 |
| 219 IWO every 10 min | 0.34 | -0.03 | -0.89 | 3.29 |
| 219 IWO every 10 min + pressure | 0.19 | -0.27 | -0.97 | 2.55 |
| 219 IWO every 15 min | 0.61 | -0.52 | -1.29 | 2.86 |
| 219 IWO every 15 min + pressure | 0.48 | -0.88 | -1.54 | 2.24 |
| 219 IWO every 20 min | 0.69 | 0.03 | -0.66 | 2.54 |
| 219 IWO every 20 min + pressure | 0.42 | -0.17 | -0.75 | 1.98 |
| 219 IWO every 45 min | 0.27 | -0.44 | -1.03 | 1.96 |
| 219 IWO every 45 min + pressure | 0.18 | -0.76 | -1.28 | 1.49 |
| 219 IWO every 60 min | 0.56 | -0.09 | -0.65 | 1.71 |
| 219 IWO every 60 min + pressure | 0.38 | -0.61 | -1.09 | 1.27 |
| 219 IWO every 90 min | 0.41 | 0.03 | -0.47 | 1.47 |
| 219 IWO every 90 min + pressure | 0.29 | -0.34 | -0.75 | 1.02 |
| 220 IWO no minute exit | 0.75 | -0.48 | -0.99 | 1.89 |
| 221 IWO shock skip 1.5x | 0.85 | -0.71 | -1.30 | 1.92 |
| 221 IWO shock skip 2.5x | 0.70 | -0.62 | -1.27 | 2.23 |
| 221 IWO shock skip 3x | 0.66 | -0.63 | -1.28 | 2.26 |
| 221 IWO hourly + pressure, no minute exit | 0.62 | -0.50 | -0.89 | 1.11 |
| 221 IWO pressure + 3-sigma30 target | 0.44 | -0.84 | -1.50 | 1.91 |
| 221 IWO pressure + skip after a 2% down day | 0.71 | -0.44 | -1.00 | 1.59 |
| 221 IWO pressure + VWAP exit only on heavy volume | 0.50 | -0.67 | -1.24 | 1.71 |
| 221 IWO pressure + 90-minute time stop | 0.36 | -0.71 | -1.33 | 1.86 |
| 219 XRT every 5 min | -0.83 | -0.45 | -1.56 | 4.19 |
| 219 XRT every 5 min + pressure | -0.82 | -0.10 | -1.04 | 3.34 |
| 219 XRT every 10 min | -0.50 | -0.18 | -1.07 | 3.25 |
| 219 XRT every 10 min + pressure | -0.59 | 0.24 | -0.52 | 2.68 |
| 219 XRT every 15 min | -0.36 | -0.36 | -1.15 | 2.84 |
| 219 XRT every 15 min + pressure | -0.41 | -0.02 | -0.72 | 2.34 |
| 219 XRT every 20 min | -0.41 | -0.20 | -0.92 | 2.55 |
| 219 XRT every 20 min + pressure | -0.44 | 0.20 | -0.43 | 2.11 |
| 219 XRT every 45 min | -0.19 | -0.45 | -1.05 | 1.94 |
| 219 XRT every 45 min + pressure | -0.05 | -0.25 | -0.78 | 1.59 |
| 219 XRT every 60 min | -0.13 | -0.09 | -0.64 | 1.74 |
| 219 XRT every 60 min + pressure | -0.34 | 0.09 | -0.42 | 1.41 |
| 219 XRT every 90 min | -0.27 | 0.00 | -0.50 | 1.47 |
| 219 XRT every 90 min + pressure | 0.14 | 0.06 | -0.37 | 1.14 |
| 220 XRT no minute exit | 0.10 | 0.25 | -0.26 | 1.82 |
| 221 XRT shock skip 1.5x | 0.03 | -0.20 | -0.83 | 1.96 |
| 221 XRT shock skip 2.5x | -0.12 | -0.10 | -0.75 | 2.22 |
| 221 XRT shock skip 3x | -0.23 | -0.08 | -0.74 | 2.24 |
| 221 XRT hourly + pressure, no minute exit | -0.19 | -0.06 | -0.43 | 1.21 |
| 221 XRT pressure + 3-sigma30 target | -0.17 | 0.04 | -0.64 | 2.06 |
| 221 XRT pressure + skip after a 2% down day | -0.11 | 0.27 | -0.31 | 1.73 |
| 221 XRT pressure + VWAP exit only on heavy volume | -0.16 | 0.10 | -0.49 | 1.83 |
| 221 XRT pressure + 90-minute time stop | -0.30 | 0.07 | -0.57 | 2.01 |
