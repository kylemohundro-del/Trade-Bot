# Study 60: more minute-native entry rules for QQQ

Size 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at 2024-05-01. Rules fixed before the run (top of research_qqq_minute4.py).

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| baseline (live rule, every 30 minutes) | 1.59 | 1.32 | 0.76 | 1.71 |
| A: every minute, exit only past band or VWAP by a normal 30-minute move | 1.11 | 0.89 | 0.38 | 1.93 |
| B: every minute, side held 20 of the last 30 minutes | 1.47 | 0.90 | 0.45 | 1.33 |
| C: every minute, side held 25 of the last 30 minutes | 1.41 | 0.98 | 0.55 | 1.15 |
