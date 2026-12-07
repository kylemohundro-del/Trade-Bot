# What 40 trading days of the live setup have looked like

Backtest of the rules that go live Dec 7, at the bot's own size (up to 4 times each seat's money): QQQ $60k with the pressure filter; SPY, XLK, SMH, TSLA $5k each; every seat with the minute VWAP exit. Each row is every 40-trading-day stretch in the period. Perfect fills unless the row says otherwise; a 1-minute-late fill has cost about a sixth of QQQ's edge (Study 99).

| What | Period | Stretches | Losing | 1 in 10 worse than | Typical (median) | 1 in 10 better than | Worst |
|---|---|---|---|---|---|---|---|
| QQQ seat | 2016 on | 2,693 | 22% | -2,321 | +3,816 | +11,363 | -10,114 |
| QQQ seat | May 2024 on | 613 | 20% | -2,022 | +3,928 | +9,043 | -6,066 |
| All five shares seats | 2016 on | 2,693 | 21% | -2,445 | +4,869 | +14,482 | -8,889 |
| All five shares seats | May 2024 on | 613 | 19% | -2,080 | +4,683 | +11,710 | -7,887 |
| All seats with the options seat | 2022-11-16 on | 977 | 20% | -4,920 | +9,171 | +22,838 | -19,132 |
| Options seat alone | 2022-11-16 on | 977 | 27% | -3,611 | +4,474 | +9,070 | -11,245 |
| QQQ seat, fills 1 bp worse | 2016 on | 2,693 | 34% | -3,984 | +2,293 | +9,788 | -11,647 |
| QQQ seat, fills 1 bp worse | May 2024 on | 613 | 31% | -3,702 | +2,410 | +7,371 | -8,214 |
| All five shares seats, fills 1 bp worse | 2016 on | 2,693 | 35% | -4,703 | +2,463 | +12,340 | -10,882 |
| All five shares seats, fills 1 bp worse | May 2024 on | 613 | 33% | -4,198 | +2,364 | +9,357 | -10,882 |

Dollar amounts are 40-day totals.
A normal day for the five shares seats moves about $1,366 up or down; the worst day since May 2024 was $-2,855, the best $19,165. QQQ's seat averaged 3.7 times its money and sat at the 4x cap on 74% of days.
