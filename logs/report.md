# Paper scoreboard

The paper test started 2026-12-07: day 6 of 40. Profit since then: -$93.04 on 39 trades. Only trades from that day on count below.

| Seat | Bankroll (start) | Busts | Trades | Win % | Avg r | PF | +100% days | -50% days | Best day | Worst day | Max DD | Weeks up | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_shares | $5,114 ($5,000) | 0 | 8 | 38% | +0.00 | 1.77 | 0 | 0 | +4.2% | -1.1% | -1.9% | 50% | not yet: 32 more trades |
| mom_qqq | $60,360 ($60,000) | 0 | 6 | 17% | +0.00 | 1.45 | 0 | 0 | +1.7% | -0.4% | -0.8% | 50% | not yet: 34 more trades |
| mom_xlk | $5,002 ($5,000) | 0 | 7 | 29% | +0.00 | 1.02 | 0 | 0 | +1.7% | -0.7% | -1.3% | 50% | not yet: 33 more trades, PF 1.02 |
| mom_smh | $4,925 ($5,000) | 0 | 7 | 14% | -0.00 | 0.11 | 0 | 0 | +0.2% | -0.6% | -1.5% | 0% | not yet: 33 more trades, PF 0.11 |
| mom_tsla | $4,857 ($5,000) | 0 | 7 | 0% | -0.00 | 0.00 | 0 | 0 | -0.3% | -1.0% | -2.8% | 0% | not yet: 33 more trades, PF 0.00 |
| mom_qqq_long_0dte | $9,649 ($10,000) | 0 | 4 | 25% | -0.07 | 0.55 | 0 | 0 | +4.4% | -6.0% | -6.6% | 0% | not yet: 36 more trades, PF 0.55 |

**Data check:** 6 of 360 decisions since the test started would have gone the other way with full-market prices (the $99/month data). Near zero means the free data is good enough.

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
| 2026-12-11 | mom_qqq_long_0dte |      1 | QQQ261211C00640000 |     3 | 2026-12-11 11:00:15 |   2.82  | 2026-12-11 15:15:15 |   0.74  | -624    |   846    | -0.7376 |          9706    | vwap_exit |
| 2026-12-14 | mom_xlk           |      1 | XLK                |    57 | 2026-12-14 10:00:15 | 157.98  | 2026-12-14 10:01:15 | 158.02  |    2.28 |  5048.48 |  0.0005 |          5025.4  | vwap_exit |
| 2026-12-14 | mom_qqq           |      1 | QQQ                |   222 | 2026-12-14 10:00:15 | 647.173 | 2026-12-14 10:14:15 | 647.11  |  -13.97 | 60309.4  | -0.0002 |         60638.3  | vwap_exit |
| 2026-12-14 | mom_qqq_long_0dte |      1 | QQQ261214C00647000 |     3 | 2026-12-14 10:00:15 |   2.51  | 2026-12-14 10:14:15 |   2.32  |  -57    |   753    | -0.0757 |          9649    | vwap_exit |
| 2026-12-14 | mom_shares        |      1 | SPY                |    24 | 2026-12-14 10:30:15 | 710.39  | 2026-12-14 10:34:15 | 709.517 |  -20.94 |  4845.29 | -0.0043 |          4907.45 | vwap_exit |
| 2026-12-14 | mom_xlk           |      1 | XLK                |    57 | 2026-12-14 10:30:15 | 158.519 | 2026-12-14 10:34:15 | 158.056 |  -26.39 |  5065.72 | -0.0052 |          4999.01 | vwap_exit |
| 2026-12-14 | mom_smh           |      1 | SMH                |    12 | 2026-12-14 10:30:15 | 432.75  | 2026-12-14 10:34:15 | 431.19  |  -18.72 |  4948.32 | -0.0038 |          4982.37 | vwap_exit |
| 2026-12-14 | mom_qqq           |     -1 | QQQ                |   222 | 2026-12-14 12:30:15 | 634.689 | 2026-12-14 13:00:15 | 635.825 | -252.14 | 59146.1  | -0.0043 |         60386.2  | signal    |
| 2026-12-14 | mom_xlk           |     -1 | XLK                |    57 | 2026-12-14 12:30:15 | 154.349 | 2026-12-14 13:00:15 | 154.5   |   -8.62 |  4932.44 | -0.0017 |          4990.39 | signal    |
| 2026-12-14 | mom_smh           |     -1 | SMH                |    12 | 2026-12-14 12:30:15 | 418.89  | 2026-12-14 13:00:15 | 419.91  |  -12.24 |  4789.84 | -0.0026 |          4970.13 | signal    |
| 2026-12-14 | mom_shares        |     -1 | SPY                |    24 | 2026-12-14 12:30:15 | 699.45  | 2026-12-14 13:30:15 | 702.37  |  -70.08 |  4770.67 | -0.0147 |          4837.37 | signal    |
| 2026-12-14 | mom_tsla          |      1 | TSLA               |    17 | 2026-12-14 14:00:15 | 365.91  | 2026-12-14 14:12:15 | 364.97  |  -15.98 |  5116.54 | -0.0031 |          4891.96 | vwap_exit |
| 2026-12-14 | mom_tsla          |      1 | TSLA               |    17 | 2026-12-14 14:30:15 | 364.85  | 2026-12-14 14:31:15 | 364.65  |   -3.4  |  5101.71 | -0.0007 |          4888.56 | vwap_exit |
| 2026-12-14 | mom_tsla          |      1 | TSLA               |    17 | 2026-12-14 15:00:15 | 366.59  | 2026-12-14 15:11:15 | 364.713 |  -31.91 |  5126.05 | -0.0062 |          4856.65 | vwap_exit |
| 2026-12-14 | mom_shares        |     -1 | SPY                |    24 | 2026-12-14 15:30:15 | 700.566 | 2026-12-14 15:55:00 | 699.08  |   35.67 |  4778.29 |  0.0075 |          4873.04 | eod       |
