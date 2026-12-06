# Study 63: VWAP exit with a buffer

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| LIVE (baseline) | 1.68 | 1.39 | 0.71 | 1.96 |
| A: buffer 0.10 x 30-min move | 1.65 | 1.45 | 0.80 | 1.88 |
| B: buffer 0.25 x 30-min move | 1.62 | 1.50 | 0.89 | 1.80 |
