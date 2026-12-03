# Study 2: 5-minute ORB on Stocks in Play

Paper's sample: 2016-01-01 to 2023-12-31. **Unseen: 2024 on.** 2729 trading days. Risk 1% per trade, up to 20 trades a day, exposure capped at 4x.
Biases that flatter results: only stocks listed today, all assumed shortable.

| Costs | Period | Sharpe | CAGR | Max DD | Median week | Weeks >= +5% | Trades/day |
|---|---|---|---|---|---|---|---|
| paper costs (commission only) | 2016-2023 (paper) | -4.14 | -53.9% | -100% | -1.73% | 2% | 15.1 |
| paper costs (commission only) | 2024 on (unseen) | -3.61 | -36.8% | -76% | -1.07% | 1% | 3.8 |
| realistic (+5 bps slippage per side) | 2016-2023 (paper) | -6.58 | -61.3% | -100% | -1.85% | 0% | 10.0 |
| realistic (+5 bps slippage per side) | 2024 on (unseen) | -1.66 | -15.2% | -43% | -0.52% | 2% | 0.7 |
| harsh (+15 bps per side) | 2016-2023 (paper) | -7.83 | -63.2% | -100% | -1.22% | 0% | 5.6 |
| harsh (+15 bps per side) | 2024 on (unseen) | -2.42 | -9.8% | -26% | -0.34% | 0% | 0.2 |

Realistic costs, unseen: CAGR -15.2% | Sharpe -1.66 | maxDD -43% | median week -0.52% | weeks >= +5%: 2% | Kelly leverage -17.2x | best-case weekly at Kelly +0.00%

## By year (realistic costs)

| Year | Return | Sharpe | Max DD | Weeks >= +5% |
|---|---|---|---|---|
| 2016 | -68.2% | -6.59 | -71% | 0% |
| 2017 | -77.4% | -14.13 | -77% | 0% |
| 2018 | -76.2% | -10.28 | -76% | 0% |
| 2019 | -72.3% | -10.52 | -72% | 0% |
| 2020 | -70.2% | -5.39 | -70% | 2% |
| 2021 | -49.9% | -7.40 | -50% | 0% |
| 2022 | -8.3% | -0.61 | -15% | 2% |
| 2023 | -17.3% | -2.78 | -18% | 0% |
| 2024 | -11.0% | -0.94 | -19% | 4% |
| 2025 | -17.9% | -1.96 | -22% | 2% |
| 2026 | -15.1% | -2.82 | -15% | 0% |
