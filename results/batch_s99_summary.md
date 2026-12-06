# Study 99: Fill delay, LIVE-Q (realism, no trials)

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| LIVE-Q (baseline) | 1.70 | 1.46 | 0.84 | 1.77 |
| fills 1 minute late | 1.66 | 1.21 | 0.57 | 1.77 |
| fills 2 minutes late | 1.63 | 1.08 | 0.44 | 1.77 |
| fills 5 minutes late | 1.55 | 1.14 | 0.48 | 1.77 |
