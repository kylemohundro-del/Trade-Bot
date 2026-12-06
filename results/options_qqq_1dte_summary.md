# QQQ 1DTE (next-day expiry) options walk-forward

Source: Databento OPRA minute quotes (fills at bid/ask).

Real QQQ 0DTE prices 2022-11-14 to 2026-12-03. **Pick half:** 2022-11-14 to 2024-11-20. **Test half (unseen):** 2024-11-21 to 2026-12-03.

r = profit / money at risk per trade. Kelly = growth-maximizing % of bankroll to risk per trade.

## Every variant (Alpaca costs)

| Variant | Pick: trades | win % | avg r | Kelly | growth/yr at Kelly | Test: trades | avg r | growth/yr at pick-half Kelly |
|---|---|---|---|---|---|---|---|---|
| credit vm1.0 short_offset=0 width=1 | 393 | 32% | -0.047 | 0.0% | 1.00x | 389 | -0.071 | 1.00x |
| credit vm1.0 short_offset=1 width=1 | 389 | 35% | -0.032 | 0.0% | 1.00x | 391 | -0.063 | 1.00x |
| credit vm1.0 short_offset=2 width=1 | 390 | 34% | -0.031 | 0.0% | 1.00x | 389 | -0.055 | 1.00x |
| credit vm1.5 short_offset=0 width=1 | 281 | 28% | -0.052 | 0.0% | 1.00x | 252 | -0.081 | 1.00x |
| credit vm1.5 short_offset=1 width=1 | 280 | 30% | -0.036 | 0.0% | 1.00x | 254 | -0.066 | 1.00x |
| credit vm1.5 short_offset=2 width=1 | 281 | 30% | -0.034 | 0.0% | 1.00x | 255 | -0.062 | 1.00x |
| long vm1.0 strike_offset=0 | 402 | 38% | +0.064 | 33.5% | 7.30x | 401 | +0.045 | 1.63x |
| long vm1.0 strike_offset=1 | 401 | 37% | +0.073 | 31.0% | 7.96x | 400 | +0.050 | 1.63x |
| long vm1.0 strike_offset=2 | 399 | 36% | +0.086 | 29.0% | 9.46x | 399 | +0.053 | 1.53x |
| long vm1.0 strike_offset=3 | 399 | 35% | +0.097 | 26.5% | 10.04x | 400 | +0.059 | 1.63x |
| long vm1.0 strike_offset=5 | 401 | 31% | +0.110 | 20.5% | 7.23x | 400 | +0.065 | 1.54x |
| long vm1.5 strike_offset=0 | 286 | 33% | +0.052 | 32.0% | 3.04x | 260 | +0.020 | 0.69x |
| long vm1.5 strike_offset=1 | 286 | 33% | +0.059 | 29.5% | 3.17x | 261 | +0.022 | 0.71x |
| long vm1.5 strike_offset=2 | 286 | 33% | +0.069 | 27.5% | 3.47x | 262 | +0.022 | 0.66x |
| long vm1.5 strike_offset=3 | 285 | 32% | +0.079 | 25.5% | 3.70x | 261 | +0.025 | 0.67x |
| long vm1.5 strike_offset=5 | 284 | 30% | +0.088 | 20.2% | 3.10x | 260 | +0.030 | 0.72x |

## Seat mom_qqq_1dte_long_0dte

**Picked on first half:** `long vm1.0 strike_offset=3` | Kelly 26.5% -> risk 26.5% of bankroll per trade

- Test half, alpaca costs, 400 trades: $1,000 -> $2,673 | max drawdown -99% | +100% days 2 | -50% days 0 | never busted
- Test half, schwab costs, 400 trades: $1,000 -> $341 | max drawdown -100% | +100% days 2 | -50% days 0 | BUSTED on day 280

Bet-size menu on the test half (2,000 reshuffled years, Alpaca costs):

| Risk per trade | Median after 1 yr | Bad year (10th pct) | Great year (90th pct) | Bust odds | 50% drawdown odds | +100% days / yr | $1k to $1M within 2 yrs | Bust within 2 yrs |
|---|---|---|---|---|---|---|---|---|
| 2.0% | 1.21x | 0.97x | 1.60x | 0% | 0% | 0.0 | 0.0% | 0% |
| 5.0% | 1.52x | 0.88x | 2.93x | 0% | 2% | 0.0 | 0.0% | 0% |
| 10.0% | 1.90x | 0.66x | 6.59x | 0% | 43% | 0.0 | 0.0% | 0% |
| 13.2% (half Kelly) | 2.02x | 0.52x | 10.07x | 0% | 72% | 0.0 | 0.1% | 1% |
| 20.0% | 1.89x | 0.26x | 18.14x | 5% | 96% | 0.5 | 2.0% | 13% |
| 26.5% (Kelly) | 1.44x | 0.12x | 23.59x | 18% | 100% | 1.0 | 4.7% | 30% |
| 35.0% | 0.73x | 0.03x | 25.56x | 39% | 100% | 2.0 | 6.1% | 56% |
| 50.0% | 0.10x | 0.00x | 12.02x | 71% | 100% | 4.9 | 4.3% | 85% |
| 75.0% | 0.00x | 0.00x | 0.49x | 94% | 100% | 8.9 | 2.1% | 98% |
| 100.0% | 0.00x | 0.00x | 0.00x | 99% | 100% | 12.8 | 0.9% | 100% |

## Seat mom_qqq_1dte_credit_0dte

No variant showed an edge on the pick half. Seat sits at probe size.
