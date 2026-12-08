# Go with the 15:55 jump: QQQ, SPY, XLK, SMH (study244-closing-jump-etfs)

2020-07-01 to 2026-12-07 (1,604 trading days: 958 before May 2024, 646 since). Research only: no orders, nothing in the bot changed.

The rule: read the price move of the first 3 seconds after 15:55:00, the moment Nasdaq starts publishing its closing-auction imbalance. If it is at least 1 bp (0.01%), go with it at 15:55:05 and get out at 15:59:00 or 15:56:00. "Big jump" also asks for a jump at least as big as that symbol's usual one over its last 60 days. **Realistic** fills pay the worst print of the two seconds after each order, plus $0.0045 a share. **Harsh** adds 1 bp on every buy and sell. "Neutral" fills at the last print and is only there to show what the fill model costs. Sharpe is return per unit of risk; above 1.0 is good.

## The answer

The two bars are applied by research_score.py (its table is in the score file). Here: every trial's own numbers.

| Trial | Trades | Days traded | Won | Per trade, neutral fills, bp | Per trade, realistic, bp | Sharpe before May 2024 | Sharpe since | Sharpe since, harsh | $ per 40 days on $100,000, since May 2024 |
|---|---|---|---|---|---|---|---|---|---|
| QQQ any jump, out 15:59 | 1,183 | 74% | 41% | -0.08 ± 0.58 | -2.11 ± 0.58 | -2.36 | -3.75 | -6.76 | -$778 |
| QQQ any jump, out 15:56 | 1,183 | 74% | 36% | -0.09 ± 0.35 | -1.77 ± 0.35 | -2.64 | -6.21 | -11.01 | -$758 |
| QQQ big jump, out 15:59 | 790 | 49% | 39% | -0.30 ± 0.77 | -2.44 ± 0.76 | -2.17 | -3.06 | -5.10 | -$575 |
| QQQ big jump, out 15:56 | 790 | 49% | 35% | -0.27 ± 0.45 | -2.03 ± 0.45 | -2.49 | -5.03 | -8.03 | -$558 |
| SPY any jump, out 15:59 | 992 | 62% | 38% | -0.16 ± 0.59 | -2.12 ± 0.58 | -2.16 | -4.08 | -7.07 | -$689 |
| SPY any jump, out 15:56 | 992 | 62% | 39% | +0.07 ± 0.34 | -1.41 ± 0.34 | -1.95 | -5.27 | -9.86 | -$539 |
| SPY big jump, out 15:59 | 757 | 47% | 40% | +0.14 ± 0.71 | -1.91 ± 0.70 | -1.51 | -3.19 | -5.51 | -$503 |
| SPY big jump, out 15:56 | 757 | 47% | 39% | +0.14 ± 0.41 | -1.40 ± 0.41 | -1.32 | -4.82 | -8.20 | -$455 |
| XLK any jump, out 15:59 | 1,216 | 76% | 40% | -0.30 ± 0.66 | -2.38 ± 0.65 | -2.54 | -3.39 | -5.95 | -$887 |
| XLK any jump, out 15:56 | 1,226 | 76% | 37% | -0.39 ± 0.37 | -1.92 ± 0.37 | -2.73 | -6.11 | -10.64 | -$871 |
| XLK big jump, out 15:59 | 784 | 49% | 42% | -0.08 ± 0.90 | -2.35 ± 0.88 | -1.98 | -2.26 | -3.93 | -$512 |
| XLK big jump, out 15:56 | 790 | 49% | 36% | -0.50 ± 0.50 | -2.16 ± 0.50 | -2.42 | -4.73 | -7.30 | -$604 |
| SMH any jump, out 15:59 | 1,301 | 81% | 43% | +0.55 ± 0.79 | -1.73 ± 0.77 | -1.85 | -1.76 | -3.63 | -$676 |
| SMH any jump, out 15:56 | 1,339 | 83% | 39% | -0.23 ± 0.43 | -2.14 ± 0.43 | -2.98 | -5.15 | -8.72 | -$1,009 |
| SMH big jump, out 15:59 | 790 | 49% | 42% | +0.61 ± 1.10 | -1.81 ± 1.07 | -1.97 | -0.81 | -2.04 | -$269 |
| SMH big jump, out 15:56 | 812 | 51% | 37% | -0.31 ± 0.58 | -2.42 ± 0.59 | -2.53 | -4.11 | -6.32 | -$683 |
| The four funds together any jump, out 15:59 | 4,692 | 95% | 41% | +0.02 ± 0.34 | -2.08 ± 0.33 | -2.50 | -3.32 | -6.13 | -$758 |
| The four funds together any jump, out 15:56 | 4,740 | 95% | 38% | -0.18 ± 0.19 | -1.84 ± 0.19 | -3.00 | -6.40 | -11.40 | -$794 |
| The four funds together big jump, out 15:59 | 3,121 | 73% | 41% | +0.10 ± 0.44 | -2.13 ± 0.43 | -2.18 | -2.30 | -4.26 | -$465 |
| The four funds together big jump, out 15:56 | 3,149 | 74% | 37% | -0.24 ± 0.25 | -2.01 ± 0.25 | -2.57 | -5.18 | -8.36 | -$575 |

"Per trade" is the average over the whole period, ± two standard errors. "Together" rows count each symbol's trade.

## How big the jump is

The middle size of the first 3 seconds' move after 15:55:00, bp, and how often it is 1 bp or more.

| Year | QQQ | SPY | XLK | SMH |
|---|---|---|---|---|
| 2020 | 1.4 (65%) | 1.1 (52%) | 1.6 (54%) | 1.6 (63%) |
| 2021 | 1.1 (51%) | 0.7 (38%) | 1.1 (53%) | 2.0 (74%) |
| 2022 | 2.5 (80%) | 1.9 (68%) | 2.7 (78%) | 4.0 (86%) |
| 2023 | 2.4 (74%) | 1.5 (67%) | 2.8 (84%) | 4.3 (84%) |
| 2024 | 2.6 (80%) | 1.7 (67%) | 3.3 (83%) | 4.5 (88%) |
| 2025 | 2.4 (80%) | 1.8 (70%) | 3.4 (84%) | 5.2 (87%) |
| 2026 | 2.6 (82%) | 1.6 (66%) | 3.8 (91%) | 6.8 (94%) |

## What happens after the jump

Going with the jump from the last print at 15:55:03, before any cost: the move to 15:55:05, to 15:56:00 and to 15:59:00, bp, by size of jump. A description, not a trial.

| Days | Jump | Readings | To 15:55:05 | To 15:56:00 | To 15:59:00 |
|---|---|---|---|---|---|
| before May 2024 | 1 to 2 bp | 808 | +0.04 ± 0.10 | +0.58 ± 0.44 | +0.87 ± 0.71 |
| before May 2024 | 2 to 5 bp | 1,223 | +0.12 ± 0.10 | +0.64 ± 0.40 | +0.59 ± 0.67 |
| before May 2024 | 5 bp or more | 614 | +0.15 ± 0.17 | +0.68 ± 0.72 | +0.16 ± 1.09 |
| before May 2024 | under 1 bp (no trade) | 945 | +0.04 ± 0.08 | +0.46 ± 0.37 | +0.53 ± 0.64 |
| since May 2024 | 1 to 2 bp | 457 | +0.15 ± 0.13 | +0.05 ± 0.44 | -0.10 ± 0.68 |
| since May 2024 | 2 to 5 bp | 866 | +0.12 ± 0.12 | -0.21 ± 0.33 | -0.16 ± 0.62 |
| since May 2024 | 5 bp or more | 772 | +0.26 ± 0.18 | -0.12 ± 0.59 | +1.31 ± 1.15 |
| since May 2024 | under 1 bp (no trade) | 425 | +0.05 ± 0.13 | -0.12 ± 0.44 | -0.08 ± 0.79 |

## Checks

- Readings: 6,406 symbol-days with a price at 15:55:00, of which 6,342 have every price a trade needs. Middle number of prints: 1,622 in the 67 seconds around 15:55, 212 in the 4 seconds around 15:59.
- Weekdays with no reading for any symbol (holidays and half days) are left out. Requests sent: 13,229.
- Problems: 0
