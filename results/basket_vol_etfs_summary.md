# Same rules across 4 symbols (vol_etfs)

Unseen period starts 2024-05-01. Nothing was tuned. Costs $0.0045/share/side. Split-adjusted prices. Momentum decides every 30 minutes and exits at minute 385 (15:55, as the live bot does).

## Every sleeve

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| VXX momentum | -0.02 | 0.61 | 11.0% | -17% | +0.35% |
| VXX last-30min | -0.27 | 1.09 | 18.4% | -12% | +1.15% |
| UVXY momentum | -0.11 | 0.75 | 14.3% | -17% | +0.54% |
| UVXY last-30min | -0.06 | 0.95 | 23.5% | -21% | +0.88% |
| SVXY momentum | 0.53 | 0.51 | 8.8% | -20% | +0.25% |
| SVXY last-30min | -0.02 | 1.17 | 10.3% | -7% | +1.32% |
| VIXY momentum | 0.34 | 0.63 | 11.6% | -20% | +0.39% |
| VIXY last-30min | -0.41 | 1.02 | 17.2% | -13% | +1.01% |

## Cost stress: momentum sleeves with worse fills

Same trades, with extra slippage charged on every buy and sell (1 bp = 0.01% of the trade's value). Harsh costs for the gate: +1 bp for an ETF (ten times its usual spread cost), +3 bp for a single stock. The last column is the slippage at which the profit since May 2024 is gone.

| Sleeve | Sharpe since, as tested | +1 bp per side | +3 bp per side | Sharpe before May 2024 at +3 bp | Edge gone at |
|---|---|---|---|---|---|
| VXX momentum | 0.61 | 0.45 | 0.14 | -0.53 | about 3.9 bp |
| UVXY momentum | 0.75 | 0.65 | 0.44 | -0.34 | about 7.2 bp |
| SVXY momentum | 0.51 | 0.19 | -0.45 | -0.29 | about 1.6 bp |
| VIXY momentum | 0.63 | 0.48 | 0.17 | -0.16 | about 4.1 bp |

## Portfolios (unlevered, each sleeve at 10%/yr risk)

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| All 8 sleeves, equal risk | 0.06 | 1.02 | 8.8% | -6% | +1.01% |
| Momentum sleeves only | 0.26 | 0.65 | 8.2% | -12% | +0.41% |
| Last-30min sleeves only | -0.23 | 1.06 | 8.9% | -6% | +1.09% |
| Sleeves with Sharpe > 0.5 before May 2024 (1) | 0.53 | 0.51 | 5.1% | -11% | +0.25% |

## Levered to the first-half Kelly leverage, scored on the unseen half

| Portfolio | Leverage | CAGR since | Max DD since | Median week | Weeks >= +7% | Worst week |
|---|---|---|---|---|---|---|
| All 8 sleeves, equal risk | 0.8x (Kelly) | 7.3% | -5% | +0.07% | 0% | -2.0% |
| All 8 sleeves, equal risk | 0.8x (capped 4x) | 7.3% | -5% | +0.07% | 0% | -2.0% |
| All 8 sleeves, equal risk | 0.4x (half Kelly) | 3.6% | -3% | +0.03% | 0% | -1.0% |
| Momentum sleeves only | 2.9x (Kelly) | 20.2% | -32% | -0.21% | 8% | -12.7% |
| Momentum sleeves only | 2.9x (capped 4x) | 20.2% | -32% | -0.21% | 8% | -12.7% |
| Momentum sleeves only | 1.5x (half Kelly) | 11.6% | -17% | -0.11% | 5% | -6.5% |
| Sleeves with Sharpe > 0.5 before May 2024 (1) | 5.3x (Kelly) | 15.1% | -51% | -0.46% | 11% | -19.0% |
| Sleeves with Sharpe > 0.5 before May 2024 (1) | 4.0x (capped 4x) | 14.3% | -40% | -0.31% | 8% | -14.5% |
| Sleeves with Sharpe > 0.5 before May 2024 (1) | 2.7x (half Kelly) | 11.4% | -27% | -0.19% | 5% | -9.8% |

Average correlation between sleeves (before May 2024): 0.40. Lower is better: it is what lets a portfolio's Sharpe beat its parts.

Momentum sleeve correlations (before May 2024):

|               |   VXX momentum |   UVXY momentum |   SVXY momentum |   VIXY momentum |
|:--------------|---------------:|----------------:|----------------:|----------------:|
| VXX momentum  |           1    |            0.71 |            0.87 |            0.88 |
| UVXY momentum |           0.71 |            1    |            0.6  |            0.62 |
| SVXY momentum |           0.87 |            0.6  |            1    |            0.96 |
| VIXY momentum |           0.88 |            0.62 |            0.96 |            1    |

