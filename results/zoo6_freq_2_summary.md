# Zoo 6, freq_2: 115 tests

Rules fixed before the run (top of research_zoo6.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE GLD (reference) | -0.23 | -0.03 | -0.98 | 2.00 |
| LIVE TLT (reference) | -0.88 | -0.63 | -2.01 | 2.14 |
| LIVE EEM (reference) | -0.90 | -0.35 | -1.13 | 1.90 |
| LIVE EFA (reference) | -0.54 | 0.52 | -0.61 | 1.88 |
| LIVE XBI (reference) | 0.24 | -0.28 | -0.86 | 2.40 |
| 219 GLD every 5 min | -0.86 | 0.35 | -1.28 | 3.78 |
| 219 GLD every 5 min + pressure | -0.67 | 0.37 | -1.08 | 2.99 |
| 219 GLD every 10 min | -0.42 | 0.22 | -1.13 | 2.92 |
| 219 GLD every 10 min + pressure | -0.33 | 0.07 | -1.14 | 2.39 |
| 219 GLD every 15 min | -0.54 | 0.03 | -1.11 | 2.54 |
| 219 GLD every 15 min + pressure | -0.39 | -0.11 | -1.13 | 2.09 |
| 219 GLD every 20 min | -0.40 | 0.38 | -0.74 | 2.26 |
| 219 GLD every 20 min + pressure | -0.35 | 0.23 | -0.75 | 1.87 |
| 219 GLD every 45 min | -0.37 | 0.04 | -0.81 | 1.72 |
| 219 GLD every 45 min + pressure | -0.20 | 0.09 | -0.67 | 1.36 |
| 219 GLD every 60 min | -0.24 | 0.26 | -0.60 | 1.53 |
| 219 GLD every 60 min + pressure | -0.36 | 0.24 | -0.54 | 1.18 |
| 219 GLD every 90 min | -0.40 | 0.03 | -0.73 | 1.31 |
| 219 GLD every 90 min + pressure | -0.14 | -0.26 | -0.94 | 0.98 |
| 220 GLD no minute exit | -0.10 | 0.42 | -0.31 | 1.67 |
| 221 GLD shock skip 1.5x | -0.17 | -0.40 | -1.50 | 1.73 |
| 221 GLD shock skip 2.5x | -0.18 | -0.17 | -1.14 | 1.95 |
| 221 GLD shock skip 3x | -0.24 | -0.16 | -1.12 | 1.98 |
| 221 GLD hourly + pressure, no minute exit | -0.15 | 0.60 | 0.05 | 1.03 |
| 221 GLD pressure + 3-sigma30 target | -0.10 | -0.31 | -1.31 | 1.77 |
| 221 GLD pressure + skip after a 2% down day | -0.17 | -0.44 | -1.34 | 1.62 |
| 221 GLD pressure + VWAP exit only on heavy volume | -0.28 | -0.25 | -1.13 | 1.62 |
| 221 GLD pressure + 90-minute time stop | -0.30 | -0.35 | -1.32 | 1.76 |
| 219 TLT every 5 min | -1.35 | -1.62 | -3.94 | 4.11 |
| 219 TLT every 5 min + pressure | -1.07 | -1.39 | -3.45 | 3.36 |
| 219 TLT every 10 min | -1.04 | -1.08 | -2.94 | 3.12 |
| 219 TLT every 10 min + pressure | -0.81 | -0.92 | -2.58 | 2.62 |
| 219 TLT every 15 min | -0.93 | -1.06 | -2.74 | 2.70 |
| 219 TLT every 15 min + pressure | -0.74 | -1.03 | -2.49 | 2.30 |
| 219 TLT every 20 min | -0.98 | -0.81 | -2.31 | 2.41 |
| 219 TLT every 20 min + pressure | -0.73 | -0.93 | -2.29 | 2.06 |
| 219 TLT every 45 min | -0.70 | -0.67 | -1.94 | 1.81 |
| 219 TLT every 45 min + pressure | -0.50 | -0.82 | -2.02 | 1.53 |
| 219 TLT every 60 min | -0.58 | -0.29 | -1.48 | 1.61 |
| 219 TLT every 60 min + pressure | -0.53 | -0.25 | -1.32 | 1.32 |
| 219 TLT every 90 min | -0.67 | -0.48 | -1.59 | 1.37 |
| 219 TLT every 90 min + pressure | -0.42 | -0.67 | -1.70 | 1.07 |
| 220 TLT no minute exit | -0.38 | -0.71 | -1.80 | 1.79 |
| 221 TLT shock skip 1.5x | -0.86 | -0.42 | -1.72 | 1.85 |
| 221 TLT shock skip 2.5x | -0.90 | -0.64 | -2.01 | 2.11 |
| 221 TLT shock skip 3x | -0.89 | -0.61 | -1.99 | 2.12 |
| 221 TLT hourly + pressure, no minute exit | -0.05 | -0.46 | -1.24 | 1.15 |
| 221 TLT pressure + 3-sigma30 target | -0.48 | -0.36 | -1.76 | 1.94 |
| 221 TLT pressure + skip after a 2% down day | -0.73 | -0.32 | -1.59 | 1.80 |
| 221 TLT pressure + VWAP exit only on heavy volume | -0.63 | -0.46 | -1.71 | 1.80 |
| 221 TLT pressure + 90-minute time stop | -0.73 | -0.42 | -1.77 | 1.91 |
| 219 EEM every 5 min | -1.81 | -0.56 | -1.79 | 3.60 |
| 219 EEM every 5 min + pressure | -1.46 | -0.49 | -1.55 | 2.94 |
| 219 EEM every 10 min | -1.33 | -0.34 | -1.34 | 2.76 |
| 219 EEM every 10 min + pressure | -1.18 | -0.26 | -1.13 | 2.30 |
| 219 EEM every 15 min | -1.25 | -0.40 | -1.33 | 2.41 |
| 219 EEM every 15 min + pressure | -0.98 | -0.29 | -1.11 | 2.03 |
| 219 EEM every 20 min | -0.89 | 0.13 | -0.72 | 2.12 |
| 219 EEM every 20 min + pressure | -0.74 | 0.29 | -0.45 | 1.80 |
| 219 EEM every 45 min | -0.91 | -0.64 | -1.50 | 1.62 |
| 219 EEM every 45 min + pressure | -0.73 | -0.12 | -0.89 | 1.34 |
| 219 EEM every 60 min | -0.79 | 0.08 | -0.61 | 1.47 |
| 219 EEM every 60 min + pressure | -0.62 | 0.22 | -0.36 | 1.19 |
| 219 EEM every 90 min | -0.85 | -0.50 | -1.28 | 1.26 |
| 219 EEM every 90 min + pressure | -0.63 | 0.43 | -0.21 | 0.98 |
| 220 EEM no minute exit | -0.77 | -0.22 | -0.86 | 1.64 |
| 221 EEM shock skip 1.5x | -0.73 | -1.06 | -1.91 | 1.61 |
| 221 EEM shock skip 2.5x | -0.88 | -0.43 | -1.21 | 1.85 |
| 221 EEM shock skip 3x | -0.95 | -0.40 | -1.19 | 1.88 |
| 221 EEM hourly + pressure, no minute exit | -0.44 | 0.69 | 0.23 | 1.05 |
| 221 EEM pressure + 3-sigma30 target | -0.71 | -0.47 | -1.36 | 1.69 |
| 221 EEM pressure + skip after a 2% down day | -0.62 | 0.03 | -0.65 | 1.51 |
| 221 EEM pressure + VWAP exit only on heavy volume | -0.60 | -0.11 | -0.79 | 1.58 |
| 221 EEM pressure + 90-minute time stop | -0.85 | -0.20 | -0.94 | 1.71 |
| 219 EFA every 5 min | -1.42 | 0.04 | -1.82 | 3.61 |
| 219 EFA every 5 min + pressure | -1.13 | 0.09 | -1.47 | 2.92 |
| 219 EFA every 10 min | -0.83 | 0.10 | -1.37 | 2.77 |
| 219 EFA every 10 min + pressure | -0.50 | 0.25 | -1.04 | 2.27 |
| 219 EFA every 15 min | -0.69 | 0.18 | -1.18 | 2.38 |
| 219 EFA every 15 min + pressure | -0.45 | 0.34 | -0.85 | 1.98 |
| 219 EFA every 20 min | -0.60 | 0.20 | -0.98 | 2.10 |
| 219 EFA every 20 min + pressure | -0.38 | 0.34 | -0.68 | 1.74 |
| 219 EFA every 45 min | -0.47 | 0.14 | -0.90 | 1.61 |
| 219 EFA every 45 min + pressure | -0.35 | -0.00 | -0.97 | 1.33 |
| 219 EFA every 60 min | -0.50 | 0.68 | -0.30 | 1.43 |
| 219 EFA every 60 min + pressure | -0.64 | 0.94 | 0.08 | 1.14 |
| 219 EFA every 90 min | -0.67 | 0.38 | -0.54 | 1.23 |
| 219 EFA every 90 min + pressure | -0.78 | 0.67 | -0.12 | 0.93 |
| 220 EFA no minute exit | -0.11 | 0.29 | -0.63 | 1.61 |
| 221 EFA shock skip 1.5x | -0.60 | 0.31 | -0.82 | 1.54 |
| 221 EFA shock skip 2.5x | -0.42 | 0.45 | -0.70 | 1.82 |
| 221 EFA shock skip 3x | -0.46 | 0.51 | -0.64 | 1.85 |
| 221 EFA hourly + pressure, no minute exit | -0.23 | 1.01 | 0.38 | 1.00 |
| 221 EFA pressure + 3-sigma30 target | -0.26 | 0.87 | -0.18 | 1.66 |
| 221 EFA pressure + skip after a 2% down day | -0.35 | 0.67 | -0.36 | 1.52 |
| 221 EFA pressure + VWAP exit only on heavy volume | -0.27 | 0.76 | -0.22 | 1.54 |
| 221 EFA pressure + 90-minute time stop | -0.39 | 0.68 | -0.38 | 1.65 |
| 219 XBI every 5 min | -0.22 | -0.71 | -1.67 | 4.50 |
| 219 XBI every 5 min + pressure | -0.10 | -0.65 | -1.52 | 3.74 |
| 219 XBI every 10 min | 0.05 | -0.53 | -1.32 | 3.49 |
| 219 XBI every 10 min + pressure | 0.12 | -0.35 | -1.07 | 2.98 |
| 219 XBI every 15 min | 0.30 | -0.23 | -0.94 | 3.01 |
| 219 XBI every 15 min + pressure | 0.35 | -0.23 | -0.87 | 2.58 |
| 219 XBI every 20 min | -0.08 | -0.43 | -1.08 | 2.70 |
| 219 XBI every 20 min + pressure | 0.00 | -0.58 | -1.17 | 2.36 |
| 219 XBI every 45 min | 0.22 | -0.16 | -0.69 | 2.10 |
| 219 XBI every 45 min + pressure | 0.20 | -0.38 | -0.87 | 1.81 |
| 219 XBI every 60 min | 0.19 | -0.05 | -0.55 | 1.86 |
| 219 XBI every 60 min + pressure | 0.08 | 0.02 | -0.43 | 1.59 |
| 219 XBI every 90 min | 0.18 | -0.19 | -0.65 | 1.59 |
| 219 XBI every 90 min + pressure | 0.12 | -0.25 | -0.70 | 1.30 |
| 220 XBI no minute exit | 0.37 | 0.09 | -0.34 | 1.97 |
| 221 XBI shock skip 1.5x | 0.43 | -0.36 | -0.92 | 2.16 |
| 221 XBI shock skip 2.5x | 0.30 | -0.33 | -0.91 | 2.39 |
| 221 XBI shock skip 3x | 0.26 | -0.29 | -0.88 | 2.40 |
| 221 XBI hourly + pressure, no minute exit | 0.35 | 0.30 | -0.02 | 1.35 |
| 221 XBI pressure + 3-sigma30 target | 0.33 | -0.79 | -1.42 | 2.30 |
| 221 XBI pressure + skip after a 2% down day | 0.53 | -0.48 | -1.00 | 1.80 |
| 221 XBI pressure + VWAP exit only on heavy volume | 0.34 | -0.39 | -0.90 | 2.06 |
| 221 XBI pressure + 90-minute time stop | 0.28 | -0.59 | -1.17 | 2.23 |
