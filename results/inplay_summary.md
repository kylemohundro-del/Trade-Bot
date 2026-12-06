# Study 41: momentum on stocks in play

Each January: the 50 most traded stocks of the prior year. A stock is in play when its volume by 10:00 is M times its normal volume to 10:00; that day it trades the live momentum rule. Equal money across stocks in play. Costs: $0.0045/share plus 2 bp (realistic) or 5 bp (harsh) per side. Split at 2024-05-01. Sharpe is over all days (days with nothing in play count as zero). Rules fixed before the run (top of research_inplay.py).

| Trial | Sharpe before May 2024 (2 bp) | Sharpe since (2 bp) | Since at 5 bp | Days with a stock in play |
|---|---|---|---|---|
| A: volume 3x normal by 10:00 | -0.79 | -0.37 | -1.02 | 44% |
| B: volume 2x normal by 10:00 | -0.54 | -1.25 | -2.30 | 74% |
