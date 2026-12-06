# Study 30: QQQ strategy with SPY confirmation

Live QQQ rule at size 1x, exit 15:55, $0.0045 a share; harsh adds 1 bp per side. Split at 2024-05-01. Rules fixed before the run (top of research_confirm.py).

| Version | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|
| baseline (live rule) | 1.59 | 1.32 | 0.76 |
| A: only when SPY agrees | 1.56 | 0.72 | 0.22 |
| B: unless SPY points the other way | 1.57 | 1.32 | 0.76 |
