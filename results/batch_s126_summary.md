# Study 126: Morning reversal

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| LIVE-Q (baseline) | 1.70 | 1.46 | 0.84 | 1.77 |
| LIVE without pressure (reference) | 1.68 | 1.39 | 0.71 | 1.96 |
| fade 2 x 30-min move at 10:00 | -1.15 | 0.63 | 0.23 | 0.27 |
