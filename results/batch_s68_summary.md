# Study 68: Choppiness filter (VWAP crosses per hour)

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| LIVE (baseline) | 1.68 | 1.39 | 0.71 | 1.96 |
| A: skip entries above 4 an hour | 1.69 | 1.01 | 0.29 | 1.58 |
| B: skip entries above 8 an hour | 1.66 | 1.31 | 0.60 | 1.89 |
