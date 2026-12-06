# SPY 0DTE options walk-forward

Source: Databento OPRA minute quotes (fills at bid/ask).

Real SPY 0DTE prices 2022-11-14 to 2026-12-04. **Pick half:** 2022-11-14 to 2024-11-21. **Test half (unseen):** 2024-11-22 to 2026-12-04.

r = profit / money at risk per trade. Kelly = growth-maximizing % of bankroll to risk per trade.

## Every variant (Alpaca costs)

| Variant | Pick: trades | win % | avg r | Kelly | growth/yr at Kelly | Test: trades | avg r | growth/yr at pick-half Kelly |
|---|---|---|---|---|---|---|---|---|
| credit vm1.0 short_offset=0 width=1 | 342 | 52% | +0.007 | 5.8% | 1.03x | 330 | -0.007 | 0.89x |
| credit vm1.0 short_offset=1 width=1 | 294 | 55% | -0.004 | 0.0% | 1.00x | 306 | -0.008 | 1.00x |
| credit vm1.0 short_offset=2 width=1 | 176 | 52% | -0.019 | 0.0% | 1.00x | 240 | -0.014 | 1.00x |
| credit vm1.5 short_offset=0 width=1 | 214 | 54% | +0.007 | 6.0% | 1.02x | 215 | -0.010 | 0.91x |
| credit vm1.5 short_offset=1 width=1 | 179 | 58% | -0.002 | 0.0% | 1.00x | 192 | -0.012 | 1.00x |
| credit vm1.5 short_offset=2 width=1 | 103 | 58% | -0.005 | 0.0% | 1.00x | 153 | -0.009 | 1.00x |
| long vm1.0 strike_offset=0 | 344 | 34% | +0.104 | 12.8% | 2.89x | 335 | +0.059 | 0.73x |
| long vm1.0 strike_offset=1 | 344 | 30% | +0.116 | 7.8% | 2.01x | 335 | +0.064 | 0.83x |
| long vm1.0 strike_offset=2 | 344 | 22% | +0.086 | 2.8% | 1.21x | 335 | +0.054 | 0.99x |
| long vm1.0 strike_offset=3 | 344 | 16% | -0.017 | 0.0% | 1.00x | 335 | +0.066 | 1.00x |
| long vm1.0 strike_offset=5 | 344 | 8% | -0.391 | 0.0% | 1.00x | 335 | -0.113 | 1.00x |
| long vm1.5 strike_offset=0 | 217 | 38% | +0.124 | 15.2% | 2.55x | 217 | +0.051 | 0.70x |
| long vm1.5 strike_offset=1 | 217 | 30% | +0.151 | 10.0% | 2.10x | 217 | +0.061 | 0.80x |
| long vm1.5 strike_offset=2 | 217 | 22% | +0.154 | 5.3% | 1.48x | 216 | +0.052 | 0.88x |
| long vm1.5 strike_offset=3 | 217 | 16% | +0.065 | 1.2% | 1.05x | 216 | +0.054 | 1.03x |
| long vm1.5 strike_offset=5 | 217 | 8% | -0.342 | 0.0% | 1.00x | 216 | -0.153 | 1.00x |

## Seat mom_step60_long_0dte

**Picked on first half:** `long vm1.0 strike_offset=0` | Kelly 12.8% -> risk 12.8% of bankroll per trade

- Test half, alpaca costs, 335 trades: $1,000 -> $528 | max drawdown -98% | +100% days 1 | -50% days 0 | BUSTED on day 448
- Test half, schwab costs, 335 trades: $1,000 -> $162 | max drawdown -99% | +100% days 0 | -50% days 0 | BUSTED on day 318

Bet-size menu on the test half (2,000 reshuffled years, Alpaca costs):

| Risk per trade | Median after 1 yr | Bad year (10th pct) | Great year (90th pct) | Bust odds | 50% drawdown odds | +100% days / yr | $1k to $1M within 2 yrs | Bust within 2 yrs |
|---|---|---|---|---|---|---|---|---|
| 2.0% | 1.16x | 0.80x | 1.72x | 0% | 0% | 0.0 | 0.0% | 0% |
| 5.0% | 1.23x | 0.50x | 3.21x | 0% | 45% | 0.0 | 0.0% | 0% |
| 6.4% | 1.20x | 0.39x | 3.97x | 0% | 68% | 0.0 | 0.0% | 4% |
| 10.0% | 0.97x | 0.18x | 5.89x | 7% | 95% | 0.0 | 0.1% | 22% |
| 12.8% (Kelly) | 0.72x | 0.09x | 6.70x | 20% | 99% | 0.5 | 0.1% | 41% |
| 20.0% | 0.21x | 0.01x | 5.38x | 55% | 100% | 2.0 | 0.7% | 79% |
| 35.0% | 0.00x | 0.00x | 0.44x | 93% | 100% | 5.0 | 0.6% | 99% |
| 50.0% | 0.00x | 0.00x | 0.00x | 99% | 100% | 8.9 | 0.3% | 100% |
| 75.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 12.9 | 0.2% | 100% |
| 100.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 19.3 | 0.0% | 100% |

**Failed on unseen data.** Live seat drops to probe size (2%).

## Seat mom_step60_credit_0dte

**Picked on first half:** `credit vm1.0 short_offset=0 width=1` | Kelly 5.8% -> risk 5.8% of bankroll per trade

- Test half, alpaca costs, 330 trades: $1,000 -> $793 | max drawdown -41% | +100% days 0 | -50% days 0 | never busted
- Test half, schwab costs, 329 trades: $1,000 -> $144 | max drawdown -87% | +100% days 0 | -50% days 0 | never busted

Bet-size menu on the test half (2,000 reshuffled years, Alpaca costs):

| Risk per trade | Median after 1 yr | Bad year (10th pct) | Great year (90th pct) | Bust odds | 50% drawdown odds | +100% days / yr | $1k to $1M within 2 yrs | Bust within 2 yrs |
|---|---|---|---|---|---|---|---|---|
| 2.9% | 0.96x | 0.78x | 1.17x | 0% | 0% | 0.0 | 0.0% | 0% |
| 5.8% (Kelly) | 0.90x | 0.59x | 1.34x | 0% | 9% | 0.0 | 0.0% | 0% |
| 10.0% | 0.78x | 0.38x | 1.58x | 0% | 50% | 0.0 | 0.0% | 2% |
| 20.0% | 0.46x | 0.11x | 1.90x | 12% | 95% | 0.0 | 0.0% | 43% |
| 35.0% | 0.12x | 0.01x | 1.49x | 60% | 100% | 0.0 | 0.0% | 87% |
| 50.0% | 0.01x | 0.00x | 0.56x | 86% | 100% | 0.0 | 0.1% | 98% |
| 75.0% | 0.00x | 0.00x | 0.01x | 98% | 100% | 0.0 | 0.1% | 100% |
| 100.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 0.0 | 0.1% | 100% |

**Failed on unseen data.** Live seat drops to probe size (2%).
