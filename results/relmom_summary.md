# Study 18: intraday relative momentum (the mirror of Study 15)

**Caveat:** chosen after seeing both halves of Study 15, so the 'since' column is not truly unseen. A pass here also needs a pass on data from 2026-12-06 on.

When two related ETFs drift apart by more than K times the normal gap for that minute, buy the leader and short the laggard; flat when the gap crosses back through zero, and at 15:55. Costs: $0.0045/share plus 1 bp (realistic) or 3 bp (harsh) per leg per trade. Split at 2024-05-01.

| Pair, threshold | Sharpe before May 2024 (1 bp) | Sharpe since (1 bp) | Since at 3 bp | Days with a trade |
|---|---|---|---|---|
| A: QQQ vs XLK, K=2 | -2.81 | -1.32 | -3.13 | 19% |
| A: QQQ vs XLK, K=1 | -5.24 | -2.17 | -5.65 | 64% |
| B: QQQ vs SMH, K=2 | -0.37 | -0.29 | -1.04 | 20% |
| B: QQQ vs SMH, K=1 | -1.16 | -0.61 | -2.06 | 63% |
| C: SPY vs QQQ, K=2 | -0.30 | -1.23 | -3.09 | 21% |
| C: SPY vs QQQ, K=1 | -0.75 | -2.06 | -5.68 | 64% |
| D: XLK vs SMH, K=2 | -0.93 | -0.26 | -1.31 | 20% |
| D: XLK vs SMH, K=1 | -1.34 | -0.92 | -2.87 | 62% |
