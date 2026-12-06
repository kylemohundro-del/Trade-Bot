# Study 133: Size up when the last decision agreed

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| LIVE-Q (baseline) | 1.70 | 1.46 | 0.84 | 1.77 |
| 1.5x when the last decision agreed | 1.63 | 1.43 | 0.79 | 1.77 |
