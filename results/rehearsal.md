# Dress rehearsal: the live bot code replayed on real days

20 trading days (2026-11-06 to 2026-12-04), 5 shares seats, fake broker, no orders placed. The bot saw the data it would really have had: IEX prices for the newest 15 minutes, full-market prices after that. The backtest sees full-market prices only. Fills on both sides at the full-market close of the minute.

- Errors during the replay: 0
- Watcher rows logged: 41,160 (every enabled seat, every minute between decisions)
- Shares trades compared: 77. Same entry and exit: 64. Same entry, different exit minute: 7. In the backtest only: 2. In the bot only: 4.
- Decisions where the bot's band-rule answer differed from the full-market answer: 5 of 1200
- Options seat trades (made-up option prices, not scored): 14

Pressure reading at the 277 decisions where the band rule gave a side (all five symbols): the bot's reading disagreed with the backtest's rebuilt bot's-eye reading on the side of 0.5 in 1, and with the full-market reading in 48 (QQQ alone: 14 of 59). The first should be near zero: tracking replays the QQQ filter with the bot's own view. The second is the price of the free data feed.

| Seat | Days | Bot trades | Backtest trades | Bot P&L $ | Backtest P&L $ | Daily correlation |
|---|---|---|---|---|---|---|
| mom_shares (SPY) | 20 | 19 | 19 | 341 | 483 | 0.98 |
| mom_qqq (QQQ) | 20 | 17 | 16 | 4,754 | 5,310 | 1.00 |
| mom_xlk (XLK) | 20 | 16 | 15 | 411 | 399 | 1.00 |
| mom_smh (SMH) | 20 | 9 | 9 | 374 | 396 | 0.99 |
| mom_tsla (TSLA) | 20 | 14 | 14 | 22 | 19 | 1.00 |

Backtest P&L includes $0.0045 a share in costs; the replay's fake broker charges none, so small gaps are expected.

## Trades that differ

- 2026-11-11 SPY: exit differs, bot long 13:30 to 14:30, backtest long 13:30 to 14:00
- 2026-11-13 SPY: backtest only, short 10:00 to 12:37
- 2026-11-13 SPY: bot only, short 10:30 to 12:37
- 2026-11-13 XLK: exit differs, bot short 10:00 to 12:08, backtest short 10:00 to 12:10
- 2026-11-16 QQQ: exit differs, bot short 14:30 to 15:00, backtest short 14:30 to 15:55
- 2026-11-16 QQQ: bot only, short 15:30 to 15:55
- 2026-11-17 SPY: exit differs, bot short 11:00 to 12:17, backtest short 11:00 to 12:06
- 2026-11-17 QQQ: exit differs, bot short 14:00 to 14:11, backtest short 14:00 to 14:15
- 2026-11-17 XLK: bot only, short 12:30 to 12:31
- 2026-11-24 SMH: exit differs, bot short 15:00 to 15:55, backtest short 15:00 to 15:15
- 2026-11-24 SMH: backtest only, short 15:30 to 15:55
- 2026-11-25 QQQ: exit differs, bot short 10:30 to 10:36, backtest short 10:30 to 10:34
- 2026-12-02 SMH: bot only, short 10:30 to 11:00

## Day by day

| Day | Seat | Bot trades | Backtest trades | Bot P&L $ | Backtest P&L $ |
|---|---|---|---|---|---|
| 2026-11-06 | mom_shares | 4 | 4 | -144 | -145 |
| 2026-11-06 | mom_qqq | 1 | 1 | -704 | -525 |
| 2026-11-06 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-11-06 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-11-06 | mom_tsla | 2 | 2 | 7 | 9 |
| 2026-11-09 | mom_shares | 1 | 1 | 143 | 143 |
| 2026-11-09 | mom_qqq | 1 | 1 | 1,435 | 1,433 |
| 2026-11-09 | mom_xlk | 1 | 1 | 113 | 113 |
| 2026-11-09 | mom_smh | 1 | 1 | 84 | 84 |
| 2026-11-09 | mom_tsla | 1 | 1 | 13 | 13 |
| 2026-11-10 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-11-10 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-11-10 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-11-10 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-11-10 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-11-11 | mom_shares | 1 | 1 | -42 | -1 |
| 2026-11-11 | mom_qqq | 2 | 2 | -255 | -259 |
| 2026-11-11 | mom_xlk | 2 | 2 | 2 | 1 |
| 2026-11-11 | mom_smh | 1 | 1 | -41 | -41 |
| 2026-11-11 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-11-12 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-11-12 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-11-12 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-11-12 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-11-12 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-11-13 | mom_shares | 2 | 2 | -56 | 47 |
| 2026-11-13 | mom_qqq | 1 | 1 | 792 | 790 |
| 2026-11-13 | mom_xlk | 3 | 3 | 32 | 28 |
| 2026-11-13 | mom_smh | 1 | 1 | 37 | 37 |
| 2026-11-13 | mom_tsla | 1 | 1 | -33 | -33 |
| 2026-11-16 | mom_shares | 2 | 2 | 87 | 86 |
| 2026-11-16 | mom_qqq | 3 | 2 | -582 | -125 |
| 2026-11-16 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-11-16 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-11-16 | mom_tsla | 2 | 2 | -67 | -68 |
| 2026-11-17 | mom_shares | 3 | 3 | -45 | -45 |
| 2026-11-17 | mom_qqq | 4 | 4 | -1,369 | -1,544 |
| 2026-11-17 | mom_xlk | 5 | 4 | -109 | -113 |
| 2026-11-17 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-11-17 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-11-18 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-11-18 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-11-18 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-11-18 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-11-18 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-11-19 | mom_shares | 2 | 2 | 70 | 69 |
| 2026-11-19 | mom_qqq | 1 | 1 | 590 | 588 |
| 2026-11-19 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-11-19 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-11-19 | mom_tsla | 0 | 0 | 0 | 0 |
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
| 2026-12-01 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-12-01 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-12-01 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-12-01 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-12-02 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-12-02 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-12-02 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-12-02 | mom_smh | 1 | 0 | -50 | 0 |
| 2026-12-02 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-12-03 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-12-03 | mom_qqq | 1 | 1 | 184 | 182 |
| 2026-12-03 | mom_xlk | 2 | 2 | -28 | -29 |
| 2026-12-03 | mom_smh | 1 | 1 | 48 | 47 |
| 2026-12-03 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-12-04 | mom_shares | 2 | 2 | -70 | -70 |
| 2026-12-04 | mom_qqq | 1 | 1 | 17 | 15 |
| 2026-12-04 | mom_xlk | 1 | 1 | -3 | -3 |
| 2026-12-04 | mom_smh | 1 | 1 | -2 | -2 |
| 2026-12-04 | mom_tsla | 3 | 3 | -20 | -21 |
