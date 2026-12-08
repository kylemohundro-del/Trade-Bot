# Paper scoreboard

The paper test started 2026-12-07: day 2 of 40. Profit since then: -$47.11 on 4 trades. Only trades from that day on count below.

| Seat | Bankroll (start) | Busts | Trades | Win % | Avg r | PF | +100% days | -50% days | Best day | Worst day | Max DD | Weeks up | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_shares | $4,994 ($5,000) | 0 | 2 | 50% | -0.00 | 0.75 | 0 | 0 | -0.1% | -0.1% | -0.4% | 0% | not yet: 38 more trades, PF 0.75 |
| mom_qqq | $60,000 ($60,000) | 0 | 0 | n/a | n/a | n/a | 0 | 0 | n/a | n/a | n/a | n/a | not yet: 40 more trades |
| mom_xlk | $5,000 ($5,000) | 0 | 0 | n/a | n/a | n/a | 0 | 0 | n/a | n/a | n/a | n/a | not yet: 40 more trades |
| mom_smh | $4,976 ($5,000) | 0 | 1 | 0% | -0.01 | 0.00 | 0 | 0 | -0.5% | -0.5% | -0.5% | 0% | not yet: 39 more trades, PF 0.00 |
| mom_tsla | $4,983 ($5,000) | 0 | 1 | 0% | -0.00 | 0.00 | 0 | 0 | -0.3% | -0.3% | -0.3% | 0% | not yet: 39 more trades, PF 0.00 |
| mom_qqq_long_0dte | $10,000 ($10,000) | 0 | 0 | n/a | n/a | n/a | 0 | 0 | n/a | n/a | n/a | n/a | not yet: 40 more trades |

**Data check:** 1 of 120 decisions since the test started would have gone the other way with full-market prices (the $99/month data). Near zero means the free data is good enough.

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

| date       | seat            |   side | symbols                               |   qty | entry_time          |   entry | exit_time           |    exit |     pnl |   risked |       r |   bankroll_after | reason    |
|:-----------|:----------------|-------:|:--------------------------------------|------:|:--------------------|--------:|:--------------------|--------:|--------:|---------:|--------:|-----------------:|:----------|
| 2026-12-03 | mom_qqq         |      1 | QQQ                                   |    21 | 2026-12-03 11:30:15 | 673.43  | 2026-12-03 13:00:15 | 673.59  |    3.36 | 19992.1  |  0.0002 |         20003.4  | signal    |
| 2026-12-03 | mom_smh         |      1 | SMH                                   |    14 | 2026-12-03 10:43:29 | 463.811 | 2026-12-03 13:30:15 | 467.01  |   44.78 | 19628.2  |  0.0023 |         20044.8  | signal    |
| 2026-12-03 | mom_xlk         |      1 | XLK                                   |    66 | 2026-12-03 11:00:15 | 166.573 | 2026-12-03 14:00:15 | 166.68  |    7.06 | 20208.3  |  0.0003 |         20007.1  | signal    |
| 2026-12-04 | mom_qqq         |     -1 | QQQ                                   |    63 | 2026-12-04 10:30:15 | 655.449 | 2026-12-04 11:00:15 | 655.085 |   22.94 | 19557.6  |  0.0012 |         20026.3  | signal    |
| 2026-12-04 | mom_xlk         |     -1 | XLK                                   |   198 | 2026-12-04 10:30:15 | 160.58  | 2026-12-04 11:00:15 | 160.674 |  -18.59 | 19731    | -0.0009 |         19988.5  | signal    |
| 2026-12-04 | mom_smh         |     -1 | SMH                                   |    43 | 2026-12-04 10:30:15 | 438.418 | 2026-12-04 11:00:15 | 438.412 |    0.25 | 19242.5  |  0      |         20045    | signal    |
| 2026-12-04 | mom_shares      |     -1 | SPY                                   |    86 | 2026-12-04 10:30:15 | 730.41  | 2026-12-04 11:30:15 | 731.256 |  -72.73 | 19867    | -0.0037 |         19927.3  | signal    |
| 2026-12-04 | mom_long_0dte   |     -1 | SPY261204P00730000                    |     1 | 2026-12-04 10:30:15 |   2.27  | 2026-12-04 11:30:15 |   1.2   | -107    |   227    | -0.4714 |           893    | signal    |
| 2026-12-04 | mom_credit_0dte |     -1 | SPY261204C00731000|SPY261204C00732000 |     1 | 2026-12-04 10:30:15 |   0.41  | 2026-12-04 11:30:15 |   0.52  |  -11    |    59    | -0.1864 |           989    | signal    |
| 2026-12-04 | mom_shares      |     -1 | SPY                                   |    86 | 2026-12-04 15:30:15 | 726.894 | 2026-12-04 15:55:00 | 728.855 | -168.66 | 19771.4  | -0.0085 |         19758.6  | eod       |
| 2026-12-07 | mom_smh         |     -1 | SMH                                   |    11 | 2026-12-07 10:00:15 | 419.592 | 2026-12-07 10:02:15 | 421.8   |  -24.29 |  4830.28 | -0.005  |          5020.74 | vwap_exit |
| 2026-12-07 | mom_tsla        |     -1 | TSLA                                  |    18 | 2026-12-07 10:00:15 | 361.04  | 2026-12-07 10:04:15 | 362     |  -17.28 |  4835.56 | -0.0036 |          4982.72 | vwap_exit |
| 2026-12-07 | mom_shares      |     -1 | SPY                                   |    21 | 2026-12-07 11:30:15 | 720.401 | 2026-12-07 12:00:15 | 721.447 |  -21.97 |  4866.69 | -0.0045 |          4736.64 | signal    |
| 2026-12-07 | mom_shares      |     -1 | SPY                                   |    21 | 2026-12-07 12:30:15 | 719.902 | 2026-12-07 13:00:15 | 719.12  |   16.43 |  4863.32 |  0.0034 |          4753.07 | signal    |
