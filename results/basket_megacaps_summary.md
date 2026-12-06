# Same rules across 10 symbols (megacaps)

Unseen period starts 2024-05-01. Nothing was tuned. Costs $0.0045/share/side.

## Every sleeve

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| AAPL momentum | 0.71 | -0.04 | -1.8% | -20% | +0.00% |
| AAPL last-30min | 0.31 | -2.35 | -13.5% | -31% | +0.00% |
| MSFT momentum | 0.13 | 0.43 | 5.2% | -13% | +0.18% |
| MSFT last-30min | 0.08 | -1.55 | -8.4% | -21% | +0.00% |
| NVDA momentum | 1.22 | 0.32 | 3.4% | -27% | +0.10% |
| NVDA last-30min | 0.93 | -0.27 | -3.1% | -20% | +0.00% |
| AMZN momentum | 1.26 | -0.48 | -6.4% | -26% | +0.00% |
| AMZN last-30min | 0.36 | -0.83 | -5.4% | -12% | +0.00% |
| META momentum | 0.70 | -0.08 | -2.0% | -18% | +0.00% |
| META last-30min | 0.24 | 0.41 | 2.6% | -7% | +0.16% |
| GOOGL momentum | 0.70 | 0.42 | 4.6% | -19% | +0.17% |
| GOOGL last-30min | -0.41 | -0.60 | -3.9% | -13% | +0.00% |
| AVGO momentum | 0.36 | 0.38 | 4.0% | -13% | +0.14% |
| AVGO last-30min | -0.03 | -0.82 | -8.1% | -31% | +0.00% |
| TSLA momentum | 1.74 | 1.00 | 12.9% | -12% | +0.96% |
| TSLA last-30min | 1.42 | -0.23 | -2.9% | -23% | +0.00% |
| COST momentum | 0.25 | 0.23 | 2.3% | -24% | +0.05% |
| COST last-30min | 0.13 | 0.82 | 3.7% | -5% | +0.65% |
| NFLX momentum | 0.95 | 1.08 | 14.8% | -13% | +1.14% |
| NFLX last-30min | -0.41 | -0.37 | -2.4% | -14% | +0.00% |

## Portfolios (unlevered, each sleeve at 10%/yr risk)

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| All 20 sleeves, equal risk | 1.20 | -0.27 | -1.1% | -7% | +0.00% |
| Momentum sleeves only | 1.59 | 0.67 | 2.9% | -6% | +0.43% |
| Last-30min sleeves only | 0.42 | -1.08 | -4.9% | -13% | +0.00% |
| Sleeves with Sharpe > 0.5 before May 2024 (9) | 2.16 | 0.37 | 1.6% | -7% | +0.13% |

## Levered to the first-half Kelly leverage, scored on the unseen half

| Portfolio | Leverage | CAGR since | Max DD since | Median week | Weeks >= +7% | Worst week |
|---|---|---|---|---|---|---|
| All 20 sleeves, equal risk | 27.1x (Kelly) | -52.0% | -91% | -0.95% | 25% | -38.2% |
| All 20 sleeves, equal risk | 4.0x (capped 4x) | -4.9% | -25% | -0.09% | 0% | -6.1% |
| All 20 sleeves, equal risk | 13.6x (half Kelly) | -22.3% | -64% | -0.37% | 10% | -20.1% |
| Momentum sleeves only | 31.5x (Kelly) | 6.6% | -93% | -0.76% | 32% | -39.9% |
| Momentum sleeves only | 4.0x (capped 4x) | 10.9% | -21% | -0.05% | 1% | -5.9% |
| Momentum sleeves only | 15.8x (half Kelly) | 27.1% | -63% | -0.33% | 25% | -21.8% |
| Last-30min sleeves only | 6.8x (Kelly) | -32.0% | -64% | -0.61% | 3% | -19.5% |
| Last-30min sleeves only | 4.0x (capped 4x) | -19.3% | -44% | -0.35% | 1% | -11.7% |
| Last-30min sleeves only | 3.4x (half Kelly) | -16.5% | -39% | -0.30% | 1% | -10.0% |
| Sleeves with Sharpe > 0.5 before May 2024 (9) | 44.0x (Kelly) | -65.7% | -100% | +0.26% | 39% | -65.2% |
| Sleeves with Sharpe > 0.5 before May 2024 (9) | 4.0x (capped 4x) | 5.2% | -24% | +0.20% | 1% | -8.1% |
| Sleeves with Sharpe > 0.5 before May 2024 (9) | 22.0x (half Kelly) | -8.4% | -87% | +0.93% | 22% | -38.7% |

Average correlation between sleeves (before May 2024): 0.15. Lower is better: it is what lets a portfolio's Sharpe beat its parts.

Momentum sleeve correlations (before May 2024):

|                |   AAPL momentum |   MSFT momentum |   NVDA momentum |   AMZN momentum |   META momentum |   GOOGL momentum |   AVGO momentum |   TSLA momentum |   COST momentum |   NFLX momentum |
|:---------------|----------------:|----------------:|----------------:|----------------:|----------------:|-----------------:|----------------:|----------------:|----------------:|----------------:|
| AAPL momentum  |            1    |            0.29 |            0.21 |            0.28 |            0.22 |             0.29 |            0.19 |            0.11 |            0.13 |            0.18 |
| MSFT momentum  |            0.29 |            1    |            0.18 |            0.25 |            0.21 |             0.37 |            0.11 |            0.06 |            0.1  |            0.25 |
| NVDA momentum  |            0.21 |            0.18 |            1    |            0.22 |            0.19 |             0.2  |            0.23 |            0.08 |            0.1  |            0.12 |
| AMZN momentum  |            0.28 |            0.25 |            0.22 |            1    |            0.36 |             0.34 |            0.16 |            0.09 |            0.07 |            0.24 |
| META momentum  |            0.22 |            0.21 |            0.19 |            0.36 |            1    |             0.31 |            0.16 |            0.02 |            0.07 |            0.26 |
| GOOGL momentum |            0.29 |            0.37 |            0.2  |            0.34 |            0.31 |             1    |            0.15 |            0.08 |            0.08 |            0.23 |
| AVGO momentum  |            0.19 |            0.11 |            0.23 |            0.16 |            0.16 |             0.15 |            1    |            0.04 |            0.12 |            0.15 |
| TSLA momentum  |            0.11 |            0.06 |            0.08 |            0.09 |            0.02 |             0.08 |            0.04 |            1    |            0.05 |            0.09 |
| COST momentum  |            0.13 |            0.1  |            0.1  |            0.07 |            0.07 |             0.08 |            0.12 |            0.05 |            1    |            0.07 |
| NFLX momentum  |            0.18 |            0.25 |            0.12 |            0.24 |            0.26 |             0.23 |            0.15 |            0.09 |            0.07 |            1    |

