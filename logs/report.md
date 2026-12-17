# Paper scoreboard

The paper test started 2026-12-07: day 9 of 40. Profit since then: +$2,933.01 on 49 trades. Only trades from that day on count below.

| Seat | Bankroll (start) | Busts | Trades | Win % | Avg r | PF | +100% days | -50% days | Best day | Worst day | Max DD | Weeks up | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mom_shares | $5,318 ($5,000) | 0 | 14 | 43% | +0.00 | 2.36 | 0 | 0 | +4.2% | -1.1% | -2.8% | 100% | not yet: 26 more trades |
| mom_qqq | $63,262 ($60,000) | 0 | 7 | 29% | +0.01 | 5.04 | 0 | 0 | +4.8% | -0.4% | -0.8% | 100% | not yet: 33 more trades |
| mom_xlk | $5,002 ($5,000) | 0 | 7 | 29% | +0.00 | 1.02 | 0 | 0 | +1.7% | -0.7% | -1.3% | 50% | not yet: 33 more trades, PF 1.02 |
| mom_smh | $4,949 ($5,000) | 0 | 8 | 25% | -0.00 | 0.39 | 0 | 0 | +0.5% | -0.6% | -1.5% | 0% | not yet: 32 more trades, PF 0.39 |
| mom_tsla | $4,753 ($5,000) | 0 | 9 | 0% | -0.01 | 0.00 | 0 | 0 | -0.3% | -2.1% | -4.8% | 0% | not yet: 31 more trades, PF 0.00 |
| mom_qqq_long_0dte | $9,649 ($10,000) | 0 | 4 | 25% | -0.07 | 0.55 | 0 | 0 | +4.4% | -6.0% | -6.6% | 0% | not yet: 36 more trades, PF 0.55 |

**Data check:** 6 of 540 decisions since the test started would have gone the other way with full-market prices (the $99/month data). Near zero means the free data is good enough.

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

| date       | seat       |   side | symbols   |   qty | entry_time          |   entry | exit_time           |    exit |     pnl |   risked |       r |   bankroll_after | reason    |
|:-----------|:-----------|-------:|:----------|------:|:--------------------|--------:|:--------------------|--------:|--------:|---------:|--------:|-----------------:|:----------|
| 2026-12-14 | mom_shares |     -1 | SPY       |    24 | 2026-12-14 12:30:15 | 699.45  | 2026-12-14 13:30:15 | 702.37  |  -70.08 |  4770.67 | -0.0147 |          4837.37 | signal    |
| 2026-12-14 | mom_tsla   |      1 | TSLA      |    17 | 2026-12-14 14:00:15 | 365.91  | 2026-12-14 14:12:15 | 364.97  |  -15.98 |  5116.54 | -0.0031 |          4891.96 | vwap_exit |
| 2026-12-14 | mom_tsla   |      1 | TSLA      |    17 | 2026-12-14 14:30:15 | 364.85  | 2026-12-14 14:31:15 | 364.65  |   -3.4  |  5101.71 | -0.0007 |          4888.56 | vwap_exit |
| 2026-12-14 | mom_tsla   |      1 | TSLA      |    17 | 2026-12-14 15:00:15 | 366.59  | 2026-12-14 15:11:15 | 364.713 |  -31.91 |  5126.05 | -0.0062 |          4856.65 | vwap_exit |
| 2026-12-14 | mom_shares |     -1 | SPY       |    24 | 2026-12-14 15:30:15 | 700.566 | 2026-12-14 15:55:00 | 699.08  |   35.67 |  4778.29 |  0.0075 |          4873.04 | eod       |
| 2026-12-15 | mom_shares |     -1 | SPY       |    28 | 2026-12-15 11:00:15 | 694.329 | 2026-12-15 11:30:15 | 695.94  |  -45.12 |  4860.3  | -0.0093 |          4827.92 | signal    |
| 2026-12-15 | mom_shares |     -1 | SPY       |    28 | 2026-12-15 12:00:15 | 694.954 | 2026-12-15 13:08:15 | 695.624 |  -18.75 |  4864.68 | -0.0039 |          4809.17 | vwap_exit |
| 2026-12-15 | mom_shares |     -1 | SPY       |    28 | 2026-12-15 13:30:15 | 692.878 | 2026-12-15 14:30:15 | 693.659 |  -21.85 |  4850.15 | -0.0045 |          4787.32 | signal    |
| 2026-12-15 | mom_shares |     -1 | SPY       |    28 | 2026-12-15 15:30:15 | 692.62  | 2026-12-15 15:55:00 | 690.266 |   65.92 |  4848.34 |  0.0136 |          4853.24 | eod       |
| 2026-12-16 | mom_tsla   |     -1 | TSLA      |    20 | 2026-12-16 11:30:15 | 359.94  | 2026-12-16 12:00:15 | 363.339 |  -67.98 |  4690.7  | -0.0145 |          4788.67 | signal    |
| 2026-12-16 | mom_tsla   |     -1 | TSLA      |    20 | 2026-12-16 12:30:15 | 361.695 | 2026-12-16 13:30:15 | 363.49  |  -35.91 |  4713.56 | -0.0076 |          4752.76 | signal    |
| 2026-12-16 | mom_shares |      1 | SPY       |    28 | 2026-12-16 14:00:15 | 697.194 | 2026-12-16 15:55:00 | 698.02  |   23.13 |  4880.36 |  0.0047 |          4876.37 | eod       |
| 2026-12-16 | mom_smh    |      1 | SMH       |    19 | 2026-12-16 15:30:15 | 434.5   | 2026-12-16 15:55:00 | 435.77  |   24.13 |  4837.67 |  0.005  |          4994.26 | eod       |
| 2026-12-17 | mom_shares |      1 | SPY       |    28 | 2026-12-17 10:00:15 | 710.325 | 2026-12-17 15:55:00 | 717.472 |  200.11 |  4972.28 |  0.0402 |          5076.48 | eod       |
| 2026-12-17 | mom_qqq    |      1 | QQQ       |   308 | 2026-12-17 10:00:15 | 656.63  | 2026-12-17 15:55:00 | 666.053 | 2902.37 | 60460.8  |  0.048  |         63288.5  | eod       |
