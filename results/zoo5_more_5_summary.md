# Zoo 5, more_5: 15 tests

Rules fixed before the run (top of research_zoo5.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE TAN (reference) | -0.03 | -0.57 | -0.96 | 2.11 |
| LIVE ICLN (reference) | -3.30 | -2.35 | -2.98 | 1.95 |
| LIVE JETS (reference) | -0.93 | -0.70 | -1.20 | 2.04 |
| LIVE VNQ (reference) | -0.60 | -1.79 | -2.80 | 2.37 |
| LIVE VWO (reference) | -1.05 | -0.10 | -0.95 | 1.94 |
| 216 TAN + pressure | 0.01 | -0.92 | -1.27 | 1.71 |
| 216 TAN + 60-min pressure | 0.15 | -0.69 | -1.03 | 1.65 |
| 216 TAN + pressure since the open | 0.01 | -0.76 | -1.10 | 1.62 |
| 216 ICLN + pressure | -2.52 | -2.03 | -2.57 | 1.51 |
| 216 ICLN + 60-min pressure | -2.52 | -1.84 | -2.38 | 1.50 |
| 216 ICLN + pressure since the open | -2.49 | -2.32 | -2.85 | 1.45 |
| 216 JETS + pressure | -0.76 | -0.36 | -0.81 | 1.52 |
| 216 JETS + 60-min pressure | -0.90 | -0.60 | -1.04 | 1.53 |
| 216 JETS + pressure since the open | -0.82 | -0.42 | -0.88 | 1.57 |
| 216 VNQ + pressure | -0.57 | -1.60 | -2.53 | 2.04 |
| 216 VNQ + 60-min pressure | -0.65 | -1.58 | -2.49 | 2.02 |
| 216 VNQ + pressure since the open | -0.62 | -1.80 | -2.73 | 2.07 |
| 216 VWO + pressure | -0.98 | 0.22 | -0.53 | 1.64 |
| 216 VWO + 60-min pressure | -1.01 | 0.33 | -0.41 | 1.59 |
| 216 VWO + pressure since the open | -1.32 | 0.07 | -0.65 | 1.57 |

## Against each fund's plain live rule

| Variant | Funds | Beats LIVE before May 2024 | Beats LIVE since | Both |
|---|---|---|---|---|
| + pressure | 5 | 5 | 4 | 4 |
| + 60-min pressure | 5 | 4 | 4 | 3 |
| + pressure since the open | 5 | 3 | 3 | 2 |
