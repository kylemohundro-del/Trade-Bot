# Study 6: outside tech (volatility, cross-asset trend, overnight)

Unseen period starts 2024-05-01. Rules fixed in advance; see research_beyond.py for each one.
Costs per side: SVXY when calm 0.05% realistic, 0.15% harsh; Cross-asset trend 0.03% realistic, 0.10% harsh; SPY overnight 0.01% realistic, 0.03% harsh.

## Every sleeve (as traded: SVXY and SPY at 1x, trend scaled to 10%/yr with first-half volatility)

| Strategy | Costs | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Worst week since | Weeks >= +7% since | Days |
|---|---|---|---|---|---|---|---|---|
| SVXY when calm | realistic | 0.92 | -0.06 | -7.9% | -44% | -33.6% | 2% | 2744 |
| SVXY when calm | harsh | 0.88 | -0.10 | -9.2% | -46% | -33.6% | 2% | 2744 |
| Cross-asset trend | realistic | 0.01 | 0.86 | 8.8% | -10% | -4.8% | 0% | 2473 |
| Cross-asset trend | harsh | -0.04 | 0.81 | 8.3% | -10% | -4.8% | 0% | 2473 |
| SPY overnight | realistic | 0.27 | 0.98 | 10.3% | -17% | -8.2% | 0% | 2744 |
| SPY overnight | harsh | -0.59 | 0.03 | -0.3% | -19% | -8.4% | 0% | 2744 |

## Verdicts

Gate: Sharpe > 0.5 before May 2024, then >= 1.0 since at realistic costs and positive at harsh costs.

- SVXY when calm: **FAIL**
- Cross-asset trend: **FAIL: filtered out before May 2024**
- SPY overnight: **FAIL: filtered out before May 2024**

## Whole account since May 2024: tech seats at 3x plus one sleeve

Share of account = the sleeve's capital as a share of the account, at the sizing in the first table.

| Sleeve | Share of account | Correlation with tech | Sharpe | CAGR | Max DD | Worst week | Weeks >= +7% | Best-case weekly at Kelly |
|---|---|---|---|---|---|---|---|---|
| none | 0% | n/a | 1.05 | 30.9% | -30% | -7.9% | 5% | +1.07% |
| SVXY when calm | 25% | -0.24 | 1.07 | 30.5% | -26% | -9.2% | 5% | +1.10% |
| SVXY when calm | 50% | -0.24 | 0.99 | 29.1% | -25% | -15.5% | 4% | +0.95% |
| SVXY when calm | 100% | -0.24 | 0.74 | 23.5% | -35% | -32.1% | 9% | +0.53% |
| Cross-asset trend | 25% | -0.06 | 1.13 | 33.9% | -28% | -8.2% | 5% | +1.24% |
| Cross-asset trend | 50% | -0.06 | 1.20 | 36.9% | -27% | -8.4% | 6% | +1.40% |
| Cross-asset trend | 100% | -0.06 | 1.31 | 42.8% | -25% | -9.2% | 4% | +1.66% |
| SPY overnight | 25% | -0.01 | 1.14 | 34.3% | -29% | -7.9% | 5% | +1.25% |
| SPY overnight | 50% | -0.01 | 1.21 | 37.7% | -28% | -7.9% | 4% | +1.42% |
| SPY overnight | 100% | -0.01 | 1.33 | 44.4% | -26% | -9.0% | 4% | +1.71% |
