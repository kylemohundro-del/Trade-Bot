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
| 1 | Put the pressure filter on the SPY, XLK, SMH, TSLA seats? | Beats the plain rule on 44 of 60 funds before May 2024 and 46 since (Studies 215, 216). The 30-minute, 0.50 setting sits on a plateau (217) | On those four seats' own older halves it is flat or worse on SPY, SMH, TSLA (81, 83) | `decisions.csv` logs the reading for every symbol from Dec 7: add up the entries it would have skipped |
| 2 | Skip the QQQ seat the day after a shock day (range over 1.5x or 2x normal)? | Better on QQQ on both halves (129, 188) | Across 60 funds it helped only before 2024 (215, 221) | Almost nothing: a handful of shock days in 40 |
| 3 | Should the minute watcher keep selling on a VWAP cross? | QQQ 1.68 / 1.39 with it, 1.59 / 1.32 without (51) | Without it 47 of 60 funds did better before May 2024 and 32 since (220); it lowered the options seat's profit (57) | Each `vwap_exit` trade against holding to the next decision |
| 4 | Move QQQ to hourly decisions with the filter and no minute exit? | The most cost-proof version: 1.01 at 1 bp of extra cost, 0.61 at 2 bp (zoo 7); the base for TQQQ / SQQQ with real money (47) | Slightly lower with perfect fills (1.41 vs 1.46 since May 2024) | Real fill costs from tracking decide this one |
| 5 | Drop the $5k SPY and SMH seats; more for TSLA? | They break at 0.5 to 1 bp of extra cost (zoo 7) and add little (191) | Their paper record ends | Their tracking gap in bp |
| 6 | A $5k probe seat for the TSLA VWAP band rule (178, 187)? | Clears both bars; stable across band widths | Thin after 3 bp of costs; 0.68 correlated with the TSLA seat; TSLA was picked with hindsight; needs minute entries the bot does not have | Nothing until it is built |
| 7 | A daily IBS seat on tech funds? | 1.10 / 1.02 / 0.88 on prices an order could get (audit); beat 98% of random-day versions | A quarter weaker than first reported; needs positions held overnight, which the bot's safety design (flat by 15:55) forbids today | A fresh 40-day run of the rule on minute bars |
| 8 | Buy real-time full-market data ($99 a month)? | The free feed moved 202 of 1,265 trades in the 250-day rehearsal | It cost nothing there: before costs the bot on the free feed made $6,582 more than the same bot with paid data, and luck explains $7,016 either way (`results/rehearsal_250day.md`). Paper trading does not need it | `logs/data_audit.csv`: the same comparison on the 40 live days |
| 9 | Options seat to $20k? | The gate in `config.py`: 40 paper trades, profit factor 1.3, fills that match real quotes | Study 57: the minute exit lowers its profit | The gate itself |

Closed, not for review: deciding more often than every 30 minutes (219 and 19 failed minute-entry rules);
overnight holds (210); the daily effects on single stocks (218); adding to winners (67); option sizing by
option price (61); the published strategies in zoo 2.
