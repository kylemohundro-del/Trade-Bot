# Study 83: Buying-pressure filter as the live bot sees it (newest 15 minutes from IEX)

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| QQQ: LIVE (baseline) | 2.29 | 1.35 | 0.67 | 1.97 |
| QQQ: close location, bot's data | 2.48 | 1.45 | 0.79 | 1.70 |
| SPY: LIVE (baseline) | 2.51 | 0.81 | -0.20 | 2.04 |
| SPY: close location, bot's data | 2.41 | 0.91 | -0.02 | 1.80 |
| XLK: LIVE (baseline) | 1.56 | 1.10 | 0.53 | 2.00 |
| XLK: close location, bot's data | 1.52 | 1.12 | 0.61 | 1.66 |
| SMH: LIVE (baseline) | 1.96 | 0.68 | 0.27 | 1.99 |
| SMH: close location, bot's data | 1.62 | 0.64 | 0.28 | 1.70 |
| TSLA: LIVE (baseline) | 1.95 | 1.14 | 0.31 | 1.96 |
| TSLA: close location, bot's data | 1.89 | 1.29 | 0.52 | 1.75 |
