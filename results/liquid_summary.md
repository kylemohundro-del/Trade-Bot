# Study 10: momentum on heavily traded stocks, list picked without hindsight

Every January the list is rebuilt from the year before only: the 30 most traded stocks of a pool of 78, then ranked by how volatile they were. Each list trades the bot's momentum rule for one year, equal money in every name, 2017 to today. Costs: $0.0045 a share plus slippage on every buy and sell (1 bp = 0.01% of the trade). Realistic for these stocks: +2 bp. Harsh: +5 bp. Unseen period starts 2024-05-01. Rules were fixed before the run (see the top of research_liquid.py).

## Result

| List | Sharpe before May 2024 (+2 bp) | Sharpe since (+2 bp) | Since at +5 bp (harsh) | Return per year since | Worst drop since |
|---|---|---|---|---|---|
| A: 10 most volatile of the 30 most traded | 0.16 | 0.31 | -0.96 | 1.8% | -6% |
| B: 5 most volatile of the 30 most traded | 0.59 | 0.72 | -0.16 | 5.7% | -7% |
| C: 10 most traded | 0.37 | -0.57 | -2.45 | -4.0% | -15% |

The pass/fail call is made by research_score.py against every trial on record: luck-adjusted score above 0.95 on the first column, then 1.0 or better on the second and above 0 on the third.

## Cost ladder: Sharpe before May 2024 / since

| List | +0 bp | +1 bp | +2 bp | +5 bp |
|---|---|---|---|---|
| A: 10 most volatile of the 30 most traded | 1.42 / 1.17 | 0.79 / 0.74 | 0.16 / 0.31 | -1.72 / -0.96 |
| B: 5 most volatile of the 30 most traded | 1.50 / 1.32 | 1.04 / 1.02 | 0.59 / 0.72 | -0.75 / -0.16 |
| C: 10 most traded | 1.84 / 0.70 | 1.11 / 0.06 | 0.37 / -0.57 | -1.83 / -2.45 |

## Sharpe by year (+2 bp)

| Year | A | B | C |
|---|---|---|---|
| 2017 | -0.74 | -0.15 | -1.36 |
| 2018 | 0.59 | 1.41 | 1.11 |
| 2019 | -0.24 | 1.23 | 0.42 |
| 2020 | -0.15 | -0.12 | 1.21 |
| 2021 | 0.95 | 1.27 | 1.66 |
| 2022 | 1.07 | 0.94 | 1.42 |
| 2023 | -0.15 | -0.39 | -0.69 |
| 2024 | -0.01 | 0.31 | -0.82 |
| 2025 | 0.23 | 1.14 | -1.09 |
| 2026 | 0.52 | 0.51 | -0.01 |

## The lists, year by year

| Year | A: most volatile of the most traded (first 5 are list B) | C: most traded |
|---|---|---|
| 2017 | NVDA NFLX TSLA BAC C BABA AMZN META GILD JPM | AAPL META AMZN MSFT BAC GOOGL BABA NFLX JPM WFC |
| 2018 | AMD NVDA MU TSLA NFLX BABA BAC AMZN GE GS | AAPL AMZN META NVDA BABA TSLA BAC MSFT GOOGL JPM |
| 2019 | AMD TSLA NVDA MU NFLX GE META BABA AMZN AVGO | AMZN AAPL META NFLX BABA MSFT NVDA TSLA GOOGL MU |
| 2020 | ROKU AMD TSLA MU NVDA QCOM NFLX BABA BA META | AMZN AAPL MSFT META BABA NFLX TSLA BA NVDA GOOGL |
| 2021 | NIO MRNA TSLA BA ZM XYZ ROKU C SHOP AMD | TSLA AAPL AMZN MSFT META BA NVDA BABA AMD NFLX |
| 2022 | GME AMC MRNA NIO ROKU BIDU TSLA XYZ SHOP NVDA | TSLA AAPL AMZN MSFT NVDA META AMD BABA GOOGL AMC |
| 2023 | SHOP XYZ NFLX BABA META TSLA NVDA AMD PYPL AMZN | TSLA AAPL NVDA AMZN MSFT AMD META GOOGL NFLX BABA |
| 2024 | COIN TSLA NVDA AMD BABA INTC META PYPL NFLX UBER | TSLA NVDA AAPL MSFT AMZN AMD META GOOGL NFLX AVGO |
| 2025 | SMCI MSTR COIN TSLA PLTR INTC AVGO NVDA MU AMD | NVDA TSLA AAPL MSFT AMD AMZN META SMCI AVGO GOOGL |
| 2026 | SMCI HOOD MSTR COIN PLTR TSLA MU INTC ORCL AMD | TSLA NVDA AAPL MSFT META PLTR AMZN AMD GOOGL AVGO |
| 2027 | INTC MU MSTR AMD HOOD ORCL PLTR QCOM NVDA AVGO | NVDA MU TSLA AAPL MSFT AMD META AMZN GOOGL INTC |

## Each stock while it was on list A

For information only. Picking a stock from this table would repeat the hindsight mistake this study avoids.

| Stock | Years on list A | Sharpe while listed (+2 bp) | Sharpe while listed (+5 bp) |
|---|---|---|---|
| TSLA | 10 (2017-2026) | 1.24 | 0.59 |
| AMD | 9 (2018-2027) | 0.26 | -0.39 |
| NVDA | 9 (2017-2027) | 0.12 | -0.68 |
| BABA | 6 (2017-2024) | -0.54 | -1.62 |
| MU | 6 (2018-2027) | -0.22 | -0.91 |
| NFLX | 6 (2017-2024) | 0.67 | -0.27 |
| META | 5 (2017-2024) | -0.34 | -1.58 |
| AMZN | 4 (2017-2023) | 0.64 | -0.55 |
| INTC | 4 (2024-2027) | 0.40 | -0.21 |
| AVGO | 3 (2019-2027) | -1.87 | -2.84 |
| COIN | 3 (2024-2026) | 0.71 | 0.27 |
| MSTR | 3 (2025-2027) | 1.06 | 0.59 |
| PLTR | 3 (2025-2027) | 0.55 | 0.01 |
| ROKU | 3 (2020-2022) | 1.04 | 0.53 |
| SHOP | 3 (2021-2023) | -0.37 | -1.00 |
| XYZ | 3 (2021-2023) | 0.49 | -0.18 |
| BA | 2 (2020-2021) | 0.23 | -0.62 |
| BAC | 2 (2017-2018) | -0.87 | -1.97 |
| C | 2 (2017-2021) | -2.60 | -3.80 |
| GE | 2 (2018-2019) | -1.98 | -2.88 |
| HOOD | 2 (2026-2027) | 0.06 | -0.44 |
| MRNA | 2 (2021-2022) | -0.02 | -0.52 |
| NIO | 2 (2021-2022) | 0.55 | 0.10 |
| ORCL | 2 (2026-2027) | -0.78 | -1.34 |
| PYPL | 2 (2023-2024) | -0.15 | -1.17 |
| QCOM | 2 (2020-2027) | -0.51 | -1.27 |
| SMCI | 2 (2025-2026) | 0.20 | -0.21 |
| AMC | 1 (2022-2022) | 1.38 | 1.16 |
| BIDU | 1 (2022-2022) | -0.98 | -1.55 |
| GILD | 1 (2017-2017) | -1.26 | -2.59 |
| GME | 1 (2022-2022) | 0.19 | -0.06 |
| GS | 1 (2018-2018) | -0.60 | -1.83 |
| JPM | 1 (2017-2017) | -1.09 | -2.69 |
| UBER | 1 (2024-2024) | 0.12 | -0.64 |
| ZM | 1 (2021-2021) | 0.48 | -0.20 |
