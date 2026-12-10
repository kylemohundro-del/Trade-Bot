# February review

Written Dec 6, 2026, before the first paper day under the new rules, so nothing here can be tuned to what
the paper test shows. Held after 40 trading days from Dec 7 (about Feb 3, 2027). Nothing on this list
changes the bot before then.

Added since, each dated in its row: row 10 (Dec 7), the real-fill results of Studies 246 to 248 in rows 4 to 7 and 10 (Dec 8), one line from the small-moves studies in row 3 (Dec 8), and one from the order-flow studies in row 8 (Dec 10). All of it comes from past prices; none of it from the paper test's results.

**What 40 fresh days can and cannot do.** They show whether the bot matches its backtest
(`results/tracking.md`) and they can catch a rule that has stopped working outright. They cannot prove or
disprove a small edge: a real edge of QQQ's size still loses money in 1 of 5 forty-day stretches
(`results/outlook_40day.md`). So each decision below rests mainly on evidence already in the ledger. The
fresh data is a veto, not a vote.

| # | Question | For | Against | What the fresh data adds |
|---|---|---|---|---|
| 1 | Put the pressure filter on the SPY, XLK, SMH, TSLA seats? | Beats the plain rule on 44 of 60 funds before May 2024 and 46 since (Studies 215, 216). The 30-minute, 0.50 setting sits on a plateau (217) | On those four seats' own older halves it is flat or worse on SPY, SMH, TSLA (81, 83) | The first row of `results/shadow.md`: what the filter would have done on each seat, every day from Dec 7 |
| 2 | Skip the QQQ seat the day after a shock day (range over 1.5x or 2x normal)? | Better on QQQ on both halves (129, 188) | Across 60 funds it helped only before 2024 (215, 221) | Almost nothing: a handful of shock days in 40 (shadow rows 2 and 3 keep the count) |
| 3 | Should the minute watcher keep selling on a VWAP cross? | QQQ 1.68 / 1.39 with it, 1.59 / 1.32 without (51) | Without it 47 of 60 funds did better before May 2024 and 32 since (220); it lowered the options seat's profit (57). Other ways out tried on Dec 8 at real-order fills (Studies 254-258, 269-273; QQQ's rule is 1.53 / 1.17 / 0.54 at those fills): a resting limit in place of the market order on a VWAP cross is worse on every seat; selling half of QQQ by a resting limit 3 normal 30-minute moves above the entry has a higher Sharpe (1.64 / 1.30 / 0.55) and earns 3% to 8% less money. No case for a change | Shadow rows 4 and 5: each seat without the minute exit, on the same days |
| 4 | Move QQQ to hourly decisions with the filter and no minute exit? | The most cost-proof version: 1.01 at 1 bp of extra cost, 0.61 at 2 bp (zoo 7); the base for TQQQ / SQQQ with real money (47) | Slightly lower with perfect fills (1.41 vs 1.46 since May 2024) | Real fill costs from tracking decide this one. A first answer from past quotes (Dec 8, Study 246, `results/quote_cost.md`, 250 days): a real QQQ order at the real bid and ask cost 0.25 bp less than the backtest charges (±0.54), and the TQQQ / SQQQ route cost +0.02 bp (±1.64) where its record charges 1.81. The costs these tests assume held; the paper fills are the second opinion |
| 5 | Drop the $5k SPY and SMH seats; more for TSLA? | They break at 0.5 to 1 bp of extra cost (zoo 7) and add little (191) | Their paper record ends. Against more for TSLA (Dec 8, Study 246): at the real bid and ask over the last 250 days TSLA's orders cost 1.58 bp more than its backtest charges (±0.95), $143 per 40 days against $152 of backtested profit in those days, nearly all of it at the 15:55 close-out (row 10). SPY, XLK and SMH cost what their backtests charge within luck (-0.23 ±0.29, -0.37 ±0.62, +0.25 ±0.93 bp), so SMH's range still reaches its break point | Their tracking gap in bp |
| 6 | A $5k probe seat for the TSLA VWAP band rule (178, 187)? | Clears both bars; stable across band widths | Thin after 3 bp of costs; 0.68 correlated with the TSLA seat; TSLA was picked with hindsight; needs minute entries the bot does not have. It does not hold at real fills (Dec 8, Study 247, `results/band_fill_check.md`): since May 2024 the Sharpe is 1.30 at the bar's close, 0.99 with the bot's 20-second delay alone and 0.43 when the order pays the worst print of the next two seconds (0.72 with TSLA's measured bid-ask spread instead); $541 per 40 days becomes $178. Under the 1.0 bar on every reading, so on today's evidence it has not earned a probe seat | Its shadow row, from Dec 7: the rule scored on real prices with no bot code needed. The shadow fills at the bar's close, so for this rule read its harsh-cost column (3 bp a side, what a real order cost in Study 247), and leave the main column aside |
| 7 | A daily IBS seat on tech funds? | 1.10 / 1.02 / 0.88 on prices an order could get (audit); beat 98% of random-day versions. Holds at real fills (Dec 8, Study 248, `results/ibs_fill_check.md`): with every order 3 seconds after 15:55:00 on trade-by-trade prices, 1.10 / 1.07 / 0.94; at 27 seconds, 1.06 / 1.10 / 0.97. Since October 2018 a buy that late got a price 1.00 bp better than the backtest's (±0.75) | A quarter weaker than first reported; needs positions held overnight, which the bot's safety design (flat by 15:55) forbids today | Its shadow row, from Dec 7: the rule on minute bars, bought and sold at 15:55 |
| 8 | Buy real-time full-market data ($99 a month)? | The free feed moved 202 of 1,265 trades in the 250-day rehearsal | It cost nothing there: before costs the bot on the free feed made $6,582 more than the same bot with paid data, and luck explains $7,016 either way (`results/rehearsal_250day.md`). Paper trading does not need it. Nothing read from the full tape earns the fee either (Dec 10, Studies 319-348, 176 trials on QQQ's trade tape since July 2020, 0 pass). The one lead, sweep-order flow over 30 minutes as QQQ's entry filter, scored 2.11 / 1.44 / 0.88 against the seat's 2.06 / 1.11 / 0.48 at the same fills; it does not hold at 15 or 60 minutes, and over the whole sample it adds about 6% to the seat's profit (t 0.6): about $110 a month for $99 a month | The paid-data shadow row: the same comparison on every live day |
| 9 | Options seat to $20k? | The gate in `config.py`: 40 paper trades, profit factor 1.3, fills that match real quotes | Study 57: the minute exit lowers its profit | The gate itself |
| 10 | Does the 15:55 close-out get the backtest's price? (added Dec 7, after the first paper day, from the order-delay and close-out checks on past prices; no rule change) | QQQ, the seat that carries the account, does: -0.08 bp a close-out (±0.45) over 525 close-outs from Oct 29, 2018 to Dec 8, 2025. SPY and XLK the same within luck. SMH gets a better price than the backtest's, confirmed: 1.35 bp (±0.74), about 9% more profit than its backtest shows. All five seats together: +$1 per 40 days (`results/closeout_check.md`) | TSLA gets a worse price, confirmed at 4.9 standard errors: 2.61 bp a close-out (±1.07), 5% of its backtested profit over those seven years, and growing: 4.4 bp in 2024, 12.2 in 2025, 5.4 in 2026, which is 39%, 34% and 41% of the seat's backtested profit in those years. The cause checks out: before Nasdaq moved its market-on-close cutoff to 15:55 (Oct 29, 2018) there was no jump at 15:55:00 and no cost. Read TSLA's backtest with that haircut in rows 5 and 6. With the bid-ask spread added (Dec 8, Study 246, the last 250 days): a TSLA close-out cost 7.57 bp (±3.24, 82 close-outs), and all of TSLA's orders together cost $143 per 40 days more than the backtest charges (±$88), against $152 of backtested profit in those days. QQQ's close-outs cost -1.34 bp (±1.45): still the backtest's price | The "15:55 close-out" line of the fill-cost table in `results/tracking.md`: about 13 TSLA close-outs in 40 days, a check on the sign and no more. Closing TSLA at another minute would be a rule change and needs its own study (only if Kyle asks) |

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
