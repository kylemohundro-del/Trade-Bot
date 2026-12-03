# Paper vs backtest tracking

Each row re-runs the backtest on the days the bot traded. Good tracking: correlation near 1, small gap per day, no missed days.

Dollar figures are daily returns times the seat's capital.

| Seat | Days | Paper $ | Backtest $ | Gap $/day | Daily correlation | Missed days | Opposite-sign days |
|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 2 | 962 | 1,019 | -28 | nan | 0 | 0 |
| mom_qqq (QQQ) | 2 | 962 | 1,019 | -28 | nan | 0 | 0 |
| mom_xlk (XLK) | 2 | 962 | 1,019 | -28 | nan | 0 | 0 |
| mom_smh (SMH) | 2 | 962 | 1,019 | -28 | nan | 0 | 0 |

Biggest daily gaps:

- mom_shares 2025-06-23: paper +940 vs backtest +994
- mom_shares 2025-06-24: paper +23 vs backtest +26
- mom_qqq 2025-06-23: paper +940 vs backtest +994
- mom_qqq 2025-06-24: paper +23 vs backtest +26
- mom_xlk 2025-06-23: paper +940 vs backtest +994
- mom_xlk 2025-06-24: paper +23 vs backtest +26
- mom_smh 2025-06-23: paper +940 vs backtest +994
- mom_smh 2025-06-24: paper +23 vs backtest +26
