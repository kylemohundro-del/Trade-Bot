# Study 82: Buying-pressure filter on data the bot can see (window ends 16 minutes before)

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| QQQ: LIVE (baseline) | 1.68 | 1.39 | 0.71 | 1.96 |
| QQQ: close location, 16-minute lag | 1.72 | 1.20 | 0.54 | 1.67 |
| SPY: LIVE (baseline) | 1.42 | 0.81 | -0.20 | 2.06 |
| SPY: close location, 16-minute lag | 1.50 | 0.77 | -0.17 | 1.73 |
| XLK: LIVE (baseline) | 0.99 | 0.97 | 0.39 | 1.96 |
| XLK: close location, 16-minute lag | 1.04 | 1.20 | 0.64 | 1.63 |
| SMH: LIVE (baseline) | 1.12 | 0.72 | 0.31 | 2.00 |
| SMH: close location, 16-minute lag | 1.07 | 0.50 | 0.12 | 1.67 |
| TSLA: LIVE (baseline) | 1.70 | 1.24 | 0.43 | 1.98 |
| TSLA: close location, 16-minute lag | 1.70 | 1.26 | 0.51 | 1.71 |
