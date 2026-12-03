# Study 2: 5-minute ORB on Stocks in Play

Paper's sample: 2016-01-01 to 2023-12-31. **Unseen: 2024 on.** 202 trading days. Risk 1% per trade, up to 20 trades a day, exposure capped at 4x.
Biases that flatter results: only stocks listed today, all assumed shortable.

| Costs | Period | Sharpe | CAGR | Max DD | Median week | Weeks >= +5% | Trades/day |
|---|---|---|---|---|---|---|---|
| paper costs (commission only) | 2016-2023 (paper) | 50.28 | 166860277391755113018339683944961671168.0% | 0% | +455.29% | 100% | 18.0 |
| paper costs (commission only) | 2024 on (unseen) | 68.87 | 12103420334153532595867640363246828912640.0% | 0% | +439.24% | 100% | 18.6 |
| realistic (+5 bps slippage per side) | 2016-2023 (paper) | 50.06 | 87321401243375315902426897174736404480.0% | 0% | +448.01% | 100% | 18.0 |
| realistic (+5 bps slippage per side) | 2024 on (unseen) | 68.42 | 6229404202601755465227187237536818790400.0% | 0% | +432.82% | 100% | 18.6 |
| harsh (+15 bps per side) | 2016-2023 (paper) | 49.63 | 23801049957717256216209992155305869312.0% | 0% | +433.67% | 100% | 18.0 |
| harsh (+15 bps per side) | 2024 on (unseen) | 67.52 | 1641381812555324595333129573232390701056.0% | 0% | +420.15% | 100% | 18.6 |

Realistic costs, unseen: CAGR 6229404202601755465227187237536818790400.0% | Sharpe 68.42 | maxDD 0% | median week +432.82% | weeks >= +5%: 100% | Kelly leverage 44.7x | best-case weekly at Kelly +3537994132542499323904.00%

## By year (realistic costs)

| Year | Return | Sharpe | Max DD | Weeks >= +5% |
|---|---|---|---|---|
| 2023 | 4808861686847241191424.0% | 50.06 | 0% | 100% |
| 2024 | 396816379292.2% | 68.42 | 0% | 100% |
