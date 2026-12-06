# Study 77: Gap fade

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| QQQ: LIVE (baseline) | 1.68 | 1.39 | 0.71 | 1.96 |
| QQQ: fade gaps over 1 daily std | 0.05 | -0.36 | -0.50 | 0.23 |
| SPY: LIVE (baseline) | 1.42 | 0.81 | -0.20 | 2.06 |
| SPY: fade gaps over 1 daily std | -0.33 | -0.47 | -0.63 | 0.24 |
