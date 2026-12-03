# Study 1: same rules across 12 ETFs

Unseen period starts 2024-05-01. Nothing was tuned. Costs $0.0045/share/side.

Skipped: IWM: skipped (FileNotFoundError: [Errno 2] No such file or directory: '/home/claude/test/basket/IWM.csv'); DIA: skipped (FileNotFoundError: [Errno 2] No such file or directory: '/home/claude/test/basket/DIA.csv'); XLK: skipped (FileNotFoundError: [Errno 2] No such file or directory: '/home/claude/test/basket/XLK.csv'); XLF: skipped (FileNotFoundError: [Errno 2] No such file or directory: '/home/claude/test/basket/XLF.csv'); XLE: skipped (FileNotFoundError: [Errno 2] No such file or directory: '/home/claude/test/basket/XLE.csv'); SMH: skipped (FileNotFoundError: [Errno 2] No such file or directory: '/home/claude/test/basket/SMH.csv'); EEM: skipped (FileNotFoundError: [Errno 2] No such file or directory: '/home/claude/test/basket/EEM.csv'); TLT: skipped (FileNotFoundError: [Errno 2] No such file or directory: '/home/claude/test/basket/TLT.csv'); USO: skipped (FileNotFoundError: [Errno 2] No such file or directory: '/home/claude/test/basket/USO.csv')

## Every sleeve

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| SPY momentum | 1.06 | -0.16 | -5.0% | -27% | +0.00% |
| SPY last-30min | 1.03 | -0.09 | -0.8% | -6% | +0.00% |
| QQQ momentum | 0.13 | -0.85 | -18.3% | -27% | +0.00% |
| QQQ last-30min | 1.91 | -0.99 | -6.8% | -11% | +0.00% |
| GLD momentum | 0.75 | -0.06 | -3.4% | -19% | +0.00% |
| GLD last-30min | 0.55 | -0.96 | -5.7% | -8% | +0.00% |

## Portfolios (unlevered, each sleeve at 10%/yr risk)

| Strategy | Sharpe before May 2024 | Sharpe since (unseen) | CAGR since | Max DD since | Best-case weekly at Kelly (since) |
|---|---|---|---|---|---|
| All 24 sleeves, equal risk | 1.55 | -0.84 | -5.6% | -8% | +0.00% |
| Momentum sleeves only | 0.85 | -0.44 | -4.4% | -10% | +0.00% |
| Last-30min sleeves only | 1.48 | -0.93 | -7.1% | -11% | +0.00% |
| Sleeves with Sharpe > 0.5 before May 2024 (5) | 1.70 | -0.73 | -4.8% | -9% | +0.00% |

## Levered to the first-half Kelly leverage, scored on the unseen half

| Portfolio | Leverage | CAGR since | Max DD since | Median week | Weeks >= +5% | Worst week |
|---|---|---|---|---|---|---|
| All 24 sleeves, equal risk | 25.0x (Kelly) | -93.3% | -97% | -1.06% | 32% | -38.0% |
| All 24 sleeves, equal risk | 4.0x (capped 4x) | -22.7% | -31% | -0.03% | 3% | -7.0% |
| All 24 sleeves, equal risk | 12.5x (half Kelly) | -64.4% | -75% | -0.27% | 24% | -20.7% |
| Momentum sleeves only | 11.1x (Kelly) | -60.2% | -71% | -2.32% | 26% | -22.8% |
| Momentum sleeves only | 4.0x (capped 4x) | -20.3% | -35% | -0.76% | 11% | -8.7% |
| Momentum sleeves only | 5.5x (half Kelly) | -29.3% | -45% | -1.08% | 19% | -11.9% |
| Last-30min sleeves only | 18.8x (Kelly) | -90.9% | -96% | -4.28% | 34% | -36.5% |
| Last-30min sleeves only | 4.0x (capped 4x) | -28.2% | -39% | -0.69% | 10% | -8.6% |
| Last-30min sleeves only | 9.4x (half Kelly) | -60.5% | -74% | -1.81% | 26% | -19.5% |
| Sleeves with Sharpe > 0.5 before May 2024 (5) | 26.2x (Kelly) | -93.0% | -97% | -2.94% | 32% | -43.7% |
| Sleeves with Sharpe > 0.5 before May 2024 (5) | 4.0x (capped 4x) | -20.0% | -31% | -0.13% | 3% | -7.9% |
| Sleeves with Sharpe > 0.5 before May 2024 (5) | 13.1x (half Kelly) | -62.4% | -74% | -0.80% | 27% | -24.2% |

Average correlation between sleeves (before May 2024): 0.25. Lower is better: it is what lets a portfolio's Sharpe beat its parts.

Momentum sleeve correlations (before May 2024):

|              |   SPY momentum |   QQQ momentum |   GLD momentum |
|:-------------|---------------:|---------------:|---------------:|
| SPY momentum |           1    |           0.44 |           0.37 |
| QQQ momentum |           0.44 |           1    |           0.33 |
| GLD momentum |           0.37 |           0.33 |           1    |

