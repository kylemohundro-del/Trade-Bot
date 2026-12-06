# Study 67: Add 50% to winners

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| LIVE (baseline) | 1.68 | 1.39 | 0.71 | 1.96 |
| A: add at +1 x 30-min move | 1.55 | 1.28 | 0.70 | 2.30 |
| B: add at +2 x 30-min move | 1.47 | 1.27 | 0.69 | 2.14 |
