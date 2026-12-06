# Study 15: intraday pairs

Short the ETF that ran ahead of its partner since the open, buy the laggard, when the gap is more than 2 times its normal size for that minute (last 14 days); flat when it shrinks below 0.5, and at 15:55. Decisions every half hour from 10:00, like the bot. Costs: $0.0045/share plus 1 bp (realistic) or 3 bp (harsh) per leg per trade. Unseen period starts 2024-05-01. Rules fixed before the run (top of research_pairs.py).

| Pair | Sharpe before May 2024 (1 bp) | Sharpe since (1 bp) | Since at 3 bp | Days with a trade | Correlation with QQQ momentum (before) |
|---|---|---|---|---|---|
| A: QQQ vs XLK | -2.10 | -1.09 | -2.95 | 19% | -0.02 |
| B: QQQ vs SMH | -1.38 | -0.52 | -1.27 | 20% | 0.00 |
| C: SPY vs QQQ | -1.63 | -1.08 | -2.98 | 21% | -0.28 |
| D: XLK vs SMH | -1.24 | -1.04 | -2.06 | 20% | -0.03 |
