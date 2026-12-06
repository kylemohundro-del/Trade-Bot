# Study 55: TSLA shares seat with exits watched every minute

Entries at the half-hour decisions; exits checked every minute; the baseline row uses the same entries with no minute exits. Size 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at 2024-05-01. Rules fixed before the run (top of research_qqq_exits.py).

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| baseline (live rule) | 1.61 | 1.10 | 0.88 | 1.72 |
| A: exit the minute the rule stops agreeing | 1.49 | 0.78 | 0.44 | 2.47 |
| B: exit on a VWAP cross | 1.70 | 1.24 | 0.97 | 1.98 |
| C: stop at 1x the normal 30-minute move | 1.39 | 1.25 | 1.01 | 1.85 |
| D: stop at 2x the normal 30-minute move | 1.52 | 1.09 | 0.86 | 1.73 |
