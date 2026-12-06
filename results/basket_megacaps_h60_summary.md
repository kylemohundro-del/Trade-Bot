# Same rules across 10 symbols (megacaps_h60)

Unseen period starts 2024-05-01. Nothing was tuned. Costs $0.0045/share/side. Split-adjusted prices. Momentum decides every 60 minutes and exits at minute 385 (15:55, as the live bot does).

## Every sleeve

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| AAPL momentum | 0.65 | 0.18 | 1.6% | -20% | +0.03% |
| AAPL last-30min | 0.28 | -2.35 | -13.5% | -31% | +0.00% |
| MSFT momentum | 0.17 | 0.43 | 5.2% | -13% | +0.17% |
| MSFT last-30min | 0.08 | -1.55 | -8.4% | -21% | +0.00% |
| NVDA momentum | 0.91 | -0.10 | -2.1% | -27% | +0.00% |
| NVDA last-30min | 0.93 | -0.32 | -3.6% | -20% | +0.00% |
| AMZN momentum | 1.13 | -0.60 | -7.3% | -31% | +0.00% |
| AMZN last-30min | 0.37 | -0.83 | -5.4% | -12% | +0.00% |
| META momentum | 0.84 | -0.71 | -10.0% | -31% | +0.00% |
| META last-30min | 0.24 | 0.41 | 2.6% | -7% | +0.16% |
| GOOGL momentum | 0.78 | 0.47 | 5.2% | -17% | +0.22% |
| GOOGL last-30min | -0.41 | -0.60 | -3.9% | -13% | +0.00% |
| AVGO momentum | 0.19 | 0.66 | 7.3% | -14% | +0.42% |
| AVGO last-30min | -0.03 | -0.83 | -8.2% | -31% | +0.00% |
| TSLA momentum | 1.58 | 1.19 | 15.1% | -6% | +1.37% |
| TSLA last-30min | 1.42 | -0.23 | -2.9% | -23% | +0.00% |
| COST momentum | 0.43 | -0.13 | -3.2% | -20% | +0.00% |
| COST last-30min | 0.13 | 0.82 | 3.7% | -5% | +0.65% |
| NFLX momentum | 1.10 | 0.91 | 11.5% | -16% | +0.80% |
| NFLX last-30min | -0.41 | -0.37 | -2.4% | -14% | +0.00% |

## Cost stress: momentum sleeves with worse fills

Same trades, with extra slippage charged on every buy and sell (1 bp = 0.01% of the trade's value). Harsh costs for the gate: +1 bp for an ETF (ten times its usual spread cost), +3 bp for a single stock. The last column is the slippage at which the profit since May 2024 is gone.

| Sleeve | Sharpe since, as tested | +1 bp per side | +3 bp per side | Sharpe before May 2024 at +3 bp | Edge gone at |
|---|---|---|---|---|---|
| AAPL momentum | 0.18 | -0.12 | -0.71 | -0.43 | about 0.6 bp |
| MSFT momentum | 0.43 | 0.08 | -0.59 | -1.02 | about 1.2 bp |
| NVDA momentum | -0.10 | -0.31 | -0.74 | 0.29 | no edge |
| AMZN momentum | -0.60 | -0.95 | -1.63 | 0.21 | no edge |
| META momentum | -0.71 | -0.98 | -1.51 | -0.12 | no edge |
| GOOGL momentum | 0.47 | 0.16 | -0.45 | -0.32 | about 1.5 bp |
| AVGO momentum | 0.66 | 0.45 | 0.05 | -0.71 | about 3.2 bp |
| TSLA momentum | 1.19 | 1.01 | 0.67 | 1.07 | about 6.8 bp |
| COST momentum | -0.13 | -0.51 | -1.26 | -0.89 | no edge |
| NFLX momentum | 0.91 | 0.61 | 0.03 | 0.39 | about 3.1 bp |

## Portfolios (unlevered, each sleeve at 10%/yr risk)

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| All 20 sleeves, equal risk | 1.19 | -0.44 | -1.6% | -7% | +0.00% |
| Momentum sleeves only | 1.54 | 0.48 | 1.9% | -5% | +0.22% |
| Last-30min sleeves only | 0.42 | -1.09 | -5.0% | -13% | +0.00% |
| Sleeves with Sharpe > 0.5 before May 2024 (9) | 2.10 | 0.15 | 0.5% | -7% | +0.02% |

## Levered to the first-half Kelly leverage, scored on the unseen half

| Portfolio | Leverage | CAGR since | Max DD since | Median week | Weeks >= +7% | Worst week |
|---|---|---|---|---|---|---|
| All 20 sleeves, equal risk | 27.6x (Kelly) | -57.8% | -92% | -1.31% | 24% | -39.1% |
| All 20 sleeves, equal risk | 4.0x (capped 4x) | -6.7% | -25% | -0.15% | 1% | -6.2% |
| All 20 sleeves, equal risk | 13.8x (half Kelly) | -27.4% | -66% | -0.54% | 9% | -20.6% |
| Momentum sleeves only | 30.4x (Kelly) | -12.6% | -92% | -0.15% | 32% | -33.6% |
| Momentum sleeves only | 4.0x (capped 4x) | 6.8% | -18% | +0.04% | 1% | -4.6% |
| Momentum sleeves only | 15.2x (half Kelly) | 12.0% | -60% | +0.03% | 20% | -17.3% |
| Last-30min sleeves only | 6.7x (Kelly) | -32.0% | -64% | -0.61% | 3% | -19.3% |
| Last-30min sleeves only | 4.0x (capped 4x) | -19.5% | -44% | -0.35% | 1% | -11.7% |
| Last-30min sleeves only | 3.4x (half Kelly) | -16.6% | -39% | -0.30% | 1% | -9.9% |
| Sleeves with Sharpe > 0.5 before May 2024 (9) | 42.8x (Kelly) | -72.4% | -99% | -1.90% | 35% | -55.7% |
| Sleeves with Sharpe > 0.5 before May 2024 (9) | 4.0x (capped 4x) | 1.1% | -26% | +0.03% | 1% | -6.5% |
| Sleeves with Sharpe > 0.5 before May 2024 (9) | 21.4x (half Kelly) | -22.2% | -85% | -0.14% | 24% | -31.5% |

Average correlation between sleeves (before May 2024): 0.14. Lower is better: it is what lets a portfolio's Sharpe beat its parts.

Momentum sleeve correlations (before May 2024):

|                |   AAPL momentum |   MSFT momentum |   NVDA momentum |   AMZN momentum |   META momentum |   GOOGL momentum |   AVGO momentum |   TSLA momentum |   COST momentum |   NFLX momentum |
|:---------------|----------------:|----------------:|----------------:|----------------:|----------------:|-----------------:|----------------:|----------------:|----------------:|----------------:|
| AAPL momentum  |            1    |            0.25 |            0.21 |            0.28 |            0.23 |             0.26 |            0.21 |            0.12 |            0.12 |            0.19 |
| MSFT momentum  |            0.25 |            1    |            0.17 |            0.26 |            0.18 |             0.33 |            0.13 |            0.07 |            0.1  |            0.25 |
| NVDA momentum  |            0.21 |            0.17 |            1    |            0.22 |            0.17 |             0.17 |            0.22 |            0.1  |            0.09 |            0.12 |
| AMZN momentum  |            0.28 |            0.26 |            0.22 |            1    |            0.36 |             0.36 |            0.19 |            0.13 |            0.07 |            0.27 |
| META momentum  |            0.23 |            0.18 |            0.17 |            0.36 |            1    |             0.33 |            0.15 |            0.05 |            0.06 |            0.26 |
| GOOGL momentum |            0.26 |            0.33 |            0.17 |            0.36 |            0.33 |             1    |            0.15 |            0.09 |            0.08 |            0.23 |
| AVGO momentum  |            0.21 |            0.13 |            0.22 |            0.19 |            0.15 |             0.15 |            1    |            0.06 |            0.12 |            0.15 |
| TSLA momentum  |            0.12 |            0.07 |            0.1  |            0.13 |            0.05 |             0.09 |            0.06 |            1    |            0.08 |            0.1  |
| COST momentum  |            0.12 |            0.1  |            0.09 |            0.07 |            0.06 |             0.08 |            0.12 |            0.08 |            1    |            0.06 |
| NFLX momentum  |            0.19 |            0.25 |            0.12 |            0.27 |            0.26 |             0.23 |            0.15 |            0.1  |            0.06 |            1    |

