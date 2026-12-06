# Study 14: short-term reversal on the 50 most traded stocks

Each January: the 50 most traded stocks of the prior year (78 of 78 pool stocks had data). Every 5 trading days: buy the 10 biggest losers over the lookback, short the 10 biggest winners (or all 50 for B), trade one day after the signal, hold a week. Costs per side: 5 bp realistic, 10 bp harsh. Unseen period starts 2024-05-01. Rules fixed before the run (top of research_reversal.py).

| Trial | Sharpe before May 2024 (5 bp) | Sharpe since (5 bp) | Since at 10 bp | Return per year since | Worst drop since |
|---|---|---|---|---|---|
| A: 1-week, losers vs winners | -0.37 | -0.16 | -0.41 | -9.6% | -40% |
| B: 1-week, losers vs all 50 | -0.25 | -0.29 | -0.52 | -6.5% | -21% |
| C: 1-month, losers vs winners | -0.34 | -0.31 | -0.43 | -14.6% | -49% |

## Sharpe by year (5 bp)

| Year | A | B | C |
|---|---|---|---|
| 2017 | -0.49 | 0.30 | -0.93 |
| 2018 | -0.43 | -0.50 | -0.22 |
| 2019 | 1.00 | 0.58 | 1.42 |
| 2020 | -0.69 | -0.12 | -1.32 |
| 2021 | -0.15 | -0.12 | -0.76 |
| 2022 | -0.31 | -0.53 | 0.33 |
| 2023 | -2.03 | -1.68 | -0.78 |
| 2024 | -0.65 | -0.56 | 0.03 |
| 2025 | 1.30 | 0.85 | -0.25 |
| 2026 | -0.48 | -0.56 | -0.56 |
