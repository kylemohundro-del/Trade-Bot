# Same rules across 6 symbols (fx)

Unseen period starts 2024-05-01. Nothing was tuned. Costs $0.0045/share/side. Split-adjusted prices. Momentum decides every 30 minutes and exits at minute 385 (15:55, as the live bot does).

## Every sleeve

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| FXE momentum | -1.39 | -1.51 | -11.2% | -26% | +0.00% |
| FXE last-30min | -2.00 | -3.13 | -2.6% | -6% | +0.00% |
| FXY momentum | -1.28 | -1.04 | -8.5% | -24% | +0.00% |
| FXY last-30min | -2.54 | -4.48 | -3.9% | -10% | +0.00% |
| FXB momentum | -1.35 | -0.44 | -4.2% | -14% | +0.00% |
| FXB last-30min | -1.24 | -2.30 | -2.5% | -7% | +0.00% |
| FXA momentum | -1.62 | -0.72 | -7.1% | -25% | +0.00% |
| FXA last-30min | -2.59 | -2.72 | -3.4% | -9% | +0.00% |
| FXC momentum | -1.93 | -2.02 | -14.1% | -32% | +0.00% |
| FXC last-30min | -2.71 | -3.37 | -3.1% | -8% | +0.00% |
| UUP momentum | -4.42 | -3.88 | -27.2% | -56% | +0.00% |
| UUP last-30min | -8.29 | -9.70 | -7.6% | -18% | +0.00% |

## Cost stress: momentum sleeves with worse fills

Same trades, with extra slippage charged on every buy and sell (1 bp = 0.01% of the trade's value). Harsh costs for the gate: +1 bp for an ETF (ten times its usual spread cost), +3 bp for a single stock. The last column is the slippage at which the profit since May 2024 is gone.

| Sleeve | Sharpe since, as tested | +1 bp per side | +3 bp per side | Sharpe before May 2024 at +3 bp | Edge gone at |
|---|---|---|---|---|---|
| FXE momentum | -1.51 | -3.49 | -6.75 | -6.48 | no edge |
| FXY momentum | -1.04 | -2.59 | -5.24 | -5.97 | no edge |
| FXB momentum | -0.44 | -2.07 | -4.95 | -5.59 | no edge |
| FXA momentum | -0.72 | -2.08 | -4.54 | -5.38 | no edge |
| FXC momentum | -2.02 | -4.08 | -7.36 | -6.57 | no edge |
| UUP momentum | -3.88 | -5.60 | -7.96 | -8.79 | no edge |

## Portfolios (unlevered, each sleeve at 10%/yr risk)

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| All 12 sleeves, equal risk | -6.34 | -5.99 | -23.5% | -50% | +0.00% |
| Momentum sleeves only | -3.52 | -2.43 | -14.3% | -33% | +0.00% |
| Last-30min sleeves only | -6.02 | -6.64 | -31.9% | -63% | +0.00% |

## Levered to the first-half Kelly leverage, scored on the unseen half

| Portfolio | Leverage | CAGR since | Max DD since | Median week | Weeks >= +7% | Worst week |
|---|---|---|---|---|---|---|

Average correlation between sleeves (before May 2024): 0.09. Lower is better: it is what lets a portfolio's Sharpe beat its parts.

Momentum sleeve correlations (before May 2024):

|              |   FXE momentum |   FXY momentum |   FXB momentum |   FXA momentum |   FXC momentum |   UUP momentum |
|:-------------|---------------:|---------------:|---------------:|---------------:|---------------:|---------------:|
| FXE momentum |           1    |           0.15 |           0.19 |           0.16 |           0.07 |           0.6  |
| FXY momentum |           0.15 |           1    |           0.06 |           0.2  |           0.02 |           0.26 |
| FXB momentum |           0.19 |           0.06 |           1    |           0.17 |           0.07 |           0.23 |
| FXA momentum |           0.16 |           0.2  |           0.17 |           1    |           0.2  |           0.26 |
| FXC momentum |           0.07 |           0.02 |           0.07 |           0.2  |           1    |           0.15 |
| UUP momentum |           0.6  |           0.26 |           0.23 |           0.26 |           0.15 |           1    |

