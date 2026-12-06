# Study 55: SPY shares seat with exits watched every minute

Entries at the half-hour decisions; exits checked every minute; the baseline row uses the same entries with no minute exits. Size 1x, flat 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at 2024-05-01. Rules fixed before the run (top of research_qqq_exits.py).

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Orders per day |
|---|---|---|---|---|
| baseline (live rule) | 1.26 | 0.50 | -0.34 | 1.78 |
| A: exit the minute the rule stops agreeing | 1.39 | 0.78 | -0.51 | 2.55 |
| B: exit on a VWAP cross | 1.42 | 0.81 | -0.20 | 2.06 |
| C: stop at 1x the normal 30-minute move | 1.48 | 0.37 | -0.59 | 1.90 |
| D: stop at 2x the normal 30-minute move | 1.31 | 0.49 | -0.35 | 1.80 |
