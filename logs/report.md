# Paper scoreboard

The paper test started 2026-12-07: day 3 of 40. Profit since then: -$426.17 on 12 trades. Only trades from that day on count below.

| Seat | Bankroll (start) | Busts | Trades | Win % | Avg r | PF | +100% days | -50% days | Best day | Worst day | Max DD | Weeks up | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_shares | $4,961 ($5,000) | 0 | 3 | 33% | -0.00 | 0.30 | 0 | 0 | -0.1% | -0.7% | -0.8% | 0% | not yet: 37 more trades, PF 0.30 |
| mom_qqq | $59,821 ($60,000) | 0 | 1 | 0% | -0.00 | 0.00 | 0 | 0 | -0.3% | -0.3% | -0.3% | 0% | not yet: 39 more trades, PF 0.00 |
| mom_xlk | $4,982 ($5,000) | 0 | 1 | 0% | -0.00 | 0.00 | 0 | 0 | -0.4% | -0.4% | -0.4% | 0% | not yet: 39 more trades, PF 0.00 |
| mom_smh | $4,969 ($5,000) | 0 | 3 | 0% | -0.00 | 0.00 | 0 | 0 | -0.1% | -0.5% | -0.6% | 0% | not yet: 37 more trades, PF 0.00 |
| mom_tsla | $4,944 ($5,000) | 0 | 3 | 0% | -0.00 | 0.00 | 0 | 0 | -0.3% | -0.8% | -1.1% | 0% | not yet: 37 more trades, PF 0.00 |
| mom_qqq_long_0dte | $9,896 ($10,000) | 0 | 1 | 0% | -0.13 | 0.00 | 0 | 0 | -1.0% | -1.0% | -1.0% | 0% | not yet: 39 more trades, PF 0.00 |

**Data check:** 1 of 180 decisions since the test started would have gone the other way with full-market prices (the $99/month data). Near zero means the free data is good enough.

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

| date       | seat              |   side | symbols                               |   qty | entry_time          |   entry | exit_time           |    exit |     pnl |   risked |       r |   bankroll_after | reason    |
|:-----------|:------------------|-------:|:--------------------------------------|------:|:--------------------|--------:|:--------------------|--------:|--------:|---------:|--------:|-----------------:|:----------|
| 2026-12-04 | mom_long_0dte     |     -1 | SPY261204P00730000                    |     1 | 2026-12-04 10:30:15 |   2.27  | 2026-12-04 11:30:15 |   1.2   | -107    |   227    | -0.4714 |           893    | signal    |
| 2026-12-04 | mom_credit_0dte   |     -1 | SPY261204C00731000|SPY261204C00732000 |     1 | 2026-12-04 10:30:15 |   0.41  | 2026-12-04 11:30:15 |   0.52  |  -11    |    59    | -0.1864 |           989    | signal    |
| 2026-12-04 | mom_shares        |     -1 | SPY                                   |    86 | 2026-12-04 15:30:15 | 726.894 | 2026-12-04 15:55:00 | 728.855 | -168.66 | 19771.4  | -0.0085 |         19758.6  | eod       |
| 2026-12-07 | mom_smh           |     -1 | SMH                                   |    11 | 2026-12-07 10:00:15 | 419.592 | 2026-12-07 10:02:15 | 421.8   |  -24.29 |  4830.28 | -0.005  |          5020.74 | vwap_exit |
| 2026-12-07 | mom_tsla          |     -1 | TSLA                                  |    18 | 2026-12-07 10:00:15 | 361.04  | 2026-12-07 10:04:15 | 362     |  -17.28 |  4835.56 | -0.0036 |          4982.72 | vwap_exit |
| 2026-12-07 | mom_shares        |     -1 | SPY                                   |    21 | 2026-12-07 11:30:15 | 720.401 | 2026-12-07 12:00:15 | 721.447 |  -21.97 |  4866.69 | -0.0045 |          4736.64 | signal    |
| 2026-12-07 | mom_shares        |     -1 | SPY                                   |    21 | 2026-12-07 12:30:15 | 719.902 | 2026-12-07 13:00:15 | 719.12  |   16.43 |  4863.32 |  0.0034 |          4753.07 | signal    |
| 2026-12-09 | mom_shares        |      1 | SPY                                   |    22 | 2026-12-09 10:00:15 | 726.8   | 2026-12-09 10:22:15 | 725.29  |  -33.22 |  4995.37 | -0.0067 |          4719.85 | vwap_exit |
| 2026-12-09 | mom_qqq           |      1 | QQQ                                   |   194 | 2026-12-09 10:00:15 | 653.534 | 2026-12-09 10:26:15 | 652.61  | -179.3  | 60402.5  | -0.003  |         59847    | vwap_exit |
| 2026-12-09 | mom_qqq_long_0dte |      1 | QQQ261209C00653000                    |     2 | 2026-12-09 10:00:15 |   3.95  | 2026-12-09 10:26:15 |   3.43  | -104    |   790    | -0.1316 |          9896    | vwap_exit |
| 2026-12-09 | mom_xlk           |      1 | XLK                                   |    50 | 2026-12-09 10:00:15 | 160.547 | 2026-12-09 10:28:15 | 160.19  |  -17.87 |  5066.42 | -0.0035 |          4970.6  | vwap_exit |
| 2026-12-09 | mom_smh           |      1 | SMH                                   |    11 | 2026-12-09 10:00:15 | 430.65  | 2026-12-09 11:50:15 | 430.46  |   -2.09 |  4911.86 | -0.0004 |          5018.65 | vwap_exit |
| 2026-12-09 | mom_smh           |      1 | SMH                                   |    11 | 2026-12-09 14:00:15 | 428.529 | 2026-12-09 14:01:15 | 428.15  |   -4.17 |  4887.67 | -0.0009 |          5014.48 | vwap_exit |
| 2026-12-09 | mom_tsla          |     -1 | TSLA                                  |    15 | 2026-12-09 14:30:15 | 351.95  | 2026-12-09 15:00:15 | 353.405 |  -21.83 |  4645.08 | -0.0047 |          4960.89 | signal    |
| 2026-12-09 | mom_tsla          |     -1 | TSLA                                  |    15 | 2026-12-09 15:30:15 | 349.169 | 2026-12-09 15:55:00 | 350.275 |  -16.58 |  4608.38 | -0.0036 |          4944.31 | eod       |
