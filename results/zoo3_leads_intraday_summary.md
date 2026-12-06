# Zoo 3, leads_intraday: 23 tests

Rules fixed before the run (top of research_zoo3.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE-Q (baseline) | 1.70 | 1.46 | 0.84 | 1.77 |
| LIVE SPY (baseline) | 1.42 | 0.81 | -0.20 | 2.06 |
| LIVE XLK (baseline) | 0.99 | 0.97 | 0.39 | 1.96 |
| LIVE SMH (baseline) | 1.12 | 0.72 | 0.31 | 2.00 |
| LIVE TSLA (baseline) | 1.70 | 1.24 | 0.43 | 1.98 |
| 187 VWAP band TSLA 0.5 sigma30 | 1.55 | 1.22 | -0.16 | 5.98 |
| 187 VWAP band TSLA 0.75 sigma30 | 1.70 | 1.23 | 0.17 | 4.28 |
| 187 VWAP band TSLA 1.25 sigma30 | 1.56 | 1.01 | 0.32 | 2.47 |
| 187 VWAP band TSLA 1.5 sigma30 | 1.22 | 1.30 | 0.74 | 1.93 |
| 187 VWAP band TSLA, entries to 12:00 | 1.47 | 0.97 | 0.29 | 2.20 |
| 187 VWAP band TSLA, exit halfway to VWAP | 1.33 | 1.20 | -0.09 | 4.56 |
| 188 shock 1.5x | 1.88 | 1.74 | 1.12 | 1.45 |
| 188 shock 2.5x | 1.81 | 1.41 | 0.74 | 1.71 |
| 188 shock 3x | 1.79 | 1.47 | 0.85 | 1.74 |
| 188 shock 2x, skip two days | 1.86 | 1.37 | 0.73 | 1.56 |
| 188 shock 2x, down shocks only | 1.80 | 1.60 | 0.93 | 1.68 |
| 188 shock 2x, up shocks only | 1.74 | 1.47 | 0.85 | 1.73 |
| 189 volatility breakout QQQ k=0.3 | 0.83 | 1.36 | 1.00 | 1.86 |
| 189 volatility breakout QQQ k=0.4 | 1.15 | 1.25 | 0.89 | 1.64 |
| 189 volatility breakout QQQ k=0.6 | 0.89 | 2.26 | 1.91 | 1.19 |
| 189 volatility breakout QQQ k=0.7 | 0.79 | 2.01 | 1.68 | 1.00 |
| 189 volatility breakout QQQ, VWAP exit | 1.34 | 1.69 | 1.21 | 1.42 |
| 189 volatility breakout QQQ, entries to 12:00 | 0.94 | 2.11 | 1.80 | 1.11 |
| 188 shock 2x on the SPY seat | 1.47 | 0.96 | -0.03 | 1.88 |
| 188 shock 2x on the XLK seat | 1.12 | 1.26 | 0.64 | 1.82 |
| 188 shock 2x on the SMH seat | 1.18 | 0.83 | 0.40 | 1.89 |
| 188 shock 2x on the TSLA seat | 1.82 | 1.21 | 0.42 | 1.89 |
| 190 overnight QQQ, sold at 10:00 | 1.21 | 1.29 | 0.93 | 2.00 |
