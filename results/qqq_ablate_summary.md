# Study 37: taking the QQQ strategy apart

Live QQQ rule at size 1x, exit 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at 2024-05-01. Rules fixed before the run (top of research_qqq_ablate.py).

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|
| baseline (live rule) | 1.59 | 1.32 | 0.76 |
| A: morning only | 0.98 | 1.12 | 0.59 |
| B: afternoon only | 1.25 | 0.72 | 0.21 |
| C: band only, no VWAP condition | 1.53 | 1.31 | 0.78 |
| D: high-volume days only | 1.10 | 1.02 | 0.60 |
