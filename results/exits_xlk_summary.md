# Study 55: XLK shares seat with exits watched every minute

Entries at the half-hour decisions; exits checked every minute; the baseline row uses the same entries with no minute exits. Size 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at 2024-05-01. Rules fixed before the run (top of research_qqq_exits.py).

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| baseline (live rule) | 0.99 | 0.82 | 0.35 | 1.69 |
| A: exit the minute the rule stops agreeing | 0.83 | 0.98 | 0.25 | 2.44 |
| B: exit on a VWAP cross | 0.99 | 0.97 | 0.39 | 1.96 |
| C: stop at 1x the normal 30-minute move | 0.97 | 0.62 | 0.05 | 1.83 |
| D: stop at 2x the normal 30-minute move | 0.91 | 0.70 | 0.23 | 1.71 |
