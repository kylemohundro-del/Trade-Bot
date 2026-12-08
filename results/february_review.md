# February review

Written Dec 6, 2026, before the first paper day under the new rules, so nothing here can be tuned to what
the paper test shows. Held after 40 trading days from Dec 7 (about Feb 3, 2027). Nothing on this list
changes the bot before then.

**What 40 fresh days can and cannot do.** They show whether the bot matches its backtest
(`results/tracking.md`) and they can catch a rule that has stopped working outright. They cannot prove or
disprove a small edge: a real edge of QQQ's size still loses money in 1 of 5 forty-day stretches
(`results/outlook_40day.md`). So each decision below rests mainly on evidence already in the ledger. The
fresh data is a veto, not a vote.

| # | Question | For | Against | What the fresh data adds |
|---|---|---|---|---|
| 1 | Put the pressure filter on the SPY, XLK, SMH, TSLA seats? | Beats the plain rule on 44 of 60 funds before May 2024 and 46 since (Studies 215, 216). The 30-minute, 0.50 setting sits on a plateau (217) | On those four seats' own older halves it is flat or worse on SPY, SMH, TSLA (81, 83) | The first row of `results/shadow.md`: what the filter would have done on each seat, every day from Dec 7 |
| 2 | Skip the QQQ seat the day after a shock day (range over 1.5x or 2x normal)? | Better on QQQ on both halves (129, 188) | Across 60 funds it helped only before 2024 (215, 221) | Almost nothing: a handful of shock days in 40 (shadow rows 2 and 3 keep the count) |
| 3 | Should the minute watcher keep selling on a VWAP cross? | QQQ 1.68 / 1.39 with it, 1.59 / 1.32 without (51) | Without it 47 of 60 funds did better before May 2024 and 32 since (220); it lowered the options seat's profit (57) | Shadow rows 4 and 5: each seat without the minute exit, on the same days |
| 4 | Move QQQ to hourly decisions with the filter and no minute exit? | The most cost-proof version: 1.01 at 1 bp of extra cost, 0.61 at 2 bp (zoo 7); the base for TQQQ / SQQQ with real money (47) | Slightly lower with perfect fills (1.41 vs 1.46 since May 2024) | Real fill costs from tracking decide this one |
| 5 | Drop the $5k SPY and SMH seats; more for TSLA? | They break at 0.5 to 1 bp of extra cost (zoo 7) and add little (191) | Their paper record ends | Their tracking gap in bp |
| 6 | A $5k probe seat for the TSLA VWAP band rule (178, 187)? | Clears both bars; stable across band widths | Thin after 3 bp of costs; 0.68 correlated with the TSLA seat; TSLA was picked with hindsight; needs minute entries the bot does not have | Its shadow row, from Dec 7: the rule scored on real prices with no bot code needed |
| 7 | A daily IBS seat on tech funds? | 1.10 / 1.02 / 0.88 on prices an order could get (audit); beat 98% of random-day versions | A quarter weaker than first reported; needs positions held overnight, which the bot's safety design (flat by 15:55) forbids today | Its shadow row, from Dec 7: the rule on minute bars, bought and sold at 15:55 |
| 8 | Buy real-time full-market data ($99 a month)? | The free feed moved 202 of 1,265 trades in the 250-day rehearsal | It cost nothing there: before costs the bot on the free feed made $6,582 more than the same bot with paid data, and luck explains $7,016 either way (`results/rehearsal_250day.md`). Paper trading does not need it | The paid-data shadow row: the same comparison on every live day |
| 9 | Options seat to $20k? | The gate in `config.py`: 40 paper trades, profit factor 1.3, fills that match real quotes | Study 57: the minute exit lowers its profit | The gate itself |
| 10 | Does the 15:55 close-out get the backtest's price? (added Dec 7, after the first paper day, from the order-delay and close-out checks on past prices; no rule change) | QQQ, the seat that carries the account, does: -0.08 bp a close-out (±0.45) over 525 close-outs from Oct 29, 2018 to Dec 8, 2025. SPY and XLK the same within luck. SMH gets a better price than the backtest's, confirmed: 1.35 bp (±0.74), about 9% more profit than its backtest shows. All five seats together: +$1 per 40 days (`results/closeout_check.md`) | TSLA gets a worse price, confirmed at 4.9 standard errors: 2.61 bp a close-out (±1.07), 5% of its backtested profit over those seven years, and growing: 4.4 bp in 2024, 12.2 in 2025, 5.4 in 2026, which is 39%, 34% and 41% of the seat's backtested profit in those years. The cause checks out: before Nasdaq moved its market-on-close cutoff to 15:55 (Oct 29, 2018) there was no jump at 15:55:00 and no cost. Read TSLA's backtest with that haircut in rows 5 and 6 | The "15:55 close-out" line of the fill-cost table in `results/tracking.md`: about 13 TSLA close-outs in 40 days, a check on the sign and no more. Closing TSLA at another minute would be a rule change and needs its own study (only if Kyle asks) |

## The shadow test (added Dec 6, before the first paper day)

Every lead above with a rule on record is scored each day from Dec 7 in `results/shadow.md`, beside the Dec 7
live rule of its seat: rows 1, 2, 3, 4, 6, 7 and 8, plus the TQQQ / SQQQ setup for real money. The rules,
sizes and the way a result is read were frozen in `shadow.py` on Dec 6. A lead is read at day 40, 80, 120 and
250; it counts as better or worse only when its difference from the live rule, at the same risk, is more
than 2.5 standard errors from zero.

What that means for this review: almost nothing will read as better or worse by February, and that is the
honest answer. From May 2024 to Dec 4, 2026, at the bot's size (`results/shadow_reference.md`):

| Lead | Worth per 40 days, at the same risk | Fresh days before it stands clear of luck |
|---|---|---|
| Pressure filter on the four small seats | +$134 | 943 (3.7 years) |
| QQQ shock skip, 2x | +$442 | 26,938 (107 years) |
| QQQ shock skip, 1.5x | +$1,068 | 5,569 (22 years) |
| Four small seats without the minute exit | -$113 | 3,965 (16 years) |
| QQQ on its old rule | -$389 | 9,464 (38 years) |
| QQQ hourly with the filter, no minute exit | +$87 | 512,243 (never, in practice) |
| TSLA VWAP band rule, $5k | +$542 | 929 (3.7 years) |
| IBS on four tech funds, $5k | +$152 | 1,528 (6.1 years) |
| QQQ hourly through TQQQ / SQQQ, $10k | +$458 | 957 (3.8 years) |

So in February each row is decided on the ten-year tests in the ledger (which already include 652 days the
rules were not chosen on) and on what 40 days measure well: the paper account's fill cost against the
backtest (`results/tracking.md`: the table "What the fills cost" sets every paper order beside the full-market close the backtest fills at, by seat and by kind of order), which decides rows 4 and 5 and adds to row 10. A shadow reading can only veto:
a lead that reads "worse, beyond luck" is dropped; a live rule whose leads all pull ahead of it gets a hard look.

Closed, not for review: deciding more often than every 30 minutes (219 and 19 failed minute-entry rules);
overnight holds (210); the daily effects on single stocks (218); adding to winners (67); option sizing by
option price (61); the published strategies in zoo 2.
