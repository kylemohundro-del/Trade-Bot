# Same rules across 12 symbols (etfs_h60)

Unseen period starts 2024-05-01. Nothing was tuned. Costs $0.0045/share/side. Split-adjusted prices. Momentum decides every 60 minutes and exits at minute 385 (15:55, as the live bot does).

## Every sleeve

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| SPY momentum | 1.15 | 0.69 | 8.9% | -13% | +0.46% |
| SPY last-30min | 0.47 | -1.76 | -6.0% | -14% | +0.00% |
| QQQ momentum | 1.61 | 1.51 | 22.4% | -13% | +2.20% |
| QQQ last-30min | 0.57 | -1.44 | -6.2% | -15% | +0.00% |
| IWM momentum | 0.45 | -0.22 | -3.9% | -24% | +0.00% |
| IWM last-30min | 0.41 | -2.11 | -7.7% | -19% | +0.00% |
| DIA momentum | 0.25 | -0.04 | -1.4% | -24% | +0.00% |
| DIA last-30min | 0.27 | -0.97 | -2.8% | -8% | +0.00% |
| XLK momentum | 1.10 | 1.11 | 14.2% | -13% | +1.20% |
| XLK last-30min | 0.62 | -1.65 | -8.7% | -22% | +0.00% |
| XLF momentum | -0.76 | -0.35 | -5.4% | -24% | +0.00% |
| XLF last-30min | -1.02 | -1.60 | -5.4% | -15% | +0.00% |
| XLE momentum | -0.38 | -0.66 | -8.5% | -28% | +0.00% |
| XLE last-30min | -0.62 | -2.12 | -8.9% | -22% | +0.00% |
| SMH momentum | 1.03 | 0.51 | 5.2% | -10% | +0.25% |
| SMH last-30min | 0.95 | -1.03 | -7.9% | -33% | +0.00% |
| EEM momentum | -0.61 | 0.43 | 3.9% | -12% | +0.17% |
| EEM last-30min | -1.43 | -2.29 | -6.2% | -15% | +0.00% |
| GLD momentum | -0.07 | 0.62 | 6.0% | -9% | +0.38% |
| GLD last-30min | 0.23 | 0.85 | 2.2% | -3% | +0.70% |
| TLT momentum | 0.02 | -0.56 | -6.4% | -25% | +0.00% |
| TLT last-30min | 0.82 | -1.44 | -2.4% | -7% | +0.00% |
| USO momentum | -0.05 | -1.09 | -11.3% | -32% | +0.00% |
| USO last-30min | -3.04 | -0.82 | -3.7% | -17% | +0.00% |

## Cost stress: momentum sleeves with worse fills

Same trades, with extra slippage charged on every buy and sell (1 bp = 0.01% of the trade's value). Harsh costs for the gate: +1 bp for an ETF (ten times its usual spread cost), +3 bp for a single stock. The last column is the slippage at which the profit since May 2024 is gone.

| Sleeve | Sharpe since, as tested | +1 bp per side | +3 bp per side | Sharpe before May 2024 at +3 bp | Edge gone at |
|---|---|---|---|---|---|
| SPY momentum | 0.69 | 0.04 | -1.23 | -0.82 | about 1.1 bp |
| QQQ momentum | 1.51 | 1.08 | 0.22 | 0.11 | about 3.5 bp |
| IWM momentum | -0.22 | -0.65 | -1.50 | -1.03 | no edge |
| DIA momentum | -0.04 | -0.75 | -2.12 | -1.78 | no edge |
| XLK momentum | 1.11 | 0.75 | 0.02 | -0.36 | about 3.1 bp |
| XLF momentum | -0.35 | -0.97 | -2.17 | -2.27 | no edge |
| XLE momentum | -0.66 | -1.10 | -1.99 | -1.62 | no edge |
| SMH momentum | 0.51 | 0.24 | -0.30 | -0.01 | about 1.9 bp |
| EEM momentum | 0.43 | -0.10 | -1.13 | -2.54 | about 0.8 bp |
| GLD momentum | 0.62 | 0.04 | -1.13 | -2.44 | about 1.1 bp |
| TLT momentum | -0.56 | -1.43 | -3.10 | -2.56 | no edge |
| USO momentum | -1.09 | -1.43 | -2.10 | -0.92 | no edge |

## Portfolios (unlevered, each sleeve at 10%/yr risk)

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| All 24 sleeves, equal risk | 0.21 | -1.12 | -4.0% | -11% | +0.00% |
| Momentum sleeves only | 0.61 | 0.35 | 1.6% | -5% | +0.12% |
| Last-30min sleeves only | -0.23 | -2.26 | -9.5% | -22% | +0.00% |
| Sleeves with Sharpe > 0.5 before May 2024 (8) | 1.66 | -0.18 | -1.2% | -11% | +0.00% |

## Levered to the first-half Kelly leverage, scored on the unseen half

| Portfolio | Leverage | CAGR since | Max DD since | Median week | Weeks >= +7% | Worst week |
|---|---|---|---|---|---|---|
| All 24 sleeves, equal risk | 4.8x (Kelly) | -18.9% | -44% | -0.59% | 1% | -6.8% |
| All 24 sleeves, equal risk | 4.0x (capped 4x) | -15.9% | -38% | -0.49% | 1% | -5.7% |
| All 24 sleeves, equal risk | 2.4x (half Kelly) | -9.6% | -25% | -0.29% | 0% | -3.4% |
| Momentum sleeves only | 11.9x (Kelly) | 4.7% | -57% | -0.59% | 15% | -17.5% |
| Momentum sleeves only | 4.0x (capped 4x) | 5.1% | -21% | -0.18% | 1% | -6.0% |
| Momentum sleeves only | 5.9x (half Kelly) | 6.3% | -31% | -0.28% | 4% | -8.9% |
| Sleeves with Sharpe > 0.5 before May 2024 (8) | 28.1x (Kelly) | -76.0% | -99% | -2.80% | 28% | -41.0% |
| Sleeves with Sharpe > 0.5 before May 2024 (8) | 4.0x (capped 4x) | -6.3% | -39% | -0.37% | 3% | -6.3% |
| Sleeves with Sharpe > 0.5 before May 2024 (8) | 14.0x (half Kelly) | -35.3% | -87% | -1.36% | 17% | -21.5% |

Average correlation between sleeves (before May 2024): 0.16. Lower is better: it is what lets a portfolio's Sharpe beat its parts.

Momentum sleeve correlations (before May 2024):

|              |   SPY momentum |   QQQ momentum |   IWM momentum |   DIA momentum |   XLK momentum |   XLF momentum |   XLE momentum |   SMH momentum |   EEM momentum |   GLD momentum |   TLT momentum |   USO momentum |
|:-------------|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|
| SPY momentum |           1    |           0.63 |           0.46 |           0.69 |           0.63 |           0.37 |           0.21 |           0.38 |           0.33 |           0    |          -0    |           0.07 |
| QQQ momentum |           0.63 |           1    |           0.34 |           0.41 |           0.8  |           0.18 |           0.1  |           0.58 |           0.35 |           0.01 |          -0.01 |           0.01 |
| IWM momentum |           0.46 |           0.34 |           1    |           0.4  |           0.32 |           0.33 |           0.15 |           0.27 |           0.25 |           0.03 |           0.04 |           0.02 |
| DIA momentum |           0.69 |           0.41 |           0.4  |           1    |           0.44 |           0.42 |           0.19 |           0.25 |           0.25 |           0.02 |           0.01 |           0.04 |
| XLK momentum |           0.63 |           0.8  |           0.32 |           0.44 |           1    |           0.19 |           0.11 |           0.58 |           0.31 |           0.01 |           0.02 |          -0    |
| XLF momentum |           0.37 |           0.18 |           0.33 |           0.42 |           0.19 |           1    |           0.23 |           0.12 |           0.14 |           0.01 |           0.1  |           0.01 |
| XLE momentum |           0.21 |           0.1  |           0.15 |           0.19 |           0.11 |           0.23 |           1    |           0.08 |           0.11 |           0.06 |           0.06 |           0.2  |
| SMH momentum |           0.38 |           0.58 |           0.27 |           0.25 |           0.58 |           0.12 |           0.08 |           1    |           0.27 |           0.02 |          -0    |           0.03 |
| EEM momentum |           0.33 |           0.35 |           0.25 |           0.25 |           0.31 |           0.14 |           0.11 |           0.27 |           1    |           0.03 |           0    |           0.02 |
| GLD momentum |           0    |           0.01 |           0.03 |           0.02 |           0.01 |           0.01 |           0.06 |           0.02 |           0.03 |           1    |           0.07 |           0.08 |
| TLT momentum |          -0    |          -0.01 |           0.04 |           0.01 |           0.02 |           0.1  |           0.06 |          -0    |           0    |           0.07 |           1    |           0.01 |
| USO momentum |           0.07 |           0.01 |           0.02 |           0.04 |          -0    |           0.01 |           0.2  |           0.03 |           0.02 |           0.08 |           0.01 |           1    |

