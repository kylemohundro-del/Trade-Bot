# Study 58: minute-native entry rules for QQQ

Size 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at 2024-05-01. Rules fixed before the run (top of research_qqq_minute3.py).

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| baseline (live rule, every 30 minutes) | 1.59 | 1.32 | 0.76 | 1.71 |
| A: 15-minute smoothed price, every minute | 1.41 | 0.92 | 0.15 | 2.24 |
| B: 30-minute smoothed price, every minute | 1.14 | 0.51 | -0.22 | 1.80 |
| C: every minute, wider band to re-enter after an exit | 1.12 | 0.84 | -0.27 | 3.53 |
| D: every minute, agree with the half-hour signal and clear the band by a quarter | 1.43 | 1.02 | 0.22 | 2.06 |
