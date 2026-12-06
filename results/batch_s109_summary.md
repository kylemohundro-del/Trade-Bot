# Study 109: Daily reversal after a big down day

Rules fixed before the run (top of research_batch.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7. Here: positions held past the close; orders per day = buys and sells per day.

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| SPY: buy and hold (reference) | 0.85 | 0.71 | 0.71 | 0.00 |
| SPY: Daily reversal after a big down day | 0.18 | 1.03 | 0.92 | 0.23 |
| QQQ: buy and hold (reference) | 1.05 | 0.81 | 0.81 | 0.00 |
| QQQ: Daily reversal after a big down day | 0.38 | 0.69 | 0.62 | 0.24 |
