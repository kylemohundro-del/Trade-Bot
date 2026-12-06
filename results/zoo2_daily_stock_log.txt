# Zoo 2, daily_stock: 10 strategies

Rules fixed before the run (top of research_zoo2.py). Split at 2024-05-01. Turnover = average daily change in position (daily) or orders a day (intraday).

| Strategy | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| 159 low volatility, hedged | 0.00 | -0.60 | -0.62 | 0.02 |
| 160 betting against beta | -0.41 | -0.57 | -0.57 | 0.01 |
| 161 MAX effect | -0.42 | -0.92 | -0.97 | 0.12 |
| 162 idiosyncratic volatility | -0.32 | -0.81 | -0.83 | 0.05 |
| 163 momentum 12-1 long-short | 0.32 | 0.47 | 0.46 | 0.05 |
| 163 momentum 12-1 long top 10, hedged | 0.66 | 0.58 | 0.57 | 0.02 |
| 164 stock IBS portfolio, hedged | -0.95 | -1.35 | -2.74 | 1.53 |
| 164 stock RSI(2) portfolio, hedged | -0.56 | -0.26 | -0.81 | 0.66 |
| 164 every member overnight, hedged | -8.25 | -9.83 | -19.38 | 0.00 |
| 165 tax-loss reversal, hedged | 0.22 | -0.57 | -0.59 | 0.01 |
