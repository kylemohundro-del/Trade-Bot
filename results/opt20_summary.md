# Studies 224 to 243: twenty options strategies, QQQ and SPY

Real minute quotes (Databento OPRA) 2022-11-14 to 2026-12-04; halves split at 2024-11-22. Rules written before the run (top of research_options20.py). r = profit per dollar at risk. Sharpe: the daily series at 5% of the bankroll at risk per trade, the luck bar's own measure. Alpaca costs unless marked.

| Strategy | Symbol | Trades | Win % | Avg r, first half | Avg r, second half | Avg r, second half at Schwab costs | Sharpe, first half | Sharpe, second half | $ per trade (1 lot) | Worst r | Skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S01 same-day iron condor, 10:00 to 15:30 | QQQ | 1010 | 69% | -0.012 | -0.010 | -0.034 | -0.59 | -0.52 | -4 | -1.51 | 7 |
| S01 same-day iron condor, 10:00 to 15:30 | SPY | 1012 | 70% | -0.008 | -0.016 | -0.036 | -0.51 | -1.02 | -6 | -1.46 | 6 |
| S02 same-day iron butterfly, 10:00 to 15:30 | QQQ | 1014 | 52% | -0.048 | -0.077 | -0.121 | -1.21 | -1.96 | -13 | -2.96 | 3 |
| S02 same-day iron butterfly, 10:00 to 15:30 | SPY | 1013 | 55% | -0.018 | -0.063 | -0.095 | -0.57 | -2.02 | -11 | -3.49 | 5 |
| S03 same-day iron condor over lunch, 11:30 to 13:30 | QQQ | 1011 | 68% | -0.001 | -0.013 | -0.037 | -0.18 | -1.37 | -3 | -1.28 | 6 |
| S03 same-day iron condor over lunch, 11:30 to 13:30 | SPY | 1009 | 66% | -0.004 | -0.012 | -0.033 | -0.68 | -1.63 | -4 | -1.19 | 9 |
| S04 same-day iron butterfly at the open, 9:45 to 10:30 | QQQ | 1011 | 52% | -0.051 | -0.024 | -0.078 | -4.97 | -1.30 | -8 | -0.84 | 6 |
| S04 same-day iron butterfly at the open, 9:45 to 10:30 | SPY | 1012 | 58% | -0.014 | -0.015 | -0.052 | -1.94 | -1.86 | -4 | -0.60 | 6 |
| S05 same-day iron condor, last hour, 14:30 to 15:30 | QQQ | 995 | 69% | +0.004 | -0.003 | -0.025 | 0.71 | -0.45 | +0 | -0.95 | 22 |
| S05 same-day iron condor, last hour, 14:30 to 15:30 | SPY | 1001 | 72% | +0.005 | -0.002 | -0.021 | 1.01 | -0.41 | +0 | -0.85 | 17 |
| S06 weekly put spread, week start to expiry | QQQ | 199 | 82% | +0.039 | -0.039 | -0.043 | 1.45 | -0.90 | -20 | -1.03 | 13 |
| S06 weekly put spread, week start to expiry | SPY | 209 | 87% | +0.017 | +0.004 | +0.001 | 0.96 | 0.16 | +11 | -1.02 | 3 |
| S07 weekly iron condor, week start to expiry | QQQ | 176 | 68% | -0.014 | -0.062 | -0.069 | -0.27 | -0.91 | -41 | -1.54 | 36 |
| S07 weekly iron condor, week start to expiry | SPY | 159 | 74% | +0.014 | -0.035 | -0.041 | 0.38 | -0.75 | -15 | -1.02 | 53 |
| S08 overnight iron butterfly, 15:50 to 9:45 | QQQ | 985 | 54% | -0.037 | -0.056 | -0.076 | -2.72 | -3.01 | -25 | -1.69 | 31 |
| S08 overnight iron butterfly, 15:50 to 9:45 | SPY | 986 | 61% | -0.003 | -0.018 | -0.032 | -0.29 | -1.32 | -8 | -1.24 | 31 |
| S09 weekend and holiday iron butterfly, 15:50 to 9:45 | QQQ | 207 | 57% | -0.022 | -0.072 | -0.093 | -0.73 | -1.45 | -25 | -1.43 | 18 |
| S09 weekend and holiday iron butterfly, 15:50 to 9:45 | SPY | 209 | 64% | +0.015 | -0.021 | -0.036 | 0.78 | -0.55 | -4 | -1.20 | 16 |
| S10 weekly straddle bought for the day, 9:45 to 15:50 | QQQ | 1003 | 20% | -0.058 | -0.039 | -0.043 | -9.83 | -5.08 | -52 | -0.37 | 14 |
| S10 weekly straddle bought for the day, 9:45 to 15:50 | SPY | 998 | 27% | -0.023 | -0.027 | -0.033 | -3.86 | -3.16 | -23 | -0.44 | 20 |
| S11 straddle or butterfly by implied vs recent moves | QQQ | 453 | 43% | -0.086 | -0.152 | -0.189 | -1.28 | -2.46 | -27 | -1.77 | 0 |
| S11 straddle or butterfly by implied vs recent moves | SPY | 456 | 47% | -0.109 | -0.090 | -0.121 | -2.09 | -1.56 | -24 | -3.49 | 1 |
| S12 straddle momentum, last 20 days | QQQ | 1005 | 43% | -0.088 | -0.056 | -0.088 | -2.20 | -1.45 | -20 | -1.77 | 2 |
| S12 straddle momentum, last 20 days | SPY | 1005 | 46% | -0.074 | -0.041 | -0.065 | -2.16 | -1.02 | -16 | -3.49 | 3 |
| S13 straddle the day after a shock | QQQ | 41 | 34% | -0.249 | +0.117 | +0.107 | -1.74 | 0.40 | +52 | -0.75 | 0 |
| S13 straddle the day after a shock | SPY | 49 | 16% | -0.261 | -0.056 | -0.068 | -2.25 | -0.25 | +1 | -0.73 | 0 |
| S14 straddle after a fast first half hour | QQQ | 357 | 36% | -0.060 | -0.051 | -0.068 | -0.71 | -0.83 | -21 | -0.79 | 0 |
| S14 straddle after a fast first half hour | SPY | 163 | 37% | -0.006 | +0.027 | +0.006 | -0.04 | 0.28 | +1 | -0.74 | 0 |
| S15 iron condor after a quiet first half hour | QQQ | 62 | 66% | -0.013 | +0.112 | +0.084 | -0.22 | 2.05 | +8 | -1.01 | 0 |
| S15 iron condor after a quiet first half hour | SPY | 168 | 68% | -0.003 | -0.019 | -0.040 | -0.08 | -0.44 | -6 | -1.04 | 2 |
| S16 straddle, delta-hedged every 30 minutes | QQQ | 1016 | 30% | -0.119 | -0.067 | -0.122 | -7.15 | -3.26 | -28 | -0.74 | 1 |
| S16 straddle, delta-hedged every 30 minutes | SPY | 1018 | 29% | -0.121 | -0.055 | -0.128 | -7.82 | -2.78 | -22 | -0.80 | 0 |
| S17 same-day vs next-day calendar | QQQ | 1013 | 48% | -0.091 | -0.080 | -0.121 | -3.46 | -3.13 | -24 | -1.55 | 4 |
| S17 same-day vs next-day calendar | SPY | 1018 | 50% | -0.057 | -0.072 | -0.125 | -2.16 | -2.89 | -14 | -2.77 | 0 |
| S18 delta-hedged skew trade | QQQ | 1014 | 41% | -0.021 | -0.016 | -0.039 | -2.43 | -1.32 | -9 | -0.55 | 3 |
| S18 delta-hedged skew trade | SPY | 1015 | 44% | -0.015 | -0.012 | -0.033 | -2.19 | -1.33 | -7 | -0.48 | 3 |
| S19 call on Fed days, 10:00 to 13:55 | QQQ | 32 | 34% | -0.020 | -0.134 | -0.146 | -0.23 | -1.31 | -18 | -0.65 | 0 |
| S19 call on Fed days, 10:00 to 13:55 | SPY | 32 | 34% | -0.036 | -0.153 | -0.167 | -0.50 | -1.46 | -21 | -0.68 | 0 |
| S20 iron butterfly over the Fed statement, 13:50 to 14:30 | QQQ | 32 | 66% | +0.006 | +0.013 | -0.042 | 0.15 | 0.19 | +3 | -0.57 | 0 |
| S20 iron butterfly over the Fed statement, 13:50 to 14:30 | SPY | 32 | 69% | -0.011 | +0.002 | -0.037 | -0.20 | 0.03 | -2 | -0.66 | 0 |

Positive on both halves and at Schwab costs on the second half: S06.

## Data checks

- QQQ part 1: 2022-11-14 to 2023-11-17, 6,288 trade rows, 0 exits at intrinsic value (no quote), 12 lookups of contracts not downloaded
- QQQ part 2: 2023-11-20 to 2024-11-22, 6,282 trade rows, 4 exits at intrinsic value (no quote), 76 lookups of contracts not downloaded
- QQQ part 3: 2024-11-25 to 2025-12-01, 6,262 trade rows, 0 exits at intrinsic value (no quote), 90 lookups of contracts not downloaded
- QQQ part 4: 2025-12-02 to 2026-12-04, 6,440 trade rows, 0 exits at intrinsic value (no quote), 80 lookups of contracts not downloaded
- SPY part 1: 2022-11-14 to 2023-11-17, 6,236 trade rows, 0 exits at intrinsic value (no quote), 14 lookups of contracts not downloaded
- SPY part 2: 2023-11-20 to 2024-11-22, 6,278 trade rows, 0 exits at intrinsic value (no quote), 162 lookups of contracts not downloaded
- SPY part 3: 2024-11-25 to 2025-12-01, 6,288 trade rows, 0 exits at intrinsic value (no quote), 76 lookups of contracts not downloaded
- SPY part 4: 2025-12-02 to 2026-12-04, 6,324 trade rows, 0 exits at intrinsic value (no quote), 54 lookups of contracts not downloaded
