# Study 26: month-end pension rebalancing (SPY vs TLT)

At the 4th-to-last close of each month, short SPY and buy TLT if stocks beat bonds month to date (the reverse if bonds won); close at the first close of the next month. Costs per side per leg: 2 bp realistic, 5 bp harsh. Split at 2024-05-01. Rules fixed before the run (top of research_rebalance.py).

| Trial | Sharpe before May 2024 (2 bp) | Sharpe since (2 bp) | Since at 5 bp | Return per year since |
|---|---|---|---|---|
| A: every month | -0.38 | -0.36 | -0.72 | -1.5% |
| B: big-spread months only | -0.27 | 0.47 | 0.20 | 1.3% |
