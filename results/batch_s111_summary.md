# Study 111: TQQQ / SQQQ with LIVE-Q's signal

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7. Here: TQQQ / SQQQ, a third of the QQQ exposure, $0.0045 + 1 bp; harsh 3 bp.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| baseline: LIVE without pressure | 0.61 | 1.03 | 0.56 | 2.37 |
| LIVE-Q signal | 0.71 | 1.14 | 0.70 | 2.21 |
