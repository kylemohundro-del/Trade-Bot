# QQQ 0DTE options walk-forward

Source: Databento OPRA minute quotes (fills at bid/ask).

Real QQQ 0DTE prices 2022-11-14 to 2026-12-03. **Pick half:** 2022-11-14 to 2024-11-20. **Test half (unseen):** 2024-11-21 to 2026-12-03.

r = profit / money at risk per trade. Kelly = growth-maximizing % of bankroll to risk per trade.

## Every variant (Alpaca costs)

| Variant | Pick: trades | win % | avg r | Kelly | growth/yr at Kelly | Test: trades | avg r | growth/yr at pick-half Kelly |
|---|---|---|---|---|---|---|---|---|
| credit vm1.0 short_offset=0 width=1 | 400 | 45% | -0.006 | 0.0% | 1.00x | 403 | -0.031 | 1.00x |
| credit vm1.0 short_offset=1 width=1 | 360 | 47% | -0.010 | 0.0% | 1.00x | 382 | -0.028 | 1.00x |
| credit vm1.0 short_offset=2 width=1 | 253 | 49% | -0.014 | 0.0% | 1.00x | 315 | -0.030 | 1.00x |
| credit vm1.5 short_offset=0 width=1 | 284 | 39% | -0.017 | 0.0% | 1.00x | 262 | -0.040 | 1.00x |
| credit vm1.5 short_offset=1 width=1 | 259 | 41% | -0.017 | 0.0% | 1.00x | 247 | -0.030 | 1.00x |
| credit vm1.5 short_offset=2 width=1 | 179 | 41% | -0.014 | 0.0% | 1.00x | 209 | -0.031 | 1.00x |
| long vm1.0 strike_offset=0 | 402 | 32% | +0.145 | 17.5% | 10.01x | 403 | +0.101 | 1.32x |
| long vm1.0 strike_offset=1 | 402 | 28% | +0.175 | 12.2% | 6.88x | 403 | +0.101 | 1.08x |
| long vm1.0 strike_offset=2 | 401 | 23% | +0.138 | 5.8% | 2.06x | 403 | +0.091 | 1.20x |
| long vm1.0 strike_offset=3 | 400 | 16% | +0.016 | 0.2% | 1.00x | 403 | +0.065 | 1.03x |
| long vm1.0 strike_offset=5 | 402 | 8% | -0.308 | 0.0% | 1.00x | 403 | -0.035 | 1.00x |
| long vm1.5 strike_offset=0 | 286 | 30% | +0.111 | 15.8% | 3.15x | 263 | +0.063 | 0.83x |
| long vm1.5 strike_offset=1 | 286 | 27% | +0.137 | 11.5% | 2.79x | 263 | +0.065 | 0.80x |
| long vm1.5 strike_offset=2 | 285 | 23% | +0.109 | 5.5% | 1.48x | 263 | +0.058 | 0.96x |
| long vm1.5 strike_offset=3 | 284 | 15% | -0.012 | 0.0% | 1.00x | 263 | +0.038 | 1.00x |
| long vm1.5 strike_offset=5 | 285 | 7% | -0.370 | 0.0% | 1.00x | 263 | -0.017 | 1.00x |

## Seat mom_qqq_long_0dte

**Picked on first half:** `long vm1.0 strike_offset=0` | Kelly 17.5% -> risk 17.5% of bankroll per trade

- Test half, alpaca costs, 403 trades: $1,000 -> $1,750 | max drawdown -100% | +100% days 3 | -50% days 0 | BUSTED on day 289
- Test half, schwab costs, 403 trades: $1,000 -> $359 | max drawdown -100% | +100% days 3 | -50% days 0 | BUSTED on day 269

Bet-size menu on the test half (2,000 reshuffled years, Alpaca costs):

| Risk per trade | Median after 1 yr | Bad year (10th pct) | Great year (90th pct) | Bust odds | 50% drawdown odds | +100% days / yr | $1k to $1M within 2 yrs | Bust within 2 yrs |
|---|---|---|---|---|---|---|---|---|
| 2.0% | 1.39x | 0.96x | 2.11x | 0% | 0% | 0.0 | 0.0% | 0% |
| 5.0% | 1.90x | 0.77x | 5.16x | 0% | 28% | 0.0 | 0.0% | 0% |
| 8.8% (half Kelly) | 2.19x | 0.48x | 11.45x | 1% | 83% | 0.0 | 0.2% | 3% |
| 10.0% | 2.14x | 0.39x | 13.86x | 2% | 91% | 0.0 | 0.8% | 6% |
| 17.5% (Kelly) | 1.22x | 0.07x | 25.26x | 27% | 100% | 1.5 | 5.2% | 40% |
| 20.0% | 0.83x | 0.04x | 25.59x | 37% | 100% | 2.0 | 5.8% | 52% |
| 35.0% | 0.02x | 0.00x | 4.51x | 84% | 100% | 6.9 | 2.5% | 94% |
| 50.0% | 0.00x | 0.00x | 0.05x | 97% | 100% | 10.8 | 1.5% | 100% |
| 75.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 17.3 | 0.7% | 100% |
| 100.0% | 0.00x | 0.00x | 0.00x | 100% | 100% | 22.2 | 0.3% | 100% |

## Seat mom_qqq_credit_0dte

No variant showed an edge on the pick half. Seat sits at probe size.
