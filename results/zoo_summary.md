# Study 8: the strategy zoo

98 variants from 15 families, rules fixed in advance (see research_zoo.py). Pick half: 2016 to Apr 2024; unseen: 2024-05-01 on. Costs per side: 2 bps realistic, 6 bps harsh (ORB 1 and 3 bps plus stop slippage).

Luck bar: the best of 98 trials with no edge at all would show a pick-half Sharpe near 1.05. A variant survives only if its deflated Sharpe ratio is above 0.95.

Survived the luck bar: 0. Passed the unseen half too: 0.

## Leaderboard (top 30 by deflated Sharpe, then every PASS)

| Family | Variant | Sharpe before May 2024 | Deflated Sharpe | Sharpe since (unseen) | Harsh costs | CAGR since | Max DD since | Worst week | Days in market | Corr. with live book | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F10 vol-managed | QQQ 15% vol target, 2x cap | 1.09 | 0.55 | 0.90 | 0.88 | 15.0% | -17% | -5.3% | 100% | -0.18 | luck-level on pick half |
| F5 IBS | QQQ IBS < 0.2 | 1.06 | 0.52 | 1.00 | 0.80 | 12.9% | -7% | -6.4% | 32% | 0.10 | luck-level on pick half |
| F10 vol-managed | SPY 15% vol target, 2x cap | 1.00 | 0.45 | 0.84 | 0.81 | 13.8% | -18% | -6.4% | 100% | -0.19 | luck-level on pick half |
| F14 leveraged + filters | TQQQ while QQQ > 200-day and VIX < VIX3M | 0.96 | 0.41 | 0.32 | 0.31 | 2.8% | -43% | -17.1% | 82% | -0.21 | luck-level on pick half |
| F1 trend timing | QQQ above 200-day average | 0.96 | 0.41 | 0.84 | 0.83 | 14.3% | -15% | -5.8% | 84% | -0.21 | luck-level on pick half |
| F1 trend timing | SPY above 100-day average | 0.96 | 0.41 | 1.19 | 1.17 | 13.8% | -8% | -4.1% | 82% | -0.20 | luck-level on pick half |
| F2 time-series momentum | QQQ 126-day return > 0 | 0.96 | 0.41 | 0.95 | 0.95 | 16.6% | -13% | -5.8% | 84% | -0.19 | luck-level on pick half |
| F1 trend timing | QQQ above 50-day average | 0.92 | 0.36 | 0.76 | 0.71 | 10.5% | -15% | -5.5% | 75% | -0.15 | luck-level on pick half |
| F1 trend timing | SOXL above 200-day average | 0.91 | 0.36 | 0.86 | 0.86 | 37.8% | -77% | -33.9% | 84% | -0.15 | luck-level on pick half |
| F3 sector momentum | top 1 by 12-1m | 0.89 | 0.34 | 0.37 | 0.35 | 5.8% | -22% | -12.0% | 100% | -0.07 | luck-level on pick half |
| F1 trend timing | TQQQ above 200-day average | 0.89 | 0.33 | 0.66 | 0.66 | 23.1% | -43% | -17.1% | 84% | -0.21 | luck-level on pick half |
| F11 VIX curve | SPY while VIX < VIX3M | 0.89 | 0.33 | 0.86 | 0.81 | 10.7% | -11% | -4.3% | 95% | -0.21 | luck-level on pick half |
| F2 time-series momentum | QQQ 252-day return > 0 | 0.87 | 0.32 | 0.73 | 0.72 | 14.1% | -28% | -10.5% | 89% | -0.21 | luck-level on pick half |
| F5 IBS | QQQ IBS < 0.1 | 0.90 | 0.32 | 0.89 | 0.73 | 7.8% | -7% | -6.3% | 18% | -0.09 | luck-level on pick half |
| F1 trend timing | UPRO above 100-day average | 0.85 | 0.30 | 0.93 | 0.92 | 29.5% | -24% | -12.3% | 82% | -0.20 | luck-level on pick half |
| F1 trend timing | TQQQ above 50-day average | 0.85 | 0.29 | 0.60 | 0.58 | 17.9% | -43% | -16.0% | 75% | -0.15 | luck-level on pick half |
| F1 trend timing | SOXL above 100-day average | 0.83 | 0.27 | 0.55 | 0.55 | 4.0% | -85% | -31.0% | 79% | -0.15 | luck-level on pick half |
| F1 trend timing | SPY above 200-day average | 0.81 | 0.27 | 0.96 | 0.95 | 11.7% | -11% | -5.4% | 85% | -0.21 | luck-level on pick half |
| F11 VIX curve | QQQ while VIX < VIX3M | 0.81 | 0.25 | 0.60 | 0.57 | 9.9% | -16% | -5.9% | 95% | -0.21 | luck-level on pick half |
| F3 sector momentum | top 3 by 3m | 0.79 | 0.24 | 0.84 | 0.81 | 12.0% | -17% | -9.0% | 100% | -0.10 | luck-level on pick half |
| F2 time-series momentum | QQQ 63-day return > 0 | 0.78 | 0.23 | 0.68 | 0.66 | 10.1% | -13% | -5.5% | 78% | -0.21 | luck-level on pick half |
| F1 trend timing | QQQ above 100-day average | 0.76 | 0.21 | 0.61 | 0.58 | 8.9% | -19% | -6.1% | 81% | -0.16 | luck-level on pick half |
| F2 time-series momentum | SPY 126-day return > 0 | 0.75 | 0.21 | 0.99 | 0.97 | 12.1% | -10% | -4.1% | 83% | -0.20 | luck-level on pick half |
| F2 time-series momentum | QQQ 21-day return > 0 | 0.74 | 0.19 | 0.80 | 0.73 | 10.7% | -15% | -5.5% | 72% | -0.21 | luck-level on pick half |
| F11 VIX curve | TQQQ while VIX < VIX3M | 0.72 | 0.18 | 0.43 | 0.42 | 8.3% | -46% | -17.1% | 95% | -0.21 | luck-level on pick half |
| F2 time-series momentum | SPY 21-day return > 0 | 0.72 | 0.18 | 0.83 | 0.75 | 7.8% | -10% | -4.1% | 74% | -0.20 | luck-level on pick half |
| F3 sector momentum | top 3 by 6m | 0.70 | 0.17 | 0.42 | 0.40 | 5.6% | -21% | -11.8% | 100% | -0.10 | luck-level on pick half |
| F1 trend timing | UPRO above 200-day average | 0.69 | 0.17 | 0.69 | 0.69 | 20.5% | -30% | -15.6% | 85% | -0.20 | luck-level on pick half |
| F2 time-series momentum | SPY 252-day return > 0 | 0.68 | 0.17 | 0.89 | 0.88 | 13.0% | -23% | -9.2% | 88% | -0.20 | luck-level on pick half |
| F2 time-series momentum | SPY 63-day return > 0 | 0.69 | 0.17 | 1.22 | 1.20 | 14.0% | -8% | -4.1% | 80% | -0.21 | luck-level on pick half |

## By family (best unseen Sharpe among its variants, realistic costs)

| Family | Variants | Best pick-half Sharpe | Best deflated Sharpe | Best unseen Sharpe |
|---|---|---|---|---|
| F1 trend timing | 18 | 0.96 | 0.41 | 1.19 |
| F10 vol-managed | 2 | 1.09 | 0.55 | 0.90 |
| F11 VIX curve | 3 | 0.89 | 0.33 | 0.86 |
| F12 dual momentum | 2 | 0.65 | 0.15 | 1.05 |
| F13 Halloween | 2 | 0.57 | 0.09 | 0.18 |
| F14 leveraged + filters | 1 | 0.96 | 0.41 | 0.32 |
| F15 opening-range breakout | 6 | 0.38 | 0.02 | 0.56 |
| F2 time-series momentum | 16 | 0.96 | 0.41 | 1.22 |
| F3 sector momentum | 9 | 0.89 | 0.34 | 1.01 |
| F4 short-term reversal | 4 | 0.66 | 0.14 | 1.20 |
| F5 IBS | 8 | 1.06 | 0.52 | 1.07 |
| F6 RSI(2) | 8 | 0.51 | 0.08 | 1.40 |
| F7 turn of month | 3 | 0.38 | 0.03 | 0.69 |
| F8 overnight drift | 4 | 0.27 | 0.01 | 0.65 |
| F9 opening gaps | 12 | 0.16 | 0.01 | 1.30 |
