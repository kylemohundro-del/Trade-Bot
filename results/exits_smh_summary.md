# Study 55: SMH shares seat with exits watched every minute

Entries at the half-hour decisions; exits checked every minute; the baseline row uses the same entries with no minute exits. Size 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at 2024-05-01. Rules fixed before the run (top of research_qqq_exits.py).

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| baseline (live rule) | 1.26 | 0.75 | 0.42 | 1.65 |
| A: exit the minute the rule stops agreeing | 1.02 | 0.87 | 0.34 | 2.41 |
| B: exit on a VWAP cross | 1.12 | 0.72 | 0.31 | 2.00 |
| C: stop at 1x the normal 30-minute move | 1.30 | 0.71 | 0.33 | 1.75 |
| D: stop at 2x the normal 30-minute move | 1.28 | 0.73 | 0.40 | 1.66 |
