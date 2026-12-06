# Zoo 5, more_7: 15 tests

Rules fixed before the run (top of research_zoo5.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE HYG (reference) | -1.17 | -1.70 | -4.63 | 2.28 |
| LIVE LQD (reference) | -0.66 | -0.59 | -2.87 | 2.04 |
| LIVE SLV (reference) | -1.94 | 0.14 | -0.30 | 1.96 |
| LIVE USO (reference) | -0.89 | -1.29 | -1.89 | 2.11 |
| LIVE TQQQ (reference) | 1.62 | 1.16 | 0.93 | 1.94 |
| 216 HYG + pressure | -0.85 | -1.88 | -4.48 | 1.87 |
| 216 HYG + 60-min pressure | -0.93 | -1.67 | -4.17 | 1.80 |
| 216 HYG + pressure since the open | -1.11 | -1.25 | -3.71 | 1.76 |
| 216 LQD + pressure | -0.55 | -0.39 | -2.55 | 1.68 |
| 216 LQD + 60-min pressure | -0.48 | -0.60 | -2.67 | 1.62 |
| 216 LQD + pressure since the open | -0.59 | -0.47 | -2.45 | 1.52 |
| 216 SLV + pressure | -1.66 | 0.19 | -0.20 | 1.61 |
| 216 SLV + 60-min pressure | -1.61 | 0.32 | -0.06 | 1.57 |
| 216 SLV + pressure since the open | -1.63 | -0.17 | -0.61 | 1.57 |
| 216 USO + pressure | -0.54 | -1.41 | -1.96 | 1.76 |
| 216 USO + 60-min pressure | -0.64 | -1.31 | -1.86 | 1.73 |
| 216 USO + pressure since the open | -0.64 | -1.06 | -1.61 | 1.68 |
| 216 TQQQ + pressure | 1.57 | 1.31 | 1.11 | 1.79 |
| 216 TQQQ + 60-min pressure | 1.74 | 1.31 | 1.11 | 1.76 |
| 216 TQQQ + pressure since the open | 1.69 | 1.33 | 1.10 | 1.80 |

## Against each fund's plain live rule

| Variant | Funds | Beats LIVE before May 2024 | Beats LIVE since | Both |
|---|---|---|---|---|
| + pressure | 5 | 4 | 3 | 2 |
| + 60-min pressure | 5 | 5 | 3 | 3 |
| + pressure since the open | 5 | 5 | 4 | 4 |
