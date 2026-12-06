# Same rules across 10 symbols (megacaps)

Unseen period starts 2024-05-01. Nothing was tuned. Costs $0.0045/share/side. Split-adjusted prices. Momentum exits at minute 385 (15:55, as the live bot does).

## Every sleeve

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| AAPL momentum | 0.76 | 0.01 | -1.2% | -21% | +0.00% |
| AAPL last-30min | 0.27 | -2.35 | -13.5% | -31% | +0.00% |
| MSFT momentum | 0.21 | 0.62 | 8.1% | -14% | +0.37% |
| MSFT last-30min | 0.08 | -1.55 | -8.4% | -21% | +0.00% |
| NVDA momentum | 1.20 | 0.28 | 2.9% | -27% | +0.08% |
| NVDA last-30min | 0.92 | -0.32 | -3.6% | -20% | +0.00% |
| AMZN momentum | 1.34 | -0.48 | -6.4% | -26% | +0.00% |
| AMZN last-30min | 0.37 | -0.83 | -5.4% | -12% | +0.00% |
| META momentum | 0.82 | 0.05 | -0.2% | -17% | +0.00% |
| META last-30min | 0.24 | 0.41 | 2.6% | -7% | +0.16% |
| GOOGL momentum | 0.83 | 0.60 | 7.2% | -18% | +0.35% |
| GOOGL last-30min | -0.41 | -0.60 | -3.9% | -13% | +0.00% |
| AVGO momentum | 0.30 | 0.48 | 5.2% | -13% | +0.22% |
| AVGO last-30min | -0.05 | -0.83 | -8.2% | -31% | +0.00% |
| TSLA momentum | 1.66 | 1.10 | 14.3% | -10% | +1.17% |
| TSLA last-30min | 1.41 | -0.23 | -2.9% | -23% | +0.00% |
| COST momentum | 0.32 | 0.26 | 2.8% | -23% | +0.06% |
| COST last-30min | 0.13 | 0.82 | 3.7% | -5% | +0.65% |
| NFLX momentum | 1.06 | 0.99 | 13.4% | -14% | +0.95% |
| NFLX last-30min | -0.46 | -0.37 | -2.4% | -14% | +0.00% |

## Portfolios (unlevered, each sleeve at 10%/yr risk)

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| All 20 sleeves, equal risk | 1.26 | -0.20 | -0.8% | -6% | +0.00% |
| Momentum sleeves only | 1.68 | 0.81 | 3.6% | -4% | +0.63% |
| Last-30min sleeves only | 0.40 | -1.09 | -5.0% | -13% | +0.00% |
| Sleeves with Sharpe > 0.5 before May 2024 (9) | 2.25 | 0.45 | 1.9% | -5% | +0.19% |

## Levered to the first-half Kelly leverage, scored on the unseen half

| Portfolio | Leverage | CAGR since | Max DD since | Median week | Weeks >= +7% | Worst week |
|---|---|---|---|---|---|---|
| All 20 sleeves, equal risk | 29.1x (Kelly) | -51.3% | -90% | -0.70% | 26% | -40.6% |
| All 20 sleeves, equal risk | 4.0x (capped 4x) | -3.7% | -21% | -0.05% | 0% | -6.1% |
| All 20 sleeves, equal risk | 14.6x (half Kelly) | -20.7% | -61% | -0.26% | 10% | -21.4% |
| Momentum sleeves only | 33.3x (Kelly) | 26.7% | -91% | -1.51% | 33% | -39.1% |
| Momentum sleeves only | 4.0x (capped 4x) | 13.8% | -16% | -0.12% | 1% | -5.3% |
| Momentum sleeves only | 16.7x (half Kelly) | 41.6% | -55% | -0.64% | 24% | -20.8% |
| Last-30min sleeves only | 6.4x (Kelly) | -30.6% | -62% | -0.58% | 2% | -18.5% |
| Last-30min sleeves only | 4.0x (capped 4x) | -19.5% | -44% | -0.35% | 1% | -11.7% |
| Last-30min sleeves only | 3.2x (half Kelly) | -15.8% | -37% | -0.28% | 1% | -9.4% |
| Sleeves with Sharpe > 0.5 before May 2024 (9) | 45.9x (Kelly) | -62.7% | -99% | +0.35% | 40% | -66.5% |
| Sleeves with Sharpe > 0.5 before May 2024 (9) | 4.0x (capped 4x) | 6.6% | -19% | +0.20% | 1% | -8.0% |
| Sleeves with Sharpe > 0.5 before May 2024 (9) | 23.0x (half Kelly) | -2.5% | -80% | +0.83% | 27% | -39.6% |

Average correlation between sleeves (before May 2024): 0.14. Lower is better: it is what lets a portfolio's Sharpe beat its parts.

Momentum sleeve correlations (before May 2024):

|                |   AAPL momentum |   MSFT momentum |   NVDA momentum |   AMZN momentum |   META momentum |   GOOGL momentum |   AVGO momentum |   TSLA momentum |   COST momentum |   NFLX momentum |
|:---------------|----------------:|----------------:|----------------:|----------------:|----------------:|-----------------:|----------------:|----------------:|----------------:|----------------:|
| AAPL momentum  |            1    |            0.29 |            0.22 |            0.29 |            0.22 |             0.29 |            0.19 |            0.11 |            0.13 |            0.18 |
| MSFT momentum  |            0.29 |            1    |            0.18 |            0.26 |            0.21 |             0.37 |            0.11 |            0.06 |            0.1  |            0.26 |
| NVDA momentum  |            0.22 |            0.18 |            1    |            0.22 |            0.19 |             0.2  |            0.22 |            0.08 |            0.1  |            0.12 |
| AMZN momentum  |            0.29 |            0.26 |            0.22 |            1    |            0.36 |             0.34 |            0.16 |            0.1  |            0.07 |            0.25 |
| META momentum  |            0.22 |            0.21 |            0.19 |            0.36 |            1    |             0.33 |            0.16 |            0.03 |            0.07 |            0.25 |
| GOOGL momentum |            0.29 |            0.37 |            0.2  |            0.34 |            0.33 |             1    |            0.16 |            0.09 |            0.07 |            0.23 |
| AVGO momentum  |            0.19 |            0.11 |            0.22 |            0.16 |            0.16 |             0.16 |            1    |            0.04 |            0.12 |            0.13 |
| TSLA momentum  |            0.11 |            0.06 |            0.08 |            0.1  |            0.03 |             0.09 |            0.04 |            1    |            0.05 |            0.09 |
| COST momentum  |            0.13 |            0.1  |            0.1  |            0.07 |            0.07 |             0.07 |            0.12 |            0.05 |            1    |            0.06 |
| NFLX momentum  |            0.18 |            0.26 |            0.12 |            0.25 |            0.25 |             0.23 |            0.13 |            0.09 |            0.06 |            1    |

