# Study 78: Intraday seasonality (Heston et al. 2010)

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| SPY: LIVE (baseline) | 1.42 | 0.81 | -0.20 | 2.06 |
| SPY: same half hour, previous 20 days | -1.32 | -0.73 | nan | 7.70 |
| QQQ: LIVE (baseline) | 1.68 | 1.39 | 0.71 | 1.96 |
| QQQ: same half hour, previous 20 days | -1.46 | -0.08 | 0.86 | 7.70 |
