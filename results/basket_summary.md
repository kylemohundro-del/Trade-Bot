# Same rules across 12 symbols (Study 1)

Unseen period starts 2024-05-01. Nothing was tuned. Costs $0.0045/share/side. Split-adjusted prices. Momentum exits at minute 385 (15:55, as the live bot does).

## Every sleeve

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| SPY momentum | 1.26 | 0.50 | 6.3% | -18% | +0.24% |
| SPY last-30min | 0.47 | -1.76 | -6.0% | -14% | +0.00% |
| QQQ momentum | 1.59 | 1.32 | 20.1% | -15% | +1.68% |
| QQQ last-30min | 0.57 | -1.44 | -6.2% | -15% | +0.00% |
| IWM momentum | 0.31 | -0.23 | -4.4% | -23% | +0.00% |
| IWM last-30min | 0.41 | -2.11 | -7.7% | -19% | +0.00% |
| DIA momentum | 0.14 | 0.36 | 3.9% | -14% | +0.12% |
| DIA last-30min | 0.27 | -0.97 | -2.8% | -8% | +0.00% |
| XLK momentum | 0.99 | 0.82 | 10.6% | -17% | +0.64% |
| XLK last-30min | 0.62 | -1.65 | -8.7% | -22% | +0.00% |
| XLF momentum | -0.94 | -0.26 | -4.7% | -25% | +0.00% |
| XLF last-30min | -1.02 | -1.60 | -5.4% | -15% | +0.00% |
| XLE momentum | -0.57 | -0.43 | -6.1% | -28% | +0.00% |
| XLE last-30min | -0.62 | -2.12 | -8.9% | -22% | +0.00% |
| SMH momentum | 1.26 | 0.75 | 8.8% | -13% | +0.54% |
| SMH last-30min | 0.95 | -1.03 | -7.9% | -33% | +0.00% |
| EEM momentum | -0.77 | -0.22 | -3.1% | -20% | +0.00% |
| EEM last-30min | -1.43 | -2.29 | -6.2% | -15% | +0.00% |
| GLD momentum | -0.10 | 0.42 | 4.1% | -13% | +0.17% |
| GLD last-30min | 0.23 | 0.85 | 2.2% | -3% | +0.70% |
| TLT momentum | -0.38 | -0.71 | -8.1% | -28% | +0.00% |
| TLT last-30min | 0.82 | -1.44 | -2.4% | -7% | +0.00% |
| USO momentum | -0.43 | -1.13 | -11.8% | -36% | +0.00% |
| USO last-30min | -3.04 | -0.82 | -3.7% | -17% | +0.00% |

## Cost stress: momentum sleeves with worse fills

Same trades, with extra slippage charged on every buy and sell (1 bp = 0.01% of the trade's value). Harsh costs for the gate: +1 bp for an ETF (ten times its usual spread cost), +3 bp for a single stock. The last column is the slippage at which the profit since May 2024 is gone.

| Sleeve | Sharpe since, as tested | +1 bp per side | +3 bp per side | Sharpe before May 2024 at +3 bp | Edge gone at |
|---|---|---|---|---|---|
| SPY momentum | 0.50 | -0.34 | -1.95 | -1.29 | about 0.6 bp |
| QQQ momentum | 1.32 | 0.76 | -0.34 | -0.36 | about 2.4 bp |
| IWM momentum | -0.23 | -0.77 | -1.82 | -1.61 | no edge |
| DIA momentum | 0.36 | -0.57 | -2.31 | -2.45 | about 0.4 bp |
| XLK momentum | 0.82 | 0.35 | -0.55 | -0.90 | about 1.8 bp |
| XLF momentum | -0.26 | -0.97 | -2.35 | -2.83 | no edge |
| XLE momentum | -0.43 | -0.98 | -2.04 | -2.18 | no edge |
| SMH momentum | 0.75 | 0.42 | -0.22 | -0.09 | about 2.3 bp |
| EEM momentum | -0.22 | -0.86 | -2.07 | -3.26 | no edge |
| GLD momentum | 0.42 | -0.31 | -1.74 | -3.09 | about 0.6 bp |
| TLT momentum | -0.71 | -1.80 | -3.82 | -3.59 | no edge |
| USO momentum | -1.13 | -1.59 | -2.46 | -1.54 | no edge |

## Portfolios (unlevered, each sleeve at 10%/yr risk)

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| All 24 sleeves, equal risk | 0.08 | -1.13 | -4.4% | -12% | +0.00% |
| Momentum sleeves only | 0.38 | 0.20 | 0.9% | -7% | +0.04% |
| Last-30min sleeves only | -0.23 | -2.26 | -9.5% | -22% | +0.00% |
| Sleeves with Sharpe > 0.5 before May 2024 (8) | 1.70 | -0.25 | -1.6% | -13% | +0.00% |

## Levered to the first-half Kelly leverage, scored on the unseen half

| Portfolio | Leverage | CAGR since | Max DD since | Median week | Weeks >= +7% | Worst week |
|---|---|---|---|---|---|---|
| All 24 sleeves, equal risk | 1.8x (Kelly) | -7.9% | -21% | -0.21% | 0% | -2.6% |
| All 24 sleeves, equal risk | 1.8x (capped 4x) | -7.9% | -21% | -0.21% | 0% | -2.6% |
| All 24 sleeves, equal risk | 0.9x (half Kelly) | -4.0% | -11% | -0.11% | 0% | -1.3% |
| Momentum sleeves only | 7.3x (Kelly) | 0.5% | -43% | -0.50% | 8% | -11.2% |
| Momentum sleeves only | 4.0x (capped 4x) | 2.0% | -25% | -0.27% | 2% | -6.3% |
| Momentum sleeves only | 3.6x (half Kelly) | 2.0% | -23% | -0.25% | 1% | -5.7% |
| Sleeves with Sharpe > 0.5 before May 2024 (8) | 28.7x (Kelly) | -81.7% | -100% | -2.12% | 27% | -42.1% |
| Sleeves with Sharpe > 0.5 before May 2024 (8) | 4.0x (capped 4x) | -8.1% | -45% | -0.20% | 4% | -6.8% |
| Sleeves with Sharpe > 0.5 before May 2024 (8) | 14.4x (half Kelly) | -41.6% | -92% | -0.85% | 17% | -22.9% |

Average correlation between sleeves (before May 2024): 0.16. Lower is better: it is what lets a portfolio's Sharpe beat its parts.

Momentum sleeve correlations (before May 2024):

|              |   SPY momentum |   QQQ momentum |   IWM momentum |   DIA momentum |   XLK momentum |   XLF momentum |   XLE momentum |   SMH momentum |   EEM momentum |   GLD momentum |   TLT momentum |   USO momentum |
|:-------------|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|
| SPY momentum |           1    |           0.63 |           0.49 |           0.73 |           0.59 |           0.4  |           0.18 |           0.35 |           0.35 |           0.02 |           0.02 |           0.04 |
| QQQ momentum |           0.63 |           1    |           0.37 |           0.43 |           0.82 |           0.19 |           0.11 |           0.57 |           0.37 |           0.01 |           0.02 |           0.01 |
| IWM momentum |           0.49 |           0.37 |           1    |           0.42 |           0.35 |           0.33 |           0.17 |           0.3  |           0.27 |           0.04 |           0.07 |           0.04 |
| DIA momentum |           0.73 |           0.43 |           0.42 |           1    |           0.44 |           0.45 |           0.19 |           0.26 |           0.26 |           0.03 |           0.05 |           0.04 |
| XLK momentum |           0.59 |           0.82 |           0.35 |           0.44 |           1    |           0.18 |           0.11 |           0.58 |           0.34 |           0.02 |           0.02 |           0    |
| XLF momentum |           0.4  |           0.19 |           0.33 |           0.45 |           0.18 |           1    |           0.21 |           0.09 |           0.15 |           0.04 |           0.12 |           0.02 |
| XLE momentum |           0.18 |           0.11 |           0.17 |           0.19 |           0.11 |           0.21 |           1    |           0.08 |           0.09 |           0.04 |           0.08 |           0.22 |
| SMH momentum |           0.35 |           0.57 |           0.3  |           0.26 |           0.58 |           0.09 |           0.08 |           1    |           0.31 |           0.02 |           0.02 |           0.02 |
| EEM momentum |           0.35 |           0.37 |           0.27 |           0.26 |           0.34 |           0.15 |           0.09 |           0.31 |           1    |           0.04 |           0.03 |           0.07 |
| GLD momentum |           0.02 |           0.01 |           0.04 |           0.03 |           0.02 |           0.04 |           0.04 |           0.02 |           0.04 |           1    |           0.09 |           0.09 |
| TLT momentum |           0.02 |           0.02 |           0.07 |           0.05 |           0.02 |           0.12 |           0.08 |           0.02 |           0.03 |           0.09 |           1    |           0.03 |
| USO momentum |           0.04 |           0.01 |           0.04 |           0.04 |           0    |           0.02 |           0.22 |           0.02 |           0.07 |           0.09 |           0.03 |           1    |

