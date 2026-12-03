# Study 2: 5-minute ORB on Stocks in Play

Paper's sample: 2016-01-01 to 2023-12-31. **Unseen: 2024 on.** 2729 trading days. Risk 1% per trade, up to 20 trades a day, exposure capped at 4x. Each period starts fresh at $100,000.
Biases that flatter results: only stocks listed today, all assumed shortable.
Main stop convention: path (entry minute read as open-low-high-close if it closed in the trade's favor, else open-high-low-close).

| Costs | Period | Sharpe | CAGR | Max DD | Median week | Weeks >= +7% | Trades/day |
|---|---|---|---|---|---|---|---|
| paper costs (commission only) | 2016-2023 (paper) | 2.81 | 108.4% | -29% | +0.88% | 8% | 16.2 |
| paper costs (commission only) | 2024 on (unseen) | 3.00 | 178.6% | -15% | +1.35% | 11% | 16.0 |
| realistic (+5 bps slippage per side) | 2016-2023 (paper) | -0.17 | -7.9% | -74% | -0.73% | 6% | 16.2 |
| realistic (+5 bps slippage per side) | 2024 on (unseen) | 0.79 | 25.0% | -31% | -0.20% | 8% | 16.0 |
| harsh (+15 bps per side) | 2016-2023 (paper) | -5.16 | -60.5% | -100% | -1.66% | 1% | 9.2 |
| harsh (+15 bps per side) | 2024 on (unseen) | -3.60 | -74.2% | -98% | -3.29% | 5% | 16.0 |

Realistic costs, unseen: CAGR 25.0% | Sharpe 0.79 | maxDD -31% | median week -0.20% | weeks >= +7%: 8% | Kelly leverage 2.2x | best-case weekly at Kelly +0.60%
Gate (unseen Sharpe >= 1.0 at realistic costs, positive at harsh): **FAIL**

## Stop convention check (realistic costs)

1-minute bars cannot show whether the stop traded before or after the entry inside the entry minute.
With a stop only 10% of ATR away, that assumption can decide the result, so all three are shown.

- path: entry minute read as open-low-high-close if it closed in the trade's favor, else open-high-low-close
- next: stop active from the minute after entry, as event-driven backtesters do
- worst: any entry minute whose range reached the stop counts as stopped

| Convention | Period | Sharpe | CAGR | Max DD | Trades/day | Win rate | Avg trade (R) | Stopped in entry minute |
|---|---|---|---|---|---|---|---|---|
| path | 2016-2023 (paper) | -0.17 | -7.9% | -74% | 16.2 | 14% | -0.132 | 12% |
| path | 2024 on (unseen) | 0.79 | 25.0% | -31% | 16.0 | 13% | -0.028 | 16% |
| next | 2016-2023 (paper) | -0.88 | -24.6% | -90% | 16.2 | 15% | -0.203 | 0% |
| next | 2024 on (unseen) | -0.31 | -16.9% | -54% | 16.0 | 13% | -0.140 | 0% |
| worst | 2016-2023 (paper) | -6.42 | -61.2% | -100% | 10.0 | 10% | -0.664 | 44% |
| worst | 2024 on (unseen) | -7.89 | -85.8% | -100% | 15.4 | 8% | -0.664 | 53% |

## By year (main convention, realistic costs)

| Year | Return | Sharpe | Max DD | Weeks >= +7% |
|---|---|---|---|---|
| 2016 | -16.5% | -0.80 | -30% | 2% |
| 2017 | -30.1% | -2.37 | -30% | 2% |
| 2018 | 9.4% | 0.53 | -15% | 4% |
| 2019 | -16.9% | -0.83 | -29% | 2% |
| 2020 | -43.9% | -1.67 | -55% | 4% |
| 2021 | 38.9% | 1.05 | -26% | 13% |
| 2022 | 115.2% | 2.33 | -15% | 17% |
| 2023 | -41.3% | -1.90 | -41% | 2% |
| 2024 | 4.6% | 0.29 | -27% | 8% |
| 2025 | 24.5% | 0.80 | -31% | 6% |
| 2026 | 46.7% | 1.24 | -25% | 12% |
