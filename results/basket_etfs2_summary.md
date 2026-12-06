# Same rules across 13 symbols (etfs2)

Unseen period starts 2024-05-01. Nothing was tuned. Costs $0.0045/share/side. Split-adjusted prices. Momentum exits at minute 385 (15:55, as the live bot does).

## Every sleeve

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| XLY momentum | 0.23 | 0.89 | 10.5% | -10% | +0.76% |
| XLY last-30min | 0.17 | -1.38 | -5.8% | -14% | +0.00% |
| XLV momentum | -0.32 | -1.03 | -14.8% | -37% | +0.00% |
| XLV last-30min | -0.47 | 0.98 | 3.0% | -4% | +0.93% |
| XLI momentum | -0.45 | 0.09 | 0.2% | -24% | +0.01% |
| XLI last-30min | 0.01 | -1.19 | -4.2% | -11% | +0.00% |
| XLP momentum | -0.38 | -0.33 | -5.5% | -24% | +0.00% |
| XLP last-30min | -1.00 | 0.76 | 2.2% | -4% | +0.55% |
| XLU momentum | -0.39 | -0.74 | -11.9% | -34% | +0.00% |
| XLU last-30min | -0.50 | -0.27 | -1.1% | -6% | +0.00% |
| XLB momentum | -0.49 | -0.17 | -3.3% | -24% | +0.00% |
| XLB last-30min | -0.47 | -0.89 | -3.2% | -10% | +0.00% |
| XLRE momentum | -0.72 | -1.75 | -24.2% | -52% | +0.00% |
| XLRE last-30min | -0.21 | -0.20 | -0.9% | -12% | +0.00% |
| XLC momentum | 0.89 | -0.42 | -6.2% | -30% | +0.00% |
| XLC last-30min | -0.48 | -0.90 | -3.3% | -11% | +0.00% |
| SOXX momentum | 1.32 | 1.14 | 14.5% | -7% | +1.26% |
| SOXX last-30min | 1.22 | -1.39 | -11.7% | -41% | +0.00% |
| IBB momentum | 0.08 | 1.00 | 13.3% | -11% | +0.96% |
| IBB last-30min | 0.75 | 0.03 | 0.0% | -6% | +0.00% |
| XBI momentum | 0.37 | 0.09 | 0.3% | -18% | +0.01% |
| XBI last-30min | 2.14 | 0.20 | 0.9% | -8% | +0.04% |
| KRE momentum | -0.41 | 0.56 | 8.1% | -18% | +0.30% |
| KRE last-30min | 0.11 | -0.43 | -2.4% | -14% | +0.00% |
| ARKK momentum | 0.58 | 0.13 | 0.9% | -14% | +0.02% |
| ARKK last-30min | 0.31 | -1.43 | -8.9% | -22% | +0.00% |

## Cost stress: momentum sleeves with worse fills

Same trades, with extra slippage charged on every buy and sell (1 bp = 0.01% of the trade's value). Harsh costs for the gate: +1 bp for an ETF (ten times its usual spread cost), +3 bp for a single stock. The last column is the slippage at which the profit since May 2024 is gone.

| Sleeve | Sharpe since, as tested | +1 bp per side | +3 bp per side | Sharpe before May 2024 at +3 bp | Edge gone at |
|---|---|---|---|---|---|
| XLY momentum | 0.89 | 0.24 | -1.03 | -1.93 | about 1.4 bp |
| XLV momentum | -1.03 | -1.78 | -3.18 | -2.71 | no edge |
| XLI momentum | 0.09 | -0.55 | -1.78 | -2.68 | about 0.1 bp |
| XLP momentum | -0.33 | -1.20 | -2.86 | -3.01 | no edge |
| XLU momentum | -0.74 | -1.41 | -2.69 | -2.39 | no edge |
| XLB momentum | -0.17 | -0.88 | -2.27 | -2.63 | no edge |
| XLRE momentum | -1.75 | -2.42 | -3.67 | -2.70 | no edge |
| XLC momentum | -0.42 | -1.21 | -2.74 | -0.92 | no edge |
| SOXX momentum | 1.14 | 0.85 | 0.26 | 0.07 | about 3.9 bp |
| IBB momentum | 1.00 | 0.43 | -0.70 | -1.55 | about 1.8 bp |
| XBI momentum | 0.09 | -0.34 | -1.21 | -0.79 | about 0.2 bp |
| KRE momentum | 0.56 | 0.17 | -0.62 | -1.75 | about 1.4 bp |
| ARKK momentum | 0.13 | -0.19 | -0.82 | -0.43 | about 0.4 bp |

## Portfolios (unlevered, each sleeve at 10%/yr risk)

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| All 26 sleeves, equal risk | 0.16 | -0.69 | -2.5% | -8% | +0.00% |
| Momentum sleeves only | -0.00 | -0.12 | -0.7% | -5% | +0.00% |
| Last-30min sleeves only | 0.19 | -1.07 | -4.4% | -13% | +0.00% |
| Sleeves with Sharpe > 0.5 before May 2024 (6) | 2.03 | -0.27 | -1.5% | -13% | +0.00% |

## Levered to the first-half Kelly leverage, scored on the unseen half

| Portfolio | Leverage | CAGR since | Max DD since | Median week | Weeks >= +7% | Worst week |
|---|---|---|---|---|---|---|
| All 26 sleeves, equal risk | 3.3x (Kelly) | -8.6% | -24% | -0.13% | 1% | -4.4% |
| All 26 sleeves, equal risk | 3.3x (capped 4x) | -8.6% | -24% | -0.13% | 1% | -4.4% |
| All 26 sleeves, equal risk | 1.7x (half Kelly) | -4.2% | -13% | -0.06% | 0% | -2.2% |
| Last-30min sleeves only | 2.7x (Kelly) | -11.6% | -30% | -0.24% | 0% | -6.6% |
| Last-30min sleeves only | 2.7x (capped 4x) | -11.6% | -30% | -0.24% | 0% | -6.6% |
| Last-30min sleeves only | 1.3x (half Kelly) | -5.8% | -16% | -0.12% | 0% | -3.3% |
| Sleeves with Sharpe > 0.5 before May 2024 (6) | 34.9x (Kelly) | -85.3% | -100% | -3.05% | 32% | -56.3% |
| Sleeves with Sharpe > 0.5 before May 2024 (6) | 4.0x (capped 4x) | -7.1% | -44% | -0.06% | 1% | -7.2% |
| Sleeves with Sharpe > 0.5 before May 2024 (6) | 17.5x (half Kelly) | -45.0% | -95% | -0.82% | 24% | -30.1% |

Average correlation between sleeves (before May 2024): 0.19. Lower is better: it is what lets a portfolio's Sharpe beat its parts.

Momentum sleeve correlations (before May 2024):

|               |   XLY momentum |   XLV momentum |   XLI momentum |   XLP momentum |   XLU momentum |   XLB momentum |   XLRE momentum |   XLC momentum |   SOXX momentum |   IBB momentum |   XBI momentum |   KRE momentum |   ARKK momentum |
|:--------------|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|----------------:|---------------:|----------------:|---------------:|---------------:|---------------:|----------------:|
| XLY momentum  |           1    |           0.25 |           0.35 |           0.17 |           0.02 |           0.31 |            0.15 |           0.39 |            0.28 |           0.28 |           0.21 |           0.17 |            0.31 |
| XLV momentum  |           0.25 |           1    |           0.28 |           0.3  |           0.16 |           0.23 |            0.17 |           0.19 |            0.14 |           0.41 |           0.21 |           0.13 |            0.09 |
| XLI momentum  |           0.35 |           0.28 |           1    |           0.25 |           0.12 |           0.49 |            0.2  |           0.26 |            0.23 |           0.19 |           0.12 |           0.3  |            0.15 |
| XLP momentum  |           0.17 |           0.3  |           0.25 |           1    |           0.31 |           0.2  |            0.25 |           0.17 |            0.08 |           0.12 |           0.03 |           0.08 |            0.02 |
| XLU momentum  |           0.02 |           0.16 |           0.12 |           0.31 |           1    |           0.14 |            0.27 |           0.05 |            0.02 |           0.09 |           0.03 |           0.12 |           -0.02 |
| XLB momentum  |           0.31 |           0.23 |           0.49 |           0.2  |           0.14 |           1    |            0.12 |           0.24 |            0.24 |           0.2  |           0.13 |           0.29 |            0.16 |
| XLRE momentum |           0.15 |           0.17 |           0.2  |           0.25 |           0.27 |           0.12 |            1    |           0.14 |            0.06 |           0.09 |           0.07 |           0.13 |            0.01 |
| XLC momentum  |           0.39 |           0.19 |           0.26 |           0.17 |           0.05 |           0.24 |            0.14 |           1    |            0.33 |           0.22 |           0.15 |           0.1  |            0.27 |
| SOXX momentum |           0.28 |           0.14 |           0.23 |           0.08 |           0.02 |           0.24 |            0.06 |           0.33 |            1    |           0.19 |           0.16 |           0.1  |            0.25 |
| IBB momentum  |           0.28 |           0.41 |           0.19 |           0.12 |           0.09 |           0.2  |            0.09 |           0.22 |            0.19 |           1    |           0.65 |           0.17 |            0.32 |
| XBI momentum  |           0.21 |           0.21 |           0.12 |           0.03 |           0.03 |           0.13 |            0.07 |           0.15 |            0.16 |           0.65 |           1    |           0.14 |            0.36 |
| KRE momentum  |           0.17 |           0.13 |           0.3  |           0.08 |           0.12 |           0.29 |            0.13 |           0.1  |            0.1  |           0.17 |           0.14 |           1    |            0.13 |
| ARKK momentum |           0.31 |           0.09 |           0.15 |           0.02 |          -0.02 |           0.16 |            0.01 |           0.27 |            0.25 |           0.32 |           0.36 |           0.13 |            1    |

