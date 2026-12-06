# Study 31: momentum across sector ETFs

11 of 11 funds had data. Every 21 trading days: buy the 3 with the best return from L days ago to a month ago, short the 3 worst, hold a month. Costs per side: 5 bp realistic, 10 bp harsh. Split at 2024-05-01. Rules fixed before the run (top of research_countries.py).

| Trial | Sharpe before May 2024 (5 bp) | Sharpe since (5 bp) | Since at 10 bp | Return per year since | Worst drop since |
|---|---|---|---|---|---|
| A: 12-month momentum | 0.12 | 0.04 | 0.00 | -0.4% | -20% |
| B: 6-month momentum | 0.22 | -1.46 | -1.52 | -20.3% | -45% |
