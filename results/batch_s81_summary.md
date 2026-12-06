# Study 81: Buying-pressure filter on the other shares seats

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| SPY: LIVE (baseline) | 1.42 | 0.81 | -0.20 | 2.06 |
| SPY: close location agrees | 1.41 | 1.04 | 0.13 | 1.83 |
| XLK: LIVE (baseline) | 0.99 | 0.97 | 0.39 | 1.96 |
| XLK: close location agrees | 1.15 | 1.04 | 0.52 | 1.71 |
| SMH: LIVE (baseline) | 1.12 | 0.72 | 0.31 | 2.00 |
| SMH: close location agrees | 1.04 | 0.81 | 0.43 | 1.76 |
| TSLA: LIVE (baseline) | 1.70 | 1.24 | 0.43 | 1.98 |
| TSLA: close location agrees | 1.62 | 1.46 | 0.70 | 1.81 |
