# Study 62: Minute VWAP exit kept on from 15:31 to 15:54

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| QQQ: LIVE (baseline) | 1.68 | 1.39 | 0.71 | 1.96 |
| QQQ: extended to 15:54 | 1.67 | 1.27 | 0.59 | 1.96 |
| SPY: LIVE (baseline) | 1.42 | 0.81 | -0.20 | 2.06 |
| SPY: extended to 15:54 | 1.42 | 0.81 | -0.21 | 2.06 |
| XLK: LIVE (baseline) | 0.99 | 0.97 | 0.39 | 1.96 |
| XLK: extended to 15:54 | 0.93 | 0.94 | 0.37 | 1.96 |
| SMH: LIVE (baseline) | 1.12 | 0.72 | 0.31 | 2.00 |
| SMH: extended to 15:54 | 1.12 | 0.71 | 0.31 | 2.00 |
| TSLA: LIVE (baseline) | 1.70 | 1.24 | 0.43 | 1.98 |
| TSLA: extended to 15:54 | 1.71 | 1.31 | 0.49 | 1.98 |
