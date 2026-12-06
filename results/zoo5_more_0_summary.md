# Zoo 5, more_0: 15 tests

Rules fixed before the run (top of research_zoo5.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE MDY (reference) | 0.52 | 0.23 | -0.51 | 2.12 |
| LIVE RSP (reference) | 0.48 | -0.16 | -1.25 | 2.21 |
| LIVE VTI (reference) | 1.02 | 0.38 | -0.61 | 2.06 |
| LIVE IJR (reference) | -0.01 | 0.23 | -0.44 | 2.24 |
| LIVE IWB (reference) | 1.10 | 0.66 | -0.32 | 2.05 |
| 216 MDY + pressure | 0.26 | 0.31 | -0.34 | 1.75 |
| 216 MDY + 60-min pressure | 0.36 | 0.03 | -0.61 | 1.72 |
| 216 MDY + pressure since the open | 0.29 | 0.54 | -0.07 | 1.63 |
| 216 RSP + pressure | 0.56 | 0.36 | -0.61 | 1.82 |
| 216 RSP + 60-min pressure | 0.54 | 0.24 | -0.70 | 1.77 |
| 216 RSP + pressure since the open | 0.52 | 0.34 | -0.62 | 1.70 |
| 216 VTI + pressure | 1.03 | 0.39 | -0.48 | 1.77 |
| 216 VTI + 60-min pressure | 0.99 | 0.40 | -0.47 | 1.73 |
| 216 VTI + pressure since the open | 0.86 | 0.20 | -0.63 | 1.65 |
| 216 IJR + pressure | 0.02 | 0.44 | -0.16 | 1.91 |
| 216 IJR + 60-min pressure | 0.09 | 0.25 | -0.36 | 1.86 |
| 216 IJR + pressure since the open | -0.05 | 0.49 | -0.13 | 1.84 |
| 216 IWB + pressure | 0.92 | 0.83 | 0.01 | 1.63 |
| 216 IWB + 60-min pressure | 0.85 | 0.74 | -0.09 | 1.57 |
| 216 IWB + pressure since the open | 0.87 | 0.33 | -0.47 | 1.43 |

## Against each fund's plain live rule

| Variant | Funds | Beats LIVE before May 2024 | Beats LIVE since | Both |
|---|---|---|---|---|
| + pressure | 5 | 3 | 5 | 3 |
| + 60-min pressure | 5 | 2 | 4 | 2 |
| + pressure since the open | 5 | 1 | 3 | 1 |
