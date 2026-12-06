# Same rules across 1 symbols (qqq_step5)

Unseen period starts 2024-05-01. Nothing was tuned. Costs $0.0045/share/side. Split-adjusted prices. Momentum decides every 5 minutes and exits at minute 385 (15:55, as the live bot does).

## Every sleeve

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| QQQ momentum | 1.13 | 1.03 | 15.8% | -12% | +1.03% |
| QQQ last-30min | 0.57 | -1.44 | -6.2% | -15% | +0.00% |

## Cost stress: momentum sleeves with worse fills

Same trades, with extra slippage charged on every buy and sell (1 bp = 0.01% of the trade's value). Harsh costs for the gate: +1 bp for an ETF (ten times its usual spread cost), +3 bp for a single stock. The last column is the slippage at which the profit since May 2024 is gone.

| Sleeve | Sharpe since, as tested | +1 bp per side | +3 bp per side | Sharpe before May 2024 at +3 bp | Edge gone at |
|---|---|---|---|---|---|
| QQQ momentum | 1.03 | -0.00 | -1.87 | -2.47 | about 1.0 bp |

## Portfolios (unlevered, each sleeve at 10%/yr risk)

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| All 2 sleeves, equal risk | 1.15 | 0.01 | -0.2% | -10% | +0.00% |
| Momentum sleeves only | 1.13 | 1.03 | 10.8% | -8% | +1.03% |
| Last-30min sleeves only | 0.57 | -1.44 | -10.4% | -24% | +0.00% |
| Sleeves with Sharpe > 0.5 before May 2024 (2) | 1.15 | 0.01 | -0.2% | -10% | +0.00% |

## Levered to the first-half Kelly leverage, scored on the unseen half

| Portfolio | Leverage | CAGR since | Max DD since | Median week | Weeks >= +7% | Worst week |
|---|---|---|---|---|---|---|
| All 2 sleeves, equal risk | 15.4x (Kelly) | -41.8% | -90% | -1.26% | 26% | -33.5% |
| All 2 sleeves, equal risk | 4.0x (capped 4x) | -3.5% | -37% | -0.19% | 3% | -9.2% |
| All 2 sleeves, equal risk | 7.7x (half Kelly) | -12.7% | -62% | -0.51% | 12% | -17.4% |
| Momentum sleeves only | 11.3x (Kelly) | 82.0% | -73% | -1.51% | 31% | -29.0% |
| Momentum sleeves only | 4.0x (capped 4x) | 41.8% | -30% | -0.46% | 7% | -10.7% |
| Momentum sleeves only | 5.7x (half Kelly) | 56.6% | -41% | -0.66% | 14% | -15.0% |
| Last-30min sleeves only | 5.7x (Kelly) | -50.4% | -82% | -0.85% | 6% | -18.0% |
| Last-30min sleeves only | 4.0x (capped 4x) | -37.6% | -69% | -0.52% | 3% | -12.8% |
| Last-30min sleeves only | 2.9x (half Kelly) | -27.9% | -56% | -0.33% | 2% | -9.2% |
| Sleeves with Sharpe > 0.5 before May 2024 (2) | 15.4x (Kelly) | -41.8% | -90% | -1.26% | 26% | -33.5% |
| Sleeves with Sharpe > 0.5 before May 2024 (2) | 4.0x (capped 4x) | -3.5% | -37% | -0.19% | 3% | -9.2% |
| Sleeves with Sharpe > 0.5 before May 2024 (2) | 7.7x (half Kelly) | -12.7% | -62% | -0.51% | 12% | -17.4% |

Average correlation between sleeves (before May 2024): 0.10. Lower is better: it is what lets a portfolio's Sharpe beat its parts.

Momentum sleeve correlations (before May 2024):

|              |   QQQ momentum |
|:-------------|---------------:|
| QQQ momentum |              1 |

