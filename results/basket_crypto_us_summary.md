# Same rules across 4 symbols (crypto_us)

Unseen period starts 2024-05-01. Nothing was tuned. Costs $0.0045/share/side. Split-adjusted prices. Momentum decides every 30 minutes and exits at minute 385 (15:55, as the live bot does).

## Every sleeve

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| BITO momentum | 1.63 | -0.55 | -6.5% | -21% | +0.00% |
| BITO last-30min | 0.81 | -2.99 | -17.8% | -46% | +0.00% |
| IBIT momentum | 0.90 | 0.36 | 3.5% | -16% | +0.12% |
| IBIT last-30min | 1.06 | -1.45 | -9.1% | -30% | +0.00% |
| COIN momentum | 0.82 | 0.94 | 13.1% | -11% | +0.85% |
| COIN last-30min | 1.15 | -1.13 | -13.9% | -39% | +0.00% |
| MSTR momentum | -2.52 | 1.27 | 15.8% | -13% | +1.56% |
| MSTR last-30min | 0.48 | 1.43 | 24.8% | -23% | +1.99% |

## Cost stress: momentum sleeves with worse fills

Same trades, with extra slippage charged on every buy and sell (1 bp = 0.01% of the trade's value). Harsh costs for the gate: +1 bp for an ETF (ten times its usual spread cost), +3 bp for a single stock. The last column is the slippage at which the profit since May 2024 is gone.

| Sleeve | Sharpe since, as tested | +1 bp per side | +3 bp per side | Sharpe before May 2024 at +3 bp | Edge gone at |
|---|---|---|---|---|---|
| BITO momentum | -0.55 | -0.85 | -1.44 | 1.10 | no edge |
| IBIT momentum | 0.36 | 0.04 | -0.60 | 0.43 | about 1.1 bp |
| COIN momentum | 0.94 | 0.79 | 0.50 | 0.44 | about 6.4 bp |
| MSTR momentum | 1.27 | 1.21 | -0.09 | -3.40 | about 2.9 bp |

## Portfolios (unlevered, each sleeve at 10%/yr risk)

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| All 8 sleeves, equal risk | -1.53 | -0.21 | -1.2% | -11% | +0.00% |
| Momentum sleeves only | -2.32 | 0.61 | 3.9% | -7% | +0.36% |
| Last-30min sleeves only | 0.39 | -0.86 | -6.2% | -25% | +0.00% |
| Sleeves with Sharpe > 0.5 before May 2024 (6) | 1.74 | -1.09 | -5.8% | -19% | +0.00% |

## Levered to the first-half Kelly leverage, scored on the unseen half

| Portfolio | Leverage | CAGR since | Max DD since | Median week | Weeks >= +7% | Worst week |
|---|---|---|---|---|---|---|
| Last-30min sleeves only | 5.2x (Kelly) | -32.6% | -81% | -0.43% | 10% | -19.4% |
| Last-30min sleeves only | 4.0x (capped 4x) | -25.0% | -71% | -0.32% | 5% | -14.9% |
| Last-30min sleeves only | 2.6x (half Kelly) | -16.4% | -54% | -0.20% | 0% | -9.9% |
| Sleeves with Sharpe > 0.5 before May 2024 (6) | 28.7x (Kelly) | -94.1% | -100% | -5.18% | 24% | -62.2% |
| Sleeves with Sharpe > 0.5 before May 2024 (6) | 4.0x (capped 4x) | -22.6% | -58% | -0.62% | 1% | -10.6% |
| Sleeves with Sharpe > 0.5 before May 2024 (6) | 14.4x (half Kelly) | -67.6% | -97% | -2.41% | 18% | -35.1% |

Average correlation between sleeves (before May 2024): 0.19. Lower is better: it is what lets a portfolio's Sharpe beat its parts.

Momentum sleeve correlations (before May 2024):

|               |   BITO momentum |   IBIT momentum |   COIN momentum |   MSTR momentum |
|:--------------|----------------:|----------------:|----------------:|----------------:|
| BITO momentum |            1    |            0.56 |            0.3  |            0.46 |
| IBIT momentum |            0.56 |            1    |            0.13 |            0.25 |
| COIN momentum |            0.3  |            0.13 |            1    |            0.42 |
| MSTR momentum |            0.46 |            0.25 |            0.42 |            1    |

