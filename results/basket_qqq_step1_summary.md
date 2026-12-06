# Same rules across 1 symbols (qqq_step1)

Unseen period starts 2024-05-01. Nothing was tuned. Costs $0.0045/share/side. Split-adjusted prices. Momentum decides every 1 minutes and exits at minute 385 (15:55, as the live bot does).

## Every sleeve

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| QQQ momentum | 0.89 | 0.99 | 15.1% | -15% | +0.94% |
| QQQ last-30min | 0.57 | -1.44 | -6.2% | -15% | +0.00% |

## Cost stress: momentum sleeves with worse fills

Same trades, with extra slippage charged on every buy and sell (1 bp = 0.01% of the trade's value). Harsh costs for the gate: +1 bp for an ETF (ten times its usual spread cost), +3 bp for a single stock. The last column is the slippage at which the profit since May 2024 is gone.

| Sleeve | Sharpe since, as tested | +1 bp per side | +3 bp per side | Sharpe before May 2024 at +3 bp | Edge gone at |
|---|---|---|---|---|---|
| QQQ momentum | 0.99 | -1.05 | -0.94 | -4.52 | about 0.5 bp |

## Portfolios (unlevered, each sleeve at 10%/yr risk)

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| All 2 sleeves, equal risk | 0.98 | -0.02 | -0.4% | -11% | +0.00% |
| Momentum sleeves only | 0.89 | 0.99 | 10.3% | -10% | +0.94% |
| Last-30min sleeves only | 0.57 | -1.44 | -10.4% | -24% | +0.00% |
| Sleeves with Sharpe > 0.5 before May 2024 (2) | 0.98 | -0.02 | -0.4% | -11% | +0.00% |

## Levered to the first-half Kelly leverage, scored on the unseen half

| Portfolio | Leverage | CAGR since | Max DD since | Median week | Weeks >= +7% | Worst week |
|---|---|---|---|---|---|---|
| All 2 sleeves, equal risk | 13.1x (Kelly) | -34.4% | -86% | -1.11% | 20% | -26.5% |
| All 2 sleeves, equal risk | 4.0x (capped 4x) | -4.4% | -37% | -0.11% | 4% | -8.3% |
| All 2 sleeves, equal risk | 6.5x (half Kelly) | -10.7% | -56% | -0.17% | 9% | -13.5% |
| Momentum sleeves only | 8.9x (Kelly) | 70.3% | -65% | -0.56% | 22% | -16.4% |
| Momentum sleeves only | 4.0x (capped 4x) | 39.3% | -36% | -0.25% | 7% | -7.5% |
| Momentum sleeves only | 4.4x (half Kelly) | 42.9% | -40% | -0.28% | 7% | -8.3% |
| Last-30min sleeves only | 5.7x (Kelly) | -50.4% | -82% | -0.85% | 6% | -18.0% |
| Last-30min sleeves only | 4.0x (capped 4x) | -37.6% | -69% | -0.52% | 3% | -12.8% |
| Last-30min sleeves only | 2.9x (half Kelly) | -27.9% | -56% | -0.33% | 2% | -9.2% |
| Sleeves with Sharpe > 0.5 before May 2024 (2) | 13.1x (Kelly) | -34.4% | -86% | -1.11% | 20% | -26.5% |
| Sleeves with Sharpe > 0.5 before May 2024 (2) | 4.0x (capped 4x) | -4.4% | -37% | -0.11% | 4% | -8.3% |
| Sleeves with Sharpe > 0.5 before May 2024 (2) | 6.5x (half Kelly) | -10.7% | -56% | -0.17% | 9% | -13.5% |

Average correlation between sleeves (before May 2024): 0.11. Lower is better: it is what lets a portfolio's Sharpe beat its parts.

Momentum sleeve correlations (before May 2024):

|              |   QQQ momentum |
|:-------------|---------------:|
| QQQ momentum |              1 |

