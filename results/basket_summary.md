# Study 1: same rules across 12 ETFs

Unseen period starts 2024-05-01. Nothing was tuned. Costs $0.0045/share/side.

## Every sleeve

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| SPY momentum | 1.29 | 0.37 | 4.6% | -22% | +0.13% |
| SPY last-30min | 0.47 | -1.72 | -5.9% | -14% | +0.00% |
| QQQ momentum | 1.46 | 1.33 | 21.2% | -15% | +1.73% |
| QQQ last-30min | 0.57 | -1.42 | -6.1% | -15% | +0.00% |
| IWM momentum | 0.38 | -0.29 | -5.3% | -24% | +0.00% |
| IWM last-30min | 0.41 | -2.09 | -7.7% | -19% | +0.00% |
| DIA momentum | 0.22 | 0.16 | 1.3% | -17% | +0.03% |
| DIA last-30min | 0.27 | -0.94 | -2.8% | -8% | +0.00% |
| XLK momentum | 0.98 | 0.96 | 13.0% | -17% | +0.89% |
| XLK last-30min | 0.62 | -1.63 | -8.6% | -22% | +0.00% |
| XLF momentum | -0.87 | -0.35 | -6.2% | -29% | +0.00% |
| XLF last-30min | -1.02 | -1.55 | -5.3% | -15% | +0.00% |
| XLE momentum | -0.48 | -0.46 | -6.6% | -28% | +0.00% |
| XLE last-30min | -0.62 | -1.98 | -8.3% | -21% | +0.00% |
| SMH momentum | 1.27 | 1.01 | 12.8% | -12% | +0.98% |
| SMH last-30min | 0.95 | -1.05 | -8.1% | -33% | +0.00% |
| EEM momentum | -0.69 | -0.19 | -2.9% | -19% | +0.00% |
| EEM last-30min | -1.43 | -2.25 | -6.1% | -15% | +0.00% |
| GLD momentum | -0.06 | 0.47 | 4.6% | -12% | +0.21% |
| GLD last-30min | 0.23 | 0.86 | 2.2% | -3% | +0.72% |
| TLT momentum | -0.20 | -0.57 | -7.0% | -27% | +0.00% |
| TLT last-30min | 0.82 | -1.41 | -2.4% | -7% | +0.00% |
| USO momentum | -0.45 | -1.18 | -12.5% | -37% | +0.00% |
| USO last-30min | -3.04 | -0.80 | -3.6% | -17% | +0.00% |

## Portfolios (unlevered, each sleeve at 10%/yr risk)

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| All 24 sleeves, equal risk | 0.12 | -1.05 | -4.2% | -12% | +0.00% |
| Momentum sleeves only | 0.45 | 0.21 | 1.0% | -7% | +0.04% |
| Last-30min sleeves only | -0.23 | -2.21 | -9.3% | -22% | +0.00% |
| Sleeves with Sharpe > 0.5 before May 2024 (8) | 1.65 | -0.16 | -1.2% | -13% | +0.00% |

## Levered to the first-half Kelly leverage, scored on the unseen half

| Portfolio | Leverage | CAGR since | Max DD since | Median week | Weeks >= +5% | Worst week |
|---|---|---|---|---|---|---|
| All 24 sleeves, equal risk | 2.7x (Kelly) | -11.5% | -30% | -0.27% | 1% | -3.9% |
| All 24 sleeves, equal risk | 2.7x (capped 4x) | -11.5% | -30% | -0.27% | 1% | -3.9% |
| All 24 sleeves, equal risk | 1.4x (half Kelly) | -5.8% | -16% | -0.14% | 0% | -2.0% |
| Momentum sleeves only | 8.6x (Kelly) | -0.5% | -53% | -0.47% | 14% | -13.7% |
| Momentum sleeves only | 4.0x (capped 4x) | 2.3% | -27% | -0.21% | 4% | -6.4% |
| Momentum sleeves only | 4.3x (half Kelly) | 2.3% | -29% | -0.23% | 7% | -6.9% |
| Sleeves with Sharpe > 0.5 before May 2024 (8) | 27.3x (Kelly) | -77.4% | -100% | -1.88% | 32% | -40.6% |
| Sleeves with Sharpe > 0.5 before May 2024 (8) | 4.0x (capped 4x) | -6.5% | -45% | -0.19% | 7% | -6.7% |
| Sleeves with Sharpe > 0.5 before May 2024 (8) | 13.6x (half Kelly) | -36.3% | -91% | -0.78% | 22% | -21.7% |

Average correlation between sleeves (before May 2024): 0.17. Lower is better: it is what lets a portfolio's Sharpe beat its parts.

Momentum sleeve correlations (before May 2024):

|              |   SPY momentum |   QQQ momentum |   IWM momentum |   DIA momentum |   XLK momentum |   XLF momentum |   XLE momentum |   SMH momentum |   EEM momentum |   GLD momentum |   TLT momentum |   USO momentum |
|:-------------|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|
| SPY momentum |           1    |           0.63 |           0.5  |           0.73 |           0.6  |           0.41 |           0.19 |           0.36 |           0.36 |           0.02 |           0.02 |           0.04 |
| QQQ momentum |           0.63 |           1    |           0.39 |           0.45 |           0.81 |           0.21 |           0.12 |           0.58 |           0.38 |           0.01 |           0.01 |           0.01 |
| IWM momentum |           0.5  |           0.39 |           1    |           0.43 |           0.36 |           0.34 |           0.17 |           0.32 |           0.28 |           0.04 |           0.06 |           0.04 |
| DIA momentum |           0.73 |           0.45 |           0.43 |           1    |           0.46 |           0.47 |           0.2  |           0.27 |           0.27 |           0.02 |           0.04 |           0.03 |
| XLK momentum |           0.6  |           0.81 |           0.36 |           0.46 |           1    |           0.2  |           0.12 |           0.59 |           0.35 |           0.01 |           0.02 |           0    |
| XLF momentum |           0.41 |           0.21 |           0.34 |           0.47 |           0.2  |           1    |           0.22 |           0.11 |           0.17 |           0.04 |           0.1  |           0.03 |
| XLE momentum |           0.19 |           0.12 |           0.17 |           0.2  |           0.12 |           0.22 |           1    |           0.09 |           0.09 |           0.04 |           0.08 |           0.21 |
| SMH momentum |           0.36 |           0.58 |           0.32 |           0.27 |           0.59 |           0.11 |           0.09 |           1    |           0.33 |           0.02 |           0.01 |           0.02 |
| EEM momentum |           0.36 |           0.38 |           0.28 |           0.27 |           0.35 |           0.17 |           0.09 |           0.33 |           1    |           0.03 |           0.02 |           0.07 |
| GLD momentum |           0.02 |           0.01 |           0.04 |           0.02 |           0.01 |           0.04 |           0.04 |           0.02 |           0.03 |           1    |           0.09 |           0.1  |
| TLT momentum |           0.02 |           0.01 |           0.06 |           0.04 |           0.02 |           0.1  |           0.08 |           0.01 |           0.02 |           0.09 |           1    |           0.03 |
| USO momentum |           0.04 |           0.01 |           0.04 |           0.03 |           0    |           0.03 |           0.21 |           0.02 |           0.07 |           0.1  |           0.03 |           1    |

