# Study 43: overnight and intraday persistence on the 50 most traded stocks

78 of 78 pool stocks had data. Long the 10 with the best recent overnight (or intraday) returns, short the 10 worst, over the matching hours only. Costs per side: 2 bp realistic, 5 bp harsh, paid twice a day. Split at 2024-05-01. Rules fixed before the run (top of research_overnight.py).

| Trial | Sharpe before May 2024 (2 bp) | Sharpe since (2 bp) | Since at 5 bp | Return per year since | Same, before costs (since) |
|---|---|---|---|---|---|
| A: overnight, 20 days | -0.45 | -0.17 | -1.60 | -2.3% | 0.79 |
| B: overnight, 60 days | -0.15 | -0.52 | -2.07 | -5.3% | 0.52 |
| C: intraday, 20 days | -0.61 | -0.56 | -1.86 | -6.9% | 0.31 |
