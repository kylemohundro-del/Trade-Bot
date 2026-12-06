# Same rules across 10 symbols (megacaps)

Unseen period starts 2024-05-01. Nothing was tuned. Costs $0.0045/share/side. Split-adjusted prices. Momentum exits at minute 385 (15:55, as the live bot does).

## Every sleeve

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| AAPL momentum | 0.77 | 0.01 | -1.2% | -21% | +0.00% |
| AAPL last-30min | 0.28 | -2.35 | -13.5% | -31% | +0.00% |
| MSFT momentum | 0.21 | 0.62 | 8.1% | -14% | +0.37% |
| MSFT last-30min | 0.08 | -1.55 | -8.4% | -21% | +0.00% |
| NVDA momentum | 1.21 | 0.28 | 2.9% | -27% | +0.08% |
| NVDA last-30min | 0.93 | -0.32 | -3.6% | -20% | +0.00% |
| AMZN momentum | 1.35 | -0.48 | -6.4% | -26% | +0.00% |
| AMZN last-30min | 0.37 | -0.83 | -5.4% | -12% | +0.00% |
| META momentum | 0.82 | 0.05 | -0.2% | -17% | +0.00% |
| META last-30min | 0.24 | 0.41 | 2.6% | -7% | +0.16% |
| GOOGL momentum | 0.84 | 0.60 | 7.2% | -18% | +0.35% |
| GOOGL last-30min | -0.41 | -0.60 | -3.9% | -13% | +0.00% |
| AVGO momentum | 0.29 | 0.48 | 5.2% | -13% | +0.22% |
| AVGO last-30min | -0.03 | -0.83 | -8.2% | -31% | +0.00% |
| TSLA momentum | 1.61 | 1.10 | 14.3% | -10% | +1.17% |
| TSLA last-30min | 1.42 | -0.23 | -2.9% | -23% | +0.00% |
| COST momentum | 0.32 | 0.26 | 2.8% | -23% | +0.06% |
| COST last-30min | 0.13 | 0.82 | 3.7% | -5% | +0.65% |
| NFLX momentum | 1.08 | 1.01 | 13.6% | -14% | +0.98% |
| NFLX last-30min | -0.41 | -0.37 | -2.4% | -14% | +0.00% |

## Cost stress: momentum sleeves with worse fills

Same trades, with extra slippage charged on every buy and sell (1 bp = 0.01% of the trade's value). Harsh costs for the gate: +1 bp for an ETF (ten times its usual spread cost), +3 bp for a single stock. The last column is the slippage at which the profit since May 2024 is gone.

| Sleeve | Sharpe since, as tested | +1 bp per side | +3 bp per side | Sharpe before May 2024 at +3 bp | Edge gone at |
|---|---|---|---|---|---|
| AAPL momentum | 0.01 | -0.38 | -1.15 | -0.62 | about 0.0 bp |
| MSFT momentum | 0.62 | 0.18 | -0.69 | -1.30 | about 1.4 bp |
| NVDA momentum | 0.28 | 0.02 | -0.50 | 0.39 | about 1.1 bp |
| AMZN momentum | -0.48 | -0.91 | -1.74 | 0.11 | no edge |
| META momentum | 0.05 | -0.30 | -0.98 | -0.45 | about 0.1 bp |
| GOOGL momentum | 0.60 | 0.23 | -0.51 | -0.58 | about 1.6 bp |
| AVGO momentum | 0.48 | 0.22 | -0.29 | -0.88 | about 1.9 bp |
| TSLA momentum | 1.10 | 0.88 | 0.44 | 0.94 | about 5.0 bp |
| COST momentum | 0.26 | -0.26 | -1.28 | -1.37 | about 0.5 bp |
| NFLX momentum | 1.01 | 0.65 | -0.05 | 0.16 | about 2.9 bp |

## Portfolios (unlevered, each sleeve at 10%/yr risk)

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| All 20 sleeves, equal risk | 1.27 | -0.19 | -0.8% | -6% | +0.00% |
| Momentum sleeves only | 1.68 | 0.81 | 3.6% | -4% | +0.64% |
| Last-30min sleeves only | 0.42 | -1.09 | -5.0% | -13% | +0.00% |
| Sleeves with Sharpe > 0.5 before May 2024 (9) | 2.26 | 0.45 | 1.9% | -5% | +0.20% |

## Levered to the first-half Kelly leverage, scored on the unseen half

| Portfolio | Leverage | CAGR since | Max DD since | Median week | Weeks >= +7% | Worst week |
|---|---|---|---|---|---|---|
| All 20 sleeves, equal risk | 29.5x (Kelly) | -51.9% | -91% | -0.71% | 26% | -41.0% |
| All 20 sleeves, equal risk | 4.0x (capped 4x) | -3.7% | -21% | -0.05% | 0% | -6.1% |
| All 20 sleeves, equal risk | 14.7x (half Kelly) | -21.0% | -62% | -0.26% | 10% | -21.7% |
| Momentum sleeves only | 33.3x (Kelly) | 27.1% | -90% | -1.51% | 33% | -39.1% |
| Momentum sleeves only | 4.0x (capped 4x) | 13.8% | -16% | -0.12% | 1% | -5.2% |
| Momentum sleeves only | 16.7x (half Kelly) | 41.8% | -55% | -0.63% | 24% | -20.8% |
| Last-30min sleeves only | 6.7x (Kelly) | -32.0% | -64% | -0.61% | 3% | -19.3% |
| Last-30min sleeves only | 4.0x (capped 4x) | -19.5% | -44% | -0.35% | 1% | -11.7% |
| Last-30min sleeves only | 3.4x (half Kelly) | -16.6% | -39% | -0.30% | 1% | -9.9% |
| Sleeves with Sharpe > 0.5 before May 2024 (9) | 46.1x (Kelly) | -62.9% | -99% | +0.35% | 40% | -66.6% |
| Sleeves with Sharpe > 0.5 before May 2024 (9) | 4.0x (capped 4x) | 6.6% | -19% | +0.20% | 1% | -7.9% |
| Sleeves with Sharpe > 0.5 before May 2024 (9) | 23.1x (half Kelly) | -2.4% | -80% | +0.83% | 27% | -39.7% |

Average correlation between sleeves (before May 2024): 0.14. Lower is better: it is what lets a portfolio's Sharpe beat its parts.

Momentum sleeve correlations (before May 2024):

|                |   AAPL momentum |   MSFT momentum |   NVDA momentum |   AMZN momentum |   META momentum |   GOOGL momentum |   AVGO momentum |   TSLA momentum |   COST momentum |   NFLX momentum |
|:---------------|----------------:|----------------:|----------------:|----------------:|----------------:|-----------------:|----------------:|----------------:|----------------:|----------------:|
| AAPL momentum  |            1    |            0.29 |            0.22 |            0.28 |            0.22 |             0.29 |            0.2  |            0.12 |            0.13 |            0.18 |
| MSFT momentum  |            0.29 |            1    |            0.18 |            0.26 |            0.21 |             0.37 |            0.11 |            0.06 |            0.1  |            0.25 |
| NVDA momentum  |            0.22 |            0.18 |            1    |            0.22 |            0.18 |             0.19 |            0.22 |            0.08 |            0.1  |            0.12 |
| AMZN momentum  |            0.28 |            0.26 |            0.22 |            1    |            0.36 |             0.35 |            0.16 |            0.1  |            0.07 |            0.25 |
| META momentum  |            0.22 |            0.21 |            0.18 |            0.36 |            1    |             0.33 |            0.16 |            0.03 |            0.07 |            0.25 |
| GOOGL momentum |            0.29 |            0.37 |            0.19 |            0.35 |            0.33 |             1    |            0.15 |            0.09 |            0.08 |            0.23 |
| AVGO momentum  |            0.2  |            0.11 |            0.22 |            0.16 |            0.16 |             0.15 |            1    |            0.04 |            0.12 |            0.13 |
| TSLA momentum  |            0.12 |            0.06 |            0.08 |            0.1  |            0.03 |             0.09 |            0.04 |            1    |            0.05 |            0.09 |
| COST momentum  |            0.13 |            0.1  |            0.1  |            0.07 |            0.07 |             0.08 |            0.12 |            0.05 |            1    |            0.06 |
| NFLX momentum  |            0.18 |            0.25 |            0.12 |            0.25 |            0.25 |             0.23 |            0.13 |            0.09 |            0.06 |            1    |

