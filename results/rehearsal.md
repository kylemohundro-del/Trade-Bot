# Dress rehearsal: the live bot code replayed on real days

250 trading days (2025-12-08 to 2026-12-04), 5 shares seats, fake broker, no orders placed. The bot saw the data it would really have had: IEX prices for the newest 15 minutes, full-market prices after that. The backtest sees full-market prices only. Fills on both sides at the full-market close of the minute.

- Errors during the replay: 0
- Watcher rows logged: 514,500 (every enabled seat, every minute between decisions)
- Shares trades compared: 1265. Same entry and exit: 1063. Same entry, different exit minute: 99. In the backtest only: 48. In the bot only: 55.
- Decisions where the bot's band-rule answer differed from the full-market answer: 77 of 15000
- Options seat trades (made-up option prices, not scored): 183

Pressure reading at the 4284 decisions where the band rule gave a side (all five symbols): the bot's reading disagreed with the backtest's rebuilt bot's-eye reading on the side of 0.5 in 2, and with the full-market reading in 744 (QQQ alone: 166 of 847). The first should be near zero: tracking replays the QQQ filter with the bot's own view. The second is the price of the free data feed.

| Seat | Days | Bot trades | Backtest trades | Bot P&L $ | Backtest P&L $ | Daily correlation |
|---|---|---|---|---|---|---|
| mom_shares (SPY) | 250 | 284 | 283 | 336 | 232 | 0.97 |
| mom_qqq (QQQ) | 250 | 212 | 215 | 30,858 | 28,494 | 0.99 |
| mom_xlk (XLK) | 250 | 232 | 233 | 1,179 | 1,015 | 0.97 |
| mom_smh (SMH) | 250 | 226 | 221 | 153 | 650 | 0.97 |
| mom_tsla (TSLA) | 250 | 263 | 258 | 877 | 1,038 | 0.97 |

Backtest P&L includes $0.0045 a share in costs; the replay's fake broker charges none, so small gaps are expected.

## Trades that differ

- 2025-12-11 SMH: exit differs, bot short 11:00 to 11:04, backtest short 11:00 to 11:01
- 2025-12-11 TSLA: exit differs, bot short 10:00 to 10:13, backtest short 10:00 to 10:20
- 2025-12-15 TSLA: backtest only, long 12:30 to 12:33
- 2025-12-15 TSLA: exit differs, bot long 14:00 to 14:10, backtest long 14:00 to 14:12
- 2025-12-15 TSLA: bot only, long 14:30 to 14:31
- 2025-12-19 SPY: bot only, long 11:00 to 11:01
- 2025-12-19 XLK: exit differs, bot long 11:30 to 11:51, backtest long 11:30 to 11:49
- 2025-12-19 SMH: exit differs, bot long 10:00 to 10:22, backtest long 10:00 to 10:18
- 2025-12-19 SMH: backtest only, long 12:00 to 15:55
- 2025-12-19 SMH: bot only, long 12:30 to 15:55
- 2025-12-29 TSLA: exit differs, bot short 10:00 to 10:23, backtest short 10:00 to 10:18
- 2026-01-02 SMH: exit differs, bot long 10:00 to 10:21, backtest long 10:00 to 10:19
- 2026-01-05 TSLA: backtest only, long 10:00 to 13:21
- 2026-01-05 TSLA: bot only, long 10:30 to 13:21
- 2026-01-06 SPY: backtest only, long 12:30 to 15:55
- 2026-01-06 SPY: bot only, long 13:00 to 15:55
- 2026-01-06 SMH: exit differs, bot long 10:00 to 10:42, backtest long 10:00 to 10:40
- 2026-01-06 SMH: exit differs, bot long 11:30 to 11:45, backtest long 11:30 to 12:49
- 2026-01-06 SMH: bot only, long 12:00 to 12:50
- 2026-01-08 SMH: exit differs, bot short 15:00 to 15:29, backtest short 15:00 to 15:11
- 2026-01-09 SPY: exit differs, bot long 10:30 to 10:46, backtest long 10:30 to 10:49
- 2026-01-14 SPY: exit differs, bot short 10:30 to 11:26, backtest short 10:30 to 11:28
- 2026-01-14 SMH: exit differs, bot short 12:00 to 14:32, backtest short 12:00 to 14:41
- 2026-01-14 SMH: bot only, short 11:30 to 11:31
- 2026-01-20 TSLA: exit differs, bot short 10:00 to 10:24, backtest short 10:00 to 10:22
- 2026-01-26 XLK: exit differs, bot long 10:00 to 10:11, backtest long 10:00 to 10:30
- 2026-01-26 TSLA: exit differs, bot short 10:00 to 10:09, backtest short 10:00 to 10:15
- 2026-01-26 TSLA: bot only, short 12:00 to 12:01
- 2026-01-29 SPY: exit differs, bot short 10:00 to 12:04, backtest short 10:00 to 12:08
- 2026-01-29 SMH: exit differs, bot short 10:30 to 11:44, backtest short 10:30 to 11:47
- 2026-01-30 QQQ: backtest only, short 15:30 to 15:55
- 2026-01-30 QQQ: bot only, short 15:00 to 15:55
- 2026-02-02 SMH: exit differs, bot long 10:30 to 15:29, backtest long 10:30 to 15:00
- 2026-02-02 TSLA: backtest only, short 10:00 to 10:03
- 2026-02-04 QQQ: exit differs, bot short 10:00 to 10:10, backtest short 10:00 to 10:24
- 2026-02-04 XLK: exit differs, bot short 10:00 to 10:10, backtest short 10:00 to 10:26
- 2026-02-06 SMH: exit differs, bot long 10:00 to 10:02, backtest long 10:00 to 10:05
- 2026-02-09 SPY: exit differs, bot long 11:00 to 15:30, backtest long 11:00 to 15:55
- 2026-02-09 XLK: bot only, long 10:00 to 10:30
- 2026-02-10 TSLA: bot only, long 10:00 to 10:01
- 2026-02-20 SPY: exit differs, bot long 11:00 to 11:30, backtest long 11:00 to 11:28
- 2026-02-23 TSLA: backtest only, short 11:00 to 15:55
- 2026-02-23 TSLA: bot only, short 10:30 to 15:55
- 2026-02-24 SPY: exit differs, bot long 11:30 to 13:30, backtest long 11:30 to 14:30
- 2026-02-24 SPY: bot only, long 14:00 to 14:30
- 2026-02-24 QQQ: backtest only, long 11:30 to 12:00
- 2026-02-26 XLK: exit differs, bot short 10:00 to 14:18, backtest short 10:00 to 14:21
- 2026-02-26 SMH: exit differs, bot short 10:00 to 11:28, backtest short 10:00 to 11:26
- 2026-02-26 SMH: exit differs, bot short 15:00 to 15:07, backtest short 15:00 to 15:55
- 2026-02-26 SMH: bot only, short 15:30 to 15:55
- 2026-03-04 SMH: backtest only, long 14:00 to 15:30
- 2026-03-04 SMH: bot only, long 14:30 to 15:30
- 2026-03-12 SPY: backtest only, short 10:30 to 10:47
- 2026-03-12 QQQ: exit differs, bot short 10:00 to 10:03, backtest short 10:00 to 10:13
- 2026-03-13 XLK: bot only, long 10:00 to 10:03
- 2026-03-19 TSLA: exit differs, bot short 12:30 to 12:31, backtest short 12:30 to 12:41
- 2026-03-19 TSLA: exit differs, bot short 13:30 to 14:13, backtest short 13:30 to 14:11
- 2026-03-19 TSLA: bot only, short 12:00 to 12:02
- 2026-03-20 SMH: exit differs, bot short 11:30 to 11:57, backtest short 11:30 to 11:55
- 2026-03-20 TSLA: exit differs, bot short 10:00 to 11:01, backtest short 10:00 to 10:56
- 2026-03-20 TSLA: backtest only, short 11:00 to 11:01
- 2026-03-24 SMH: exit differs, bot long 11:30 to 12:30, backtest long 11:30 to 12:00
- 2026-03-31 XLK: exit differs, bot long 10:00 to 10:46, backtest long 10:00 to 10:49
- 2026-03-31 SMH: exit differs, bot long 10:00 to 10:10, backtest long 10:00 to 10:49
- 2026-03-31 SMH: bot only, long 10:30 to 10:49
- 2026-04-07 QQQ: exit differs, bot short 11:00 to 11:56, backtest short 11:00 to 11:37
- 2026-04-07 XLK: exit differs, bot short 11:00 to 11:55, backtest short 11:00 to 11:30
- 2026-04-07 TSLA: exit differs, bot short 10:30 to 12:04, backtest short 10:30 to 12:25
- 2026-04-15 QQQ: exit differs, bot long 11:00 to 12:48, backtest long 11:00 to 12:53
- 2026-04-17 SPY: exit differs, bot long 14:00 to 14:04, backtest long 14:00 to 14:06
- 2026-04-17 QQQ: backtest only, long 11:30 to 12:00
- 2026-04-22 XLK: backtest only, long 10:30 to 11:00
- 2026-04-27 XLK: backtest only, short 10:30 to 10:36
- 2026-04-27 SMH: exit differs, bot short 10:30 to 12:41, backtest short 10:30 to 12:43
- 2026-04-27 SMH: exit differs, bot short 13:00 to 13:38, backtest short 13:00 to 13:46
- 2026-04-29 QQQ: backtest only, long 11:00 to 11:30
- 2026-04-30 SMH: backtest only, short 10:30 to 10:49
- 2026-04-30 TSLA: backtest only, long 13:30 to 15:55
- 2026-04-30 TSLA: bot only, long 14:00 to 15:55
- 2026-05-01 XLK: exit differs, bot long 11:30 to 14:47, backtest long 11:30 to 12:26
- 2026-05-01 XLK: backtest only, long 12:30 to 14:47
- 2026-05-01 SMH: backtest only, long 13:30 to 15:00
- 2026-05-01 SMH: bot only, long 14:00 to 15:00
- 2026-05-04 SMH: exit differs, bot short 11:30 to 13:25, backtest short 11:30 to 13:22
- 2026-05-06 SMH: backtest only, long 11:30 to 15:55
- 2026-05-06 SMH: bot only, long 11:00 to 15:55
- 2026-05-12 XLK: exit differs, bot short 10:00 to 10:16, backtest short 10:00 to 10:20
- 2026-05-13 QQQ: backtest only, long 12:30 to 15:55
- 2026-05-13 QQQ: bot only, long 13:30 to 15:55
- 2026-05-15 QQQ: exit differs, bot short 10:00 to 10:03, backtest short 10:00 to 10:09
- 2026-05-18 XLK: backtest only, short 10:00 to 10:16
- 2026-05-20 SMH: backtest only, long 14:00 to 14:30
- 2026-05-22 SPY: backtest only, long 10:00 to 10:01
- 2026-05-26 SMH: backtest only, long 10:00 to 11:11
- 2026-05-26 SMH: bot only, long 10:30 to 11:11
- 2026-05-28 SMH: backtest only, short 10:00 to 10:13
- 2026-06-03 QQQ: exit differs, bot short 10:00 to 10:07, backtest short 10:00 to 10:09
- 2026-06-03 XLK: exit differs, bot short 12:00 to 12:13, backtest short 12:00 to 13:47
- 2026-06-03 XLK: bot only, short 12:30 to 13:47
- 2026-06-03 TSLA: backtest only, long 10:30 to 11:37
- 2026-06-03 TSLA: bot only, long 11:00 to 11:38
- 2026-06-09 SPY: backtest only, short 11:30 to 13:42
- 2026-06-09 SPY: exit differs, bot short 14:00 to 14:01, backtest short 14:00 to 14:08
- 2026-06-09 SPY: bot only, short 11:00 to 13:42
- 2026-06-09 TSLA: backtest only, short 11:30 to 15:55
- 2026-06-09 TSLA: bot only, short 11:00 to 15:55
- 2026-06-10 SPY: bot only, short 13:30 to 14:00
- 2026-06-11 SPY: backtest only, long 13:30 to 15:55
- 2026-06-11 SPY: bot only, long 14:00 to 15:55
- 2026-06-11 SMH: exit differs, bot long 10:00 to 10:17, backtest long 10:00 to 10:15
- 2026-06-24 XLK: backtest only, long 11:00 to 11:26
- 2026-06-24 SMH: bot only, short 14:00 to 14:30
- 2026-06-24 SMH: bot only, short 15:00 to 15:30
- 2026-06-25 QQQ: exit differs, bot short 10:00 to 10:22, backtest short 10:00 to 10:12
- 2026-06-25 SMH: bot only, short 10:00 to 10:30
- 2026-06-25 TSLA: bot only, short 10:00 to 10:03
- 2026-06-29 XLK: exit differs, bot long 14:30 to 15:55, backtest long 14:30 to 15:30
- 2026-06-30 SPY: exit differs, bot long 10:00 to 10:55, backtest long 10:00 to 10:58
- 2026-07-02 XLK: exit differs, bot long 10:00 to 10:11, backtest long 10:00 to 10:18
- 2026-07-02 XLK: backtest only, short 10:30 to 15:55
- 2026-07-02 XLK: bot only, short 11:00 to 15:55
- 2026-07-06 XLK: exit differs, bot long 12:30 to 12:35, backtest long 12:30 to 12:31
- 2026-07-06 SMH: exit differs, bot long 10:30 to 10:58, backtest long 10:30 to 11:00
- 2026-07-15 XLK: backtest only, short 11:00 to 13:48
- 2026-07-15 XLK: bot only, short 10:30 to 13:48
- 2026-07-24 TSLA: backtest only, short 10:30 to 15:55
- 2026-07-24 TSLA: bot only, short 10:00 to 15:55
- 2026-07-27 SMH: exit differs, bot short 10:00 to 14:56, backtest short 10:00 to 14:59
- 2026-07-28 QQQ: exit differs, bot short 10:00 to 10:42, backtest short 10:00 to 10:38
- 2026-07-28 XLK: exit differs, bot short 10:00 to 10:37, backtest short 10:00 to 10:07
- 2026-07-28 XLK: backtest only, short 10:30 to 10:37
- 2026-07-29 XLK: exit differs, bot short 10:00 to 10:06, backtest short 10:00 to 13:11
- 2026-07-29 XLK: bot only, short 10:30 to 13:11
- 2026-08-04 XLK: backtest only, long 10:30 to 15:55
- 2026-08-04 XLK: bot only, long 11:00 to 15:55
- 2026-08-12 TSLA: exit differs, bot short 13:30 to 14:12, backtest short 13:30 to 14:33
- 2026-08-12 TSLA: bot only, short 14:30 to 14:33
- 2026-08-13 SMH: exit differs, bot long 11:30 to 11:41, backtest long 11:30 to 11:35
- 2026-08-13 SMH: exit differs, bot long 13:30 to 14:30, backtest long 13:30 to 14:00
- 2026-08-19 XLK: backtest only, short 15:00 to 15:21
- 2026-08-19 XLK: bot only, short 14:30 to 15:22
- 2026-08-19 SMH: exit differs, bot short 10:00 to 10:38, backtest short 10:00 to 10:40
- 2026-08-20 TSLA: exit differs, bot short 10:30 to 11:16, backtest short 10:30 to 11:14
- 2026-08-27 XLK: exit differs, bot long 12:30 to 14:30, backtest long 12:30 to 14:28
- 2026-08-28 QQQ: exit differs, bot long 11:00 to 11:30, backtest long 11:00 to 11:47
- 2026-09-03 XLK: bot only, long 10:30 to 10:48
- 2026-09-04 SMH: exit differs, bot long 10:00 to 10:32, backtest long 10:00 to 10:34
- 2026-09-09 SPY: exit differs, bot short 13:00 to 13:11, backtest short 13:00 to 13:03
- 2026-09-11 XLK: bot only, long 10:30 to 10:44
- 2026-09-15 SPY: exit differs, bot short 14:30 to 15:55, backtest short 14:30 to 15:01
- 2026-09-15 SPY: backtest only, short 15:30 to 15:55
- 2026-09-16 XLK: exit differs, bot long 10:00 to 10:30, backtest long 10:00 to 10:28
- 2026-09-16 XLK: backtest only, long 11:00 to 12:00
- 2026-09-16 XLK: bot only, long 11:30 to 12:00
- 2026-09-21 TSLA: backtest only, long 10:30 to 10:39
- 2026-09-23 QQQ: backtest only, short 15:00 to 15:01
- 2026-09-23 SMH: exit differs, bot short 10:00 to 10:02, backtest short 10:00 to 10:54
- 2026-09-23 SMH: bot only, short 10:30 to 10:54
- 2026-09-25 XLK: exit differs, bot long 13:30 to 15:00, backtest long 13:30 to 14:30
- 2026-09-28 QQQ: exit differs, bot short 10:30 to 11:39, backtest short 10:30 to 11:37
- 2026-09-28 XLK: exit differs, bot short 10:30 to 12:11, backtest short 10:30 to 12:00
- 2026-09-29 TSLA: exit differs, bot short 11:30 to 11:34, backtest short 11:30 to 11:38
- 2026-09-29 TSLA: exit differs, bot short 12:30 to 14:05, backtest short 12:30 to 14:03
- 2026-09-30 QQQ: exit differs, bot long 10:00 to 10:30, backtest long 10:00 to 10:35
- 2026-09-30 XLK: exit differs, bot long 11:00 to 12:30, backtest long 11:00 to 11:23
- 2026-09-30 XLK: backtest only, long 11:30 to 12:28
- 2026-10-09 TSLA: exit differs, bot long 10:30 to 11:08, backtest long 10:30 to 11:00
- 2026-10-12 SMH: exit differs, bot short 13:00 to 13:01, backtest short 13:00 to 13:03
- 2026-10-15 TSLA: exit differs, bot short 10:00 to 10:11, backtest short 10:00 to 10:30
- 2026-10-16 XLK: exit differs, bot short 10:00 to 10:36, backtest short 10:00 to 10:18
- 2026-10-16 XLK: backtest only, short 10:30 to 10:34
- 2026-10-19 TSLA: exit differs, bot long 10:00 to 10:03, backtest long 10:00 to 15:55
- 2026-10-19 TSLA: bot only, long 10:30 to 15:55
- 2026-10-22 SMH: backtest only, short 10:30 to 15:55
- 2026-10-22 SMH: bot only, short 11:00 to 15:55
- 2026-10-23 SMH: bot only, long 14:00 to 14:06
- 2026-10-26 SPY: exit differs, bot long 10:30 to 12:06, backtest long 10:30 to 12:40
- 2026-10-26 SPY: exit differs, bot long 14:00 to 14:55, backtest long 14:00 to 14:53
- 2026-10-26 SPY: bot only, long 12:30 to 12:41
- 2026-10-26 TSLA: exit differs, bot long 10:00 to 15:28, backtest long 10:00 to 15:55
- 2026-10-26 TSLA: bot only, long 15:30 to 15:55
- 2026-10-27 SMH: exit differs, bot long 11:30 to 15:55, backtest long 11:30 to 14:00
- 2026-10-27 SMH: backtest only, long 14:30 to 15:55
- 2026-10-28 TSLA: bot only, short 12:00 to 12:01
- 2026-10-30 SMH: exit differs, bot short 10:30 to 10:39, backtest short 10:30 to 10:41
- 2026-11-02 SMH: backtest only, short 14:00 to 15:55
- 2026-11-02 SMH: bot only, short 14:30 to 15:55
- 2026-11-04 QQQ: exit differs, bot long 12:30 to 13:25, backtest long 12:30 to 13:23
- 2026-11-05 SMH: exit differs, bot short 10:00 to 11:21, backtest short 10:00 to 11:23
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
| 2025-12-08 | mom_shares | 0 | 0 | 0 | 0 |
| 2025-12-08 | mom_qqq | 0 | 0 | 0 | 0 |
| 2025-12-08 | mom_xlk | 0 | 0 | 0 | 0 |
| 2025-12-08 | mom_smh | 0 | 0 | 0 | 0 |
| 2025-12-08 | mom_tsla | 1 | 1 | 53 | 53 |
| 2025-12-09 | mom_shares | 0 | 0 | 0 | 0 |
| 2025-12-09 | mom_qqq | 0 | 0 | 0 | 0 |
| 2025-12-09 | mom_xlk | 0 | 0 | 0 | 0 |
| 2025-12-09 | mom_smh | 0 | 0 | 0 | 0 |
| 2025-12-09 | mom_tsla | 1 | 1 | -22 | -22 |
| 2025-12-10 | mom_shares | 1 | 1 | 6 | 6 |
| 2025-12-10 | mom_qqq | 0 | 0 | 0 | 0 |
| 2025-12-10 | mom_xlk | 0 | 0 | 0 | 0 |
| 2025-12-10 | mom_smh | 1 | 1 | -3 | -3 |
| 2025-12-10 | mom_tsla | 1 | 1 | -55 | -55 |
| 2025-12-11 | mom_shares | 1 | 1 | -45 | -45 |
| 2025-12-11 | mom_qqq | 2 | 2 | -1,654 | -1,661 |
| 2025-12-11 | mom_xlk | 2 | 2 | -173 | -175 |
| 2025-12-11 | mom_smh | 4 | 4 | -220 | -256 |
| 2025-12-11 | mom_tsla | 3 | 3 | -128 | -135 |
| 2025-12-12 | mom_shares | 2 | 2 | 28 | 27 |
| 2025-12-12 | mom_qqq | 2 | 2 | 512 | 505 |
| 2025-12-12 | mom_xlk | 2 | 2 | 95 | 93 |
| 2025-12-12 | mom_smh | 2 | 2 | 277 | 276 |
| 2025-12-12 | mom_tsla | 3 | 3 | -55 | -56 |
| 2025-12-15 | mom_shares | 1 | 1 | -39 | -39 |
| 2025-12-15 | mom_qqq | 1 | 1 | -772 | -776 |
| 2025-12-15 | mom_xlk | 3 | 3 | -148 | -151 |
| 2025-12-15 | mom_smh | 0 | 0 | 0 | 0 |
| 2025-12-15 | mom_tsla | 9 | 9 | -330 | -332 |
| 2025-12-16 | mom_shares | 1 | 1 | -76 | -76 |
| 2025-12-16 | mom_qqq | 0 | 0 | 0 | 0 |
| 2025-12-16 | mom_xlk | 0 | 0 | 0 | 0 |
| 2025-12-16 | mom_smh | 0 | 0 | 0 | 0 |
| 2025-12-16 | mom_tsla | 1 | 1 | 179 | 178 |
| 2025-12-17 | mom_shares | 1 | 1 | 80 | 80 |
| 2025-12-17 | mom_qqq | 1 | 1 | 1,355 | 1,351 |
| 2025-12-17 | mom_xlk | 1 | 1 | 111 | 109 |
| 2025-12-17 | mom_smh | 1 | 1 | 491 | 491 |
| 2025-12-17 | mom_tsla | 1 | 1 | 294 | 294 |
| 2025-12-18 | mom_shares | 1 | 1 | -8 | -9 |
| 2025-12-18 | mom_qqq | 0 | 0 | 0 | 0 |
| 2025-12-18 | mom_xlk | 0 | 0 | 0 | 0 |
| 2025-12-18 | mom_smh | 0 | 0 | 0 | 0 |
| 2025-12-18 | mom_tsla | 2 | 2 | 44 | 44 |
| 2025-12-19 | mom_shares | 4 | 3 | -43 | -39 |
| 2025-12-19 | mom_qqq | 3 | 3 | -873 | -883 |
| 2025-12-19 | mom_xlk | 4 | 4 | -15 | -48 |
| 2025-12-19 | mom_smh | 3 | 3 | -134 | -65 |
| 2025-12-19 | mom_tsla | 1 | 1 | -89 | -89 |
| 2025-12-22 | mom_shares | 0 | 0 | 0 | 0 |
| 2025-12-22 | mom_qqq | 0 | 0 | 0 | 0 |
| 2025-12-22 | mom_xlk | 0 | 0 | 0 | 0 |
| 2025-12-22 | mom_smh | 0 | 0 | 0 | 0 |
| 2025-12-22 | mom_tsla | 0 | 0 | 0 | 0 |
| 2025-12-23 | mom_shares | 1 | 1 | 10 | 10 |
| 2025-12-23 | mom_qqq | 0 | 0 | 0 | 0 |
| 2025-12-23 | mom_xlk | 0 | 0 | 0 | 0 |
| 2025-12-23 | mom_smh | 0 | 0 | 0 | 0 |
| 2025-12-23 | mom_tsla | 0 | 0 | 0 | 0 |
| 2025-12-24 | mom_shares | 0 | 0 | 0 | 0 |
| 2025-12-24 | mom_qqq | 0 | 0 | 0 | 0 |
| 2025-12-24 | mom_xlk | 0 | 0 | 0 | 0 |
| 2025-12-24 | mom_smh | 0 | 0 | 0 | 0 |
| 2025-12-24 | mom_tsla | 1 | 1 | -14 | -15 |
| 2025-12-26 | mom_shares | 0 | 0 | 0 | 0 |
| 2025-12-26 | mom_qqq | 0 | 0 | 0 | 0 |
| 2025-12-26 | mom_xlk | 0 | 0 | 0 | 0 |
| 2025-12-26 | mom_smh | 0 | 0 | 0 | 0 |
| 2025-12-26 | mom_tsla | 1 | 1 | -33 | -33 |
| 2025-12-29 | mom_shares | 0 | 0 | 0 | 0 |
| 2025-12-29 | mom_qqq | 0 | 0 | 0 | 0 |
| 2025-12-29 | mom_xlk | 0 | 0 | 0 | 0 |
| 2025-12-29 | mom_smh | 0 | 0 | 0 | 0 |
| 2025-12-29 | mom_tsla | 1 | 1 | -52 | -49 |
| 2025-12-30 | mom_shares | 0 | 0 | 0 | 0 |
| 2025-12-30 | mom_qqq | 0 | 0 | 0 | 0 |
| 2025-12-30 | mom_xlk | 0 | 0 | 0 | 0 |
| 2025-12-30 | mom_smh | 0 | 0 | 0 | 0 |
| 2025-12-30 | mom_tsla | 0 | 0 | 0 | 0 |
| 2025-12-31 | mom_shares | 2 | 2 | -17 | -17 |
| 2025-12-31 | mom_qqq | 1 | 1 | -12 | -15 |
| 2025-12-31 | mom_xlk | 1 | 1 | -9 | -10 |
| 2025-12-31 | mom_smh | 0 | 0 | 0 | 0 |
| 2025-12-31 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-01-02 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-01-02 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-01-02 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-01-02 | mom_smh | 2 | 2 | -64 | -39 |
| 2026-01-02 | mom_tsla | 1 | 1 | 163 | 163 |
| 2026-01-05 | mom_shares | 1 | 1 | -6 | -6 |
| 2026-01-05 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-01-05 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-01-05 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-01-05 | mom_tsla | 2 | 2 | -82 | -13 |
| 2026-01-06 | mom_shares | 2 | 2 | 21 | 36 |
| 2026-01-06 | mom_qqq | 2 | 2 | -143 | -150 |
| 2026-01-06 | mom_xlk | 2 | 2 | 16 | 13 |
| 2026-01-06 | mom_smh | 7 | 6 | -162 | -125 |
| 2026-01-06 | mom_tsla | 2 | 2 | -6 | -7 |
| 2026-01-07 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-01-07 | mom_qqq | 1 | 1 | -664 | -668 |
| 2026-01-07 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-01-07 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-01-07 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-01-08 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-01-08 | mom_qqq | 4 | 4 | -1,532 | -1,546 |
| 2026-01-08 | mom_xlk | 1 | 1 | -37 | -30 |
| 2026-01-08 | mom_smh | 3 | 3 | -110 | -93 |
| 2026-01-08 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-01-09 | mom_shares | 3 | 3 | -6 | -10 |
| 2026-01-09 | mom_qqq | 1 | 1 | 923 | 919 |
| 2026-01-09 | mom_xlk | 1 | 1 | 114 | 113 |
| 2026-01-09 | mom_smh | 1 | 1 | 160 | 159 |
| 2026-01-09 | mom_tsla | 1 | 1 | 63 | 63 |
| 2026-01-12 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-01-12 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-01-12 | mom_xlk | 2 | 2 | -18 | -20 |
| 2026-01-12 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-01-12 | mom_tsla | 2 | 2 | -143 | -144 |
| 2026-01-13 | mom_shares | 3 | 3 | -19 | -18 |
| 2026-01-13 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-01-13 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-01-13 | mom_smh | 1 | 1 | -55 | -55 |
| 2026-01-13 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-01-14 | mom_shares | 4 | 4 | -89 | -92 |
| 2026-01-14 | mom_qqq | 2 | 2 | -116 | -122 |
| 2026-01-14 | mom_xlk | 4 | 4 | -167 | -165 |
| 2026-01-14 | mom_smh | 6 | 5 | -267 | -247 |
| 2026-01-14 | mom_tsla | 4 | 4 | -241 | -242 |
| 2026-01-15 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-01-15 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-01-15 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-01-15 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-01-15 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-01-16 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-01-16 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-01-16 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-01-16 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-01-16 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-01-20 | mom_shares | 1 | 1 | 56 | 56 |
| 2026-01-20 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-01-20 | mom_xlk | 1 | 1 | 18 | 17 |
| 2026-01-20 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-01-20 | mom_tsla | 2 | 2 | 55 | 69 |
| 2026-01-21 | mom_shares | 2 | 2 | 19 | 18 |
| 2026-01-21 | mom_qqq | 2 | 2 | 452 | 445 |
| 2026-01-21 | mom_xlk | 2 | 2 | -176 | -179 |
| 2026-01-21 | mom_smh | 3 | 3 | 16 | 42 |
| 2026-01-21 | mom_tsla | 2 | 2 | -101 | -102 |
| 2026-01-22 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-01-22 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-01-22 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-01-22 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-01-22 | mom_tsla | 1 | 1 | 105 | 105 |
| 2026-01-23 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-01-23 | mom_qqq | 1 | 1 | -896 | -899 |
| 2026-01-23 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-01-23 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-01-23 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-01-26 | mom_shares | 2 | 2 | -2 | -2 |
| 2026-01-26 | mom_qqq | 1 | 1 | -223 | -227 |
| 2026-01-26 | mom_xlk | 2 | 2 | -21 | -17 |
| 2026-01-26 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-01-26 | mom_tsla | 4 | 3 | 4 | -14 |
| 2026-01-27 | mom_shares | 1 | 1 | -22 | -22 |
| 2026-01-27 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-01-27 | mom_xlk | 1 | 1 | -7 | -8 |
| 2026-01-27 | mom_smh | 1 | 1 | -3 | -3 |
| 2026-01-27 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-01-28 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-01-28 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-01-28 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-01-28 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-01-28 | mom_tsla | 1 | 1 | -54 | -54 |
| 2026-01-29 | mom_shares | 2 | 2 | 29 | 24 |
| 2026-01-29 | mom_qqq | 2 | 2 | 648 | 641 |
| 2026-01-29 | mom_xlk | 2 | 2 | 102 | 99 |
| 2026-01-29 | mom_smh | 2 | 2 | 1 | -18 |
| 2026-01-29 | mom_tsla | 2 | 2 | 119 | 118 |
| 2026-01-30 | mom_shares | 1 | 1 | -59 | -60 |
| 2026-01-30 | mom_qqq | 2 | 2 | -552 | -1,137 |
| 2026-01-30 | mom_xlk | 1 | 1 | 154 | 153 |
| 2026-01-30 | mom_smh | 1 | 1 | 144 | 144 |
| 2026-01-30 | mom_tsla | 3 | 3 | -103 | -108 |
| 2026-02-02 | mom_shares | 1 | 1 | 20 | 20 |
| 2026-02-02 | mom_qqq | 1 | 1 | -170 | -174 |
| 2026-02-02 | mom_xlk | 1 | 1 | 73 | 72 |
| 2026-02-02 | mom_smh | 1 | 1 | -20 | -18 |
| 2026-02-02 | mom_tsla | 0 | 1 | 0 | -38 |
| 2026-02-03 | mom_shares | 2 | 2 | 50 | 50 |
| 2026-02-03 | mom_qqq | 1 | 1 | 1,913 | 1,909 |
| 2026-02-03 | mom_xlk | 1 | 1 | 98 | 97 |
| 2026-02-03 | mom_smh | 2 | 2 | 17 | 26 |
| 2026-02-03 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-02-04 | mom_shares | 1 | 1 | 1 | 1 |
| 2026-02-04 | mom_qqq | 3 | 3 | 936 | 711 |
| 2026-02-04 | mom_xlk | 2 | 2 | 23 | 13 |
| 2026-02-04 | mom_smh | 1 | 1 | 250 | 250 |
| 2026-02-04 | mom_tsla | 1 | 1 | 159 | 159 |
| 2026-02-05 | mom_shares | 1 | 1 | -68 | -69 |
| 2026-02-05 | mom_qqq | 1 | 1 | -543 | -546 |
| 2026-02-05 | mom_xlk | 2 | 2 | -57 | -60 |
| 2026-02-05 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-02-05 | mom_tsla | 1 | 1 | -87 | -87 |
| 2026-02-06 | mom_shares | 3 | 3 | 137 | 121 |
| 2026-02-06 | mom_qqq | 1 | 1 | 1,931 | 1,928 |
| 2026-02-06 | mom_xlk | 1 | 1 | 142 | 141 |
| 2026-02-06 | mom_smh | 2 | 2 | 206 | 195 |
| 2026-02-06 | mom_tsla | 1 | 1 | 132 | 132 |
| 2026-02-09 | mom_shares | 1 | 1 | 10 | 2 |
| 2026-02-09 | mom_qqq | 1 | 1 | 87 | 83 |
| 2026-02-09 | mom_xlk | 2 | 1 | 60 | 30 |
| 2026-02-09 | mom_smh | 2 | 2 | -24 | -24 |
| 2026-02-09 | mom_tsla | 1 | 1 | 8 | 8 |
| 2026-02-10 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-02-10 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-02-10 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-02-10 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-02-10 | mom_tsla | 3 | 2 | -17 | -9 |
| 2026-02-11 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-02-11 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-02-11 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-02-11 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-02-11 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-02-12 | mom_shares | 1 | 1 | 52 | 52 |
| 2026-02-12 | mom_qqq | 1 | 1 | 2,147 | 2,143 |
| 2026-02-12 | mom_xlk | 1 | 1 | 160 | 159 |
| 2026-02-12 | mom_smh | 2 | 2 | -123 | -123 |
| 2026-02-12 | mom_tsla | 1 | 1 | 89 | 89 |
| 2026-02-13 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-02-13 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-02-13 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-02-13 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-02-13 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-02-17 | mom_shares | 1 | 1 | -78 | -88 |
| 2026-02-17 | mom_qqq | 1 | 1 | -1,448 | -1,451 |
| 2026-02-17 | mom_xlk | 1 | 1 | -132 | -133 |
| 2026-02-17 | mom_smh | 1 | 1 | -126 | -126 |
| 2026-02-17 | mom_tsla | 1 | 1 | -63 | -64 |
| 2026-02-18 | mom_shares | 1 | 1 | 40 | 39 |
| 2026-02-18 | mom_qqq | 1 | 1 | 1,178 | 1,174 |
| 2026-02-18 | mom_xlk | 1 | 1 | 6 | 5 |
| 2026-02-18 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-02-18 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-02-19 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-02-19 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-02-19 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-02-19 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-02-19 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-02-20 | mom_shares | 3 | 3 | -152 | -144 |
| 2026-02-20 | mom_qqq | 2 | 2 | -2,460 | -2,468 |
| 2026-02-20 | mom_xlk | 1 | 1 | -95 | -96 |
| 2026-02-20 | mom_smh | 1 | 1 | -81 | -81 |
| 2026-02-20 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-02-23 | mom_shares | 2 | 2 | 48 | 47 |
| 2026-02-23 | mom_qqq | 2 | 2 | -431 | -438 |
| 2026-02-23 | mom_xlk | 2 | 2 | -46 | -48 |
| 2026-02-23 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-02-23 | mom_tsla | 2 | 2 | 175 | 83 |
| 2026-02-24 | mom_shares | 4 | 3 | -35 | -23 |
| 2026-02-24 | mom_qqq | 2 | 3 | -476 | -351 |
| 2026-02-24 | mom_xlk | 1 | 1 | -41 | -42 |
| 2026-02-24 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-02-24 | mom_tsla | 2 | 2 | -45 | -46 |
| 2026-02-25 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-02-25 | mom_qqq | 1 | 1 | -466 | -470 |
| 2026-02-25 | mom_xlk | 3 | 3 | -27 | -30 |
| 2026-02-25 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-02-25 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-02-26 | mom_shares | 3 | 3 | -7 | -8 |
| 2026-02-26 | mom_qqq | 2 | 2 | 1,008 | 1,001 |
| 2026-02-26 | mom_xlk | 3 | 3 | 43 | 37 |
| 2026-02-26 | mom_smh | 5 | 4 | -157 | -96 |
| 2026-02-26 | mom_tsla | 4 | 4 | -95 | -96 |
| 2026-02-27 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-02-27 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-02-27 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-02-27 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-02-27 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-03-02 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-03-02 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-03-02 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-03-02 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-03-02 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-03-03 | mom_shares | 1 | 1 | 12 | 11 |
| 2026-03-03 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-03-03 | mom_xlk | 1 | 1 | -118 | -119 |
| 2026-03-03 | mom_smh | 1 | 1 | -109 | -109 |
| 2026-03-03 | mom_tsla | 1 | 1 | 19 | 19 |
| 2026-03-04 | mom_shares | 2 | 2 | -17 | -17 |
| 2026-03-04 | mom_qqq | 1 | 1 | 44 | 40 |
| 2026-03-04 | mom_xlk | 2 | 2 | -40 | -42 |
| 2026-03-04 | mom_smh | 2 | 2 | -100 | -98 |
| 2026-03-04 | mom_tsla | 2 | 2 | -195 | -195 |
| 2026-03-05 | mom_shares | 1 | 1 | -97 | -97 |
| 2026-03-05 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-03-05 | mom_xlk | 1 | 1 | -72 | -80 |
| 2026-03-05 | mom_smh | 1 | 1 | -218 | -218 |
| 2026-03-05 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-03-06 | mom_shares | 1 | 1 | -39 | -40 |
| 2026-03-06 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-03-06 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-03-06 | mom_smh | 1 | 1 | -28 | -28 |
| 2026-03-06 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-03-09 | mom_shares | 2 | 2 | -45 | -45 |
| 2026-03-09 | mom_qqq | 1 | 1 | 0 | -4 |
| 2026-03-09 | mom_xlk | 1 | 1 | -16 | -18 |
| 2026-03-09 | mom_smh | 2 | 2 | 211 | 210 |
| 2026-03-09 | mom_tsla | 1 | 1 | -54 | -49 |
| 2026-03-10 | mom_shares | 1 | 1 | -35 | -36 |
| 2026-03-10 | mom_qqq | 1 | 1 | -397 | -400 |
| 2026-03-10 | mom_xlk | 1 | 1 | -37 | -38 |
| 2026-03-10 | mom_smh | 1 | 1 | -58 | -58 |
| 2026-03-10 | mom_tsla | 1 | 1 | -75 | -76 |
| 2026-03-11 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-03-11 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-03-11 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-03-11 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-03-11 | mom_tsla | 1 | 1 | -65 | -65 |
| 2026-03-12 | mom_shares | 1 | 2 | -41 | -106 |
| 2026-03-12 | mom_qqq | 1 | 1 | -645 | -788 |
| 2026-03-12 | mom_xlk | 2 | 2 | -15 | -18 |
| 2026-03-12 | mom_smh | 3 | 3 | -55 | -56 |
| 2026-03-12 | mom_tsla | 3 | 3 | 39 | 38 |
| 2026-03-13 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-03-13 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-03-13 | mom_xlk | 1 | 0 | -32 | 0 |
| 2026-03-13 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-03-13 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-03-16 | mom_shares | 1 | 1 | -15 | -16 |
| 2026-03-16 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-03-16 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-03-16 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-03-16 | mom_tsla | 1 | 1 | -19 | -20 |
| 2026-03-17 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-03-17 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-03-17 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-03-17 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-03-17 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-03-18 | mom_shares | 1 | 1 | 41 | 41 |
| 2026-03-18 | mom_qqq | 1 | 1 | 638 | 635 |
| 2026-03-18 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-03-18 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-03-18 | mom_tsla | 1 | 1 | -91 | -91 |
| 2026-03-19 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-03-19 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-03-19 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-03-19 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-03-19 | mom_tsla | 6 | 5 | -220 | -205 |
| 2026-03-20 | mom_shares | 5 | 5 | 82 | 82 |
| 2026-03-20 | mom_qqq | 2 | 2 | 1,987 | 1,980 |
| 2026-03-20 | mom_xlk | 3 | 3 | 171 | 173 |
| 2026-03-20 | mom_smh | 4 | 4 | 106 | 112 |
| 2026-03-20 | mom_tsla | 2 | 3 | 103 | 71 |
| 2026-03-23 | mom_shares | 1 | 1 | -14 | -15 |
| 2026-03-23 | mom_qqq | 1 | 1 | 93 | 90 |
| 2026-03-23 | mom_xlk | 1 | 1 | -23 | -25 |
| 2026-03-23 | mom_smh | 1 | 1 | -18 | -15 |
| 2026-03-23 | mom_tsla | 3 | 3 | -82 | -83 |
| 2026-03-24 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-03-24 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-03-24 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-03-24 | mom_smh | 1 | 1 | -38 | -17 |
| 2026-03-24 | mom_tsla | 1 | 1 | -11 | -16 |
| 2026-03-25 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-03-25 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-03-25 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-03-25 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-03-25 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-03-26 | mom_shares | 1 | 1 | 134 | 134 |
| 2026-03-26 | mom_qqq | 1 | 1 | 2,232 | 2,228 |
| 2026-03-26 | mom_xlk | 1 | 1 | 231 | 229 |
| 2026-03-26 | mom_smh | 2 | 2 | 174 | 173 |
| 2026-03-26 | mom_tsla | 1 | 1 | 168 | 168 |
| 2026-03-27 | mom_shares | 3 | 3 | 72 | 71 |
| 2026-03-27 | mom_qqq | 2 | 2 | 1,008 | 1,000 |
| 2026-03-27 | mom_xlk | 2 | 2 | 2 | -0 |
| 2026-03-27 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-03-27 | mom_tsla | 2 | 2 | 48 | 47 |
| 2026-03-30 | mom_shares | 1 | 1 | -76 | -76 |
| 2026-03-30 | mom_qqq | 1 | 1 | 211 | 207 |
| 2026-03-30 | mom_xlk | 3 | 3 | 121 | 117 |
| 2026-03-30 | mom_smh | 2 | 2 | 116 | 116 |
| 2026-03-30 | mom_tsla | 2 | 2 | 28 | 28 |
| 2026-03-31 | mom_shares | 2 | 2 | 192 | 191 |
| 2026-03-31 | mom_qqq | 3 | 3 | 2,778 | 2,767 |
| 2026-03-31 | mom_xlk | 2 | 2 | 329 | 312 |
| 2026-03-31 | mom_smh | 3 | 2 | 233 | 315 |
| 2026-03-31 | mom_tsla | 1 | 1 | 36 | 36 |
| 2026-04-01 | mom_shares | 1 | 1 | 9 | 8 |
| 2026-04-01 | mom_qqq | 1 | 1 | -339 | -342 |
| 2026-04-01 | mom_xlk | 1 | 1 | 15 | 14 |
| 2026-04-01 | mom_smh | 1 | 1 | 50 | 49 |
| 2026-04-01 | mom_tsla | 1 | 1 | -24 | -25 |
| 2026-04-02 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-04-02 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-04-02 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-04-02 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-04-02 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-04-06 | mom_shares | 2 | 2 | -109 | -109 |
| 2026-04-06 | mom_qqq | 1 | 1 | -700 | -703 |
| 2026-04-06 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-04-06 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-04-06 | mom_tsla | 1 | 1 | 78 | 78 |
| 2026-04-07 | mom_shares | 2 | 2 | -43 | -43 |
| 2026-04-07 | mom_qqq | 2 | 2 | -1,071 | -948 |
| 2026-04-07 | mom_xlk | 1 | 1 | -87 | -68 |
| 2026-04-07 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-04-07 | mom_tsla | 1 | 1 | 14 | 2 |
| 2026-04-08 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-04-08 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-04-08 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-04-08 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-04-08 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-04-09 | mom_shares | 1 | 1 | 1 | 0 |
| 2026-04-09 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-04-09 | mom_xlk | 1 | 1 | -32 | -33 |
| 2026-04-09 | mom_smh | 1 | 1 | -5 | -5 |
| 2026-04-09 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-04-10 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-04-10 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-04-10 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-04-10 | mom_smh | 3 | 3 | -87 | -106 |
| 2026-04-10 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-04-13 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-04-13 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-04-13 | mom_xlk | 1 | 1 | 167 | 167 |
| 2026-04-13 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-04-13 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-04-14 | mom_shares | 1 | 1 | 74 | 74 |
| 2026-04-14 | mom_qqq | 1 | 1 | 1,424 | 1,420 |
| 2026-04-14 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-04-14 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-04-14 | mom_tsla | 2 | 2 | -40 | -41 |
| 2026-04-15 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-04-15 | mom_qqq | 2 | 2 | 659 | 631 |
| 2026-04-15 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-04-15 | mom_smh | 1 | 1 | -24 | -24 |
| 2026-04-15 | mom_tsla | 1 | 1 | 630 | 630 |
| 2026-04-16 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-04-16 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-04-16 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-04-16 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-04-16 | mom_tsla | 3 | 3 | -138 | -124 |
| 2026-04-17 | mom_shares | 2 | 2 | 3 | -0 |
| 2026-04-17 | mom_qqq | 0 | 1 | 0 | -345 |
| 2026-04-17 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-04-17 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-04-17 | mom_tsla | 1 | 1 | -95 | -103 |
| 2026-04-20 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-04-20 | mom_qqq | 1 | 1 | -555 | -558 |
| 2026-04-20 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-04-20 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-04-20 | mom_tsla | 2 | 2 | 33 | 33 |
| 2026-04-21 | mom_shares | 2 | 2 | -65 | -66 |
| 2026-04-21 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-04-21 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-04-21 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-04-21 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-04-22 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-04-22 | mom_qqq | 3 | 3 | -52 | -62 |
| 2026-04-22 | mom_xlk | 1 | 2 | 118 | 104 |
| 2026-04-22 | mom_smh | 1 | 1 | 54 | 54 |
| 2026-04-22 | mom_tsla | 1 | 1 | -66 | -66 |
| 2026-04-23 | mom_shares | 1 | 1 | -16 | -17 |
| 2026-04-23 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-04-23 | mom_xlk | 1 | 1 | -24 | -25 |
| 2026-04-23 | mom_smh | 4 | 4 | -183 | -193 |
| 2026-04-23 | mom_tsla | 1 | 1 | -158 | -159 |
| 2026-04-24 | mom_shares | 4 | 4 | -37 | -38 |
| 2026-04-24 | mom_qqq | 1 | 1 | 1,056 | 1,052 |
| 2026-04-24 | mom_xlk | 1 | 1 | 79 | 78 |
| 2026-04-24 | mom_smh | 1 | 1 | 41 | 41 |
| 2026-04-24 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-04-27 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-04-27 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-04-27 | mom_xlk | 0 | 1 | 0 | -24 |
| 2026-04-27 | mom_smh | 2 | 2 | -134 | -141 |
| 2026-04-27 | mom_tsla | 1 | 1 | -43 | -44 |
| 2026-04-28 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-04-28 | mom_qqq | 1 | 1 | -64 | -67 |
| 2026-04-28 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-04-28 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-04-28 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-04-29 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-04-29 | mom_qqq | 0 | 1 | 0 | -247 |
| 2026-04-29 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-04-29 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-04-29 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-04-30 | mom_shares | 1 | 1 | 36 | 36 |
| 2026-04-30 | mom_qqq | 1 | 1 | -360 | -363 |
| 2026-04-30 | mom_xlk | 2 | 2 | -61 | -63 |
| 2026-04-30 | mom_smh | 0 | 1 | 0 | -61 |
| 2026-04-30 | mom_tsla | 2 | 2 | 58 | 81 |
| 2026-05-01 | mom_shares | 2 | 2 | -32 | -42 |
| 2026-05-01 | mom_qqq | 4 | 4 | -1,264 | -1,277 |
| 2026-05-01 | mom_xlk | 3 | 4 | -50 | -71 |
| 2026-05-01 | mom_smh | 3 | 3 | -121 | -101 |
| 2026-05-01 | mom_tsla | 1 | 1 | 65 | 64 |
| 2026-05-04 | mom_shares | 2 | 2 | -20 | -20 |
| 2026-05-04 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-05-04 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-05-04 | mom_smh | 2 | 2 | -59 | -61 |
| 2026-05-04 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-05-05 | mom_shares | 3 | 3 | -39 | -40 |
| 2026-05-05 | mom_qqq | 2 | 2 | -349 | -356 |
| 2026-05-05 | mom_xlk | 1 | 1 | 21 | 20 |
| 2026-05-05 | mom_smh | 1 | 1 | 84 | 84 |
| 2026-05-05 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-05-06 | mom_shares | 2 | 2 | 99 | 98 |
| 2026-05-06 | mom_qqq | 1 | 1 | 1,357 | 1,354 |
| 2026-05-06 | mom_xlk | 2 | 2 | 67 | 64 |
| 2026-05-06 | mom_smh | 2 | 2 | 158 | 15 |
| 2026-05-06 | mom_tsla | 2 | 2 | 91 | 90 |
| 2026-05-07 | mom_shares | 2 | 2 | -20 | -21 |
| 2026-05-07 | mom_qqq | 1 | 1 | -151 | -154 |
| 2026-05-07 | mom_xlk | 2 | 2 | -149 | -151 |
| 2026-05-07 | mom_smh | 2 | 2 | -151 | -152 |
| 2026-05-07 | mom_tsla | 1 | 1 | -101 | -102 |
| 2026-05-08 | mom_shares | 2 | 2 | -10 | -10 |
| 2026-05-08 | mom_qqq | 1 | 1 | 1,878 | 1,874 |
| 2026-05-08 | mom_xlk | 1 | 1 | 234 | 233 |
| 2026-05-08 | mom_smh | 2 | 2 | 79 | 78 |
| 2026-05-08 | mom_tsla | 3 | 3 | -305 | -306 |
| 2026-05-11 | mom_shares | 2 | 2 | -32 | -32 |
| 2026-05-11 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-05-11 | mom_xlk | 1 | 1 | -19 | -20 |
| 2026-05-11 | mom_smh | 3 | 3 | -104 | -104 |
| 2026-05-11 | mom_tsla | 2 | 2 | 150 | 150 |
| 2026-05-12 | mom_shares | 2 | 2 | -4 | -5 |
| 2026-05-12 | mom_qqq | 3 | 3 | 51 | 42 |
| 2026-05-12 | mom_xlk | 3 | 3 | -48 | -52 |
| 2026-05-12 | mom_smh | 3 | 3 | 11 | 10 |
| 2026-05-12 | mom_tsla | 1 | 1 | 148 | 148 |
| 2026-05-13 | mom_shares | 1 | 1 | 20 | 20 |
| 2026-05-13 | mom_qqq | 1 | 1 | -230 | 169 |
| 2026-05-13 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-05-13 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-05-13 | mom_tsla | 1 | 1 | 86 | 86 |
| 2026-05-14 | mom_shares | 3 | 3 | 17 | 17 |
| 2026-05-14 | mom_qqq | 3 | 3 | -196 | -205 |
| 2026-05-14 | mom_xlk | 3 | 3 | -11 | -14 |
| 2026-05-14 | mom_smh | 4 | 4 | -90 | -97 |
| 2026-05-14 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-05-15 | mom_shares | 1 | 1 | -21 | -22 |
| 2026-05-15 | mom_qqq | 1 | 1 | -499 | -657 |
| 2026-05-15 | mom_xlk | 1 | 1 | -68 | -69 |
| 2026-05-15 | mom_smh | 1 | 1 | -66 | -66 |
| 2026-05-15 | mom_tsla | 3 | 3 | -102 | -103 |
| 2026-05-18 | mom_shares | 3 | 3 | -199 | -200 |
| 2026-05-18 | mom_qqq | 1 | 1 | -215 | -219 |
| 2026-05-18 | mom_xlk | 1 | 2 | -17 | -62 |
| 2026-05-18 | mom_smh | 1 | 1 | -10 | -11 |
| 2026-05-18 | mom_tsla | 3 | 3 | 0 | -0 |
| 2026-05-19 | mom_shares | 2 | 2 | -52 | -56 |
| 2026-05-19 | mom_qqq | 1 | 1 | -766 | -769 |
| 2026-05-19 | mom_xlk | 1 | 1 | -97 | -98 |
| 2026-05-19 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-05-19 | mom_tsla | 1 | 1 | 35 | 35 |
| 2026-05-20 | mom_shares | 1 | 1 | 83 | 83 |
| 2026-05-20 | mom_qqq | 2 | 2 | -214 | -220 |
| 2026-05-20 | mom_xlk | 4 | 4 | -61 | -65 |
| 2026-05-20 | mom_smh | 2 | 3 | -56 | -58 |
| 2026-05-20 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-05-21 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-05-21 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-05-21 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-05-21 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-05-21 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-05-22 | mom_shares | 0 | 1 | 0 | -26 |
| 2026-05-22 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-05-22 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-05-22 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-05-22 | mom_tsla | 1 | 1 | -44 | -45 |
| 2026-05-26 | mom_shares | 1 | 1 | -4 | -4 |
| 2026-05-26 | mom_qqq | 1 | 1 | -43 | -46 |
| 2026-05-26 | mom_xlk | 2 | 2 | 60 | 58 |
| 2026-05-26 | mom_smh | 2 | 2 | -15 | 48 |
| 2026-05-26 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-05-27 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-05-27 | mom_qqq | 1 | 1 | -185 | -188 |
| 2026-05-27 | mom_xlk | 1 | 1 | -100 | -101 |
| 2026-05-27 | mom_smh | 2 | 2 | -169 | -169 |
| 2026-05-27 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-05-28 | mom_shares | 1 | 1 | 51 | 51 |
| 2026-05-28 | mom_qqq | 1 | 1 | 253 | 250 |
| 2026-05-28 | mom_xlk | 1 | 1 | -47 | -48 |
| 2026-05-28 | mom_smh | 0 | 1 | 0 | -80 |
| 2026-05-28 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-05-29 | mom_shares | 1 | 1 | -21 | -21 |
| 2026-05-29 | mom_qqq | 1 | 1 | -632 | -635 |
| 2026-05-29 | mom_xlk | 1 | 1 | -103 | -104 |
| 2026-05-29 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-05-29 | mom_tsla | 1 | 1 | -79 | -79 |
| 2026-06-01 | mom_shares | 1 | 1 | -34 | -34 |
| 2026-06-01 | mom_qqq | 1 | 1 | -84 | -87 |
| 2026-06-01 | mom_xlk | 1 | 1 | 167 | 166 |
| 2026-06-01 | mom_smh | 1 | 1 | -68 | -68 |
| 2026-06-01 | mom_tsla | 3 | 3 | 102 | 101 |
| 2026-06-02 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-06-02 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-06-02 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-06-02 | mom_smh | 2 | 2 | -157 | -166 |
| 2026-06-02 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-06-03 | mom_shares | 4 | 4 | -8 | -9 |
| 2026-06-03 | mom_qqq | 1 | 1 | -568 | -626 |
| 2026-06-03 | mom_xlk | 3 | 2 | -184 | -119 |
| 2026-06-03 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-06-03 | mom_tsla | 1 | 1 | -161 | -33 |
| 2026-06-04 | mom_shares | 1 | 1 | 27 | 27 |
| 2026-06-04 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-06-04 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-06-04 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-06-04 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-06-05 | mom_shares | 3 | 3 | 202 | 202 |
| 2026-06-05 | mom_qqq | 2 | 2 | 3,558 | 3,552 |
| 2026-06-05 | mom_xlk | 3 | 3 | 366 | 363 |
| 2026-06-05 | mom_smh | 3 | 3 | 187 | 154 |
| 2026-06-05 | mom_tsla | 1 | 1 | 488 | 487 |
| 2026-06-08 | mom_shares | 1 | 1 | -46 | -46 |
| 2026-06-08 | mom_qqq | 1 | 1 | -382 | -385 |
| 2026-06-08 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-06-08 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-06-08 | mom_tsla | 2 | 2 | 196 | 196 |
| 2026-06-09 | mom_shares | 2 | 2 | 110 | -76 |
| 2026-06-09 | mom_qqq | 1 | 1 | 2,455 | 2,453 |
| 2026-06-09 | mom_xlk | 2 | 2 | 156 | 155 |
| 2026-06-09 | mom_smh | 1 | 1 | -36 | -36 |
| 2026-06-09 | mom_tsla | 1 | 1 | 142 | -69 |
| 2026-06-10 | mom_shares | 2 | 1 | 44 | 73 |
| 2026-06-10 | mom_qqq | 1 | 1 | -54 | -57 |
| 2026-06-10 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-06-10 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-06-10 | mom_tsla | 2 | 2 | 33 | 33 |
| 2026-06-11 | mom_shares | 1 | 1 | 91 | 156 |
| 2026-06-11 | mom_qqq | 3 | 3 | 2,302 | 2,381 |
| 2026-06-11 | mom_xlk | 2 | 2 | 135 | 134 |
| 2026-06-11 | mom_smh | 3 | 3 | 128 | 160 |
| 2026-06-11 | mom_tsla | 1 | 1 | 75 | 75 |
| 2026-06-12 | mom_shares | 1 | 1 | -120 | -120 |
| 2026-06-12 | mom_qqq | 1 | 1 | -950 | -952 |
| 2026-06-12 | mom_xlk | 1 | 1 | -65 | -65 |
| 2026-06-12 | mom_smh | 2 | 2 | -85 | -85 |
| 2026-06-12 | mom_tsla | 2 | 2 | -185 | -186 |
| 2026-06-15 | mom_shares | 2 | 2 | 12 | 12 |
| 2026-06-15 | mom_qqq | 1 | 1 | 142 | 140 |
| 2026-06-15 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-06-15 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-06-15 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-06-16 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-06-16 | mom_qqq | 1 | 1 | 1,752 | 1,750 |
| 2026-06-16 | mom_xlk | 1 | 1 | 129 | 128 |
| 2026-06-16 | mom_smh | 1 | 1 | 133 | 133 |
| 2026-06-16 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-06-17 | mom_shares | 2 | 2 | 65 | 64 |
| 2026-06-17 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-06-17 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-06-17 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-06-17 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-06-18 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-06-18 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-06-18 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-06-18 | mom_smh | 1 | 1 | -8 | -8 |
| 2026-06-18 | mom_tsla | 2 | 2 | -62 | -62 |
| 2026-06-22 | mom_shares | 1 | 1 | -26 | -26 |
| 2026-06-22 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-06-22 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-06-22 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-06-22 | mom_tsla | 4 | 4 | -114 | -115 |
| 2026-06-23 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-06-23 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-06-23 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-06-23 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-06-23 | mom_tsla | 1 | 1 | 101 | 101 |
| 2026-06-24 | mom_shares | 1 | 1 | -43 | -43 |
| 2026-06-24 | mom_qqq | 2 | 2 | -1,102 | -1,105 |
| 2026-06-24 | mom_xlk | 2 | 3 | -83 | -160 |
| 2026-06-24 | mom_smh | 2 | 0 | -64 | 0 |
| 2026-06-24 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-06-25 | mom_shares | 1 | 1 | -123 | -106 |
| 2026-06-25 | mom_qqq | 1 | 1 | -1,831 | -1,779 |
| 2026-06-25 | mom_xlk | 1 | 1 | -147 | -148 |
| 2026-06-25 | mom_smh | 1 | 0 | -91 | 0 |
| 2026-06-25 | mom_tsla | 1 | 0 | -87 | 0 |
| 2026-06-26 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-06-26 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-06-26 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-06-26 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-06-26 | mom_tsla | 1 | 1 | -95 | -95 |
| 2026-06-29 | mom_shares | 1 | 1 | 12 | 12 |
| 2026-06-29 | mom_qqq | 1 | 1 | 765 | 763 |
| 2026-06-29 | mom_xlk | 1 | 1 | 0 | 25 |
| 2026-06-29 | mom_smh | 1 | 1 | 53 | 53 |
| 2026-06-29 | mom_tsla | 1 | 1 | 506 | 506 |
| 2026-06-30 | mom_shares | 2 | 2 | 43 | 37 |
| 2026-06-30 | mom_qqq | 1 | 1 | 1,226 | 1,224 |
| 2026-06-30 | mom_xlk | 1 | 1 | 113 | 113 |
| 2026-06-30 | mom_smh | 1 | 1 | 102 | 102 |
| 2026-06-30 | mom_tsla | 1 | 1 | -26 | -26 |
| 2026-07-01 | mom_shares | 2 | 2 | -51 | -51 |
| 2026-07-01 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-07-01 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-07-01 | mom_smh | 2 | 2 | -38 | -39 |
| 2026-07-01 | mom_tsla | 2 | 2 | -92 | -92 |
| 2026-07-02 | mom_shares | 2 | 2 | -46 | -50 |
| 2026-07-02 | mom_qqq | 2 | 2 | 1,146 | 1,142 |
| 2026-07-02 | mom_xlk | 2 | 2 | 115 | 174 |
| 2026-07-02 | mom_smh | 1 | 1 | 198 | 198 |
| 2026-07-02 | mom_tsla | 1 | 1 | 438 | 438 |
| 2026-07-06 | mom_shares | 1 | 1 | 9 | 9 |
| 2026-07-06 | mom_qqq | 2 | 2 | -544 | -549 |
| 2026-07-06 | mom_xlk | 3 | 3 | -68 | -62 |
| 2026-07-06 | mom_smh | 1 | 1 | -22 | -14 |
| 2026-07-06 | mom_tsla | 1 | 1 | 248 | 248 |
| 2026-07-07 | mom_shares | 1 | 1 | -17 | -17 |
| 2026-07-07 | mom_qqq | 1 | 1 | -509 | -512 |
| 2026-07-07 | mom_xlk | 1 | 1 | -55 | -50 |
| 2026-07-07 | mom_smh | 1 | 1 | -43 | -43 |
| 2026-07-07 | mom_tsla | 2 | 2 | -27 | -27 |
| 2026-07-08 | mom_shares | 1 | 1 | -18 | -18 |
| 2026-07-08 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-07-08 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-07-08 | mom_smh | 3 | 3 | -36 | -36 |
| 2026-07-08 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-07-09 | mom_shares | 1 | 1 | 12 | 12 |
| 2026-07-09 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-07-09 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-07-09 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-07-09 | mom_tsla | 1 | 1 | -28 | -28 |
| 2026-07-10 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-07-10 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-07-10 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-07-10 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-07-10 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-07-13 | mom_shares | 2 | 2 | -25 | -26 |
| 2026-07-13 | mom_qqq | 1 | 1 | -351 | -353 |
| 2026-07-13 | mom_xlk | 2 | 2 | -67 | -68 |
| 2026-07-13 | mom_smh | 1 | 1 | 26 | 26 |
| 2026-07-13 | mom_tsla | 1 | 1 | -19 | -19 |
| 2026-07-14 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-07-14 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-07-14 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-07-14 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-07-14 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-07-15 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-07-15 | mom_qqq | 2 | 2 | -251 | -257 |
| 2026-07-15 | mom_xlk | 2 | 2 | 60 | -35 |
| 2026-07-15 | mom_smh | 2 | 2 | 27 | 27 |
| 2026-07-15 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-07-16 | mom_shares | 1 | 1 | -23 | -23 |
| 2026-07-16 | mom_qqq | 1 | 1 | 292 | 289 |
| 2026-07-16 | mom_xlk | 1 | 1 | -73 | -82 |
| 2026-07-16 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-07-16 | mom_tsla | 1 | 1 | -29 | -29 |
| 2026-07-17 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-07-17 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-07-17 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-07-17 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-07-17 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-07-20 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-07-20 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-07-20 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-07-20 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-07-20 | mom_tsla | 2 | 2 | 4 | 3 |
| 2026-07-21 | mom_shares | 1 | 1 | 1 | 1 |
| 2026-07-21 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-07-21 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-07-21 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-07-21 | mom_tsla | 1 | 1 | 45 | 45 |
| 2026-07-22 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-07-22 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-07-22 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-07-22 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-07-22 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-07-23 | mom_shares | 1 | 1 | -52 | -52 |
| 2026-07-23 | mom_qqq | 1 | 1 | 66 | 62 |
| 2026-07-23 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-07-23 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-07-23 | mom_tsla | 1 | 1 | 135 | 135 |
| 2026-07-24 | mom_shares | 1 | 1 | -10 | -10 |
| 2026-07-24 | mom_qqq | 2 | 2 | -212 | -218 |
| 2026-07-24 | mom_xlk | 2 | 2 | -63 | -69 |
| 2026-07-24 | mom_smh | 2 | 2 | 8 | 8 |
| 2026-07-24 | mom_tsla | 1 | 1 | 77 | 20 |
| 2026-07-27 | mom_shares | 1 | 1 | -42 | -42 |
| 2026-07-27 | mom_qqq | 2 | 2 | -1,692 | -1,698 |
| 2026-07-27 | mom_xlk | 1 | 1 | -106 | -97 |
| 2026-07-27 | mom_smh | 1 | 1 | 185 | 179 |
| 2026-07-27 | mom_tsla | 1 | 1 | -39 | -39 |
| 2026-07-28 | mom_shares | 3 | 3 | -102 | -102 |
| 2026-07-28 | mom_qqq | 1 | 1 | -899 | -786 |
| 2026-07-28 | mom_xlk | 1 | 2 | -81 | -191 |
| 2026-07-28 | mom_smh | 2 | 2 | -152 | -141 |
| 2026-07-28 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-07-29 | mom_shares | 2 | 2 | 165 | 164 |
| 2026-07-29 | mom_qqq | 2 | 2 | 3,175 | 3,169 |
| 2026-07-29 | mom_xlk | 3 | 2 | -175 | 36 |
| 2026-07-29 | mom_smh | 2 | 2 | -63 | -63 |
| 2026-07-29 | mom_tsla | 1 | 1 | -17 | -17 |
| 2026-07-30 | mom_shares | 2 | 2 | 30 | 30 |
| 2026-07-30 | mom_qqq | 3 | 3 | -990 | -897 |
| 2026-07-30 | mom_xlk | 4 | 4 | -120 | -124 |
| 2026-07-30 | mom_smh | 1 | 1 | -54 | -54 |
| 2026-07-30 | mom_tsla | 3 | 3 | -94 | -95 |
| 2026-07-31 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-07-31 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-07-31 | mom_xlk | 1 | 1 | -63 | -64 |
| 2026-07-31 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-07-31 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-08-03 | mom_shares | 1 | 1 | 108 | 108 |
| 2026-08-03 | mom_qqq | 1 | 1 | 1,851 | 1,848 |
| 2026-08-03 | mom_xlk | 2 | 2 | -31 | -32 |
| 2026-08-03 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-08-03 | mom_tsla | 2 | 2 | -1 | -1 |
| 2026-08-04 | mom_shares | 1 | 1 | 217 | 217 |
| 2026-08-04 | mom_qqq | 1 | 1 | 3,164 | 3,161 |
| 2026-08-04 | mom_xlk | 1 | 1 | 186 | 180 |
| 2026-08-04 | mom_smh | 1 | 1 | -3 | -3 |
| 2026-08-04 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-08-05 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-08-05 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-08-05 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-08-05 | mom_smh | 1 | 1 | -70 | -70 |
| 2026-08-05 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-08-06 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-08-06 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-08-06 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-08-06 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-08-06 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-08-07 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-08-07 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-08-07 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-08-07 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-08-07 | mom_tsla | 1 | 1 | -34 | -35 |
| 2026-08-10 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-08-10 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-08-10 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-08-10 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-08-10 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-08-11 | mom_shares | 1 | 1 | -14 | -15 |
| 2026-08-11 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-08-11 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-08-11 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-08-11 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-08-12 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-08-12 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-08-12 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-08-12 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-08-12 | mom_tsla | 3 | 2 | -1 | 4 |
| 2026-08-13 | mom_shares | 2 | 2 | -10 | -14 |
| 2026-08-13 | mom_qqq | 2 | 2 | -171 | -177 |
| 2026-08-13 | mom_xlk | 3 | 3 | -57 | -59 |
| 2026-08-13 | mom_smh | 4 | 4 | -59 | -40 |
| 2026-08-13 | mom_tsla | 1 | 1 | 263 | 263 |
| 2026-08-14 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-08-14 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-08-14 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-08-14 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-08-14 | mom_tsla | 1 | 1 | -116 | -117 |
| 2026-08-17 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-08-17 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-08-17 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-08-17 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-08-17 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-08-18 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-08-18 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-08-18 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-08-18 | mom_smh | 4 | 4 | -145 | -146 |
| 2026-08-18 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-08-19 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-08-19 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-08-19 | mom_xlk | 3 | 3 | -48 | -59 |
| 2026-08-19 | mom_smh | 4 | 4 | -20 | -34 |
| 2026-08-19 | mom_tsla | 1 | 1 | 99 | 99 |
| 2026-08-20 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-08-20 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-08-20 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-08-20 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-08-20 | mom_tsla | 1 | 1 | -111 | -102 |
| 2026-08-21 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-08-21 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-08-21 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-08-21 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-08-21 | mom_tsla | 1 | 1 | 349 | 348 |
| 2026-08-24 | mom_shares | 1 | 1 | -12 | -12 |
| 2026-08-24 | mom_qqq | 1 | 1 | -142 | -145 |
| 2026-08-24 | mom_xlk | 1 | 1 | -29 | -30 |
| 2026-08-24 | mom_smh | 2 | 2 | -48 | -59 |
| 2026-08-24 | mom_tsla | 4 | 4 | 62 | 60 |
| 2026-08-25 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-08-25 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-08-25 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-08-25 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-08-25 | mom_tsla | 1 | 1 | -62 | -63 |
| 2026-08-26 | mom_shares | 1 | 1 | -24 | -24 |
| 2026-08-26 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-08-26 | mom_xlk | 2 | 2 | -103 | -108 |
| 2026-08-26 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-08-26 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-08-27 | mom_shares | 1 | 1 | -12 | -13 |
| 2026-08-27 | mom_qqq | 1 | 1 | 67 | 64 |
| 2026-08-27 | mom_xlk | 3 | 3 | 17 | 14 |
| 2026-08-27 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-08-27 | mom_tsla | 2 | 2 | 34 | 33 |
| 2026-08-28 | mom_shares | 3 | 3 | -71 | -72 |
| 2026-08-28 | mom_qqq | 2 | 2 | -165 | -1,152 |
| 2026-08-28 | mom_xlk | 1 | 1 | 89 | 88 |
| 2026-08-28 | mom_smh | 1 | 1 | 71 | 70 |
| 2026-08-28 | mom_tsla | 1 | 1 | 3 | 2 |
| 2026-08-31 | mom_shares | 5 | 5 | -35 | -31 |
| 2026-08-31 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-08-31 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-08-31 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-08-31 | mom_tsla | 1 | 1 | 275 | 275 |
| 2026-09-01 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-09-01 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-09-01 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-09-01 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-09-01 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-09-02 | mom_shares | 3 | 3 | -27 | -28 |
| 2026-09-02 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-09-02 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-09-02 | mom_smh | 2 | 2 | -24 | -25 |
| 2026-09-02 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-09-03 | mom_shares | 2 | 2 | -14 | -14 |
| 2026-09-03 | mom_qqq | 3 | 3 | 340 | 503 |
| 2026-09-03 | mom_xlk | 2 | 1 | -37 | 23 |
| 2026-09-03 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-09-03 | mom_tsla | 1 | 1 | -27 | -27 |
| 2026-09-04 | mom_shares | 4 | 4 | -64 | -65 |
| 2026-09-04 | mom_qqq | 1 | 1 | -503 | -506 |
| 2026-09-04 | mom_xlk | 1 | 1 | -86 | -87 |
| 2026-09-04 | mom_smh | 2 | 2 | -79 | -92 |
| 2026-09-04 | mom_tsla | 1 | 1 | -26 | -26 |
| 2026-09-08 | mom_shares | 4 | 4 | 1 | -0 |
| 2026-09-08 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-09-08 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-09-08 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-09-08 | mom_tsla | 2 | 2 | 39 | 39 |
| 2026-09-09 | mom_shares | 2 | 2 | -39 | -42 |
| 2026-09-09 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-09-09 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-09-09 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-09-09 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-09-10 | mom_shares | 1 | 1 | -32 | -32 |
| 2026-09-10 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-09-10 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-09-10 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-09-10 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-09-11 | mom_shares | 1 | 1 | -30 | -31 |
| 2026-09-11 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-09-11 | mom_xlk | 2 | 1 | -117 | -34 |
| 2026-09-11 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-09-11 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-09-14 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-09-14 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-09-14 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-09-14 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-09-14 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-09-15 | mom_shares | 4 | 5 | -16 | -33 |
| 2026-09-15 | mom_qqq | 1 | 1 | 749 | 746 |
| 2026-09-15 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-09-15 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-09-15 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-09-16 | mom_shares | 1 | 1 | -5 | -5 |
| 2026-09-16 | mom_qqq | 3 | 3 | -1,295 | -1,305 |
| 2026-09-16 | mom_xlk | 2 | 2 | -60 | -44 |
| 2026-09-16 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-09-16 | mom_tsla | 1 | 1 | -10 | -10 |
| 2026-09-17 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-09-17 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-09-17 | mom_xlk | 2 | 2 | -4 | -6 |
| 2026-09-17 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-09-17 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-09-18 | mom_shares | 2 | 2 | -16 | -17 |
| 2026-09-18 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-09-18 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-09-18 | mom_smh | 1 | 1 | -13 | -13 |
| 2026-09-18 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-09-21 | mom_shares | 1 | 1 | 156 | 156 |
| 2026-09-21 | mom_qqq | 1 | 1 | 2,968 | 2,965 |
| 2026-09-21 | mom_xlk | 1 | 1 | 203 | 202 |
| 2026-09-21 | mom_smh | 1 | 1 | 246 | 246 |
| 2026-09-21 | mom_tsla | 1 | 2 | -39 | -71 |
| 2026-09-22 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-09-22 | mom_qqq | 2 | 2 | 604 | 598 |
| 2026-09-22 | mom_xlk | 1 | 1 | 23 | 23 |
| 2026-09-22 | mom_smh | 2 | 2 | 116 | 127 |
| 2026-09-22 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-09-23 | mom_shares | 2 | 2 | 60 | 60 |
| 2026-09-23 | mom_qqq | 3 | 4 | 197 | 179 |
| 2026-09-23 | mom_xlk | 3 | 3 | 21 | 18 |
| 2026-09-23 | mom_smh | 3 | 2 | -169 | -28 |
| 2026-09-23 | mom_tsla | 1 | 1 | -54 | -54 |
| 2026-09-24 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-09-24 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-09-24 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-09-24 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-09-24 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-09-25 | mom_shares | 2 | 2 | -44 | -44 |
| 2026-09-25 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-09-25 | mom_xlk | 4 | 4 | -148 | -153 |
| 2026-09-25 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-09-25 | mom_tsla | 5 | 5 | -122 | -124 |
| 2026-09-28 | mom_shares | 1 | 1 | -60 | -61 |
| 2026-09-28 | mom_qqq | 1 | 1 | 194 | 253 |
| 2026-09-28 | mom_xlk | 1 | 1 | -5 | -2 |
| 2026-09-28 | mom_smh | 1 | 1 | 3 | 3 |
| 2026-09-28 | mom_tsla | 2 | 2 | 158 | 176 |
| 2026-09-29 | mom_shares | 1 | 1 | -35 | -35 |
| 2026-09-29 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-09-29 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-09-29 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-09-29 | mom_tsla | 4 | 4 | -136 | -131 |
| 2026-09-30 | mom_shares | 2 | 2 | -15 | -15 |
| 2026-09-30 | mom_qqq | 2 | 2 | -137 | -418 |
| 2026-09-30 | mom_xlk | 4 | 5 | -114 | -143 |
| 2026-09-30 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-09-30 | mom_tsla | 2 | 2 | -84 | -85 |
| 2026-10-01 | mom_shares | 1 | 1 | -4 | -5 |
| 2026-10-01 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-10-01 | mom_xlk | 1 | 1 | -29 | -30 |
| 2026-10-01 | mom_smh | 1 | 1 | 21 | 21 |
| 2026-10-01 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-10-02 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-10-02 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-10-02 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-10-02 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-10-02 | mom_tsla | 4 | 4 | -98 | -99 |
| 2026-10-05 | mom_shares | 1 | 1 | 40 | 40 |
| 2026-10-05 | mom_qqq | 2 | 2 | 360 | 354 |
| 2026-10-05 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-10-05 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-10-05 | mom_tsla | 1 | 1 | 102 | 102 |
| 2026-10-06 | mom_shares | 2 | 2 | -17 | -18 |
| 2026-10-06 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-10-06 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-10-06 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-10-06 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-10-07 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-10-07 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-10-07 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-10-07 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-10-07 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-10-08 | mom_shares | 1 | 1 | -56 | -57 |
| 2026-10-08 | mom_qqq | 1 | 1 | 464 | 461 |
| 2026-10-08 | mom_xlk | 1 | 1 | 51 | 50 |
| 2026-10-08 | mom_smh | 1 | 1 | 66 | 66 |
| 2026-10-08 | mom_tsla | 1 | 1 | -60 | -61 |
| 2026-10-09 | mom_shares | 1 | 1 | -13 | -13 |
| 2026-10-09 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-10-09 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-10-09 | mom_smh | 1 | 1 | -12 | -13 |
| 2026-10-09 | mom_tsla | 1 | 1 | -66 | -5 |
| 2026-10-12 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-10-12 | mom_qqq | 2 | 2 | -198 | -204 |
| 2026-10-12 | mom_xlk | 1 | 1 | 82 | 81 |
| 2026-10-12 | mom_smh | 3 | 3 | -45 | -53 |
| 2026-10-12 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-10-13 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-10-13 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-10-13 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-10-13 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-10-13 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-10-14 | mom_shares | 1 | 1 | 104 | 104 |
| 2026-10-14 | mom_qqq | 2 | 2 | 1,627 | 1,621 |
| 2026-10-14 | mom_xlk | 1 | 1 | 197 | 196 |
| 2026-10-14 | mom_smh | 1 | 1 | 193 | 193 |
| 2026-10-14 | mom_tsla | 3 | 3 | -176 | -191 |
| 2026-10-15 | mom_shares | 1 | 1 | -3 | -3 |
| 2026-10-15 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-10-15 | mom_xlk | 1 | 1 | -76 | -77 |
| 2026-10-15 | mom_smh | 1 | 1 | -66 | -67 |
| 2026-10-15 | mom_tsla | 1 | 1 | -74 | -50 |
| 2026-10-16 | mom_shares | 1 | 1 | 141 | 141 |
| 2026-10-16 | mom_qqq | 2 | 2 | 3,347 | 3,342 |
| 2026-10-16 | mom_xlk | 2 | 3 | 296 | 241 |
| 2026-10-16 | mom_smh | 2 | 2 | 147 | 146 |
| 2026-10-16 | mom_tsla | 1 | 1 | 135 | 135 |
| 2026-10-19 | mom_shares | 1 | 1 | -12 | -12 |
| 2026-10-19 | mom_qqq | 1 | 1 | -741 | -744 |
| 2026-10-19 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-10-19 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-10-19 | mom_tsla | 2 | 1 | -20 | 233 |
| 2026-10-20 | mom_shares | 5 | 5 | -36 | -37 |
| 2026-10-20 | mom_qqq | 1 | 1 | -1,032 | -1,035 |
| 2026-10-20 | mom_xlk | 1 | 1 | -116 | -117 |
| 2026-10-20 | mom_smh | 1 | 1 | -109 | -109 |
| 2026-10-20 | mom_tsla | 1 | 1 | -18 | -18 |
| 2026-10-21 | mom_shares | 1 | 1 | -55 | -55 |
| 2026-10-21 | mom_qqq | 2 | 2 | -484 | -490 |
| 2026-10-21 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-10-21 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-10-21 | mom_tsla | 2 | 2 | -112 | -112 |
| 2026-10-22 | mom_shares | 3 | 3 | -44 | -45 |
| 2026-10-22 | mom_qqq | 2 | 2 | 628 | 622 |
| 2026-10-22 | mom_xlk | 2 | 2 | 69 | 64 |
| 2026-10-22 | mom_smh | 1 | 1 | 144 | 255 |
| 2026-10-22 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-10-23 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-10-23 | mom_qqq | 2 | 2 | -926 | -932 |
| 2026-10-23 | mom_xlk | 1 | 1 | -59 | -60 |
| 2026-10-23 | mom_smh | 3 | 2 | -63 | -45 |
| 2026-10-23 | mom_tsla | 1 | 1 | -88 | -88 |
| 2026-10-26 | mom_shares | 5 | 4 | -54 | -35 |
| 2026-10-26 | mom_qqq | 1 | 1 | 788 | 785 |
| 2026-10-26 | mom_xlk | 1 | 1 | -12 | -13 |
| 2026-10-26 | mom_smh | 1 | 1 | 19 | 19 |
| 2026-10-26 | mom_tsla | 2 | 1 | -85 | -82 |
| 2026-10-27 | mom_shares | 1 | 1 | -32 | -33 |
| 2026-10-27 | mom_qqq | 2 | 2 | 673 | 667 |
| 2026-10-27 | mom_xlk | 2 | 2 | 8 | 6 |
| 2026-10-27 | mom_smh | 1 | 2 | 52 | 48 |
| 2026-10-27 | mom_tsla | 1 | 1 | 45 | 45 |
| 2026-10-28 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-10-28 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-10-28 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-10-28 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-10-28 | mom_tsla | 3 | 2 | -30 | -26 |
| 2026-10-29 | mom_shares | 0 | 0 | 0 | 0 |
| 2026-10-29 | mom_qqq | 0 | 0 | 0 | 0 |
| 2026-10-29 | mom_xlk | 0 | 0 | 0 | 0 |
| 2026-10-29 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-10-29 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-10-30 | mom_shares | 2 | 2 | 19 | 19 |
| 2026-10-30 | mom_qqq | 2 | 2 | 22 | -512 |
| 2026-10-30 | mom_xlk | 2 | 2 | -11 | -13 |
| 2026-10-30 | mom_smh | 2 | 2 | 4 | -3 |
| 2026-10-30 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-11-02 | mom_shares | 1 | 1 | 14 | 14 |
| 2026-11-02 | mom_qqq | 2 | 2 | -458 | -464 |
| 2026-11-02 | mom_xlk | 1 | 1 | 261 | 260 |
| 2026-11-02 | mom_smh | 2 | 2 | -29 | 10 |
| 2026-11-02 | mom_tsla | 2 | 2 | -57 | -57 |
| 2026-11-03 | mom_shares | 3 | 3 | -48 | -49 |
| 2026-11-03 | mom_qqq | 1 | 1 | -721 | -724 |
| 2026-11-03 | mom_xlk | 4 | 4 | -96 | -99 |
| 2026-11-03 | mom_smh | 0 | 0 | 0 | 0 |
| 2026-11-03 | mom_tsla | 2 | 2 | -28 | -28 |
| 2026-11-04 | mom_shares | 3 | 3 | -90 | -91 |
| 2026-11-04 | mom_qqq | 3 | 3 | -1,434 | -1,459 |
| 2026-11-04 | mom_xlk | 2 | 2 | -77 | -79 |
| 2026-11-04 | mom_smh | 3 | 3 | -142 | -143 |
| 2026-11-04 | mom_tsla | 0 | 0 | 0 | 0 |
| 2026-11-05 | mom_shares | 1 | 1 | 478 | 478 |
| 2026-11-05 | mom_qqq | 2 | 2 | 3,605 | 3,599 |
| 2026-11-05 | mom_xlk | 1 | 1 | 358 | 357 |
| 2026-11-05 | mom_smh | 3 | 3 | 232 | 220 |
| 2026-11-05 | mom_tsla | 2 | 2 | -136 | -137 |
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
