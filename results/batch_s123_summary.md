# Study 123: Prior-day high/low breakout

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| QQQ: LIVE-Q (baseline) | 1.70 | 1.46 | 0.84 | 1.77 |
| QQQ: LIVE without pressure (reference) | 1.68 | 1.39 | 0.71 | 1.96 |
| QQQ: yesterday's high/low + VWAP | 1.00 | 0.89 | -0.24 | 3.25 |
| SPY: LIVE-Q (baseline) | 1.41 | 1.04 | 0.13 | 1.83 |
| SPY: LIVE without pressure (reference) | 1.42 | 0.81 | -0.20 | 2.06 |
| SPY: yesterday's high/low + VWAP | 0.64 | 0.67 | -0.76 | 3.33 |
