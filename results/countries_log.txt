# Study 29: momentum across country ETFs

19 of 19 country funds had data. Every 21 trading days: buy the 4 with the best return from L days ago to a month ago, short the 4 worst, hold a month. Costs per side: 5 bp realistic, 10 bp harsh. Split at 2024-05-01. Rules fixed before the run (top of research_countries.py).

| Trial | Sharpe before May 2024 (5 bp) | Sharpe since (5 bp) | Since at 10 bp | Return per year since | Worst drop since |
|---|---|---|---|---|---|
| A: 12-month momentum | -0.35 | -0.02 | -0.05 | -2.2% | -30% |
| B: 6-month momentum | -0.67 | 0.93 | 0.89 | 16.3% | -22% |
