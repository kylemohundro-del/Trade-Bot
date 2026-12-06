# Study 23: QQQ strategy timing and band width

Live rule at size 1x, exit 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at 2024-05-01. Rules fixed before the run (top of research_qqq_tune.py).

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|
| baseline (live rule) | 1.59 | 1.32 | 0.76 |
| 23 A: every 15 minutes | 1.60 | 0.90 | 0.22 |
| 23 B: every 60 minutes | 1.61 | 1.51 | 1.08 |
| 23 C: band 0.8 | 1.52 | 0.67 | 0.09 |
| 23 D: band 1.2 | 1.40 | 1.04 | 0.48 |
