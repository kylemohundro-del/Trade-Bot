# Dress rehearsal: the live bot code replayed on real days

20 trading days (2026-11-06 to 2026-12-04), 5 shares seats, fake broker, no orders placed. The bot saw the data it would really have had: IEX prices for the newest 15 minutes, full-market prices after that. The backtest sees full-market prices only. Fills on both sides at the full-market close of the minute. No trading costs on either side, so read the dollar figures as a comparison of decisions only.

- Errors during the replay: 0
- Watcher rows logged: 41,160 (every enabled seat, every minute between decisions)
- Shares trades compared: 77. Same entry and exit: 64. Same entry, different exit minute: 7. In the backtest only: 2. In the bot only: 4.
- Decisions where the bot's band-rule answer differed from the full-market answer: 5 of 1200
- Options seat trades (made-up option prices, not scored): 14

Pressure reading at the 277 decisions where the band rule gave a side (all five symbols): the bot's reading disagreed with the backtest's rebuilt bot's-eye reading on the side of 0.5 in 1, and with the full-market reading in 48 (QQQ alone: 14 of 59). The first should be near zero: tracking replays the QQQ filter with the bot's own view. The second is the price of the free data feed.

| Seat | Days | Bot trades | Backtest trades | Bot P&L $ | Backtest P&L $ | With paid real-time data $ | Daily correlation |
|---|---|---|---|---|---|---|---|
| mom_shares (SPY) | 20 | 19 | 19 | 341 | 487 | same | 0.98 |
| mom_qqq (QQQ) | 20 | 17 | 16 | 4,754 | 5,341 | 4,335 | 1.00 |
| mom_xlk (XLK) | 20 | 16 | 15 | 411 | 406 | same | 1.00 |
| mom_smh (SMH) | 20 | 9 | 9 | 374 | 397 | same | 0.99 |
| mom_tsla (TSLA) | 20 | 14 | 14 | 22 | 21 | same | 1.00 |

All dollar figures are before trading costs. Bot: the live code on the free data feed. Backtest: full-market prices, with the QQQ pressure reading rebuilt the way the bot saw it. With paid real-time data: what the bot would have done with the full market in real time (for seats with no pressure filter that is the backtest column).

**What the free feed cost over these 20 days:** a bot with paid real-time data made $5,646, the bot on the free feed made $5,903: a difference of -$257, or -$257 a month against a $99 a month data bill. Luck alone moves this figure by about $1,866 either way over this many days, so a smaller difference is noise.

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

| Day | Seat | Bot trades | Backtest trades | Bot P&L $ | Backtest P&L $ | With paid real-time data $ |
|---|---|---|---|---|---|---|
| 2026-11-06 | mom_shares | 4 | 4 | -144 | -144 | -144 |
| 2026-11-06 | mom_qqq | 1 | 1 | -704 | -523 | -523 |
| 2026-11-06 | mom_xlk | 0 | 0 | 0 | 0 | 0 |
| 2026-11-06 | mom_smh | 0 | 0 | 0 | 0 | 0 |
| 2026-11-06 | mom_tsla | 2 | 2 | 7 | 9 | 9 |
| 2026-11-09 | mom_shares | 1 | 1 | 143 | 143 | 143 |
| 2026-11-09 | mom_qqq | 1 | 1 | 1,435 | 1,435 | 1,435 |
| 2026-11-09 | mom_xlk | 1 | 1 | 113 | 113 | 113 |
| 2026-11-09 | mom_smh | 1 | 1 | 84 | 84 | 84 |
| 2026-11-09 | mom_tsla | 1 | 1 | 13 | 13 | 13 |
| 2026-11-10 | mom_shares | 0 | 0 | 0 | 0 | 0 |
| 2026-11-10 | mom_qqq | 0 | 0 | 0 | 0 | 0 |
| 2026-11-10 | mom_xlk | 0 | 0 | 0 | 0 | 0 |
| 2026-11-10 | mom_smh | 0 | 0 | 0 | 0 | 0 |
| 2026-11-10 | mom_tsla | 0 | 0 | 0 | 0 | 0 |
| 2026-11-11 | mom_shares | 1 | 1 | -42 | -1 | -1 |
| 2026-11-11 | mom_qqq | 2 | 2 | -255 | -255 | -255 |
| 2026-11-11 | mom_xlk | 2 | 2 | 2 | 2 | 2 |
| 2026-11-11 | mom_smh | 1 | 1 | -41 | -41 | -41 |
| 2026-11-11 | mom_tsla | 0 | 0 | 0 | 0 | 0 |
| 2026-11-12 | mom_shares | 0 | 0 | 0 | 0 | 0 |
| 2026-11-12 | mom_qqq | 0 | 0 | 0 | 0 | 0 |
| 2026-11-12 | mom_xlk | 0 | 0 | 0 | 0 | 0 |
| 2026-11-12 | mom_smh | 0 | 0 | 0 | 0 | 0 |
| 2026-11-12 | mom_tsla | 0 | 0 | 0 | 0 | 0 |
| 2026-11-13 | mom_shares | 2 | 2 | -56 | 48 | 48 |
| 2026-11-13 | mom_qqq | 1 | 1 | 792 | 792 | 792 |
| 2026-11-13 | mom_xlk | 3 | 3 | 32 | 29 | 29 |
| 2026-11-13 | mom_smh | 1 | 1 | 37 | 37 | 37 |
| 2026-11-13 | mom_tsla | 1 | 1 | -33 | -33 | -33 |
| 2026-11-16 | mom_shares | 2 | 2 | 87 | 87 | 87 |
| 2026-11-16 | mom_qqq | 3 | 2 | -582 | -122 | -921 |
| 2026-11-16 | mom_xlk | 0 | 0 | 0 | 0 | 0 |
| 2026-11-16 | mom_smh | 0 | 0 | 0 | 0 | 0 |
| 2026-11-16 | mom_tsla | 2 | 2 | -67 | -67 | -67 |
| 2026-11-17 | mom_shares | 3 | 3 | -45 | -44 | -44 |
| 2026-11-17 | mom_qqq | 4 | 4 | -1,369 | -1,536 | -942 |
| 2026-11-17 | mom_xlk | 5 | 4 | -109 | -111 | -111 |
| 2026-11-17 | mom_smh | 0 | 0 | 0 | 0 | 0 |
| 2026-11-17 | mom_tsla | 0 | 0 | 0 | 0 | 0 |
| 2026-11-18 | mom_shares | 0 | 0 | 0 | 0 | 0 |
| 2026-11-18 | mom_qqq | 0 | 0 | 0 | 0 | 0 |
| 2026-11-18 | mom_xlk | 0 | 0 | 0 | 0 | 0 |
| 2026-11-18 | mom_smh | 0 | 0 | 0 | 0 | 0 |
| 2026-11-18 | mom_tsla | 0 | 0 | 0 | 0 | 0 |
| 2026-11-19 | mom_shares | 2 | 2 | 70 | 70 | 70 |
| 2026-11-19 | mom_qqq | 1 | 1 | 590 | 590 | 590 |
| 2026-11-19 | mom_xlk | 0 | 0 | 0 | 0 | 0 |
| 2026-11-19 | mom_smh | 0 | 0 | 0 | 0 | 0 |
| 2026-11-19 | mom_tsla | 0 | 0 | 0 | 0 | 0 |
| 2026-11-20 | mom_shares | 1 | 1 | 444 | 444 | 444 |
| 2026-11-20 | mom_qqq | 1 | 1 | 5,235 | 5,235 | 5,235 |
| 2026-11-20 | mom_xlk | 1 | 1 | 400 | 400 | 400 |
| 2026-11-20 | mom_smh | 1 | 1 | 335 | 335 | 335 |
| 2026-11-20 | mom_tsla | 1 | 1 | 234 | 234 | 234 |
| 2026-11-23 | mom_shares | 0 | 0 | 0 | 0 | 0 |
| 2026-11-23 | mom_qqq | 0 | 0 | 0 | 0 | 0 |
| 2026-11-23 | mom_xlk | 0 | 0 | 0 | 0 | 0 |
| 2026-11-23 | mom_smh | 0 | 0 | 0 | 0 | 0 |
| 2026-11-23 | mom_tsla | 3 | 3 | -99 | -102 | -102 |
| 2026-11-24 | mom_shares | 0 | 0 | 0 | 0 | 0 |
| 2026-11-24 | mom_qqq | 0 | 0 | 0 | 0 | 0 |
| 2026-11-24 | mom_xlk | 1 | 1 | 4 | 4 | 4 |
| 2026-11-24 | mom_smh | 2 | 3 | -37 | -64 | -64 |
| 2026-11-24 | mom_tsla | 0 | 0 | 0 | 0 | 0 |
| 2026-11-25 | mom_shares | 1 | 1 | -45 | -45 | -45 |
| 2026-11-25 | mom_qqq | 1 | 1 | -588 | -476 | -476 |
| 2026-11-25 | mom_xlk | 0 | 0 | 0 | 0 | 0 |
| 2026-11-25 | mom_smh | 0 | 0 | 0 | 0 | 0 |
| 2026-11-25 | mom_tsla | 0 | 0 | 0 | 0 | 0 |
| 2026-11-27 | mom_shares | 0 | 0 | 0 | 0 | 0 |
| 2026-11-27 | mom_qqq | 0 | 0 | 0 | 0 | 0 |
| 2026-11-27 | mom_xlk | 0 | 0 | 0 | 0 | 0 |
| 2026-11-27 | mom_smh | 0 | 0 | 0 | 0 | 0 |
| 2026-11-27 | mom_tsla | 1 | 1 | -12 | -12 | -12 |
| 2026-11-30 | mom_shares | 0 | 0 | 0 | 0 | 0 |
| 2026-11-30 | mom_qqq | 0 | 0 | 0 | 0 | 0 |
| 2026-11-30 | mom_xlk | 0 | 0 | 0 | 0 | 0 |
| 2026-11-30 | mom_smh | 0 | 0 | 0 | 0 | 0 |
| 2026-11-30 | mom_tsla | 0 | 0 | 0 | 0 | 0 |
| 2026-12-01 | mom_shares | 0 | 0 | 0 | 0 | 0 |
| 2026-12-01 | mom_qqq | 0 | 0 | 0 | 0 | -676 |
| 2026-12-01 | mom_xlk | 0 | 0 | 0 | 0 | 0 |
| 2026-12-01 | mom_smh | 0 | 0 | 0 | 0 | 0 |
| 2026-12-01 | mom_tsla | 0 | 0 | 0 | 0 | 0 |
| 2026-12-02 | mom_shares | 0 | 0 | 0 | 0 | 0 |
| 2026-12-02 | mom_qqq | 0 | 0 | 0 | 0 | 0 |
| 2026-12-02 | mom_xlk | 0 | 0 | 0 | 0 | 0 |
| 2026-12-02 | mom_smh | 1 | 0 | -50 | 0 | 0 |
| 2026-12-02 | mom_tsla | 0 | 0 | 0 | 0 | 0 |
| 2026-12-03 | mom_shares | 0 | 0 | 0 | 0 | 0 |
| 2026-12-03 | mom_qqq | 1 | 1 | 184 | 184 | 59 |
| 2026-12-03 | mom_xlk | 2 | 2 | -28 | -28 | -28 |
| 2026-12-03 | mom_smh | 1 | 1 | 48 | 48 | 48 |
| 2026-12-03 | mom_tsla | 0 | 0 | 0 | 0 | 0 |
| 2026-12-04 | mom_shares | 2 | 2 | -70 | -70 | -70 |
| 2026-12-04 | mom_qqq | 1 | 1 | 17 | 17 | 17 |
| 2026-12-04 | mom_xlk | 1 | 1 | -3 | -3 | -3 |
| 2026-12-04 | mom_smh | 1 | 1 | -2 | -2 | -2 |
| 2026-12-04 | mom_tsla | 3 | 3 | -20 | -20 | -20 |
