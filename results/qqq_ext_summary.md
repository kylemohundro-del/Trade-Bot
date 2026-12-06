# Studies 21 and 22: filters and an overnight hold for the QQQ strategy

Baseline: the live QQQ rule at size 1x, exit 15:55, $0.0045 a share. Harsh: 1 bp extra slippage per side. Split at 2024-05-01. Rules fixed before the run (top of research_qqq_ext.py).

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh | Days traded |
|---|---|---|---|---|
| baseline | 1.59 | 1.32 | 0.76 | 59% |
| 21 A: high-volatility days only | 1.28 | 1.08 | 0.71 | 27% |
| 21 B: low-volatility days only | 1.06 | 0.83 | 0.41 | 32% |
| 21 C: with the 20-day trend only | 1.30 | 2.05 | 1.60 | 30% |
| 21 D: against the 20-day trend only | 0.96 | 0.23 | -0.13 | 31% |
| 22 E: hold overnight to the open | 0.98 | 0.78 | 0.23 | 70% |
| 22 F: hold overnight to 10:00 | 0.97 | 0.71 | 0.18 | 70% |
