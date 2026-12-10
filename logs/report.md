# Paper scoreboard

The paper test started 2026-12-07: day 4 of 40. Profit since then: +$1,285.89 on 20 trades. Only trades from that day on count below.

| Seat | Bankroll (start) | Busts | Trades | Win % | Avg r | PF | +100% days | -50% days | Best day | Worst day | Max DD | Weeks up | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_shares | $5,172 ($5,000) | 0 | 4 | 50% | +0.01 | 4.12 | 0 | 0 | +4.2% | -0.7% | -0.8% | 100% | not yet: 36 more trades |
| mom_qqq | $60,830 ($60,000) | 0 | 3 | 33% | +0.00 | 3.45 | 0 | 0 | +1.7% | -0.3% | -0.6% | 100% | not yet: 37 more trades |
| mom_xlk | $5,068 ($5,000) | 0 | 3 | 33% | +0.01 | 3.03 | 0 | 0 | +1.7% | -0.4% | -0.7% | 100% | not yet: 37 more trades |
| mom_smh | $4,978 ($5,000) | 0 | 4 | 25% | -0.00 | 0.29 | 0 | 0 | +0.2% | -0.5% | -0.6% | 0% | not yet: 36 more trades, PF 0.29 |
| mom_tsla | $4,908 ($5,000) | 0 | 4 | 0% | -0.00 | 0.00 | 0 | 0 | -0.3% | -0.8% | -1.8% | 0% | not yet: 36 more trades, PF 0.00 |
| mom_qqq_long_0dte | $10,330 ($10,000) | 0 | 2 | 50% | +0.26 | 4.17 | 0 | 0 | +4.4% | -1.0% | -1.0% | 100% | not yet: 38 more trades |

**Data check:** 2 of 240 decisions since the test started would have gone the other way with full-market prices (the $99/month data). Near zero means the free data is good enough.

r = profit / money at risk on that trade. A shares seat's bankroll is its fixed size plus its profit in the test; an options seat's bankroll compounds, and a bust resets it to its start (paper only). Gate: 40 trades and a profit factor (PF: dollars won / dollars lost) of 1.3 or better.

## Not counted in the test

Trades from before 2026-12-07 (warm-up days at the old sizes and rules) and from seats that are switched off.

| Seat | Days | Trades | Profit | Why |
|---|---|---|---|---|
| mom_qqq | 2 | 2 | +$26.30 | before 2026-12-07 |
| mom_smh | 2 | 2 | +$45.03 | before 2026-12-07 |
| mom_xlk | 2 | 2 | -$11.53 | before 2026-12-07 |
| mom_shares | 1 | 2 | -$241.39 | before 2026-12-07 |
| mom_long_0dte | 1 | 1 | -$107.00 | seat switched off |
| mom_credit_0dte | 1 | 1 | -$11.00 | seat switched off |

## Last 15 trades

| date       | seat              |   side | symbols            |   qty | entry_time          |   entry | exit_time           |    exit |     pnl |   risked |       r |   bankroll_after | reason    |
|:-----------|:------------------|-------:|:-------------------|------:|:--------------------|--------:|:--------------------|--------:|--------:|---------:|--------:|-----------------:|:----------|
| 2026-12-09 | mom_qqq           |      1 | QQQ                |   194 | 2026-12-09 10:00:15 | 653.534 | 2026-12-09 10:26:15 | 652.61  | -179.3  | 60402.5  | -0.003  |         59847    | vwap_exit |
| 2026-12-09 | mom_qqq_long_0dte |      1 | QQQ261209C00653000 |     2 | 2026-12-09 10:00:15 |   3.95  | 2026-12-09 10:26:15 |   3.43  | -104    |   790    | -0.1316 |          9896    | vwap_exit |
| 2026-12-09 | mom_xlk           |      1 | XLK                |    50 | 2026-12-09 10:00:15 | 160.547 | 2026-12-09 10:28:15 | 160.19  |  -17.87 |  5066.42 | -0.0035 |          4970.6  | vwap_exit |
| 2026-12-09 | mom_smh           |      1 | SMH                |    11 | 2026-12-09 10:00:15 | 430.65  | 2026-12-09 11:50:15 | 430.46  |   -2.09 |  4911.86 | -0.0004 |          5018.65 | vwap_exit |
| 2026-12-09 | mom_smh           |      1 | SMH                |    11 | 2026-12-09 14:00:15 | 428.529 | 2026-12-09 14:01:15 | 428.15  |   -4.17 |  4887.67 | -0.0009 |          5014.48 | vwap_exit |
| 2026-12-09 | mom_tsla          |     -1 | TSLA               |    15 | 2026-12-09 14:30:15 | 351.95  | 2026-12-09 15:00:15 | 353.405 |  -21.83 |  4645.08 | -0.0047 |          4960.89 | signal    |
| 2026-12-09 | mom_tsla          |     -1 | TSLA               |    15 | 2026-12-09 15:30:15 | 349.169 | 2026-12-09 15:55:00 | 350.275 |  -16.58 |  4608.38 | -0.0036 |          4944.31 | eod       |
| 2026-12-10 | mom_tsla          |      1 | TSLA               |    15 | 2026-12-10 10:00:15 | 358.878 | 2026-12-10 10:07:15 | 356.453 |  -36.37 |  4823.74 | -0.0075 |          4907.94 | vwap_exit |
| 2026-12-10 | mom_qqq           |     -1 | QQQ                |   194 | 2026-12-10 11:00:15 | 641.49  | 2026-12-10 11:30:15 | 642.31  | -159.08 | 59365.4  | -0.0027 |         59687.9  | signal    |
| 2026-12-10 | mom_xlk           |     -1 | XLK                |    49 | 2026-12-10 11:00:15 | 157.19  | 2026-12-10 11:30:15 | 157.51  |  -15.68 |  4869    | -0.0032 |          4954.92 | signal    |
| 2026-12-10 | mom_qqq_long_0dte |     -1 | QQQ261210P00641000 |     2 | 2026-12-10 11:00:15 |   3.3   | 2026-12-10 15:30:15 |   5.47  |  434    |   660    |  0.6576 |         10330    | flat      |
| 2026-12-10 | mom_shares        |     -1 | SPY                |    22 | 2026-12-10 10:30:15 | 713.924 | 2026-12-10 15:55:00 | 704.34  |  210.86 |  4904.3  |  0.043  |          4930.71 | eod       |
| 2026-12-10 | mom_qqq           |     -1 | QQQ                |   194 | 2026-12-10 12:00:15 | 639.92  | 2026-12-10 15:55:00 | 633.9   | 1167.88 | 59220.1  |  0.0197 |         60855.8  | eod       |
| 2026-12-10 | mom_xlk           |     -1 | XLK                |    45 | 2026-12-10 12:00:15 | 156.806 | 2026-12-10 15:55:00 | 154.55  |  101.52 |  4460.6  |  0.0228 |          5056.44 | eod       |
| 2026-12-10 | mom_smh           |     -1 | SMH                |     5 | 2026-12-10 13:30:15 | 416.998 | 2026-12-10 15:55:00 | 415.212 |    8.93 |  2185.98 |  0.0041 |          5023.41 | eod       |
