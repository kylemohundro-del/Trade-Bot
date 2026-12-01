# Seat 1: SPY shares backtest

Data 2018-05-01 to 2026-11-27. Costs $0.0045/share/side.

- Full: 2142 days | total 401.5% | CAGR 20.9% | Sharpe 1.38 | maxDD -23.1% | weeks up 53% | worst day -5.2%
- Paper's sample window (to Apr 2024): 1495 days | total 359.4% | CAGR 29.3% | Sharpe 1.86 | maxDD -9.9% | weeks up 56% | worst day -5.2%
- **Out-of-sample (May 2024 on): 647 days | total 9.2% | CAGR 3.5% | Sharpe 0.30 | maxDD -23.1% | weeks up 44% | worst day -3.1%**

| Year | Return | Sharpe | Max DD |
|---|---|---|---|
| 2018 | 35.0% | 2.81 | -6.3% |
| 2019 | 6.9% | 0.65 | -8.8% |
| 2020 | 26.1% | 1.62 | -5.8% |
| 2021 | 31.8% | 1.91 | -6.0% |
| 2022 | 23.5% | 1.53 | -9.9% |
| 2023 | 39.5% | 2.65 | -3.4% |
| 2024 | 29.1% | 1.84 | -5.7% |
| 2025 | -3.4% | -0.15 | -14.2% |
| 2026 | -2.8% | -0.14 | -12.1% |

Robustness (out-of-sample):
- costs x2: 647 days | total 6.8% | CAGR 2.6% | Sharpe 0.25 | maxDD -24.1% | weeks up 44% | worst day -3.1%
- costs x3: 647 days | total 4.6% | CAGR 1.8% | Sharpe 0.19 | maxDD -25.0% | weeks up 44% | worst day -3.1%
- VM 1.5: 647 days | total 21.1% | CAGR 7.7% | Sharpe 0.64 | maxDD -22.8% | weeks up 38% | worst day -2.7%
