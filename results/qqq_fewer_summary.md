# Study 49: fewer trades for the QQQ strategy

Live QQQ rule at size 1x, exit 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at 2024-05-01. Rules fixed before the run (top of research_qqq_fewer.py).

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| baseline (live rule) | 1.59 | 1.32 | 0.76 | 1.71 |
| A: long only | 1.46 | 0.94 | 0.45 | 0.90 |
| B: one trade a day | 1.36 | 1.10 | 0.68 | 1.17 |
