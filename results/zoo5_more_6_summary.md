# Zoo 5, more_6: 15 tests

Rules fixed before the run (top of research_zoo5.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE FXI (reference) | -1.44 | -0.49 | -1.16 | 1.75 |
| LIVE EWJ (reference) | -1.26 | 0.09 | -0.71 | 1.82 |
| LIVE EWZ (reference) | -0.53 | 0.62 | 0.04 | 2.20 |
| LIVE EWG (reference) | -1.43 | -0.46 | -1.49 | 1.88 |
| LIVE EWU (reference) | -1.80 | -1.17 | -2.49 | 1.92 |
| 216 FXI + pressure | -1.39 | -0.40 | -1.02 | 1.49 |
| 216 FXI + 60-min pressure | -1.22 | -0.42 | -1.01 | 1.45 |
| 216 FXI + pressure since the open | -1.40 | -0.40 | -1.00 | 1.46 |
| 216 EWJ + pressure | -1.14 | 0.19 | -0.52 | 1.50 |
| 216 EWJ + 60-min pressure | -1.31 | 0.29 | -0.41 | 1.46 |
| 216 EWJ + pressure since the open | -1.37 | 0.25 | -0.44 | 1.39 |
| 216 EWZ + pressure | -0.68 | 0.62 | 0.11 | 1.86 |
| 216 EWZ + 60-min pressure | -0.54 | 0.53 | 0.03 | 1.81 |
| 216 EWZ + pressure since the open | -0.61 | 0.67 | 0.18 | 1.77 |
| 216 EWG + pressure | -1.26 | 0.11 | -0.77 | 1.47 |
| 216 EWG + 60-min pressure | -1.28 | 0.17 | -0.66 | 1.41 |
| 216 EWG + pressure since the open | -1.01 | -0.08 | -0.91 | 1.30 |
| 216 EWU + pressure | -1.83 | -1.00 | -2.20 | 1.54 |
| 216 EWU + 60-min pressure | -1.47 | -1.05 | -2.22 | 1.47 |
| 216 EWU + pressure since the open | -1.54 | -0.79 | -1.96 | 1.35 |

## Against each fund's plain live rule

| Variant | Funds | Beats LIVE before May 2024 | Beats LIVE since | Both |
|---|---|---|---|---|
| + pressure | 5 | 3 | 5 | 3 |
| + 60-min pressure | 5 | 3 | 4 | 3 |
| + pressure since the open | 5 | 3 | 5 | 3 |
