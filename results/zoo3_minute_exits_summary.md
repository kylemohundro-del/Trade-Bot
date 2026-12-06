# Zoo 3, minute_exits: 26 tests

Rules fixed before the run (top of research_zoo3.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE-Q (baseline) | 1.70 | 1.46 | 0.84 | 1.77 |
| 200 trailing 1 sigma30 | 1.73 | 1.39 | 0.22 | 2.37 |
| 200 trailing 1.5 sigma30 | 1.62 | 1.46 | 0.60 | 2.03 |
| 200 trailing 2 sigma30 | 1.76 | 1.38 | 0.62 | 1.91 |
| 200 time stop 60 min | 1.78 | 1.35 | 0.64 | 1.92 |
| 200 time stop 90 min | 1.68 | 1.47 | 0.81 | 1.85 |
| 200 target 2 sigma30 | 1.83 | 1.53 | 0.64 | 2.20 |
| 200 target 3 sigma30 | 1.86 | 1.66 | 0.90 | 1.97 |
| 200 break-even after +1 sigma30 | 1.62 | 1.49 | 0.83 | 1.85 |
| 200 out halfway from band to VWAP | 1.69 | 1.41 | 0.76 | 1.83 |
| 200 VWAP exit only on heavy volume | 1.75 | 1.50 | 0.89 | 1.74 |
| 200 out after 3 lower 5-min highs | 1.50 | 0.93 | -0.20 | 2.70 |
| 200 out on a 15-min move against | 1.69 | 1.34 | 0.18 | 2.42 |
| 200 flat at 15:00 | 1.33 | 1.39 | 0.74 | 1.60 |
| 200 flat at 14:00 | 1.39 | 1.47 | 0.83 | 1.42 |
| 200 no entries after 14:30 | 1.53 | 1.50 | 0.92 | 1.60 |
| 200 out when SPY crosses its VWAP | 1.49 | 1.76 | 1.04 | 2.06 |
| 200 out on a weak 5-min close location | 0.02 | 1.21 | -2.42 | 4.54 |
| 200 EMA20 in place of VWAP | 0.18 | 0.60 | -2.21 | 4.28 |
| 200 30-min low/high in place of VWAP | 1.26 | 0.95 | -0.07 | 2.55 |
| 200 trailing 1.5 sigma30 in place of VWAP | 1.58 | 1.38 | 0.60 | 1.93 |
| 200 VWAP buffer 0.05 sigma30 | 1.69 | 1.45 | 0.83 | 1.75 |
| 200 chandelier 3 ATR | 1.08 | 0.88 | -0.67 | 3.26 |
| 200 out on minute RSI 50 | 0.54 | 0.89 | -1.58 | 4.03 |
| 200 out on 5-min MACD cross | 1.15 | 1.38 | -0.27 | 3.43 |
| 200 out when SMH crosses its VWAP | 1.57 | 1.25 | 0.47 | 2.15 |
| 200 out back inside the band edge | 1.61 | 1.26 | 0.48 | 2.10 |
