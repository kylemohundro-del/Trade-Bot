# Study 36: the pre-holiday effect on SPY

Holidays found from the trading calendar (weekdays with no trading): 103 pre-holiday days since 2016. Costs per side: 2 bp realistic, 5 bp harsh. Split at 2024-05-01. Sharpe is over all days (flat days count as zero). Rules fixed before the run (top of research_holiday.py).

| Trial | Sharpe before May 2024 (2 bp) | Sharpe since (2 bp) | Since at 5 bp | Average return per held day |
|---|---|---|---|---|
| A: hold the day before a holiday | 0.31 | 0.74 | 0.39 | +0.10% |
| B: hold the two days before a holiday | 0.39 | 0.19 | 0.01 | +0.07% |
