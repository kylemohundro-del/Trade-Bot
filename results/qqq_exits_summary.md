# Study 51: QQQ shares seat with exits watched every minute

Entries at the half-hour decisions as now; exits checked every minute. Size 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at 2024-05-01. Rules fixed before the run (top of research_qqq_exits.py).

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| baseline (live rule) | 1.59 | 1.32 | 0.76 | 1.71 |
| A: exit the minute the rule stops agreeing | 1.62 | 1.31 | 0.42 | 2.46 |
| B: exit on a VWAP cross | 1.68 | 1.39 | 0.71 | 1.96 |
| C: stop at 1x the normal 30-minute move | 1.61 | 1.31 | 0.67 | 1.84 |
| D: stop at 2x the normal 30-minute move | 1.58 | 1.21 | 0.64 | 1.72 |
