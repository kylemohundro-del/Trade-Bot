# Study 100: Cost stress, LIVE-Q (realism, no trials)

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| LIVE-Q (baseline) | 1.70 | 1.46 | 0.84 | 1.77 |
| +1 bp per side | 0.97 | 0.84 | 0.84 | 1.77 |
| +2 bp per side | 0.26 | 0.22 | 0.22 | 1.77 |
| +3 bp per side | -0.44 | -0.39 | -0.39 | 1.77 |
