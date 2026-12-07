# Dress rehearsal: the live bot code replayed on real days

10 trading days (2026-11-20 to 2026-12-04), 5 shares seats, fake broker, no orders placed. The bot saw the data it would really have had: IEX prices for the newest 15 minutes, full-market prices after that. The backtest sees full-market prices only. Fills on both sides at the full-market close of the minute.

- Errors during the replay: 0
- Watcher rows logged: 20,580 (every enabled seat, every minute between decisions)
- Shares trades compared: 30. Same entry and exit: 23. Same entry, different exit minute: 2. In the backtest only: 3. In the bot only: 2.
- Decisions where the bot's band-rule answer differed from the full-market answer: 1 of 600
- Options seat trades (made-up option prices, not scored): 3

QQQ's pressure filter (decisions where the band rule gave a side): the bot's reading landed on the other side of 0.5 from the full-market reading in 4 of 17.

| Seat | Days | Bot trades | Backtest trades | Bot P&L $ | Backtest P&L $ | Daily correlation |
|---|---|---|---|---|---|---|
| mom_shares (SPY) | 10 | 4 | 4 | 329 | 328 | 1.00 |
| mom_qqq (QQQ) | 10 | 4 | 5 | 4,848 | 4,151 | 0.99 |
| mom_xlk (XLK) | 10 | 5 | 5 | 373 | 370 | 1.00 |
| mom_smh (SMH) | 10 | 6 | 6 | 294 | 316 | 0.99 |
| mom_tsla (TSLA) | 10 | 8 | 8 | 102 | 98 | 1.00 |

Backtest P&L includes $0.0045 a share in costs; the replay's fake broker charges none, so small gaps are expected.

## Day by day

| Day | Seat | Bot trades | Backtest trades | Bot P&L $ | Backtest P&L $ |
|---|---|---|---|---|---|
| 2026-11-20 | mom_shares | 1 | 1 | 444 | 444 |
| 2026-11-20 | mom_qqq | 1 | 1 | 5,235 | 5,233 |
| 2026-11-20 | mom_xlk | 1 | 1 | 400 | 399 |
| 2026-11-20 | mom_smh | 1 | 1 | 335 | 335 |
| 2026-11-20 | mom_tsla | 1 | 1 | 234 | 233 |
| 2026-11-23 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-11-23 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-11-23 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-11-23 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-11-23 | mom_tsla | 3 | 3 | -99 | -103 |
| 2026-11-24 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-11-24 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-11-24 | mom_xlk | 1 | 1 | 4 | 3 |
| 2026-11-24 | mom_smh | 2 | 3 | -37 | -64 |
| 2026-11-24 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-11-25 | mom_shares | 1 | 1 | -45 | -45 |
| 2026-11-25 | mom_qqq | 1 | 1 | -588 | -478 |
| 2026-11-25 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-11-25 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-11-25 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-11-27 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-11-27 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-11-27 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-11-27 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-11-27 | mom_tsla | 1 | 1 | -12 | -13 |
| 2026-11-30 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-11-30 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-11-30 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-11-30 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-11-30 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-12-01 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-12-01 | mom_qqq | 0 | 1 | 0 | -677 |
| 2026-12-01 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-12-01 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-12-01 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-12-02 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-12-02 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-12-02 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-12-02 | mom_smh | 1 | 0 | -50 | 0 |
| 2026-12-02 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-12-03 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-12-03 | mom_qqq | 1 | 1 | 184 | 57 |
| 2026-12-03 | mom_xlk | 2 | 2 | -28 | -29 |
| 2026-12-03 | mom_smh | 1 | 1 | 48 | 47 |
| 2026-12-03 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-12-04 | mom_shares | 2 | 2 | -70 | -70 |
| 2026-12-04 | mom_qqq | 1 | 1 | 17 | 15 |
| 2026-12-04 | mom_xlk | 1 | 1 | -3 | -3 |
| 2026-12-04 | mom_smh | 1 | 1 | -2 | -2 |
| 2026-12-04 | mom_tsla | 3 | 3 | -20 | -21 |
