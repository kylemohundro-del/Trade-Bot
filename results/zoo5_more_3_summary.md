# Zoo 5, more_3: 15 tests

Rules fixed before the run (top of research_zoo5.py). Split at 2024-05-01.

| Test | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| LIVE KBE (reference) | -0.74 | 0.43 | -0.09 | 2.20 |
| LIVE XHB (reference) | 0.36 | 1.13 | 0.63 | 2.17 |
| LIVE XRT (reference) | -0.22 | -0.08 | -0.74 | 2.25 |
| LIVE ITB (reference) | 0.30 | 1.29 | 0.78 | 2.16 |
| LIVE IYR (reference) | -0.67 | -1.19 | -2.15 | 2.36 |
| 216 KBE + pressure | -0.72 | 0.77 | 0.30 | 1.87 |
| 216 KBE + 60-min pressure | -0.74 | 0.82 | 0.34 | 1.83 |
| 216 KBE + pressure since the open | -0.65 | 0.47 | -0.02 | 1.84 |
| 216 XHB + pressure | 0.36 | 1.14 | 0.70 | 1.83 |
| 216 XHB + 60-min pressure | 0.54 | 1.05 | 0.62 | 1.77 |
| 216 XHB + pressure since the open | 0.42 | 1.01 | 0.58 | 1.76 |
| 216 XRT + pressure | -0.26 | 0.17 | -0.44 | 1.90 |
| 216 XRT + 60-min pressure | -0.38 | -0.33 | -0.94 | 1.86 |
| 216 XRT + pressure since the open | -0.41 | -0.49 | -1.08 | 1.85 |
| 216 ITB + pressure | 0.33 | 1.30 | 0.86 | 1.82 |
| 216 ITB + 60-min pressure | 0.26 | 1.64 | 1.21 | 1.78 |
| 216 ITB + pressure since the open | 0.18 | 1.24 | 0.79 | 1.79 |
| 216 IYR + pressure | -0.54 | -1.00 | -1.86 | 2.01 |
| 216 IYR + 60-min pressure | -0.64 | -0.90 | -1.74 | 1.96 |
| 216 IYR + pressure since the open | -0.65 | -1.19 | -2.03 | 1.97 |

## Against each fund's plain live rule

| Variant | Funds | Beats LIVE before May 2024 | Beats LIVE since | Both |
|---|---|---|---|---|
| + pressure | 5 | 4 | 5 | 4 |
| + 60-min pressure | 5 | 3 | 3 | 2 |
| + pressure since the open | 5 | 3 | 2 | 2 |
