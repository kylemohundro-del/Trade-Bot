# Study 44: pairs trading on stocks (daily)

Pairs: KO/PEP, V/MA, JPM/BAC, XOM/CVX, GS/MS, MRK/PFE, T/VZ, WMT/COST, C/WFC, CAT/GE. Bet on a pair's price ratio returning to its 60-day average when it strays past the entry level; exit at the average or after 20 days. Costs per side per leg: 3 bp realistic, 6 bp harsh. Split at 2024-05-01. Rules fixed before the run (top of research_stockpairs.py).

| Trial | Sharpe before May 2024 (3 bp) | Sharpe since (3 bp) | Since at 6 bp | Return per year since | Days with a position |
|---|---|---|---|---|---|
| A: enter at 2.0 | -0.44 | -0.30 | -0.43 | -1.9% | 97% |
| B: enter at 1.5 | -0.07 | -0.69 | -0.87 | -3.4% | 98% |
