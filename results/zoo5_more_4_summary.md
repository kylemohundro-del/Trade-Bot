# Zoo 5, more_4: 15 tests

Rules fixed before the run (top of research_zoo5.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE IGV (reference) | 0.74 | 0.63 | 0.06 | 2.08 |
| LIVE XOP (reference) | -0.57 | 0.17 | -0.33 | 2.15 |
| LIVE OIH (reference) | -0.62 | 0.65 | 0.21 | 2.22 |
| LIVE GDXJ (reference) | 0.80 | 0.62 | 0.24 | 2.07 |
| LIVE XME (reference) | -0.59 | -0.67 | -1.19 | 2.28 |
| 216 IGV + pressure | 0.75 | 0.57 | 0.07 | 1.68 |
| 216 IGV + 60-min pressure | 0.71 | 0.64 | 0.15 | 1.63 |
| 216 IGV + pressure since the open | 0.67 | 0.63 | 0.12 | 1.56 |
| 216 XOP + pressure | -0.53 | 0.26 | -0.19 | 1.88 |
| 216 XOP + 60-min pressure | -0.57 | 0.07 | -0.40 | 1.87 |
| 216 XOP + pressure since the open | -0.53 | -0.18 | -0.65 | 1.91 |
| 216 OIH + pressure | -0.51 | 0.73 | 0.34 | 1.82 |
| 216 OIH + 60-min pressure | -0.51 | 0.89 | 0.50 | 1.80 |
| 216 OIH + pressure since the open | -0.42 | 0.74 | 0.34 | 1.81 |
| 216 GDXJ + pressure | 0.72 | 0.41 | 0.06 | 1.81 |
| 216 GDXJ + 60-min pressure | 0.74 | 0.47 | 0.13 | 1.78 |
| 216 GDXJ + pressure since the open | 0.89 | 0.47 | 0.11 | 1.82 |
| 216 XME + pressure | -0.52 | -0.43 | -0.89 | 1.93 |
| 216 XME + 60-min pressure | -0.56 | -0.64 | -1.09 | 1.90 |
| 216 XME + pressure since the open | -0.65 | -0.27 | -0.73 | 1.90 |

## Against each fund's plain live rule

| Variant | Funds | Beats LIVE before May 2024 | Beats LIVE since | Both |
|---|---|---|---|---|
| + pressure | 5 | 4 | 3 | 3 |
| + 60-min pressure | 5 | 2 | 3 | 2 |
| + pressure since the open | 5 | 3 | 3 | 1 |
