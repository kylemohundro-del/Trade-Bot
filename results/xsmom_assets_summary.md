# Study 32: momentum across asset-class ETFs

16 of 16 funds had data. Every 21 trading days: buy the 4 with the best return from L days ago to a month ago, short the 4 worst, hold a month. Costs per side: 5 bp realistic, 10 bp harsh. Split at 2024-05-01. Rules fixed before the run (top of research_countries.py).

| Trial | Sharpe before May 2024 (5 bp) | Sharpe since (5 bp) | Since at 10 bp | Return per year since | Worst drop since |
|---|---|---|---|---|---|
| A: 12-month momentum | -0.05 | 0.56 | 0.53 | 10.3% | -34% |
| B: 6-month momentum | -0.06 | 0.42 | 0.38 | 6.9% | -34% |
