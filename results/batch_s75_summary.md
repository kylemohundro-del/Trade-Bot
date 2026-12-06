# Study 75: Opening range breakout (Zarattini and Aziz 2023)

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| LIVE (baseline) | 1.68 | 1.39 | 0.71 | 1.96 |
| 5-minute range | 0.73 | 0.95 | 0.38 | 1.99 |
| 15-minute range | 0.45 | 0.99 | 0.49 | 1.99 |
| 30-minute range | 0.67 | 1.17 | 0.67 | 1.99 |
