# Study 19: intraday sector momentum

Buy the 3 strongest of 11 sector funds, short the 3 weakest, at the decision time; flat at 15:55. Costs: $0.0045/share plus 1 bp (realistic) or 3 bp (harsh) per side. Split at 2024-05-01. Rules fixed before the run (top of research_sectors.py).

| Trial | Sharpe before May 2024 (1 bp) | Sharpe since (1 bp) | Since at 3 bp | Return per year since |
|---|---|---|---|---|
| A: since open, 10:00 | -1.71 | -1.38 | -3.69 | -5.9% |
| B: since open, 12:00 | -3.53 | -2.59 | -5.69 | -8.1% |
| C: since prior close, 10:00 | -2.23 | -0.86 | -2.97 | -4.1% |
| D: since prior close, 12:00 | -3.71 | -2.17 | -5.29 | -6.8% |
