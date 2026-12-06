# Zoo 5, more_1: 15 tests

Rules fixed before the run (top of research_zoo5.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE IWD (reference) | -0.20 | 0.04 | -1.21 | 2.25 |
| LIVE IWF (reference) | 1.46 | 0.90 | 0.19 | 1.99 |
| LIVE IWN (reference) | 0.11 | 0.20 | -0.51 | 2.28 |
| LIVE IWO (reference) | 0.63 | -0.63 | -1.29 | 2.27 |
| LIVE XLP (reference) | -0.78 | -0.49 | -1.57 | 2.27 |
| 216 IWD + pressure | -0.11 | 0.20 | -0.88 | 1.84 |
| 216 IWD + 60-min pressure | -0.15 | 0.01 | -1.07 | 1.78 |
| 216 IWD + pressure since the open | -0.06 | -0.14 | -1.24 | 1.69 |
| 216 IWF + pressure | 1.53 | 0.91 | 0.28 | 1.62 |
| 216 IWF + 60-min pressure | 1.57 | 1.05 | 0.44 | 1.58 |
| 216 IWF + pressure since the open | 1.44 | 1.07 | 0.49 | 1.49 |
| 216 IWN + pressure | -0.16 | 0.13 | -0.49 | 1.87 |
| 216 IWN + 60-min pressure | -0.05 | -0.08 | -0.70 | 1.81 |
| 216 IWN + pressure since the open | -0.01 | 0.06 | -0.55 | 1.71 |
| 216 IWO + pressure | 0.45 | -0.69 | -1.26 | 1.76 |
| 216 IWO + 60-min pressure | 0.44 | -0.91 | -1.48 | 1.71 |
| 216 IWO + pressure since the open | 0.45 | -0.47 | -0.98 | 1.54 |
| 216 XLP + pressure | -0.55 | -0.36 | -1.36 | 1.91 |
| 216 XLP + 60-min pressure | -0.61 | -0.33 | -1.28 | 1.88 |
| 216 XLP + pressure since the open | -0.71 | -0.57 | -1.55 | 1.92 |

## Against each fund's plain live rule

| Variant | Funds | Beats LIVE before May 2024 | Beats LIVE since | Both |
|---|---|---|---|---|
| + pressure | 5 | 3 | 3 | 3 |
| + 60-min pressure | 5 | 3 | 2 | 2 |
| + pressure since the open | 5 | 2 | 2 | 0 |
