# Study 74: Market intraday momentum (Gao et al. 2018)

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| SPY: LIVE (baseline) | 1.42 | 0.81 | -0.20 | 2.06 |
| SPY: A: first half hour | -0.90 | 0.49 | -1.44 | 2.00 |
| SPY: B: first and 12th half hour agree | -0.63 | 0.45 | -1.03 | 1.02 |
| QQQ: LIVE (baseline) | 1.68 | 1.39 | 0.71 | 1.96 |
| QQQ: A: first half hour | -0.56 | 0.29 | -1.29 | 2.00 |
| QQQ: B: first and 12th half hour agree | -0.38 | 0.05 | -1.18 | 1.04 |
