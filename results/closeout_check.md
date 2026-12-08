# Does the 15:55 close-out get the backtest's price? Ten years of trade-by-trade prices

Every 15:55 close-out of the rule each seat went live with on Dec 7, 2016-01-04 to 2026-12-07, at the bot's size. A realism check: no new trials, nothing in the bot changed.

The backtest fills the close-out at the last trade before 15:55:00. The bot's order goes out a few seconds later. **Cost** is the price 3 seconds after 15:55:00 against the backtest's price: above zero means the bot's close-out is worse than the backtest assumes, below zero better. 1 bp is 0.01% of the money in the order. ± is two standard errors.

## The answer

Test period: 2018-10-29 (the day Nasdaq moved its market-on-close cutoff to 15:55) to the day before 2025-12-09 (1,787 trading days). These are days the first look did not use. Rule written before the run: a seat is confirmed when its cost is more than 2.5 standard errors from zero on the same side as in the first look.

| Seat | Close-outs | Cost, bp a close-out | Standard errors from zero | First look, bp (one year, not evidence) | Reading | $ a close-out | $ per 40 days | Seat's backtested profit, $ per 40 days | Cost as a share of that profit |
|---|---|---|---|---|---|---|---|---|---|
| QQQ ($60,000) | 525 | -0.08 ± 0.45 | -0.4 | -1.50 ± 1.46 | not confirmed | -$0 | -$4 | +$5,008 | -0% |
| SPY ($5,000) | 516 | +0.20 ± 0.31 | +1.3 | -0.02 ± 1.00 | not confirmed | +$0 | +$5 | +$306 | +2% |
| XLK ($5,000) | 528 | -0.30 ± 0.48 | -1.2 | -2.09 ± 1.95 | not confirmed | -$0 | -$6 | +$265 | -2% |
| SMH ($5,000) | 502 | -1.35 ± 0.74 | -3.6 | -6.37 ± 2.96 | CONFIRMED better than the backtest's price | -$2 | -$23 | +$253 | -9% |
| TSLA ($5,000) | 529 | +2.61 ± 1.07 | +4.9 | +6.47 ± 3.26 | CONFIRMED worse than the backtest's price | +$2 | +$28 | +$540 | +5% |
| **All seats** | 2,600 | +0.23 ± 0.47 | +1.0 | | | +$0 | +$1 | +$6,372 | +0% |

"Seat's backtested profit" is the registered backtest at the bot's size over the same days, after its own trading costs. A cost share of +10% means the close-out takes a tenth of that profit; a negative share means the close-out adds to it.

## Longs and shorts, test period

Selling a long (an up day for the seat) and buying back a short (a down day), apart.

| Seat | Longs closed | Cost, bp | Shorts closed | Cost, bp |
|---|---|---|---|---|
| QQQ | 291 | +0.00 ± 0.46 | 234 | -0.20 ± 0.84 |
| SPY | 287 | +0.37 ± 0.32 | 229 | -0.01 ± 0.59 |
| XLK | 301 | -0.05 ± 0.50 | 227 | -0.63 ± 0.91 |
| SMH | 277 | -0.49 ± 0.75 | 225 | -2.40 ± 1.36 |
| TSLA | 275 | +1.68 ± 1.40 | 254 | +3.62 ± 1.62 |

## How long it lasts, test period

Cost in bp a close-out at each delay after 15:55:00.

| Seat | 1s | 3s | 5s | 10s | 30s | 60s |
|---|---|---|---|---|---|---|
| QQQ | -0.50 ± 0.37 | -0.08 ± 0.45 | +0.11 ± 0.48 | +0.54 ± 0.57 | +0.97 ± 0.73 | +1.30 ± 0.81 |
| SPY | -0.18 ± 0.24 | +0.20 ± 0.31 | +0.42 ± 0.35 | +0.66 ± 0.43 | +0.64 ± 0.62 | +0.76 ± 0.69 |
| XLK | -0.81 ± 0.41 | -0.30 ± 0.48 | -0.16 ± 0.53 | +0.15 ± 0.62 | +0.65 ± 0.75 | +0.86 ± 0.81 |
| SMH | -1.68 ± 0.63 | -1.35 ± 0.74 | -1.16 ± 0.80 | -0.82 ± 0.90 | -0.10 ± 1.01 | +0.53 ± 1.05 |
| TSLA | +1.77 ± 0.87 | +2.61 ± 1.07 | +2.77 ± 1.19 | +2.92 ± 1.30 | +3.15 ± 1.41 | +2.41 ± 1.72 |

## Year by year

Cost at 3 seconds, bp a close-out (close-outs in brackets). A year that holds two periods has a line for each.

| Year | QQQ | SPY | XLK | SMH | TSLA |
|---|---|---|---|---|---|
| 2016 | -0.0 (62) | -0.0 (72) | +0.1 (68) | -0.0 (60) | +0.1 (69) |
| 2017 | +0.2 (65) | +0.0 (67) | -0.0 (66) | +0.1 (63) | +0.0 (77) |
| 2018, before the cutoff moved | +0.3 (62) | +0.2 (68) | +0.5 (67) | +0.2 (65) | -0.3 (58) |
| 2018, test period | -0.4 (10) | +0.4 (14) | -0.0 (13) | -0.1 (12) | +2.1 (11) |
| 2019 | -0.6 (63) | -0.5 (68) | -0.6 (63) | -0.6 (58) | -0.5 (71) |
| 2020 | +1.1 (70) | +0.9 (65) | +1.1 (74) | +1.2 (72) | -1.4 (70) |
| 2021 | +0.4 (80) | +0.3 (79) | +0.6 (80) | +0.3 (79) | -0.1 (77) |
| 2022 | +0.7 (83) | +0.8 (80) | +1.0 (84) | +0.7 (85) | +2.4 (89) |
| 2023 | -0.5 (76) | -0.1 (75) | -0.5 (79) | -2.2 (68) | +2.3 (70) |
| 2024 | -1.0 (77) | -0.0 (68) | -2.1 (74) | -3.8 (70) | +4.4 (76) |
| 2025, test period | -0.9 (66) | -0.1 (67) | -2.2 (61) | -6.8 (58) | +12.2 (65) |
| 2025, first look | -1.3 (4) | +0.0 (5) | -2.6 (5) | -7.9 (4) | +17.6 (7) |
| 2026 | -1.7 (69) | -0.0 (70) | -2.0 (64) | -6.3 (59) | +5.4 (75) |

## Dollars by year

Added after the first run, with the result in hand: a description, outside the rule. For each calendar year: what the close-out cost per 40 days at the bot's size (at 3 seconds; below zero means it added money), over the seat's backtested profit per 40 days in that year, and the first as a share of the second.

| Year | QQQ | SPY | XLK | SMH | TSLA |
|---|---|---|---|---|---|
| 2016 | -$1 / +$349 (-0%) | -$0 / -$104 | +$2 / -$78 | +$0 / +$71 (+1%) | +$3 / -$463 |
| 2017 | +$54 / +$2,729 (+2%) | +$0 / -$55 | -$1 / -$76 | +$2 / +$120 (+2%) | -$0 / +$446 (-0%) |
| 2018 | +$41 / +$8,638 (+0%) | +$6 / +$560 (+1%) | +$11 / +$428 (+3%) | +$3 / +$116 (+2%) | -$1 / +$577 (-0%) |
| 2019 | -$130 / +$424 (-31%) | -$9 / -$30 | -$11 / -$218 | -$9 / -$146 | -$7 / +$391 (-2%) |
| 2020 | +$289 / +$4,225 (+7%) | +$19 / +$300 (+6%) | +$20 / +$227 (+9%) | +$18 / +$134 (+13%) | -$11 / +$433 (-3%) |
| 2021 | +$132 / +$5,293 (+2%) | +$8 / +$429 (+2%) | +$14 / +$368 (+4%) | +$9 / +$592 (+2%) | +$1 / +$720 (+0%) |
| 2022 | +$208 / +$7,917 (+3%) | +$20 / +$646 (+3%) | +$25 / +$478 (+5%) | +$11 / +$368 (+3%) | +$27 / +$1,034 (+3%) |
| 2023 | -$141 / +$5,966 (-2%) | -$1 / +$307 (-0%) | -$13 / +$290 (-5%) | -$40 / +$286 (-14%) | +$27 / +$516 (+5%) |
| 2024 | -$281 / +$4,286 (-7%) | -$1 / +$198 (-0%) | -$47 / +$327 (-15%) | -$68 / +$266 (-26%) | +$40 / +$103 (+39%) |
| 2025 | -$112 / +$4,050 (-3%) | +$2 / +$117 (+2%) | -$33 / +$149 (-22%) | -$90 / +$259 (-35%) | +$145 / +$429 (+34%) |
| 2026 | -$362 / +$4,149 (-9%) | +$0 / +$60 (+0%) | -$27 / +$205 (-13%) | -$65 / +$35 (-186%) | +$86 / +$209 (+41%) |

## The cause: before and after Nasdaq moved its cutoff to 15:55

If the jump comes from Nasdaq's 15:55 cutoff, the first second after 15:55:00 should hold a small share of that minute's move before 2018-10-29 and a large one after. With no jump, one second holds about an eighth of a minute's typical move. A cross-check, outside the rule.

| Seat | Period | Close-outs | Middle 1-second move, bp | Middle 60-second move, bp | First second as a share of the minute | Cost, bp |
|---|---|---|---|---|---|---|
| QQQ | before the cutoff moved | 189 | 0.4 | 1.9 | 21% | +0.16 ± 0.25 |
| QQQ | test period | 525 | 2.0 | 4.5 | 45% | -0.08 ± 0.45 |
| QQQ | first look | 73 | 3.3 | 4.6 | 72% | -1.63 ± 1.48 |
| SPY | before the cutoff moved | 207 | 0.4 | 1.8 | 21% | +0.07 ± 0.21 |
| SPY | test period | 516 | 1.3 | 3.8 | 35% | +0.20 ± 0.31 |
| SPY | first look | 75 | 1.7 | 3.1 | 56% | -0.02 ± 1.00 |
| XLK | before the cutoff moved | 201 | 0.0 | 2.2 | 0% | +0.20 ± 0.24 |
| XLK | test period | 528 | 2.4 | 5.2 | 46% | -0.30 ± 0.48 |
| XLK | first look | 69 | 3.2 | 4.6 | 69% | -2.09 ± 1.95 |
| SMH | before the cutoff moved | 188 | 0.0 | 1.9 | 0% | +0.11 ± 0.21 |
| SMH | test period | 502 | 2.9 | 5.9 | 49% | -1.35 ± 0.74 |
| SMH | first look | 63 | 6.7 | 8.6 | 78% | -6.37 ± 2.96 |
| TSLA | before the cutoff moved | 204 | 0.9 | 4.8 | 19% | -0.03 ± 0.37 |
| TSLA | test period | 529 | 3.5 | 9.8 | 36% | +2.61 ± 1.07 |
| TSLA | first look | 82 | 13.0 | 15.0 | 87% | +6.47 ± 3.26 |

## Checks

- The 15:55:00 price read from trades against the minute bar's close (after splits): median gap 0.00 bp, 0.4% of close-outs more than 5 bp apart.
- The 60-second move read from trades against the move to the next minute bar's close: correlation 0.997 over 3,951 close-outs, median gap 0.16 bp.
- The first-look year measured again here (full-market pressure reading for QQQ, so its close-outs can differ a little): QQQ -1.63 ± 1.48 (73), SPY -0.02 ± 1.00 (75), XLK -2.09 ± 1.95 (69), SMH -6.37 ± 2.96 (63), TSLA +6.47 ± 3.26 (82).
- Close-outs priced: 3,951 of 3,982. Median trades in a close-out's window: 1,715. Price feed: sip.
- Problems: 0
