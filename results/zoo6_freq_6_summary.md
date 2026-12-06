# Zoo 6, freq_6: 115 tests

Rules fixed before the run (top of research_zoo6.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE XLB (reference) | -0.59 | -0.44 | -1.31 | 2.22 |
| LIVE XLU (reference) | -0.26 | -0.70 | -1.52 | 2.29 |
| LIVE XLRE (reference) | -1.13 | -2.22 | -3.03 | 2.18 |
| LIVE XLC (reference) | 0.57 | -0.29 | -1.26 | 2.11 |
| LIVE IBB (reference) | 0.20 | 0.85 | 0.09 | 2.29 |
| 219 XLB every 5 min | -1.11 | -0.22 | -1.63 | 4.15 |
| 219 XLB every 5 min + pressure | -0.99 | -0.09 | -1.32 | 3.35 |
| 219 XLB every 10 min | -0.71 | -0.10 | -1.23 | 3.21 |
| 219 XLB every 10 min + pressure | -0.75 | 0.16 | -0.83 | 2.66 |
| 219 XLB every 15 min | -0.62 | -0.48 | -1.49 | 2.80 |
| 219 XLB every 15 min + pressure | -0.68 | -0.17 | -1.06 | 2.35 |
| 219 XLB every 20 min | -0.54 | 0.06 | -0.88 | 2.46 |
| 219 XLB every 20 min + pressure | -0.70 | 0.34 | -0.48 | 2.09 |
| 219 XLB every 45 min | -0.59 | -0.09 | -0.89 | 1.90 |
| 219 XLB every 45 min + pressure | -0.72 | 0.21 | -0.51 | 1.59 |
| 219 XLB every 60 min | -0.53 | 0.09 | -0.70 | 1.69 |
| 219 XLB every 60 min + pressure | -0.58 | 0.16 | -0.52 | 1.39 |
| 219 XLB every 90 min | -0.28 | -0.14 | -0.84 | 1.43 |
| 219 XLB every 90 min + pressure | -0.52 | 0.23 | -0.37 | 1.14 |
| 220 XLB no minute exit | -0.49 | -0.17 | -0.88 | 1.87 |
| 221 XLB shock skip 1.5x | -0.43 | -0.56 | -1.40 | 1.88 |
| 221 XLB shock skip 2.5x | -0.54 | -0.47 | -1.35 | 2.17 |
| 221 XLB shock skip 3x | -0.57 | -0.54 | -1.42 | 2.20 |
| 221 XLB hourly + pressure, no minute exit | -0.38 | 0.47 | -0.06 | 1.20 |
| 221 XLB pressure + 3-sigma30 target | -0.86 | -0.29 | -1.19 | 2.06 |
| 221 XLB pressure + skip after a 2% down day | -0.76 | -0.17 | -0.94 | 1.79 |
| 221 XLB pressure + VWAP exit only on heavy volume | -0.72 | -0.11 | -0.87 | 1.87 |
| 221 XLB pressure + 90-minute time stop | -0.87 | -0.27 | -1.11 | 2.02 |
| 219 XLU every 5 min | -1.15 | -1.24 | -2.52 | 4.38 |
| 219 XLU every 5 min + pressure | -0.96 | -0.97 | -2.08 | 3.57 |
| 219 XLU every 10 min | -0.65 | -1.08 | -2.11 | 3.35 |
| 219 XLU every 10 min + pressure | -0.62 | -1.04 | -1.96 | 2.82 |
| 219 XLU every 15 min | -0.49 | -0.62 | -1.57 | 2.92 |
| 219 XLU every 15 min + pressure | -0.58 | -0.59 | -1.44 | 2.50 |
| 219 XLU every 20 min | -0.40 | -0.81 | -1.67 | 2.58 |
| 219 XLU every 20 min + pressure | -0.58 | -0.91 | -1.68 | 2.23 |
| 219 XLU every 45 min | -0.16 | -0.39 | -1.09 | 1.97 |
| 219 XLU every 45 min + pressure | -0.15 | -0.34 | -0.97 | 1.68 |
| 219 XLU every 60 min | -0.20 | -0.53 | -1.21 | 1.77 |
| 219 XLU every 60 min + pressure | -0.32 | -0.51 | -1.14 | 1.48 |
| 219 XLU every 90 min | -0.29 | -0.45 | -1.07 | 1.53 |
| 219 XLU every 90 min + pressure | -0.30 | -0.17 | -0.72 | 1.25 |
| 220 XLU no minute exit | -0.39 | -0.74 | -1.41 | 1.95 |
| 221 XLU shock skip 1.5x | -0.24 | -0.35 | -1.13 | 1.98 |
| 221 XLU shock skip 2.5x | -0.30 | -0.61 | -1.42 | 2.26 |
| 221 XLU shock skip 3x | -0.23 | -0.62 | -1.44 | 2.28 |
| 221 XLU hourly + pressure, no minute exit | -0.25 | -0.33 | -0.81 | 1.28 |
| 221 XLU pressure + 3-sigma30 target | -0.49 | -0.81 | -1.73 | 2.23 |
| 221 XLU pressure + skip after a 2% down day | -0.47 | -0.50 | -1.24 | 1.93 |
| 221 XLU pressure + VWAP exit only on heavy volume | -0.44 | -0.74 | -1.46 | 1.95 |
| 221 XLU pressure + 90-minute time stop | -0.46 | -0.80 | -1.59 | 2.12 |
| 219 XLRE every 5 min | -1.92 | -2.67 | -3.95 | 4.11 |
| 219 XLRE every 5 min + pressure | -1.46 | -2.58 | -3.66 | 3.21 |
| 219 XLRE every 10 min | -1.39 | -2.38 | -3.42 | 3.13 |
| 219 XLRE every 10 min + pressure | -1.14 | -2.40 | -3.31 | 2.52 |
| 219 XLRE every 15 min | -1.16 | -2.38 | -3.34 | 2.73 |
| 219 XLRE every 15 min + pressure | -0.94 | -2.45 | -3.31 | 2.23 |
| 219 XLRE every 20 min | -1.30 | -2.03 | -2.91 | 2.44 |
| 219 XLRE every 20 min + pressure | -1.09 | -2.00 | -2.78 | 1.99 |
| 219 XLRE every 45 min | -0.98 | -2.13 | -2.87 | 1.87 |
| 219 XLRE every 45 min + pressure | -0.74 | -2.16 | -2.84 | 1.52 |
| 219 XLRE every 60 min | -1.12 | -2.16 | -2.86 | 1.69 |
| 219 XLRE every 60 min + pressure | -0.79 | -2.05 | -2.68 | 1.32 |
| 219 XLRE every 90 min | -1.20 | -1.67 | -2.29 | 1.41 |
| 219 XLRE every 90 min + pressure | -0.95 | -1.89 | -2.42 | 1.08 |
| 220 XLRE no minute exit | -0.72 | -1.75 | -2.42 | 1.83 |
| 221 XLRE shock skip 1.5x | -1.08 | -2.51 | -3.28 | 1.87 |
| 221 XLRE shock skip 2.5x | -1.11 | -2.29 | -3.12 | 2.14 |
| 221 XLRE shock skip 3x | -1.05 | -2.26 | -3.08 | 2.16 |
| 221 XLRE hourly + pressure, no minute exit | -0.50 | -1.92 | -2.44 | 1.16 |
| 221 XLRE pressure + 3-sigma30 target | -1.06 | -2.33 | -3.16 | 1.97 |
| 221 XLRE pressure + skip after a 2% down day | -0.86 | -2.66 | -3.40 | 1.71 |
| 221 XLRE pressure + VWAP exit only on heavy volume | -1.02 | -2.33 | -3.06 | 1.77 |
| 221 XLRE pressure + 90-minute time stop | -1.16 | -2.61 | -3.43 | 1.93 |
| 219 XLC every 5 min | -0.09 | -0.86 | -2.43 | 4.00 |
| 219 XLC every 5 min + pressure | -0.01 | -0.65 | -1.98 | 3.24 |
| 219 XLC every 10 min | 0.36 | -0.51 | -1.80 | 3.07 |
| 219 XLC every 10 min + pressure | 0.28 | -0.20 | -1.31 | 2.56 |
| 219 XLC every 15 min | 0.48 | -0.61 | -1.78 | 2.69 |
| 219 XLC every 15 min + pressure | 0.25 | -0.51 | -1.52 | 2.28 |
| 219 XLC every 20 min | 0.41 | -0.24 | -1.24 | 2.35 |
| 219 XLC every 20 min + pressure | 0.22 | -0.14 | -1.02 | 2.00 |
| 219 XLC every 45 min | 0.17 | -0.60 | -1.46 | 1.84 |
| 219 XLC every 45 min + pressure | 0.19 | -0.49 | -1.27 | 1.54 |
| 219 XLC every 60 min | 0.16 | -0.74 | -1.56 | 1.65 |
| 219 XLC every 60 min + pressure | 0.21 | -1.03 | -1.77 | 1.35 |
| 219 XLC every 90 min | 0.05 | -0.54 | -1.27 | 1.39 |
| 219 XLC every 90 min + pressure | 0.36 | -0.55 | -1.21 | 1.10 |
| 220 XLC no minute exit | 0.89 | -0.42 | -1.21 | 1.77 |
| 221 XLC shock skip 1.5x | 0.95 | 0.14 | -0.76 | 1.77 |
| 221 XLC shock skip 2.5x | 0.62 | -0.31 | -1.28 | 2.08 |
| 221 XLC shock skip 3x | 0.63 | -0.32 | -1.28 | 2.10 |
| 221 XLC hourly + pressure, no minute exit | 0.68 | -1.33 | -1.95 | 1.19 |
| 221 XLC pressure + 3-sigma30 target | 0.35 | -0.34 | -1.33 | 1.97 |
| 221 XLC pressure + skip after a 2% down day | 0.40 | -0.23 | -1.09 | 1.70 |
| 221 XLC pressure + VWAP exit only on heavy volume | 0.63 | -0.39 | -1.25 | 1.74 |
| 221 XLC pressure + 90-minute time stop | 0.39 | -0.38 | -1.32 | 1.91 |
| 219 IBB every 5 min | -0.21 | 0.87 | -0.41 | 4.33 |
| 219 IBB every 5 min + pressure | -0.04 | 0.96 | -0.12 | 3.43 |
| 219 IBB every 10 min | 0.01 | 1.08 | 0.05 | 3.32 |
| 219 IBB every 10 min + pressure | -0.06 | 1.04 | 0.16 | 2.73 |
| 219 IBB every 15 min | 0.33 | 0.94 | 0.02 | 2.87 |
| 219 IBB every 15 min + pressure | 0.30 | 0.77 | -0.04 | 2.37 |
| 219 IBB every 20 min | 0.13 | 0.93 | 0.12 | 2.59 |
| 219 IBB every 20 min + pressure | 0.13 | 0.69 | -0.03 | 2.17 |
| 219 IBB every 45 min | 0.11 | 0.94 | 0.24 | 2.01 |
| 219 IBB every 45 min + pressure | 0.13 | 0.66 | 0.04 | 1.62 |
| 219 IBB every 60 min | 0.05 | 0.52 | -0.14 | 1.80 |
| 219 IBB every 60 min + pressure | 0.28 | 0.54 | -0.04 | 1.45 |
| 219 IBB every 90 min | 0.04 | 0.81 | 0.19 | 1.51 |
| 219 IBB every 90 min + pressure | 0.08 | 0.62 | 0.06 | 1.18 |
| 220 IBB no minute exit | 0.08 | 1.00 | 0.43 | 1.88 |
| 221 IBB shock skip 1.5x | 0.29 | 0.50 | -0.25 | 2.02 |
| 221 IBB shock skip 2.5x | 0.23 | 0.74 | -0.02 | 2.27 |
| 221 IBB shock skip 3x | 0.21 | 0.81 | 0.05 | 2.28 |
| 221 IBB hourly + pressure, no minute exit | 0.14 | 0.13 | -0.28 | 1.24 |
| 221 IBB pressure + 3-sigma30 target | 0.53 | 0.60 | -0.17 | 2.11 |
| 221 IBB pressure + skip after a 2% down day | 0.39 | 0.28 | -0.41 | 1.77 |
| 221 IBB pressure + VWAP exit only on heavy volume | 0.32 | 0.79 | 0.13 | 1.86 |
| 221 IBB pressure + 90-minute time stop | 0.22 | 0.68 | -0.07 | 2.04 |
