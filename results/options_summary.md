# Seats 2 and 3: 0DTE options walk-forward

Source: Databento OPRA minute quotes (fills at bid/ask).

Real SPY 0DTE prices 2022-11-14 to 2026-11-30. **Pick half:** 2022-11-14 to 2024-11-19. **Test half (unseen):** 2024-11-20 to 2026-11-30.

r = profit / money at risk per trade. Kelly = growth-maximizing % of bankroll to risk per trade.

## Every variant (Alpaca costs)

| Variant | Pick: trades | win % | avg r | Kelly | growth/yr at Kelly | Test: trades | avg r | growth/yr at pick-half Kelly |
|---|---|---|---|---|---|---|---|---|
| credit vm1.0 short_offset=0 width=1 | 425 | 46% | +0.008 | 8.8% | 1.08x | 439 | -0.039 | 0.43x |
| credit vm1.0 short_offset=1 width=1 | 357 | 50% | -0.000 | 0.0% | 1.00x | 407 | -0.032 | 1.00x |
| credit vm1.0 short_offset=2 width=1 | 211 | 47% | -0.015 | 0.0% | 1.00x | 310 | -0.030 | 1.00x |
| credit vm1.5 short_offset=0 width=1 | 273 | 46% | +0.005 | 5.3% | 1.02x | 287 | -0.037 | 0.74x |
| credit vm1.5 short_offset=1 width=1 | 232 | 47% | -0.008 | 0.0% | 1.00x | 262 | -0.031 | 1.00x |
| credit vm1.5 short_offset=2 width=1 | 146 | 45% | -0.019 | 0.0% | 1.00x | 196 | -0.025 | 1.00x |
| long vm1.0 strike_offset=0 | 427 | 31% | +0.125 | 16.5% | 7.28x | 442 | +0.008 | 0.10x |
| long vm1.0 strike_offset=1 | 427 | 28% | +0.154 | 10.8% | 4.75x | 442 | -0.001 | 0.15x |
| long vm1.0 strike_offset=2 | 427 | 21% | +0.145 | 5.0% | 1.95x | 442 | -0.018 | 0.37x |
| long vm1.0 strike_offset=3 | 423 | 16% | +0.061 | 1.0% | 1.07x | 442 | -0.016 | 0.90x |
| long vm1.0 strike_offset=5 | 423 | 7% | -0.343 | 0.0% | 1.00x | 442 | -0.154 | 1.00x |
| long vm1.5 strike_offset=0 | 275 | 29% | +0.097 | 14.3% | 2.40x | 288 | +0.034 | 0.61x |
| long vm1.5 strike_offset=1 | 275 | 25% | +0.109 | 8.5% | 1.79x | 288 | +0.031 | 0.71x |
| long vm1.5 strike_offset=2 | 275 | 20% | +0.083 | 3.2% | 1.19x | 287 | +0.009 | 0.87x |
| long vm1.5 strike_offset=3 | 274 | 15% | -0.000 | 0.0% | 1.00x | 287 | +0.007 | 1.00x |
| long vm1.5 strike_offset=5 | 274 | 7% | -0.358 | 0.0% | 1.00x | 287 | -0.136 | 1.00x |

## Seat mom_long_0dte

**Picked on first half:** `long vm1.0 strike_offset=0` | Kelly 16.5% -> risk 16.5% of bankroll per trade

- Test half, alpaca costs, 442 trades: $1,000 -> $9 | max drawdown -100% | +100% days 3 | -50% days 0 | BUSTED on day 218
- Test half, schwab costs, 442 trades: $1,000 -> $1 | max drawdown -100% | +100% days 3 | -50% days 0 | BUSTED on day 187

Bet-size menu on the test half (2,000 reshuffled years, Alpaca costs):

| Risk per trade | Median after 1 yr | Bad year (10th pct) | Great year (90th pct) | Bust odds | 50% drawdown odds | +100% days / yr | $1k to $1M within 2 yrs | Bust within 2 yrs |
|---|---|---|---|---|---|---|---|---|
| 2.0% | 0.98x | 0.65x | 1.47x | 0% | 3% | 0.0 | 0.0% | 0% |
| 5.0% | 0.81x | 0.30x | 2.14x | 0% | 68% | 0.0 | 0.0% | 5% |
| 8.2% (half Kelly) | 0.54x | 0.11x | 2.49x | 11% | 97% | 0.0 | 0.0% | 38% |
| 10.0% | 0.40x | 0.06x | 2.49x | 22% | 99% | 0.0 | 0.0% | 55% |
| 16.5% (Kelly) | 0.09x | 0.01x | 1.63x | 65% | 100% | 1.5 | 0.1% | 90% |
| 20.0% | 0.03x | 0.00x | 0.99x | 80% | 100% | 1.5 | 0.1% | 96% |
| 35.0% | 0.00x | 0.00x | 0.02x | 98% | 100% | 4.9 | 0.1% | 100% |
| 50.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 8.4 | 0.0% | 100% |
| 75.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 12.7 | 0.1% | 100% |
| 100.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 18.7 | 0.0% | 100% |

**Failed on unseen data.** Live seat drops to probe size (2%).

## Seat mom_credit_0dte

**Picked on first half:** `credit vm1.0 short_offset=0 width=1` | Kelly 8.8% -> risk 8.8% of bankroll per trade

- Test half, alpaca costs, 439 trades: $1,000 -> $183 | max drawdown -84% | +100% days 0 | -50% days 0 | never busted
- Test half, schwab costs, 435 trades: $1,000 -> $6 | max drawdown -99% | +100% days 0 | -50% days 0 | BUSTED on day 248

Bet-size menu on the test half (2,000 reshuffled years, Alpaca costs):

| Risk per trade | Median after 1 yr | Bad year (10th pct) | Great year (90th pct) | Bust odds | 50% drawdown odds | +100% days / yr | $1k to $1M within 2 yrs | Bust within 2 yrs |
|---|---|---|---|---|---|---|---|---|
| 2.0% | 0.84x | 0.73x | 0.97x | 0% | 0% | 0.0 | 0.0% | 0% |
| 4.4% | 0.68x | 0.49x | 0.92x | 0% | 17% | 0.0 | 0.0% | 0% |
| 8.8% (Kelly) | 0.44x | 0.23x | 0.80x | 0% | 81% | 0.0 | 0.0% | 22% |
| 10.0% | 0.38x | 0.18x | 0.76x | 2% | 87% | 0.0 | 0.0% | 39% |
| 20.0% | 0.11x | 0.03x | 0.44x | 54% | 100% | 0.0 | 0.0% | 95% |
| 35.0% | 0.01x | 0.00x | 0.12x | 93% | 100% | 0.0 | 0.0% | 100% |
| 50.0% | 0.00x | 0.00x | 0.01x | 99% | 100% | 0.0 | 0.0% | 100% |
| 75.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 0.0 | 0.0% | 100% |
| 100.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 1.0 | 0.0% | 100% |

**Failed on unseen data.** Live seat drops to probe size (2%).
