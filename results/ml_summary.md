# Study 136: machine-learning model of QQQ's next half hour

Rules fixed before the run (top of research_ml.py). Live volatility sizing at 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side (3 bp for TSLA). Split at 2024-05-01. LIVE = half-hour decisions plus the minute VWAP exit up to 15:30, what the bot runs from Dec 7. Direction right 52.3% of the time on the older half (walk-forward), 51.4% on the unseen half (frozen model); 50% is a coin flip. Days from 2018 (the first model needs two years of rows).

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| LIVE-Q (baseline, same days) | 1.95 | 1.46 | 0.84 | 1.78 |
| A: model alone | -0.03 | 0.16 | -0.56 | 1.89 |
| B: LIVE-Q + model agrees | 1.85 | 0.75 | 0.17 | 1.23 |
