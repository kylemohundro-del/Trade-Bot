# Study 76: Late-day VWAP reversion

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| LIVE (baseline) | 1.42 | 0.81 | -0.20 | 2.06 |
| A: beyond 2 x 30-min move | -0.50 | -0.43 | -0.90 | 0.83 |
| B: beyond 3 x 30-min move | -0.73 | -0.53 | -0.77 | 0.33 |
