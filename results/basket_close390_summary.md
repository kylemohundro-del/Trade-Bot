# Same rules across 12 symbols (close390)

Unseen period starts 2024-05-01. Nothing was tuned. Costs $0.0045/share/side. Split-adjusted prices. Momentum exits at minute 390 (the close).

## Every sleeve

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| SPY momentum | 1.29 | 0.36 | 4.4% | -22% | +0.13% |
| SPY last-30min | 0.47 | -1.76 | -6.0% | -14% | +0.00% |
| QQQ momentum | 1.46 | 1.34 | 21.2% | -15% | +1.73% |
| QQQ last-30min | 0.57 | -1.44 | -6.2% | -15% | +0.00% |
| IWM momentum | 0.38 | -0.29 | -5.3% | -24% | +0.00% |
| IWM last-30min | 0.41 | -2.11 | -7.7% | -19% | +0.00% |
| DIA momentum | 0.22 | 0.16 | 1.2% | -17% | +0.02% |
| DIA last-30min | 0.27 | -0.97 | -2.8% | -8% | +0.00% |
| XLK momentum | 1.01 | 0.96 | 13.0% | -16% | +0.89% |
| XLK last-30min | 0.60 | -1.65 | -8.7% | -22% | +0.00% |
| XLF momentum | -0.87 | -0.35 | -6.2% | -29% | +0.00% |
| XLF last-30min | -1.02 | -1.60 | -5.4% | -15% | +0.00% |
| XLE momentum | -0.46 | -0.50 | -7.2% | -28% | +0.00% |
| XLE last-30min | -0.64 | -2.12 | -8.9% | -22% | +0.00% |
| SMH momentum | 1.33 | 1.02 | 12.9% | -12% | +1.00% |
| SMH last-30min | 0.92 | -1.03 | -7.9% | -33% | +0.00% |
| EEM momentum | -0.69 | -0.19 | -2.8% | -19% | +0.00% |
| EEM last-30min | -1.43 | -2.29 | -6.2% | -15% | +0.00% |
| GLD momentum | -0.06 | 0.46 | 4.6% | -12% | +0.21% |
| GLD last-30min | 0.23 | 0.85 | 2.2% | -3% | +0.70% |
| TLT momentum | -0.20 | -0.58 | -7.0% | -27% | +0.00% |
| TLT last-30min | 0.82 | -1.44 | -2.4% | -7% | +0.00% |
| USO momentum | -0.46 | -1.19 | -12.5% | -37% | +0.00% |
| USO last-30min | -3.04 | -0.82 | -3.7% | -17% | +0.00% |

## Portfolios (unlevered, each sleeve at 10%/yr risk)

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| All 24 sleeves, equal risk | 0.13 | -1.09 | -4.3% | -12% | +0.00% |
| Momentum sleeves only | 0.47 | 0.20 | 1.0% | -7% | +0.04% |
| Last-30min sleeves only | -0.24 | -2.26 | -9.5% | -22% | +0.00% |
| Sleeves with Sharpe > 0.5 before May 2024 (8) | 1.66 | -0.17 | -1.2% | -13% | +0.00% |

## Levered to the first-half Kelly leverage, scored on the unseen half

| Portfolio | Leverage | CAGR since | Max DD since | Median week | Weeks >= +7% | Worst week |
|---|---|---|---|---|---|---|
| All 24 sleeves, equal risk | 2.8x (Kelly) | -12.2% | -31% | -0.30% | 0% | -4.0% |
| All 24 sleeves, equal risk | 2.8x (capped 4x) | -12.2% | -31% | -0.30% | 0% | -4.0% |
| All 24 sleeves, equal risk | 1.4x (half Kelly) | -6.1% | -17% | -0.15% | 0% | -2.0% |
| Momentum sleeves only | 9.0x (Kelly) | -1.4% | -55% | -0.62% | 11% | -14.2% |
| Momentum sleeves only | 4.0x (capped 4x) | 2.1% | -27% | -0.27% | 3% | -6.4% |
| Momentum sleeves only | 4.5x (half Kelly) | 2.1% | -31% | -0.30% | 3% | -7.2% |
| Sleeves with Sharpe > 0.5 before May 2024 (8) | 27.4x (Kelly) | -78.0% | -100% | -1.92% | 26% | -40.5% |
| Sleeves with Sharpe > 0.5 before May 2024 (8) | 4.0x (capped 4x) | -6.7% | -45% | -0.19% | 4% | -6.7% |
| Sleeves with Sharpe > 0.5 before May 2024 (8) | 13.7x (half Kelly) | -36.9% | -91% | -0.78% | 17% | -21.8% |

Average correlation between sleeves (before May 2024): 0.17. Lower is better: it is what lets a portfolio's Sharpe beat its parts.

Momentum sleeve correlations (before May 2024):

|              |   SPY momentum |   QQQ momentum |   IWM momentum |   DIA momentum |   XLK momentum |   XLF momentum |   XLE momentum |   SMH momentum |   EEM momentum |   GLD momentum |   TLT momentum |   USO momentum |
|:-------------|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|
| SPY momentum |           1    |           0.63 |           0.5  |           0.73 |           0.6  |           0.41 |           0.19 |           0.36 |           0.36 |           0.02 |           0.02 |           0.04 |
| QQQ momentum |           0.63 |           1    |           0.39 |           0.45 |           0.81 |           0.21 |           0.12 |           0.58 |           0.38 |           0.01 |           0.01 |           0.01 |
| IWM momentum |           0.5  |           0.39 |           1    |           0.43 |           0.36 |           0.34 |           0.17 |           0.32 |           0.28 |           0.04 |           0.06 |           0.04 |
| DIA momentum |           0.73 |           0.45 |           0.43 |           1    |           0.46 |           0.47 |           0.2  |           0.27 |           0.27 |           0.02 |           0.04 |           0.03 |
| XLK momentum |           0.6  |           0.81 |           0.36 |           0.46 |           1    |           0.2  |           0.12 |           0.6  |           0.35 |           0.01 |           0.02 |           0    |
| XLF momentum |           0.41 |           0.21 |           0.34 |           0.47 |           0.2  |           1    |           0.22 |           0.11 |           0.17 |           0.04 |           0.1  |           0.03 |
| XLE momentum |           0.19 |           0.12 |           0.17 |           0.2  |           0.12 |           0.22 |           1    |           0.09 |           0.09 |           0.03 |           0.08 |           0.21 |
| SMH momentum |           0.36 |           0.58 |           0.32 |           0.27 |           0.6  |           0.11 |           0.09 |           1    |           0.33 |           0.02 |           0.01 |           0.02 |
| EEM momentum |           0.36 |           0.38 |           0.28 |           0.27 |           0.35 |           0.17 |           0.09 |           0.33 |           1    |           0.03 |           0.02 |           0.07 |
| GLD momentum |           0.02 |           0.01 |           0.04 |           0.02 |           0.01 |           0.04 |           0.03 |           0.02 |           0.03 |           1    |           0.09 |           0.1  |
| TLT momentum |           0.02 |           0.01 |           0.06 |           0.04 |           0.02 |           0.1  |           0.08 |           0.01 |           0.02 |           0.09 |           1    |           0.03 |
| USO momentum |           0.04 |           0.01 |           0.04 |           0.03 |           0    |           0.03 |           0.21 |           0.02 |           0.07 |           0.1  |           0.03 |           1    |

