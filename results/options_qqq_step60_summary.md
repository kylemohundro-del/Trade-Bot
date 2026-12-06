# QQQ 0DTE options walk-forward

Source: Databento OPRA minute quotes (fills at bid/ask).

Real QQQ 0DTE prices 2022-11-14 to 2026-12-04. **Pick half:** 2022-11-14 to 2024-11-21. **Test half (unseen):** 2024-11-22 to 2026-12-04.

r = profit / money at risk per trade. Kelly = growth-maximizing % of bankroll to risk per trade.

## Every variant (Alpaca costs)

| Variant | Pick: trades | win % | avg r | Kelly | growth/yr at Kelly | Test: trades | avg r | growth/yr at pick-half Kelly |
|---|---|---|---|---|---|---|---|---|
| credit vm1.0 short_offset=0 width=1 | 326 | 52% | +0.001 | 1.0% | 1.00x | 310 | -0.003 | 0.99x |
| credit vm1.0 short_offset=1 width=1 | 290 | 53% | -0.004 | 0.0% | 1.00x | 291 | -0.001 | 1.00x |
| credit vm1.0 short_offset=2 width=1 | 206 | 55% | -0.006 | 0.0% | 1.00x | 238 | -0.008 | 1.00x |
| credit vm1.5 short_offset=0 width=1 | 218 | 51% | -0.017 | 0.0% | 1.00x | 197 | +0.014 | 1.00x |
| credit vm1.5 short_offset=1 width=1 | 190 | 52% | -0.015 | 0.0% | 1.00x | 188 | +0.011 | 1.00x |
| credit vm1.5 short_offset=2 width=1 | 136 | 55% | -0.024 | 0.0% | 1.00x | 162 | +0.001 | 1.00x |
| long vm1.0 strike_offset=0 | 328 | 36% | +0.175 | 18.5% | 10.94x | 310 | +0.142 | 2.13x |
| long vm1.0 strike_offset=1 | 328 | 33% | +0.219 | 13.5% | 8.49x | 310 | +0.154 | 1.76x |
| long vm1.0 strike_offset=2 | 327 | 27% | +0.213 | 7.8% | 3.21x | 310 | +0.151 | 1.54x |
| long vm1.0 strike_offset=3 | 326 | 19% | +0.075 | 1.5% | 1.10x | 310 | +0.123 | 1.21x |
| long vm1.0 strike_offset=5 | 328 | 9% | -0.306 | 0.0% | 1.00x | 310 | -0.002 | 1.00x |
| long vm1.5 strike_offset=0 | 219 | 37% | +0.135 | 15.5% | 2.86x | 198 | +0.094 | 1.37x |
| long vm1.5 strike_offset=1 | 219 | 32% | +0.173 | 12.0% | 2.76x | 198 | +0.080 | 0.96x |
| long vm1.5 strike_offset=2 | 218 | 28% | +0.168 | 6.8% | 1.75x | 198 | +0.041 | 0.82x |
| long vm1.5 strike_offset=3 | 217 | 20% | +0.002 | 0.0% | 1.00x | 198 | -0.015 | 1.00x |
| long vm1.5 strike_offset=5 | 218 | 7% | -0.407 | 0.0% | 1.00x | 198 | -0.089 | 1.00x |

## Seat mom_qqq_step60_long_0dte

**Picked on first half:** `long vm1.0 strike_offset=0` | Kelly 18.5% -> risk 18.5% of bankroll per trade

- Test half, alpaca costs, 310 trades: $1,000 -> $4,615 | max drawdown -99% | +100% days 3 | -50% days 0 | never busted
- Test half, schwab costs, 310 trades: $1,000 -> $1,231 | max drawdown -99% | +100% days 3 | -50% days 0 | never busted

Bet-size menu on the test half (2,000 reshuffled years, Alpaca costs):

| Risk per trade | Median after 1 yr | Bad year (10th pct) | Great year (90th pct) | Bust odds | 50% drawdown odds | +100% days / yr | $1k to $1M within 2 yrs | Bust within 2 yrs |
|---|---|---|---|---|---|---|---|---|
| 2.0% | 1.47x | 0.98x | 2.23x | 0% | 0% | 0.0 | 0.0% | 0% |
| 5.0% | 2.21x | 0.84x | 6.00x | 0% | 18% | 0.0 | 0.0% | 0% |
| 9.2% (half Kelly) | 2.94x | 0.54x | 16.28x | 0% | 76% | 0.0 | 1.1% | 2% |
| 18.5% (Kelly) | 2.15x | 0.09x | 43.76x | 21% | 100% | 1.5 | 9.0% | 32% |
| 20.0% | 1.83x | 0.06x | 45.43x | 26% | 100% | 1.5 | 9.7% | 39% |
| 35.0% | 0.09x | 0.00x | 15.90x | 73% | 100% | 6.5 | 6.7% | 86% |
| 50.0% | 0.00x | 0.00x | 0.48x | 94% | 100% | 11.3 | 2.8% | 99% |
| 75.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 17.2 | 0.8% | 100% |
| 100.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 20.3 | 0.5% | 100% |

## Seat mom_qqq_step60_credit_0dte

**Picked on first half:** `credit vm1.0 short_offset=0 width=1` | Kelly 1.0% -> risk 1.0% of bankroll per trade

- Test half, alpaca costs, 310 trades: $1,000 -> $987 | max drawdown -10% | +100% days 0 | -50% days 0 | never busted
- Test half, schwab costs, 308 trades: $1,000 -> $744 | max drawdown -27% | +100% days 0 | -50% days 0 | never busted

Bet-size menu on the test half (2,000 reshuffled years, Alpaca costs):

| Risk per trade | Median after 1 yr | Bad year (10th pct) | Great year (90th pct) | Bust odds | 50% drawdown odds | +100% days / yr | $1k to $1M within 2 yrs | Bust within 2 yrs |
|---|---|---|---|---|---|---|---|---|
| 0.5% (half Kelly) | 1.00x | 0.96x | 1.03x | 0% | 0% | 0.0 | 0.0% | 0% |
| 1.0% (Kelly) | 1.00x | 0.92x | 1.07x | 0% | 0% | 0.0 | 0.0% | 0% |
| 5.0% | 0.95x | 0.65x | 1.35x | 0% | 3% | 0.0 | 0.0% | 0% |
| 10.0% | 0.83x | 0.39x | 1.70x | 0% | 45% | 0.0 | 0.0% | 1% |
| 20.0% | 0.52x | 0.11x | 2.16x | 12% | 94% | 0.0 | 0.0% | 40% |
| 35.0% | 0.14x | 0.01x | 1.72x | 57% | 100% | 0.0 | 0.0% | 85% |
| 50.0% | 0.01x | 0.00x | 0.62x | 84% | 100% | 0.0 | 0.0% | 98% |
| 75.0% | 0.00x | 0.00x | 0.01x | 99% | 100% | 0.0 | 0.1% | 100% |
| 100.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 0.0 | 0.1% | 100% |

**Failed on unseen data.** Live seat drops to probe size (2%).
