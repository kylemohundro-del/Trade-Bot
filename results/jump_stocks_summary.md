# Go with the 15:55 jump: TSLA, AAPL, MSFT, NVDA, AMZN (study245-closing-jump-stocks)

2020-07-01 to 2026-12-07 (1,604 trading days: 958 before May 2024, 646 since). Research only: no orders, nothing in the bot changed.

The rule: read the price move of the first 3 seconds after 15:55:00, the moment Nasdaq starts publishing its closing-auction imbalance. If it is at least 1 bp (0.01%), go with it at 15:55:05 and get out at 15:59:00 or 15:56:00. "Big jump" also asks for a jump at least as big as that symbol's usual one over its last 60 days. **Realistic** fills pay the worst print of the two seconds after each order, plus $0.0045 a share. **Harsh** adds 3 bp on every buy and sell. "Neutral" fills at the last print and is only there to show what the fill model costs. Sharpe is return per unit of risk; above 1.0 is good.

## The answer

The two bars are applied by research_score.py (its table is in the score file). Here: every trial's own numbers.

| Trial | Trades | Days traded | Won | Per trade, neutral fills, bp | Per trade, realistic, bp | Sharpe before May 2024 | Sharpe since | Sharpe since, harsh | $ per 40 days on $100,000, since May 2024 |
|---|---|---|---|---|---|---|---|---|---|
| TSLA any jump, out 15:59 | 1,405 | 88% | 38% | -1.05 ± 1.15 | -5.09 ± 1.15 | -2.86 | -4.41 | -8.64 | -$2,335 |
| TSLA any jump, out 15:56 | 1,406 | 88% | 35% | -0.32 ± 0.65 | -4.20 ± 0.68 | -3.65 | -6.89 | -14.45 | -$1,991 |
| TSLA big jump, out 15:59 | 814 | 51% | 37% | -1.09 ± 1.63 | -5.34 ± 1.63 | -2.07 | -3.24 | -5.80 | -$1,439 |
| TSLA big jump, out 15:56 | 815 | 51% | 33% | -0.51 ± 0.91 | -4.70 ± 0.97 | -2.92 | -5.04 | -8.99 | -$1,231 |
| AAPL any jump, out 15:59 | 1,320 | 82% | 39% | -0.83 ± 0.79 | -3.98 ± 0.79 | -3.40 | -4.82 | -10.76 | -$1,608 |
| AAPL any jump, out 15:56 | 1,320 | 82% | 35% | -0.80 ± 0.47 | -3.39 ± 0.48 | -4.37 | -7.16 | -15.91 | -$1,513 |
| AAPL big jump, out 15:59 | 798 | 50% | 37% | -1.05 ± 1.09 | -4.49 ± 1.08 | -2.78 | -3.88 | -7.41 | -$1,108 |
| AAPL big jump, out 15:56 | 798 | 50% | 35% | -0.88 ± 0.66 | -3.70 ± 0.68 | -3.20 | -5.49 | -9.88 | -$1,048 |
| MSFT any jump, out 15:59 | 1,332 | 83% | 38% | -0.38 ± 0.76 | -3.49 ± 0.74 | -2.94 | -5.08 | -12.08 | -$1,456 |
| MSFT any jump, out 15:56 | 1,332 | 83% | 33% | -0.33 ± 0.44 | -2.91 ± 0.44 | -3.88 | -7.23 | -17.64 | -$1,301 |
| MSFT big jump, out 15:59 | 805 | 50% | 37% | -0.32 ± 1.03 | -3.67 ± 1.00 | -2.04 | -4.19 | -8.21 | -$1,026 |
| MSFT big jump, out 15:56 | 805 | 50% | 32% | -0.27 ± 0.62 | -3.11 ± 0.61 | -2.80 | -5.59 | -10.71 | -$879 |
| NVDA any jump, out 15:59 | 1,404 | 88% | 41% | +0.52 ± 1.04 | -3.34 ± 1.03 | -2.38 | -2.83 | -7.33 | -$1,390 |
| NVDA any jump, out 15:56 | 1,405 | 88% | 34% | -0.44 ± 0.61 | -3.89 ± 0.61 | -4.00 | -6.41 | -13.82 | -$1,849 |
| NVDA big jump, out 15:59 | 799 | 50% | 42% | +0.83 ± 1.51 | -3.40 ± 1.50 | -1.39 | -2.32 | -5.02 | -$949 |
| NVDA big jump, out 15:56 | 799 | 50% | 35% | -0.41 ± 0.89 | -4.24 ± 0.90 | -2.96 | -4.49 | -8.07 | -$1,186 |
| AMZN any jump, out 15:59 | 1,337 | 83% | 39% | -0.40 ± 0.78 | -3.49 ± 0.77 | -3.09 | -4.35 | -10.69 | -$1,408 |
| AMZN any jump, out 15:56 | 1,337 | 83% | 37% | -0.21 ± 0.49 | -2.82 ± 0.49 | -3.65 | -5.87 | -15.26 | -$1,232 |
| AMZN big jump, out 15:59 | 803 | 50% | 38% | -0.69 ± 1.06 | -3.94 ± 1.05 | -2.81 | -3.12 | -6.94 | -$853 |
| AMZN big jump, out 15:56 | 803 | 50% | 36% | -0.47 ± 0.68 | -3.27 ± 0.67 | -3.13 | -4.65 | -9.53 | -$840 |
| The five stocks together any jump, out 15:59 | 6,798 | 100% | 39% | -0.42 ± 0.42 | -3.89 ± 0.41 | -4.58 | -6.83 | -15.63 | -$1,639 |
| The five stocks together any jump, out 15:56 | 6,800 | 100% | 35% | -0.42 ± 0.24 | -3.45 ± 0.25 | -6.12 | -10.40 | -24.00 | -$1,577 |
| The five stocks together big jump, out 15:59 | 4,019 | 91% | 38% | -0.47 ± 0.58 | -4.17 ± 0.57 | -3.45 | -5.14 | -10.25 | -$1,075 |
| The five stocks together big jump, out 15:56 | 4,020 | 91% | 34% | -0.51 ± 0.34 | -3.80 ± 0.35 | -4.70 | -7.44 | -14.32 | -$1,037 |

"Per trade" is the average over the whole period, ± two standard errors. "Together" rows count each symbol's trade.

## How big the jump is

The middle size of the first 3 seconds' move after 15:55:00, bp, and how often it is 1 bp or more.

| Year | TSLA | AAPL | MSFT | NVDA | AMZN |
|---|---|---|---|---|---|
| 2020 | 2.9 (82%) | 2.4 (71%) | 1.9 (69%) | 2.2 (76%) | 1.8 (67%) |
| 2021 | 2.3 (69%) | 1.6 (68%) | 1.8 (72%) | 2.9 (77%) | 1.5 (67%) |
| 2022 | 5.0 (90%) | 3.2 (83%) | 3.6 (85%) | 5.3 (84%) | 3.8 (84%) |
| 2023 | 4.1 (90%) | 3.0 (88%) | 3.8 (83%) | 5.7 (92%) | 4.3 (89%) |
| 2024 | 6.9 (90%) | 4.8 (88%) | 4.5 (87%) | 7.3 (94%) | 5.6 (91%) |
| 2025 | 11.3 (96%) | 5.1 (85%) | 5.8 (87%) | 7.7 (92%) | 4.7 (85%) |
| 2026 | 9.6 (94%) | 6.1 (88%) | 6.4 (91%) | 9.6 (94%) | 7.5 (93%) |

## What happens after the jump

Going with the jump from the last print at 15:55:03, before any cost: the move to 15:55:05, to 15:56:00 and to 15:59:00, bp, by size of jump. A description, not a trial.

| Days | Jump | Readings | To 15:55:05 | To 15:56:00 | To 15:59:00 |
|---|---|---|---|---|---|
| before May 2024 | 1 to 2 bp | 779 | +0.08 ± 0.15 | +0.82 ± 0.62 | +0.47 ± 1.01 |
| before May 2024 | 2 to 5 bp | 1,559 | -0.06 ± 0.12 | +0.39 ± 0.49 | +0.18 ± 0.84 |
| before May 2024 | 5 bp or more | 1,543 | +0.03 ± 0.18 | +0.41 ± 0.62 | +0.32 ± 1.00 |
| before May 2024 | under 1 bp (no trade) | 760 | -0.07 ± 0.16 | -0.17 ± 0.65 | -0.49 ± 1.09 |
| since May 2024 | 1 to 2 bp | 272 | -0.05 ± 0.31 | -0.87 ± 0.89 | -2.03 ± 1.70 |
| since May 2024 | 2 to 5 bp | 691 | -0.00 ± 0.19 | -0.03 ± 0.66 | +1.12 ± 1.04 |
| since May 2024 | 5 bp or more | 1,956 | +0.18 ± 0.17 | -0.80 ± 0.51 | -0.69 ± 0.83 |
| since May 2024 | under 1 bp (no trade) | 264 | +0.14 ± 0.28 | -0.00 ± 1.02 | -1.08 ± 1.64 |

## Checks

- Readings: 8,020 symbol-days with a price at 15:55:00, of which 8,017 have every price a trade needs. Middle number of prints: 2,669 in the 67 seconds around 15:55, 332 in the 4 seconds around 15:59.
- Weekdays with no reading for any symbol (holidays and half days) are left out. Requests sent: 17,054.
- Problems: 0
