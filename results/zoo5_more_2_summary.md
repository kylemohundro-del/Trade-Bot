# Zoo 5, more_2: 15 tests

Rules fixed before the run (top of research_zoo5.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE XLB (reference) | -0.59 | -0.44 | -1.31 | 2.22 |
| LIVE XLU (reference) | -0.26 | -0.70 | -1.52 | 2.29 |
| LIVE XLRE (reference) | -1.13 | -2.22 | -3.03 | 2.18 |
| LIVE XLC (reference) | 0.57 | -0.29 | -1.26 | 2.11 |
| LIVE IBB (reference) | 0.20 | 0.85 | 0.09 | 2.29 |
| 216 XLB + pressure | -0.79 | -0.14 | -0.92 | 1.91 |
| 216 XLB + 60-min pressure | -0.67 | 0.06 | -0.70 | 1.86 |
| 216 XLB + pressure since the open | -0.49 | -0.35 | -1.13 | 1.86 |
| 216 XLU + pressure | -0.44 | -0.59 | -1.34 | 2.01 |
| 216 XLU + 60-min pressure | -0.33 | -0.65 | -1.38 | 1.95 |
| 216 XLU + pressure since the open | -0.16 | -0.73 | -1.47 | 1.94 |
| 216 XLRE + pressure | -1.00 | -2.37 | -3.11 | 1.81 |
| 216 XLRE + 60-min pressure | -1.06 | -2.30 | -3.03 | 1.76 |
| 216 XLRE + pressure since the open | -1.05 | -2.25 | -2.96 | 1.75 |
| 216 XLC + pressure | 0.38 | -0.29 | -1.15 | 1.80 |
| 216 XLC + 60-min pressure | 0.18 | -0.29 | -1.18 | 1.78 |
| 216 XLC + pressure since the open | 0.50 | -0.38 | -1.28 | 1.74 |
| 216 IBB + pressure | 0.33 | 0.58 | -0.12 | 1.93 |
| 216 IBB + 60-min pressure | 0.27 | 0.27 | -0.40 | 1.89 |
| 216 IBB + pressure since the open | 0.28 | 1.17 | 0.50 | 1.88 |

## Against each fund's plain live rule

| Variant | Funds | Beats LIVE before May 2024 | Beats LIVE since | Both |
|---|---|---|---|---|
| + pressure | 5 | 2 | 3 | 0 |
| + 60-min pressure | 5 | 2 | 3 | 0 |
| + pressure since the open | 5 | 4 | 2 | 2 |
