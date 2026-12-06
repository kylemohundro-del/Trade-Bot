# Zoo 6, freq_8: 115 tests

Rules fixed before the run (top of research_zoo6.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE IGV (reference) | 0.74 | 0.63 | 0.06 | 2.08 |
| LIVE XOP (reference) | -0.57 | 0.17 | -0.33 | 2.15 |
| LIVE OIH (reference) | -0.62 | 0.65 | 0.21 | 2.22 |
| LIVE GDXJ (reference) | 0.80 | 0.62 | 0.24 | 2.07 |
| LIVE XME (reference) | -0.59 | -0.67 | -1.19 | 2.28 |
| 219 IGV every 5 min | 0.67 | 0.33 | -0.61 | 3.80 |
| 219 IGV every 5 min + pressure | 0.83 | 0.49 | -0.30 | 2.87 |
| 219 IGV every 10 min | 0.72 | 0.44 | -0.31 | 3.00 |
| 219 IGV every 10 min + pressure | 0.92 | 0.64 | -0.01 | 2.33 |
| 219 IGV every 15 min | 0.68 | 0.74 | 0.08 | 2.58 |
| 219 IGV every 15 min + pressure | 0.86 | 0.78 | 0.21 | 2.04 |
| 219 IGV every 20 min | 0.66 | 0.61 | 0.01 | 2.32 |
| 219 IGV every 20 min + pressure | 0.68 | 0.62 | 0.10 | 1.87 |
| 219 IGV every 45 min | 0.57 | 0.70 | 0.16 | 1.81 |
| 219 IGV every 45 min + pressure | 0.09 | 0.58 | 0.11 | 1.44 |
| 219 IGV every 60 min | 0.58 | 0.14 | -0.35 | 1.61 |
| 219 IGV every 60 min + pressure | 0.39 | 0.16 | -0.27 | 1.24 |
| 219 IGV every 90 min | 0.40 | 0.29 | -0.18 | 1.37 |
| 219 IGV every 90 min + pressure | 0.15 | 0.49 | 0.11 | 1.01 |
| 220 IGV no minute exit | 0.77 | 0.42 | 0.00 | 1.72 |
| 221 IGV shock skip 1.5x | 1.00 | 0.64 | 0.11 | 1.75 |
| 221 IGV shock skip 2.5x | 0.86 | 0.72 | 0.16 | 2.03 |
| 221 IGV shock skip 3x | 0.84 | 0.64 | 0.07 | 2.06 |
| 221 IGV hourly + pressure, no minute exit | 0.57 | -0.01 | -0.34 | 1.07 |
| 221 IGV pressure + 3-sigma30 target | 0.71 | 0.63 | 0.06 | 1.83 |
| 221 IGV pressure + skip after a 2% down day | 0.87 | 1.09 | 0.61 | 1.48 |
| 221 IGV pressure + VWAP exit only on heavy volume | 0.69 | 0.53 | 0.05 | 1.64 |
| 221 IGV pressure + 90-minute time stop | 0.71 | 0.56 | 0.03 | 1.77 |
| 219 XOP every 5 min | -1.05 | 0.16 | -0.64 | 4.02 |
| 219 XOP every 5 min + pressure | -1.07 | 0.21 | -0.48 | 3.27 |
| 219 XOP every 10 min | -0.74 | 0.02 | -0.65 | 3.11 |
| 219 XOP every 10 min + pressure | -0.81 | 0.17 | -0.42 | 2.62 |
| 219 XOP every 15 min | -0.47 | 0.16 | -0.42 | 2.66 |
| 219 XOP every 15 min + pressure | -0.55 | 0.08 | -0.44 | 2.30 |
| 219 XOP every 20 min | -0.61 | 0.26 | -0.28 | 2.41 |
| 219 XOP every 20 min + pressure | -0.66 | -0.06 | -0.55 | 2.08 |
| 219 XOP every 45 min | -0.29 | 0.21 | -0.25 | 1.86 |
| 219 XOP every 45 min + pressure | -0.27 | 0.18 | -0.25 | 1.59 |
| 219 XOP every 60 min | -0.65 | 0.23 | -0.21 | 1.69 |
| 219 XOP every 60 min + pressure | -0.49 | -0.03 | -0.42 | 1.42 |
| 219 XOP every 90 min | -0.17 | 0.14 | -0.23 | 1.41 |
| 219 XOP every 90 min + pressure | -0.18 | 0.10 | -0.23 | 1.16 |
| 220 XOP no minute exit | -0.27 | 0.34 | -0.05 | 1.77 |
| 221 XOP shock skip 1.5x | -0.22 | 0.07 | -0.41 | 1.91 |
| 221 XOP shock skip 2.5x | -0.56 | 0.07 | -0.44 | 2.13 |
| 221 XOP shock skip 3x | -0.58 | 0.21 | -0.30 | 2.14 |
| 221 XOP hourly + pressure, no minute exit | -0.33 | 0.03 | -0.26 | 1.20 |
| 221 XOP pressure + 3-sigma30 target | -0.55 | 0.15 | -0.40 | 2.04 |
| 221 XOP pressure + skip after a 2% down day | -0.52 | 0.09 | -0.35 | 1.60 |
| 221 XOP pressure + VWAP exit only on heavy volume | -0.50 | 0.28 | -0.16 | 1.83 |
| 221 XOP pressure + 90-minute time stop | -0.56 | 0.34 | -0.14 | 1.99 |
| 219 OIH every 5 min | -1.17 | 0.71 | 0.01 | 4.08 |
| 219 OIH every 5 min + pressure | -0.94 | 1.04 | 0.46 | 3.14 |
| 219 OIH every 10 min | -0.70 | 0.84 | 0.25 | 3.17 |
| 219 OIH every 10 min + pressure | -0.65 | 0.97 | 0.47 | 2.53 |
| 219 OIH every 15 min | -0.50 | 0.90 | 0.39 | 2.76 |
| 219 OIH every 15 min + pressure | -0.38 | 1.00 | 0.56 | 2.24 |
| 219 OIH every 20 min | -0.53 | 0.89 | 0.42 | 2.48 |
| 219 OIH every 20 min + pressure | -0.52 | 0.92 | 0.49 | 2.02 |
| 219 OIH every 45 min | -0.36 | 0.60 | 0.21 | 1.91 |
| 219 OIH every 45 min + pressure | -0.35 | 0.67 | 0.33 | 1.53 |
| 219 OIH every 60 min | -0.53 | 0.28 | -0.09 | 1.73 |
| 219 OIH every 60 min + pressure | -0.72 | 0.36 | 0.03 | 1.36 |
| 219 OIH every 90 min | -0.32 | 0.58 | 0.25 | 1.46 |
| 219 OIH every 90 min + pressure | -0.34 | 0.64 | 0.35 | 1.13 |
| 220 OIH no minute exit | -0.25 | 0.81 | 0.47 | 1.79 |
| 221 OIH shock skip 1.5x | -0.54 | 0.70 | 0.28 | 1.95 |
| 221 OIH shock skip 2.5x | -0.59 | 0.51 | 0.07 | 2.19 |
| 221 OIH shock skip 3x | -0.62 | 0.70 | 0.27 | 2.21 |
| 221 OIH hourly + pressure, no minute exit | -0.50 | 0.57 | 0.32 | 1.15 |
| 221 OIH pressure + 3-sigma30 target | -0.50 | 0.52 | 0.07 | 1.98 |
| 221 OIH pressure + skip after a 2% down day | -0.39 | 0.63 | 0.27 | 1.52 |
| 221 OIH pressure + VWAP exit only on heavy volume | -0.45 | 0.76 | 0.39 | 1.77 |
| 221 OIH pressure + 90-minute time stop | -0.57 | 0.63 | 0.21 | 1.92 |
| 219 GDXJ every 5 min | 0.45 | 0.62 | -0.01 | 3.85 |
| 219 GDXJ every 5 min + pressure | 0.50 | 0.51 | -0.03 | 3.14 |
| 219 GDXJ every 10 min | 0.64 | 0.84 | 0.33 | 2.98 |
| 219 GDXJ every 10 min + pressure | 0.53 | 0.47 | 0.03 | 2.51 |
| 219 GDXJ every 15 min | 0.72 | 0.89 | 0.42 | 2.60 |
| 219 GDXJ every 15 min + pressure | 0.64 | 0.60 | 0.19 | 2.22 |
| 219 GDXJ every 20 min | 0.79 | 0.54 | 0.11 | 2.34 |
| 219 GDXJ every 20 min + pressure | 0.68 | 0.28 | -0.09 | 2.01 |
| 219 GDXJ every 45 min | 0.65 | 0.35 | 0.00 | 1.82 |
| 219 GDXJ every 45 min + pressure | 0.69 | 0.39 | 0.09 | 1.54 |
| 219 GDXJ every 60 min | 0.87 | 0.18 | -0.14 | 1.61 |
| 219 GDXJ every 60 min + pressure | 0.69 | 0.38 | 0.09 | 1.35 |
| 219 GDXJ every 90 min | 0.55 | 0.40 | 0.12 | 1.39 |
| 219 GDXJ every 90 min + pressure | 0.76 | 0.35 | 0.11 | 1.13 |
| 220 GDXJ no minute exit | 1.08 | 0.90 | 0.61 | 1.72 |
| 221 GDXJ shock skip 1.5x | 0.67 | 0.43 | 0.05 | 1.83 |
| 221 GDXJ shock skip 2.5x | 0.81 | 0.49 | 0.10 | 2.04 |
| 221 GDXJ shock skip 3x | 0.79 | 0.62 | 0.24 | 2.06 |
| 221 GDXJ hourly + pressure, no minute exit | 1.13 | 0.47 | 0.26 | 1.16 |
| 221 GDXJ pressure + 3-sigma30 target | 0.77 | 0.37 | -0.01 | 1.97 |
| 221 GDXJ pressure + skip after a 2% down day | 0.67 | 0.55 | 0.24 | 1.50 |
| 221 GDXJ pressure + VWAP exit only on heavy volume | 0.82 | 0.40 | 0.07 | 1.77 |
| 221 GDXJ pressure + 90-minute time stop | 0.74 | 0.44 | 0.06 | 1.91 |
| 219 XME every 5 min | -1.45 | -0.84 | -1.63 | 4.24 |
| 219 XME every 5 min + pressure | -1.16 | -0.57 | -1.26 | 3.42 |
| 219 XME every 10 min | -1.18 | -0.62 | -1.26 | 3.30 |
| 219 XME every 10 min + pressure | -1.07 | -0.34 | -0.92 | 2.74 |
| 219 XME every 15 min | -0.83 | -0.70 | -1.28 | 2.86 |
| 219 XME every 15 min + pressure | -0.69 | -0.55 | -1.08 | 2.39 |
| 219 XME every 20 min | -0.83 | -0.32 | -0.83 | 2.56 |
| 219 XME every 20 min + pressure | -0.68 | -0.10 | -0.56 | 2.15 |
| 219 XME every 45 min | -0.74 | -0.49 | -0.94 | 1.96 |
| 219 XME every 45 min + pressure | -0.75 | -0.45 | -0.84 | 1.62 |
| 219 XME every 60 min | -0.38 | -0.56 | -0.99 | 1.75 |
| 219 XME every 60 min + pressure | -0.08 | -0.22 | -0.61 | 1.42 |
| 219 XME every 90 min | -0.36 | -0.75 | -1.13 | 1.48 |
| 219 XME every 90 min + pressure | -0.44 | -0.70 | -1.04 | 1.18 |
| 220 XME no minute exit | -0.57 | -0.76 | -1.17 | 1.90 |
| 221 XME shock skip 1.5x | -0.33 | -0.39 | -0.89 | 2.03 |
| 221 XME shock skip 2.5x | -0.58 | -0.48 | -1.00 | 2.27 |
| 221 XME shock skip 3x | -0.59 | -0.53 | -1.06 | 2.28 |
| 221 XME hourly + pressure, no minute exit | -0.36 | -0.18 | -0.47 | 1.23 |
| 221 XME pressure + 3-sigma30 target | -0.58 | -0.55 | -1.07 | 2.10 |
| 221 XME pressure + skip after a 2% down day | -0.35 | -0.26 | -0.70 | 1.68 |
| 221 XME pressure + VWAP exit only on heavy volume | -0.41 | -0.48 | -0.92 | 1.85 |
| 221 XME pressure + 90-minute time stop | -0.51 | -0.43 | -0.92 | 2.02 |
