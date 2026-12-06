# Study 53: QQQ watched every minute, acting only on confirmed changes

Size 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at 2024-05-01. Rules fixed before the run (top of research_qqq_minute.py).

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| baseline (live rule, every 30 minutes) | 1.59 | 1.32 | 0.76 | 1.71 |
| A: every minute, 5-minute confirmation | 1.45 | 0.81 | 0.09 | 2.25 |
| B: every minute, 15-minute confirmation | 1.63 | 0.89 | 0.43 | 1.32 |
| C: every minute, band in, VWAP out | 1.23 | 0.82 | -0.03 | 3.01 |
| D: C with 5-minute entry confirmation | 1.42 | 0.77 | 0.14 | 1.99 |
