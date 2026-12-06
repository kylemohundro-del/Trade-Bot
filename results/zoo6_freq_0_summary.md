# Zoo 6, freq_0: 115 tests

Rules fixed before the run (top of research_zoo6.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE SPY (reference) | 1.42 | 0.81 | -0.20 | 2.06 |
| LIVE QQQ (reference) | 1.68 | 1.39 | 0.71 | 1.96 |
| LIVE IWM (reference) | 0.21 | -0.09 | -0.72 | 2.24 |
| LIVE DIA (reference) | 0.34 | 0.60 | -0.47 | 2.04 |
| LIVE XLK (reference) | 0.99 | 0.97 | 0.39 | 1.96 |
| 219 SPY every 5 min | 0.74 | 0.39 | -1.29 | 3.94 |
| 219 SPY every 5 min + pressure | 0.94 | 0.39 | -1.06 | 3.32 |
| 219 SPY every 10 min | 1.06 | 0.64 | -0.70 | 2.98 |
| 219 SPY every 10 min + pressure | 1.13 | 0.72 | -0.46 | 2.59 |
| 219 SPY every 15 min | 1.07 | 0.40 | -0.79 | 2.61 |
| 219 SPY every 15 min + pressure | 1.15 | 0.62 | -0.46 | 2.29 |
| 219 SPY every 20 min | 1.23 | 0.68 | -0.36 | 2.30 |
| 219 SPY every 20 min + pressure | 1.25 | 0.82 | -0.12 | 2.04 |
| 219 SPY every 45 min | 1.30 | 0.83 | -0.14 | 1.78 |
| 219 SPY every 45 min + pressure | 1.30 | 0.77 | -0.12 | 1.55 |
| 219 SPY every 60 min | 1.40 | 0.97 | 0.12 | 1.57 |
| 219 SPY every 60 min + pressure | 1.30 | 0.74 | -0.05 | 1.35 |
| 219 SPY every 90 min | 1.30 | 0.95 | 0.14 | 1.34 |
| 219 SPY every 90 min + pressure | 1.26 | 0.95 | 0.23 | 1.11 |
| 220 SPY no minute exit | 1.26 | 0.50 | -0.34 | 1.78 |
| 221 SPY shock skip 1.5x | 1.49 | 1.03 | 0.10 | 1.63 |
| 221 SPY shock skip 2.5x | 1.49 | 0.86 | -0.15 | 1.97 |
| 221 SPY shock skip 3x | 1.44 | 0.85 | -0.16 | 2.01 |
| 221 SPY hourly + pressure, no minute exit | 1.08 | 0.72 | 0.10 | 1.17 |
| 221 SPY pressure + 3-sigma30 target | 1.39 | 1.05 | -0.02 | 2.03 |
| 221 SPY pressure + skip after a 2% down day | 1.45 | 1.14 | 0.24 | 1.75 |
| 221 SPY pressure + VWAP exit only on heavy volume | 1.40 | 1.04 | 0.15 | 1.80 |
| 221 SPY pressure + 90-minute time stop | 1.44 | 1.02 | 0.05 | 1.90 |
| 219 QQQ every 5 min | 1.16 | 0.98 | -0.14 | 3.72 |
| 219 QQQ every 5 min + pressure | 1.15 | 0.98 | 0.03 | 3.17 |
| 219 QQQ every 10 min | 1.48 | 1.08 | 0.18 | 2.84 |
| 219 QQQ every 10 min + pressure | 1.42 | 1.10 | 0.30 | 2.51 |
| 219 QQQ every 15 min | 1.62 | 1.10 | 0.32 | 2.45 |
| 219 QQQ every 15 min + pressure | 1.54 | 1.10 | 0.40 | 2.19 |
| 219 QQQ every 20 min | 1.36 | 1.18 | 0.48 | 2.21 |
| 219 QQQ every 20 min + pressure | 1.32 | 1.11 | 0.47 | 1.99 |
| 219 QQQ every 45 min | 1.46 | 1.37 | 0.73 | 1.69 |
| 219 QQQ every 45 min + pressure | 1.43 | 1.21 | 0.62 | 1.51 |
| 219 QQQ every 60 min | 1.65 | 1.46 | 0.92 | 1.50 |
| 219 QQQ every 60 min + pressure | 1.54 | 1.34 | 0.84 | 1.31 |
| 219 QQQ every 90 min | 1.63 | 1.56 | 0.99 | 1.32 |
| 219 QQQ every 90 min + pressure | 1.63 | 1.48 | 0.97 | 1.12 |
| 220 QQQ no minute exit | 1.59 | 1.32 | 0.76 | 1.71 |
| 221 QQQ shock skip 1.5x | 1.89 | 1.65 | 0.98 | 1.60 |
| 221 QQQ shock skip 2.5x | 1.80 | 1.33 | 0.60 | 1.89 |
| 221 QQQ shock skip 3x | 1.78 | 1.39 | 0.72 | 1.92 |
| 221 QQQ hourly + pressure, no minute exit | 1.67 | 1.41 | 1.01 | 1.14 |
| 221 QQQ pressure + 3-sigma30 target | 1.86 | 1.66 | 0.90 | 1.97 |
| 221 QQQ pressure + skip after a 2% down day | 1.74 | 1.65 | 1.05 | 1.63 |
| 221 QQQ pressure + VWAP exit only on heavy volume | 1.75 | 1.50 | 0.89 | 1.74 |
| 221 QQQ pressure + 90-minute time stop | 1.68 | 1.47 | 0.81 | 1.85 |
| 219 IWM every 5 min | -0.14 | 0.31 | -0.74 | 4.21 |
| 219 IWM every 5 min + pressure | -0.12 | -0.00 | -0.90 | 3.53 |
| 219 IWM every 10 min | 0.05 | 0.20 | -0.65 | 3.24 |
| 219 IWM every 10 min + pressure | 0.03 | 0.05 | -0.69 | 2.78 |
| 219 IWM every 15 min | 0.22 | -0.30 | -1.07 | 2.82 |
| 219 IWM every 15 min + pressure | 0.23 | -0.21 | -0.91 | 2.44 |
| 219 IWM every 20 min | 0.19 | 0.07 | -0.62 | 2.53 |
| 219 IWM every 20 min + pressure | 0.13 | 0.04 | -0.57 | 2.21 |
| 219 IWM every 45 min | -0.15 | -0.34 | -0.93 | 1.93 |
| 219 IWM every 45 min + pressure | -0.05 | -0.46 | -0.99 | 1.67 |
| 219 IWM every 60 min | 0.33 | 0.08 | -0.48 | 1.70 |
| 219 IWM every 60 min + pressure | 0.20 | -0.07 | -0.57 | 1.44 |
| 219 IWM every 90 min | 0.05 | 0.24 | -0.25 | 1.45 |
| 219 IWM every 90 min + pressure | 0.25 | 0.33 | -0.11 | 1.20 |
| 220 IWM no minute exit | 0.31 | -0.23 | -0.77 | 1.92 |
| 221 IWM shock skip 1.5x | 0.55 | -0.13 | -0.73 | 1.89 |
| 221 IWM shock skip 2.5x | 0.27 | -0.15 | -0.78 | 2.20 |
| 221 IWM shock skip 3x | 0.24 | -0.05 | -0.67 | 2.22 |
| 221 IWM hourly + pressure, no minute exit | 0.35 | -0.26 | -0.65 | 1.25 |
| 221 IWM pressure + 3-sigma30 target | 0.28 | -0.18 | -0.86 | 2.15 |
| 221 IWM pressure + skip after a 2% down day | 0.44 | 0.24 | -0.34 | 1.82 |
| 221 IWM pressure + VWAP exit only on heavy volume | 0.28 | -0.21 | -0.78 | 1.93 |
| 221 IWM pressure + 90-minute time stop | 0.30 | -0.12 | -0.74 | 2.05 |
| 219 DIA every 5 min | -0.00 | 0.50 | -1.34 | 3.88 |
| 219 DIA every 5 min + pressure | 0.10 | 0.65 | -0.90 | 3.11 |
| 219 DIA every 10 min | 0.18 | 0.71 | -0.71 | 2.98 |
| 219 DIA every 10 min + pressure | 0.29 | 0.86 | -0.37 | 2.46 |
| 219 DIA every 15 min | 0.13 | 0.57 | -0.71 | 2.59 |
| 219 DIA every 15 min + pressure | 0.21 | 0.58 | -0.53 | 2.19 |
| 219 DIA every 20 min | 0.19 | 0.70 | -0.41 | 2.30 |
| 219 DIA every 20 min + pressure | 0.39 | 0.62 | -0.37 | 1.93 |
| 219 DIA every 45 min | 0.14 | 0.44 | -0.51 | 1.76 |
| 219 DIA every 45 min + pressure | 0.29 | 0.82 | -0.02 | 1.44 |
| 219 DIA every 60 min | 0.27 | 0.50 | -0.40 | 1.56 |
| 219 DIA every 60 min + pressure | 0.49 | 0.41 | -0.37 | 1.25 |
| 219 DIA every 90 min | 0.11 | 0.63 | -0.15 | 1.33 |
| 219 DIA every 90 min + pressure | 0.09 | 0.83 | 0.17 | 1.03 |
| 220 DIA no minute exit | 0.14 | 0.36 | -0.57 | 1.78 |
| 221 DIA shock skip 1.5x | 0.33 | 0.85 | -0.17 | 1.67 |
| 221 DIA shock skip 2.5x | 0.45 | 0.58 | -0.48 | 1.97 |
| 221 DIA shock skip 3x | 0.41 | 0.55 | -0.52 | 2.01 |
| 221 DIA hourly + pressure, no minute exit | 0.48 | 0.02 | -0.63 | 1.11 |
| 221 DIA pressure + 3-sigma30 target | 0.62 | 0.75 | -0.35 | 1.93 |
| 221 DIA pressure + skip after a 2% down day | 0.53 | 0.83 | -0.13 | 1.66 |
| 221 DIA pressure + VWAP exit only on heavy volume | 0.53 | 0.76 | -0.18 | 1.71 |
| 221 DIA pressure + 90-minute time stop | 0.57 | 0.78 | -0.24 | 1.82 |
| 219 XLK every 5 min | 0.26 | 0.71 | -0.19 | 3.70 |
| 219 XLK every 5 min + pressure | 0.47 | 0.98 | 0.20 | 3.06 |
| 219 XLK every 10 min | 0.59 | 0.88 | 0.16 | 2.84 |
| 219 XLK every 10 min + pressure | 0.77 | 1.03 | 0.39 | 2.40 |
| 219 XLK every 15 min | 0.69 | 0.62 | -0.01 | 2.48 |
| 219 XLK every 15 min + pressure | 0.84 | 0.72 | 0.13 | 2.14 |
| 219 XLK every 20 min | 0.61 | 0.91 | 0.33 | 2.20 |
| 219 XLK every 20 min + pressure | 0.80 | 1.03 | 0.50 | 1.90 |
| 219 XLK every 45 min | 0.71 | 1.06 | 0.54 | 1.69 |
| 219 XLK every 45 min + pressure | 0.75 | 1.12 | 0.64 | 1.46 |
| 219 XLK every 60 min | 1.07 | 1.26 | 0.78 | 1.49 |
| 219 XLK every 60 min + pressure | 1.22 | 1.24 | 0.81 | 1.25 |
| 219 XLK every 90 min | 0.74 | 1.25 | 0.79 | 1.31 |
| 219 XLK every 90 min + pressure | 0.98 | 1.03 | 0.63 | 1.07 |
| 220 XLK no minute exit | 0.99 | 0.82 | 0.35 | 1.69 |
| 221 XLK shock skip 1.5x | 1.16 | 1.13 | 0.54 | 1.61 |
| 221 XLK shock skip 2.5x | 1.07 | 0.97 | 0.34 | 1.90 |
| 221 XLK shock skip 3x | 1.07 | 0.98 | 0.40 | 1.94 |
| 221 XLK hourly + pressure, no minute exit | 1.20 | 0.97 | 0.62 | 1.11 |
| 221 XLK pressure + 3-sigma30 target | 1.23 | 1.19 | 0.60 | 1.90 |
| 221 XLK pressure + skip after a 2% down day | 1.17 | 1.46 | 0.93 | 1.56 |
| 221 XLK pressure + VWAP exit only on heavy volume | 1.11 | 1.00 | 0.50 | 1.67 |
| 221 XLK pressure + 90-minute time stop | 1.17 | 1.12 | 0.56 | 1.80 |
