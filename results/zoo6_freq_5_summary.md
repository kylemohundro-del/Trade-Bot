# Zoo 6, freq_5: 92 tests

Rules fixed before the run (top of research_zoo6.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE IWD (reference) | -0.20 | 0.04 | -1.21 | 2.25 |
| LIVE IWF (reference) | 1.46 | 0.90 | 0.19 | 1.99 |
| LIVE IWN (reference) | 0.11 | 0.20 | -0.51 | 2.28 |
| LIVE XLP (reference) | -0.78 | -0.49 | -1.57 | 2.27 |
| 219 IWD every 5 min | -0.73 | -0.14 | -2.06 | 4.24 |
| 219 IWD every 5 min + pressure | -0.64 | -0.19 | -1.80 | 3.31 |
| 219 IWD every 10 min | -0.49 | -0.01 | -1.56 | 3.29 |
| 219 IWD every 10 min + pressure | -0.27 | -0.19 | -1.53 | 2.64 |
| 219 IWD every 15 min | -0.36 | -0.07 | -1.50 | 2.84 |
| 219 IWD every 15 min + pressure | -0.30 | 0.05 | -1.19 | 2.30 |
| 219 IWD every 20 min | -0.51 | 0.13 | -1.15 | 2.53 |
| 219 IWD every 20 min + pressure | -0.23 | -0.03 | -1.14 | 2.03 |
| 219 IWD every 45 min | -0.35 | -0.19 | -1.34 | 1.96 |
| 219 IWD every 45 min + pressure | -0.52 | 0.26 | -0.75 | 1.54 |
| 219 IWD every 60 min | -0.41 | -0.14 | -1.23 | 1.72 |
| 219 IWD every 60 min + pressure | -0.50 | -0.19 | -1.12 | 1.31 |
| 219 IWD every 90 min | -0.29 | -0.28 | -1.21 | 1.44 |
| 219 IWD every 90 min + pressure | -0.50 | 0.00 | -0.79 | 1.08 |
| 220 IWD no minute exit | -0.23 | 0.21 | -0.75 | 1.87 |
| 221 IWD shock skip 1.5x | -0.37 | -0.18 | -1.45 | 1.84 |
| 221 IWD shock skip 2.5x | -0.21 | 0.04 | -1.22 | 2.18 |
| 221 IWD shock skip 3x | -0.16 | 0.03 | -1.23 | 2.22 |
| 221 IWD hourly + pressure, no minute exit | -0.26 | -0.24 | -0.92 | 1.14 |
| 221 IWD pressure + 3-sigma30 target | -0.15 | 0.26 | -0.97 | 2.00 |
| 221 IWD pressure + skip after a 2% down day | -0.25 | 0.21 | -0.87 | 1.77 |
| 221 IWD pressure + VWAP exit only on heavy volume | -0.06 | 0.14 | -0.90 | 1.78 |
| 221 IWD pressure + 90-minute time stop | -0.05 | 0.19 | -0.95 | 1.92 |
| 219 IWF every 5 min | 1.00 | 0.98 | -0.19 | 3.74 |
| 219 IWF every 5 min + pressure | 0.89 | 0.83 | -0.13 | 2.97 |
| 219 IWF every 10 min | 1.28 | 0.86 | -0.08 | 2.89 |
| 219 IWF every 10 min + pressure | 1.22 | 0.85 | 0.06 | 2.35 |
| 219 IWF every 15 min | 1.37 | 0.81 | 0.02 | 2.50 |
| 219 IWF every 15 min + pressure | 1.30 | 0.70 | -0.01 | 2.04 |
| 219 IWF every 20 min | 1.18 | 0.86 | 0.10 | 2.24 |
| 219 IWF every 20 min + pressure | 1.17 | 0.77 | 0.12 | 1.83 |
| 219 IWF every 45 min | 1.35 | 1.06 | 0.43 | 1.71 |
| 219 IWF every 45 min + pressure | 1.41 | 0.84 | 0.29 | 1.36 |
| 219 IWF every 60 min | 1.44 | 1.36 | 0.78 | 1.50 |
| 219 IWF every 60 min + pressure | 1.57 | 1.27 | 0.75 | 1.18 |
| 219 IWF every 90 min | 1.25 | 1.18 | 0.64 | 1.32 |
| 219 IWF every 90 min + pressure | 1.38 | 1.13 | 0.68 | 0.98 |
| 220 IWF no minute exit | 1.49 | 0.79 | 0.21 | 1.71 |
| 221 IWF shock skip 1.5x | 1.71 | 1.07 | 0.36 | 1.63 |
| 221 IWF shock skip 2.5x | 1.67 | 0.89 | 0.15 | 1.90 |
| 221 IWF shock skip 3x | 1.52 | 0.92 | 0.21 | 1.96 |
| 221 IWF hourly + pressure, no minute exit | 1.59 | 1.43 | 1.02 | 1.03 |
| 221 IWF pressure + 3-sigma30 target | 1.68 | 0.98 | 0.25 | 1.80 |
| 221 IWF pressure + skip after a 2% down day | 1.60 | 1.28 | 0.66 | 1.51 |
| 221 IWF pressure + VWAP exit only on heavy volume | 1.52 | 0.77 | 0.17 | 1.58 |
| 221 IWF pressure + 90-minute time stop | 1.44 | 1.05 | 0.38 | 1.70 |
| 219 IWN every 5 min | -0.38 | 0.28 | -0.81 | 4.27 |
| 219 IWN every 5 min + pressure | -0.45 | 0.33 | -0.59 | 3.31 |
| 219 IWN every 10 min | 0.03 | 0.35 | -0.53 | 3.28 |
| 219 IWN every 10 min + pressure | -0.23 | 0.49 | -0.26 | 2.63 |
| 219 IWN every 15 min | 0.16 | 0.27 | -0.54 | 2.83 |
| 219 IWN every 15 min + pressure | -0.10 | 0.06 | -0.63 | 2.31 |
| 219 IWN every 20 min | -0.06 | 0.41 | -0.30 | 2.53 |
| 219 IWN every 20 min + pressure | -0.09 | 0.31 | -0.30 | 2.07 |
| 219 IWN every 45 min | 0.08 | 0.10 | -0.52 | 1.96 |
| 219 IWN every 45 min + pressure | 0.13 | -0.43 | -0.96 | 1.54 |
| 219 IWN every 60 min | -0.04 | 0.51 | -0.09 | 1.75 |
| 219 IWN every 60 min + pressure | -0.23 | 0.34 | -0.17 | 1.39 |
| 219 IWN every 90 min | 0.09 | 0.20 | -0.32 | 1.48 |
| 219 IWN every 90 min + pressure | 0.16 | 0.03 | -0.42 | 1.11 |
| 220 IWN no minute exit | 0.04 | 0.21 | -0.36 | 1.94 |
| 221 IWN shock skip 1.5x | 0.34 | 0.11 | -0.56 | 1.95 |
| 221 IWN shock skip 2.5x | 0.16 | 0.19 | -0.51 | 2.25 |
| 221 IWN shock skip 3x | 0.15 | 0.21 | -0.49 | 2.26 |
| 221 IWN hourly + pressure, no minute exit | -0.20 | 0.35 | -0.05 | 1.21 |
| 221 IWN pressure + 3-sigma30 target | -0.12 | -0.11 | -0.86 | 2.04 |
| 221 IWN pressure + skip after a 2% down day | -0.07 | 0.39 | -0.22 | 1.74 |
| 221 IWN pressure + VWAP exit only on heavy volume | -0.18 | 0.26 | -0.33 | 1.81 |
| 221 IWN pressure + 90-minute time stop | -0.16 | -0.03 | -0.69 | 1.96 |
| 219 XLP every 5 min | -1.65 | -1.27 | -3.01 | 4.27 |
| 219 XLP every 5 min + pressure | -1.19 | -1.03 | -2.51 | 3.38 |
| 219 XLP every 10 min | -1.27 | -1.04 | -2.48 | 3.33 |
| 219 XLP every 10 min + pressure | -0.82 | -0.82 | -2.09 | 2.70 |
| 219 XLP every 15 min | -0.83 | -0.89 | -2.19 | 2.85 |
| 219 XLP every 15 min + pressure | -0.63 | -0.68 | -1.83 | 2.36 |
| 219 XLP every 20 min | -0.90 | -0.62 | -1.79 | 2.53 |
| 219 XLP every 20 min + pressure | -0.79 | -0.66 | -1.72 | 2.12 |
| 219 XLP every 45 min | -0.70 | -0.92 | -1.89 | 1.95 |
| 219 XLP every 45 min + pressure | -0.71 | -0.91 | -1.78 | 1.64 |
| 219 XLP every 60 min | -0.72 | -0.38 | -1.23 | 1.72 |
| 219 XLP every 60 min + pressure | -0.67 | -0.59 | -1.37 | 1.39 |
| 219 XLP every 90 min | -0.57 | -0.75 | -1.54 | 1.48 |
| 219 XLP every 90 min + pressure | -0.60 | -0.74 | -1.45 | 1.17 |
| 220 XLP no minute exit | -0.38 | -0.33 | -1.20 | 1.87 |
| 221 XLP shock skip 1.5x | -0.80 | -0.66 | -1.76 | 2.00 |
| 221 XLP shock skip 2.5x | -0.83 | -0.60 | -1.68 | 2.23 |
| 221 XLP shock skip 3x | -0.75 | -0.54 | -1.63 | 2.26 |
| 221 XLP hourly + pressure, no minute exit | -0.02 | -0.73 | -1.34 | 1.19 |
| 221 XLP pressure + 3-sigma30 target | -0.73 | -0.45 | -1.60 | 2.11 |
| 221 XLP pressure + skip after a 2% down day | -0.56 | -0.39 | -1.38 | 1.88 |
| 221 XLP pressure + VWAP exit only on heavy volume | -0.46 | -0.48 | -1.44 | 1.86 |
| 221 XLP pressure + 90-minute time stop | -0.60 | -0.08 | -1.14 | 2.03 |
