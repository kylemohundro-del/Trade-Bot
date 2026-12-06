# Study 56: QQQ with hourly entries with exits watched every minute

Entries at the hourly decisions; exits checked every minute; the baseline row uses the same entries with no minute exits. Size 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at 2024-05-01. Rules fixed before the run (top of research_qqq_exits.py).

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| baseline (live rule) | 1.61 | 1.51 | 1.08 | 1.27 |
| A: exit the minute the rule stops agreeing | 1.49 | 1.37 | 0.70 | 1.78 |
| B: exit on a VWAP cross | 1.65 | 1.46 | 0.92 | 1.50 |
| C: stop at 1x the normal 30-minute move | 1.65 | 1.36 | 0.84 | 1.42 |
| D: stop at 2x the normal 30-minute move | 1.53 | 1.18 | 0.73 | 1.30 |
