# Study 79: QQQ hourly + minute VWAP exit through TQQQ / SQQQ

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7. Here: TQQQ / SQQQ, a third of the QQQ exposure capped at the account, $0.0045 + 1 bp; harsh 3 bp.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| baseline: hourly, no minute exit (Study 47) | 0.89 | 1.30 | 1.00 | 1.74 |
| hourly + minute VWAP exit | 0.75 | 1.19 | 0.80 | 1.96 |
