# Study 54: using every minute of QQQ data, smoothed

Size 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at 2024-05-01. Rules fixed before the run (top of research_qqq_minute2.py).

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| baseline (live rule) | 1.59 | 1.32 | 0.76 | 1.71 |
| A: every 30 minutes, on the 30-minute average | 1.49 | 1.26 | 0.75 | 1.41 |
| B: every minute on the 30-minute average, hold 30 minutes | 1.56 | 0.86 | 0.30 | 1.68 |
| C: every minute, exit inside half the band or across VWAP | 1.29 | 0.84 | -0.04 | 3.10 |
| D: every minute, hold at least 30 minutes | 1.23 | 0.79 | 0.03 | 2.68 |
