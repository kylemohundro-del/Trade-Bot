# Study 40: leveraged-ETF rebalancing flow on big-move days

At 15:30, if the day's move from yesterday's close passes the threshold, trade in its direction until 15:55. Costs: $0.0045/share plus 1 bp (realistic) or 3 bp (harsh) per side. Split at 2024-05-01. Sharpe is over all days (no-trade days count as zero). Rules fixed before the run (top of research_levflow.py).

| Trial | Sharpe before May 2024 (1 bp) | Sharpe since (1 bp) | Since at 3 bp | Days traded |
|---|---|---|---|---|
| A: SPY, moves over 1% | -0.12 | -0.83 | -2.05 | 23% |
| B: QQQ, moves over 1% | 0.19 | -1.70 | -3.16 | 35% |
| C: SPY, moves over 2% | 0.24 | -0.14 | -0.45 | 5% |
| D: QQQ, moves over 2% | 0.42 | -0.26 | -0.91 | 12% |
