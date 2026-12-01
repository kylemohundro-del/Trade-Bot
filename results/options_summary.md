# Seats 2 and 3: 0DTE options walk-forward

Source: Databento OPRA minute quotes (fills at bid/ask).

Real SPY 0DTE prices 2022-11-14 to 2026-11-27. **Pick half:** 2022-11-14 to 2024-11-18. **Test half (unseen):** 2024-11-19 to 2026-11-27.

r = profit / money at risk per trade. Kelly = growth-maximizing % of bankroll to risk per trade.

## Every variant (Alpaca costs)

| Variant | Pick: trades | win % | avg r | Kelly | growth/yr at Kelly | Test: trades | avg r | growth/yr at pick-half Kelly |
|---|---|---|---|---|---|---|---|---|
| credit vm1.0 short_offset=0 width=1 | 424 | 46% | +0.009 | 9.2% | 1.09x | 440 | -0.039 | 0.40x |
| credit vm1.0 short_offset=1 width=1 | 357 | 50% | -0.000 | 0.0% | 1.00x | 407 | -0.032 | 1.00x |
| credit vm1.0 short_offset=2 width=1 | 211 | 47% | -0.015 | 0.0% | 1.00x | 310 | -0.030 | 1.00x |
| credit vm1.5 short_offset=0 width=1 | 273 | 46% | +0.005 | 5.3% | 1.02x | 287 | -0.037 | 0.74x |
| credit vm1.5 short_offset=1 width=1 | 232 | 47% | -0.008 | 0.0% | 1.00x | 262 | -0.031 | 1.00x |
| credit vm1.5 short_offset=2 width=1 | 146 | 45% | -0.019 | 0.0% | 1.00x | 196 | -0.025 | 1.00x |
| long vm1.0 strike_offset=0 | 426 | 31% | +0.127 | 16.8% | 7.79x | 443 | +0.006 | 0.08x |
| long vm1.0 strike_offset=1 | 426 | 28% | +0.156 | 11.0% | 5.00x | 443 | -0.003 | 0.13x |
| long vm1.0 strike_offset=2 | 426 | 21% | +0.148 | 5.0% | 2.00x | 443 | -0.020 | 0.36x |
| long vm1.0 strike_offset=3 | 422 | 16% | +0.064 | 1.0% | 1.07x | 443 | -0.018 | 0.89x |
| long vm1.0 strike_offset=5 | 422 | 7% | -0.341 | 0.0% | 1.00x | 443 | -0.156 | 1.00x |
| long vm1.5 strike_offset=0 | 275 | 29% | +0.097 | 14.3% | 2.40x | 288 | +0.034 | 0.61x |
| long vm1.5 strike_offset=1 | 275 | 25% | +0.109 | 8.5% | 1.79x | 288 | +0.031 | 0.71x |
| long vm1.5 strike_offset=2 | 275 | 20% | +0.083 | 3.2% | 1.19x | 287 | +0.009 | 0.87x |
| long vm1.5 strike_offset=3 | 274 | 15% | -0.000 | 0.0% | 1.00x | 287 | +0.007 | 1.00x |
| long vm1.5 strike_offset=5 | 274 | 7% | -0.358 | 0.0% | 1.00x | 287 | -0.136 | 1.00x |

## Seat mom_long_0dte

**Picked on first half:** `long vm1.0 strike_offset=0` | Kelly 16.8% -> risk 16.8% of bankroll per trade

- Test half, alpaca costs, 443 trades: $1,000 -> $7 | max drawdown -100% | +100% days 3 | -50% days 0 | BUSTED on day 212
- Test half, schwab costs, 443 trades: $1,000 -> $1 | max drawdown -100% | +100% days 3 | -50% days 0 | BUSTED on day 178

Bet-size menu on the test half (2,000 reshuffled years, Alpaca costs):

| Risk per trade | Median after 1 yr | Bad year (10th pct) | Great year (90th pct) | Bust odds | 50% drawdown odds | +100% days / yr |
|---|---|---|---|---|---|---|
| 2.0% | 0.96x | 0.66x | 1.44x | 0% | 3% | 0.0 |
| 5.0% | 0.77x | 0.32x | 2.00x | 0% | 70% | 0.0 |
| 8.4% | 0.49x | 0.12x | 2.31x | 12% | 97% | 0.0 |
| 10.0% | 0.37x | 0.07x | 2.28x | 24% | 99% | 0.0 |
| 16.8% (Kelly) | 0.08x | 0.00x | 1.35x | 70% | 100% | 1.4 |
| 20.0% | 0.03x | 0.00x | 0.82x | 82% | 100% | 1.4 |
| 35.0% | 0.00x | 0.00x | 0.01x | 98% | 100% | 4.9 |
| 50.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 8.4 |
| 75.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 12.9 |
| 100.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 18.9 |

**Failed on unseen data.** Live seat drops to probe size (2%).

## Seat mom_credit_0dte

**Picked on first half:** `credit vm1.0 short_offset=0 width=1` | Kelly 9.2% -> risk 9.2% of bankroll per trade

- Test half, alpaca costs, 440 trades: $1,000 -> $161 | max drawdown -86% | +100% days 0 | -50% days 0 | never busted
- Test half, schwab costs, 436 trades: $1,000 -> $4 | max drawdown -100% | +100% days 0 | -50% days 0 | BUSTED on day 230

Bet-size menu on the test half (2,000 reshuffled years, Alpaca costs):

| Risk per trade | Median after 1 yr | Bad year (10th pct) | Great year (90th pct) | Bust odds | 50% drawdown odds | +100% days / yr |
|---|---|---|---|---|---|---|
| 2.0% | 0.84x | 0.73x | 0.97x | 0% | 0% | 0.0 |
| 4.6% | 0.66x | 0.48x | 0.91x | 0% | 22% | 0.0 |
| 9.2% (Kelly) | 0.41x | 0.21x | 0.78x | 0% | 85% | 0.0 |
| 20.0% | 0.10x | 0.03x | 0.43x | 55% | 100% | 0.0 |
| 35.0% | 0.01x | 0.00x | 0.11x | 93% | 100% | 0.0 |
| 50.0% | 0.00x | 0.00x | 0.01x | 99% | 100% | 0.0 |
| 75.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 0.0 |
| 100.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 1.0 |

**Failed on unseen data.** Live seat drops to probe size (2%).
