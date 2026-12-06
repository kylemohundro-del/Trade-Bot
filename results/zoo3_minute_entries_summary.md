# Zoo 3, minute_entries: 26 tests

Rules fixed before the run (top of research_zoo3.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE-Q (baseline) | 1.70 | 1.46 | 0.84 | 1.77 |
| 201 skip the 10:00 decision | 1.56 | 1.36 | 0.80 | 1.54 |
| 201 skip 15:30 | 1.65 | 1.44 | 0.84 | 1.68 |
| 201 skip 15:00 and 15:30 | 1.53 | 1.50 | 0.92 | 1.60 |
| 201 beyond the first 30 minutes' range | 1.48 | 1.31 | 0.77 | 1.41 |
| 201 SPY past its band too | 1.60 | 1.22 | 0.72 | 1.20 |
| 201 SPY on the same side of VWAP | 1.57 | 1.53 | 0.94 | 1.68 |
| 201 last 10 minutes agree | 1.44 | 1.52 | 0.95 | 1.53 |
| 201 strong last 5-min bar | 1.15 | 1.31 | 0.78 | 1.23 |
| 201 decision-minute volume above normal | 1.23 | 1.44 | 0.96 | 1.13 |
| 201 day not exhausted | 1.56 | 1.51 | 0.88 | 1.40 |
| 201 within a sigma30 of the band | 1.18 | 1.33 | 0.80 | 1.36 |
| 201 past the band 3 minutes | 1.78 | 1.23 | 0.58 | 1.62 |
| 201 pressure 0.6 | 1.50 | 0.73 | 0.25 | 0.90 |
| 201 pressure 45 minutes | 1.79 | 1.37 | 0.74 | 1.74 |
| 201 pressure equal-weighted | 1.70 | 1.33 | 0.64 | 1.79 |
| 201 pressure from SMH | 1.47 | 1.50 | 0.83 | 1.69 |
| 201 longs only | 1.85 | 0.80 | 0.24 | 0.92 |
| 201 shorts only | 0.68 | 1.22 | 0.85 | 0.85 |
| 201 with the 10:00 side | 1.13 | 1.11 | 0.65 | 0.85 |
| 201 30-min range above normal | 1.54 | 1.35 | 0.87 | 1.29 |
| 201 up-volume 0.55 too | 1.72 | 1.36 | 0.80 | 1.52 |
| 201 5-min EMA 9/21 agrees | 1.60 | 1.39 | 0.80 | 1.69 |
| 201 no VWAP cross in 15 minutes | 1.63 | 1.32 | 0.70 | 1.59 |
| 201 beyond the prior close | 1.70 | 1.46 | 0.84 | 1.77 |
| 201 QQQ beating SPY | 1.62 | 1.61 | 1.01 | 1.63 |
| 201 re-entry needs pressure 0.6 | 1.55 | 1.27 | 0.68 | 1.54 |
