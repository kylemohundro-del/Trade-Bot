# Study 5: outside tech (Bitcoin and Ether)

Unseen period starts 2024-05-01. Nothing was tuned. Trend rule: hold the share of 7, 14, 28-day trailing returns that are positive, decided at 16:00 ET. US-hours momentum: the bot's own rules on crypto, 9:30-16:00 ET. Data: Coinbase.

## Every sleeve

| Strategy | Fees | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Weeks >= +7% since | Days |
|---|---|---|---|---|---|---|---|
| BTC daily trend | no fees (reference) | 1.56 | 0.36 | 6.3% | -31% | 6% | 2614 |
| BTC daily trend | realistic (0.25% per side, Alpaca taker) | 1.39 | 0.01 | -3.4% | -38% | 5% | 2614 |
| BTC daily trend | harsh (0.50% per side) | 1.21 | -0.34 | -12.2% | -47% | 4% | 2614 |
| BTC US-hours momentum, long-only | no fees (reference) | 1.34 | 0.07 | 0.2% | -14% | 0% | 2227 |
| BTC US-hours momentum, long-only | realistic (0.25% per side, Alpaca taker) | -1.83 | -4.76 | -35.4% | -68% | 0% | 2227 |
| BTC US-hours momentum, long-only | harsh (0.50% per side) | -4.19 | -6.81 | -58.5% | -90% | 0% | 2227 |
| BTC US-hours momentum, long/short (reference) | no fees (reference) | 1.38 | 0.90 | 9.7% | -11% | 1% | 2227 |
| BTC US-hours momentum, long/short (reference) | realistic (0.25% per side, Alpaca taker) | -2.21 | -6.16 | -55.8% | -88% | 0% | 2227 |
| BTC US-hours momentum, long/short (reference) | harsh (0.50% per side) | -5.32 | -9.79 | -82.3% | -99% | 0% | 2227 |
| ETH daily trend | no fees (reference) | 1.61 | 0.53 | 14.1% | -40% | 9% | 2614 |
| ETH daily trend | realistic (0.25% per side, Alpaca taker) | 1.49 | 0.29 | 3.8% | -44% | 8% | 2614 |
| ETH daily trend | harsh (0.50% per side) | 1.37 | 0.04 | -5.6% | -49% | 8% | 2614 |
| ETH US-hours momentum, long-only | no fees (reference) | 1.22 | 1.03 | 9.4% | -7% | 0% | 2227 |
| ETH US-hours momentum, long-only | realistic (0.25% per side, Alpaca taker) | -1.71 | -1.71 | -15.8% | -38% | 0% | 2227 |
| ETH US-hours momentum, long-only | harsh (0.50% per side) | -3.98 | -3.73 | -35.4% | -68% | 0% | 2227 |
| ETH US-hours momentum, long/short (reference) | no fees (reference) | 1.15 | 1.37 | 19.4% | -10% | 1% | 2227 |
| ETH US-hours momentum, long/short (reference) | realistic (0.25% per side, Alpaca taker) | -2.99 | -2.69 | -32.9% | -67% | 0% | 2227 |
| ETH US-hours momentum, long/short (reference) | harsh (0.50% per side) | -6.18 | -5.86 | -62.4% | -92% | 0% | 2227 |
| BTC+ETH daily trend | no fees (reference) | 1.82 | 0.50 | 11.3% | -30% | 6% | 2614 |
| BTC+ETH daily trend | realistic (0.25% per side, Alpaca taker) | 1.66 | 0.19 | 1.2% | -34% | 6% | 2614 |
| BTC+ETH daily trend | harsh (0.50% per side) | 1.49 | -0.13 | -8.0% | -41% | 6% | 2614 |
| BTC+ETH US-hours momentum, long-only | no fees (reference) | 1.44 | 0.68 | 4.8% | -7% | 0% | 2227 |
| BTC+ETH US-hours momentum, long-only | realistic (0.25% per side, Alpaca taker) | -2.04 | -3.67 | -26.2% | -55% | 0% | 2227 |
| BTC+ETH US-hours momentum, long-only | harsh (0.50% per side) | -4.77 | -6.24 | -48.1% | -82% | 0% | 2227 |

## Verdicts

Gate: Sharpe > 0.5 before May 2024, then >= 1.0 since at 0.25% per side and positive at 0.50%.

- BTC daily trend: **FAIL**
- BTC US-hours momentum, long-only: **FAIL: filtered out before May 2024**
- BTC US-hours momentum, long/short (reference): **FAIL (not tradable on Alpaca): filtered out before May 2024**
- ETH daily trend: **FAIL**
- ETH US-hours momentum, long-only: **FAIL: filtered out before May 2024**
- ETH US-hours momentum, long/short (reference): **FAIL (not tradable on Alpaca): filtered out before May 2024**
- BTC+ETH daily trend: **FAIL**
- BTC+ETH US-hours momentum, long-only: **FAIL: filtered out before May 2024**

## Whole account since May 2024: tech seats at 3x plus a crypto seat

Tech seats: SPY momentum, QQQ momentum, XLK momentum, SMH momentum, $80,000 of a $100,000 account, at 3x the paper's size (4x cap ignored). Crypto at realistic fees, 1x, no margin.

| Crypto seat | Share of account | Correlation with tech | Sharpe | CAGR | Max DD | Weeks >= +7% | Best-case weekly at Kelly |
|---|---|---|---|---|---|---|---|
| none | 0% | n/a | 1.05 | 30.9% | -30% | 5% | +1.07% |
| BTC daily trend | 10% | -0.06 | 1.06 | 30.9% | -30% | 5% | +1.08% |
| BTC daily trend | 20% | -0.06 | 1.05 | 30.9% | -30% | 5% | +1.07% |
| BTC daily trend | 30% | -0.06 | 1.04 | 30.7% | -31% | 4% | +1.04% |
| BTC US-hours momentum, long-only | 10% | 0.06 | 0.91 | 25.4% | -31% | 5% | +0.79% |
| BTC US-hours momentum, long-only | 20% | 0.06 | 0.76 | 20.0% | -33% | 5% | +0.55% |
| BTC US-hours momentum, long-only | 30% | 0.06 | 0.61 | 14.9% | -35% | 5% | +0.36% |
| ETH daily trend | 10% | -0.07 | 1.09 | 32.4% | -28% | 5% | +1.15% |
| ETH daily trend | 20% | -0.07 | 1.11 | 33.6% | -28% | 5% | +1.19% |
| ETH daily trend | 30% | -0.07 | 1.11 | 34.7% | -29% | 6% | +1.20% |
| ETH US-hours momentum, long-only | 10% | 0.05 | 1.00 | 28.7% | -30% | 5% | +0.96% |
| ETH US-hours momentum, long-only | 20% | 0.05 | 0.94 | 26.5% | -31% | 5% | +0.85% |
| ETH US-hours momentum, long-only | 30% | 0.05 | 0.88 | 24.4% | -31% | 5% | +0.74% |
| BTC+ETH daily trend | 10% | -0.07 | 1.08 | 31.7% | -29% | 5% | +1.12% |
| BTC+ETH daily trend | 20% | -0.07 | 1.09 | 32.3% | -28% | 5% | +1.14% |
| BTC+ETH daily trend | 30% | -0.07 | 1.09 | 32.8% | -29% | 5% | +1.14% |
| BTC+ETH US-hours momentum, long-only | 10% | 0.07 | 0.95 | 27.0% | -31% | 5% | +0.87% |
| BTC+ETH US-hours momentum, long-only | 20% | 0.07 | 0.85 | 23.2% | -32% | 5% | +0.69% |
| BTC+ETH US-hours momentum, long-only | 30% | 0.07 | 0.74 | 19.6% | -33% | 5% | +0.53% |
