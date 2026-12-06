# Same rules across 14 symbols (etfs3)

Unseen period starts 2024-05-01. Nothing was tuned. Costs $0.0045/share/side. Split-adjusted prices. Momentum exits at minute 385 (15:55, as the live bot does).

## Every sleeve

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| EFA momentum | -0.11 | 0.29 | 2.6% | -9% | +0.08% |
| EFA last-30min | -0.33 | -1.16 | -2.8% | -8% | +0.00% |
| EWJ momentum | -0.82 | 0.09 | 0.4% | -12% | +0.01% |
| EWJ last-30min | -1.70 | -2.32 | -6.4% | -16% | +0.00% |
| EWZ momentum | -0.26 | 0.73 | 9.0% | -22% | +0.51% |
| EWZ last-30min | -0.58 | -3.06 | -9.7% | -22% | +0.00% |
| FXI momentum | -1.11 | -0.59 | -5.7% | -17% | +0.00% |
| FXI last-30min | -2.31 | -4.20 | -12.7% | -29% | +0.00% |
| INDA momentum | -1.22 | -0.20 | -1.9% | -10% | +0.00% |
| INDA last-30min | -0.47 | -1.83 | -3.1% | -8% | +0.00% |
| EWY momentum | 0.59 | 0.90 | 8.3% | -10% | +0.79% |
| EWY last-30min | -0.41 | 1.22 | 7.3% | -5% | +1.43% |
| EWG momentum | -0.91 | -0.28 | -3.5% | -12% | +0.00% |
| EWG last-30min | -1.88 | -3.03 | -7.2% | -17% | +0.00% |
| IEF momentum | -0.56 | -1.07 | -7.3% | -21% | +0.00% |
| IEF last-30min | -1.79 | -3.70 | -2.9% | -7% | +0.00% |
| HYG momentum | -0.81 | -1.10 | -6.9% | -19% | +0.00% |
| HYG last-30min | -0.03 | -2.76 | -2.3% | -6% | +0.00% |
| LQD momentum | -0.49 | -0.31 | -2.9% | -10% | +0.00% |
| LQD last-30min | 0.20 | -2.00 | -2.0% | -5% | +0.00% |
| SLV momentum | -1.42 | 0.07 | 0.2% | -18% | +0.01% |
| SLV last-30min | -4.08 | -1.80 | -9.1% | -22% | +0.00% |
| UNG momentum | -1.88 | -0.77 | -8.6% | -31% | +0.00% |
| UNG last-30min | -4.20 | -4.89 | -19.0% | -42% | +0.00% |
| DBA momentum | -1.72 | -0.86 | -10.4% | -28% | +0.00% |
| DBA last-30min | -9.01 | -9.91 | -9.4% | -23% | +0.00% |
| XOP momentum | -0.27 | 0.34 | 3.6% | -16% | +0.11% |
| XOP last-30min | 0.45 | -1.43 | -7.1% | -21% | +0.00% |

## Cost stress: momentum sleeves with worse fills

Same trades, with extra slippage charged on every buy and sell (1 bp = 0.01% of the trade's value). Harsh costs for the gate: +1 bp for an ETF (ten times its usual spread cost), +3 bp for a single stock. The last column is the slippage at which the profit since May 2024 is gone.

| Sleeve | Sharpe since, as tested | +1 bp per side | +3 bp per side | Sharpe before May 2024 at +3 bp | Edge gone at |
|---|---|---|---|---|---|
| EFA momentum | 0.29 | -0.63 | -2.37 | -3.05 | about 0.3 bp |
| EWJ momentum | 0.09 | -0.57 | -1.86 | -3.71 | about 0.1 bp |
| EWZ momentum | 0.73 | 0.29 | -0.58 | -1.62 | about 1.7 bp |
| FXI momentum | -0.59 | -1.16 | -2.23 | -3.22 | no edge |
| INDA momentum | -0.20 | -1.26 | -3.22 | -4.13 | no edge |
| EWY momentum | 0.90 | 0.46 | -0.40 | -1.87 | about 2.1 bp |
| EWG momentum | -0.28 | -1.12 | -2.71 | -3.28 | no edge |
| IEF momentum | -1.07 | -3.47 | -7.27 | -6.21 | no edge |
| HYG momentum | -1.10 | -3.63 | -7.50 | -5.97 | no edge |
| LQD momentum | -0.31 | -2.18 | -5.36 | -5.46 | no edge |
| SLV momentum | 0.07 | -0.28 | -0.97 | -2.94 | about 0.2 bp |
| UNG momentum | -0.77 | -1.05 | -1.62 | -2.88 | no edge |
| DBA momentum | -0.86 | -1.80 | -3.56 | -4.51 | no edge |
| XOP momentum | 0.34 | -0.05 | -0.83 | -1.31 | about 0.9 bp |

## Portfolios (unlevered, each sleeve at 10%/yr risk)

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| All 28 sleeves, equal risk | -3.76 | -3.51 | -11.1% | -25% | +0.00% |
| Momentum sleeves only | -1.85 | -0.33 | -1.6% | -5% | +0.00% |
| Last-30min sleeves only | -3.82 | -5.78 | -19.8% | -43% | +0.00% |
| Sleeves with Sharpe > 0.5 before May 2024 (1) | 0.59 | 0.90 | 10.3% | -13% | +0.79% |

## Levered to the first-half Kelly leverage, scored on the unseen half

| Portfolio | Leverage | CAGR since | Max DD since | Median week | Weeks >= +7% | Worst week |
|---|---|---|---|---|---|---|
| Sleeves with Sharpe > 0.5 before May 2024 (1) | 5.9x (Kelly) | 49.0% | -57% | +0.64% | 16% | -17.3% |
| Sleeves with Sharpe > 0.5 before May 2024 (1) | 4.0x (capped 4x) | 37.3% | -43% | +0.45% | 9% | -11.9% |
| Sleeves with Sharpe > 0.5 before May 2024 (1) | 2.9x (half Kelly) | 28.8% | -34% | +0.35% | 6% | -8.9% |

Average correlation between sleeves (before May 2024): 0.09. Lower is better: it is what lets a portfolio's Sharpe beat its parts.

Momentum sleeve correlations (before May 2024):

|               |   EFA momentum |   EWJ momentum |   EWZ momentum |   FXI momentum |   INDA momentum |   EWY momentum |   EWG momentum |   IEF momentum |   HYG momentum |   LQD momentum |   SLV momentum |   UNG momentum |   DBA momentum |   XOP momentum |
|:--------------|---------------:|---------------:|---------------:|---------------:|----------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|
| EFA momentum  |           1    |           0.58 |           0.12 |           0.3  |            0.31 |           0.45 |           0.66 |           0.04 |           0.23 |           0.03 |           0.06 |           0.01 |          -0.02 |           0.11 |
| EWJ momentum  |           0.58 |           1    |           0.13 |           0.27 |            0.27 |           0.38 |           0.4  |           0.05 |           0.22 |           0.04 |           0.08 |           0.02 |          -0.02 |           0.08 |
| EWZ momentum  |           0.12 |           0.13 |           1    |           0.14 |            0.17 |           0.17 |           0.09 |           0.04 |           0.13 |           0.1  |           0.02 |          -0.02 |           0.06 |           0.07 |
| FXI momentum  |           0.3  |           0.27 |           0.14 |           1    |            0.3  |           0.38 |           0.22 |           0.06 |           0.16 |           0    |           0.02 |           0.01 |           0.06 |           0.09 |
| INDA momentum |           0.31 |           0.27 |           0.17 |           0.3  |            1    |           0.4  |           0.24 |           0.06 |           0.19 |           0.11 |           0.06 |           0    |           0.03 |           0.03 |
| EWY momentum  |           0.45 |           0.38 |           0.17 |           0.38 |            0.4  |           1    |           0.35 |           0.05 |           0.21 |           0.02 |           0.08 |           0    |           0.04 |           0.09 |
| EWG momentum  |           0.66 |           0.4  |           0.09 |           0.22 |            0.24 |           0.35 |           1    |           0.07 |           0.21 |           0.07 |           0.05 |           0    |          -0.01 |           0.1  |
| IEF momentum  |           0.04 |           0.05 |           0.04 |           0.06 |            0.06 |           0.05 |           0.07 |           1    |           0.05 |           0.48 |           0.05 |           0.02 |           0.02 |           0.06 |
| HYG momentum  |           0.23 |           0.22 |           0.13 |           0.16 |            0.19 |           0.21 |           0.21 |           0.05 |           1    |           0.13 |           0.05 |          -0.02 |           0.01 |           0.14 |
| LQD momentum  |           0.03 |           0.04 |           0.1  |           0    |            0.11 |           0.02 |           0.07 |           0.48 |           0.13 |           1    |           0.05 |          -0.03 |           0.01 |           0.05 |
| SLV momentum  |           0.06 |           0.08 |           0.02 |           0.02 |            0.06 |           0.08 |           0.05 |           0.05 |           0.05 |           0.05 |           1    |          -0    |          -0    |           0.03 |
| UNG momentum  |           0.01 |           0.02 |          -0.02 |           0.01 |            0    |           0    |           0    |           0.02 |          -0.02 |          -0.03 |          -0    |           1    |           0.03 |           0    |
| DBA momentum  |          -0.02 |          -0.02 |           0.06 |           0.06 |            0.03 |           0.04 |          -0.01 |           0.02 |           0.01 |           0.01 |          -0    |           0.03 |           1    |           0.06 |
| XOP momentum  |           0.11 |           0.08 |           0.07 |           0.09 |            0.03 |           0.09 |           0.1  |           0.06 |           0.14 |           0.05 |           0.03 |           0    |           0.06 |           1    |

