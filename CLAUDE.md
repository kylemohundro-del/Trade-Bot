# Trade bot: notes for any Claude session working in this repo

A paper-trading bot (Alpaca PAPER account) plus a research harness that looks for strategies worth
trading. The repo is public. The owner is not a programmer: he reads short plain-language reports.

## Hard rules

1. **Paper only.** `broker.PAPER = True` stays. Real money needs the owner's explicit go-ahead in chat
   and a separate review first.
2. **Secrets** (ALPACA_KEY, ALPACA_SECRET, DATABENTO_KEY) live only in GitHub Actions secrets. Never
   print, log, commit or ask for them. Never print the account number.
3. **Nobody trades by hand** in the paper account. The bot closes positions it does not recognize.
4. **Money.** Databento downloads are capped by `DATABENTO_BUDGET`. Anything else that costs money
   (data plans, services) needs the owner's OK first.
5. **No rule changes to fit recent results.** A change to what the bot trades goes through a study
   (see Research protocol). Fixing a bug or making the bot match its backtest is not a rule change.
6. **Market hours belong to the bot.** Monday to Friday, 7:55 to 16:10 New York time:
   - No research runs. They share the bot's Alpaca data limit (200 requests a minute) and GitHub's limit of
     20 jobs at once; the bot's afternoon and safety jobs need a free machine at 12:30. A first step in every
     research workflow (`.github/market_guard.sh`) refuses to start in that window. Write and offline-test
     studies any time; launch them after 4:10 PM.
   - No pushes that change live code (`bot.py`, `run_day.py`, `broker.py`, `config.py`, `strategy.py`,
     `signals.py`, `data.py`, `options_util.py`, `report.py`, `paper-trade.yml`). The afternoon job checks out
     `main` at 12:30 and would run the new code mid-day. An urgent fix during the day needs Kyle's OK in chat.
7. **Seat sizes are not changed by the luck bar moving.** `research_score.py` judges each trial against the
   trials on record when it was scored (`trials_at`). On Dec 6 one day of batches (468 to 5,000 trials) had
   turned the old scorer's verdict on the live QQQ rule itself to "luck-level"; that was the scorer's flaw.

## Kyle's standing rule (Dec 6, 2026)

"All seats, any seats, everything is looked at as frequently as possible." "Nothing stays on half hour
decisions. Everything is minute. If there's an issue, it's with how we interpret the data, not with how
frequently we view it." So every seat is watched every minute (`bot.watch()`, called by `run_day.py`
between decisions). Research on how to read minute data is the priority (see the queue).
What the research has answered so far: watching every minute pays for exits on QQQ and for the pressure
reading; DECIDING more often than every 30 minutes loses (Study 219: every 5 minutes beat every 30 on 0 of
60 funds, 1 of 60 with the pressure filter; 19 minute-entry rules have failed on QQQ). Resting orders do not rescue
small moves either, and neither does order flow read from the trade tape (Studies 249 to 348, Dec 8 to 10, the 100 studies Kyle asked
for on catching small moves: 588 trials, 0 pass).

The paper test restarted Monday Dec 7, 2026 (`config.TEST_START`): new seat sizes, hourly options decisions,
every seat watched every minute, VWAP-cross exit (`"exit_watch": "vwap"`) on every seat. The 40 trading days
count from that day. The QQQ seat also has the buying-pressure entry filter (`"entry_filter": "pressure"`,
`strategy.close_location`, Studies 71/81/83). Buys still happen only at decisions. The minute exit acts up to the last decision
(15:30), the window Studies 51/55/57 tested; `tracking.py` replays exactly that (`signals.day_targets` rule B
for shares, `research_optexits.simulate_day` rule G for options) from `TEST_START`.

## How it runs

- Market data and keys are reachable only from GitHub Actions. Run studies and checks there
  (`workflow_dispatch`), not in the session's own shell.
- `paper-trade.yml` runs one trading day: jobs `morning` (10:00 to 12:30 ET), `afternoon` (13:00 to the
  15:55 close-out), `safety` (independent check at 15:57 that the account is flat) and `tracking`
  (paper vs backtest for every day so far, written to `results/tracking.md`).
- GitHub's own cron is unreliable here (events arrive hours late or never). Start a day with:
  `gh api -X POST repos/kylemohundro-del/Trade-Bot/actions/workflows/paper-trade.yml/dispatches -f ref=main`
  The run exits by itself on a non-trading day, before 8:30 ET, or after the close. A second run started
  the same day waits in line and exits. Check for a run first:
  `gh api "repos/kylemohundro-del/Trade-Bot/actions/workflows/paper-trade.yml/runs?per_page=5"`
  A scheduled Claude task ("Paper bot morning start", weekdays 8:43 and 9:43 AM ET, a fresh session each
  time) does this every trading day. Do not create or re-arm per-day start reminders.
- **Shadow test** (`shadow.py`, scoreboard in `results/shadow.md`; Kyle asked for it on Dec 6 and wants it to run
  for a long time, so it has no end date). Every lead from the February review, frozen on Dec 6, scored on each
  trading day from Dec 7 beside the Dec 7 live rule of its seat, at fixed sizes. It reads prices after the close:
  no orders, none of the bot's code, the paper test untouched. It is the second job of `tracking.yml`, which the
  4:25 PM review starts (backups: a weekday cron at 4:40 PM and the Saturday run; a missed day is filled in by
  the next run, because every run rescores all days from Dec 7).
  - Frozen: the 16 rules, the controls, sizes, costs, risk scales and the reading rule (`tests/test_shadow.py`
    pins the fingerprint). Every line is a trial already on record, so it adds NO trials. Do not add, edit or
    delete a line: a new rule goes through the research protocol; a line that is adopted or dropped gets
    `"until": "YYYY-MM-DD"` and a ledger row.
  - Readings happen only at day 40, 80, 120, 250 and every 250 after, and need 2.5 standard errors. Between
    readings the numbers are a tally, nothing more.
  - What it can do: catch a rule that has stopped working, and keep an honest record growing. What it cannot:
    settle the February questions. At the backtests' own pace the quickest lead needs about 3.7 years of fresh
    days and half need more than ten (`results/shadow_reference.md`). Those decisions rest on the ten-year
    tests and on the paper test's measured fill cost.
  - After a change to `shadow.py`, `signals.py` or `strategy.py`: `python tests/test_shadow.py`, then the
    `shadow-check` workflow (every rule over 2016 to Dec 4, 2026 against its registered trial: 21 of 21 must
    match; and a dry run against the one-year rehearsal).
- The scoreboard (`logs/report.md`) and `results/tracking.md` count the test from `config.TEST_START`; warm-up days and
  switched-off seats are listed apart. `tracking.md` has the paper test's measured fill cost ("What the fills cost"): every order
  beside the price the bot saw and the full-market close of that minute (where the backtest fills), by seat and by kind of order,
  with the seconds from the bar's close to the order from Alpaca's order records (read-only). On Dec 7 orders left about 22 seconds
  after the bar at decisions (34 for the second seat trading at the same decision) and 17 for minute exits.
- Live logs: `logs/` (`decisions.csv`, `watch.csv` (every seat, every minute), `trades.csv`, `errors.csv`, `safety.csv`, `skips.csv`,
  `reconcile.csv`, `data_audit.csv`, `equity.csv`, `report.md`, `state.json`).
  Study output: `results/`.
- The bot's data on the free plan: full-market (SIP) bars only once they are 15 minutes old, one exchange
  (IEX) for the newest 15 minutes, joined by `strategy.stitch`. The two feeds disagree: on 250 real days
  the bot's pressure reading sat on the other side of 0.5 from the full-market reading at 166 of 847 QQQ
  decisions, and 202 of 1,265 trades moved (99 a different exit minute, 103 an entry only one side took,
  often the same trade one decision earlier or later). Study 83 tested the filter on the bot's
  view, so `tracking.py` replays it with that view (`signals.add_bot_pressure`). The free feed cost nothing
  in that year: before costs the bot made $6,582 more than the same bot with real-time full-market data
  ($99 a month), inside what luck explains (`results/rehearsal_250day.md`). Ask Kyle before buying anything.
- Every Alpaca request has a timeout (`data.with_timeout`; the SDK sets none) and one watcher pass is cut off
  after 45 seconds (`run_day.watch_once`). `bot.log` never raises.
- Settings: `config.py` (seats, sizes). Signal: `strategy.py` + `signals.py` (shared by bot and backtests).
- Seat sizes follow the evidence: a strategy that passed both bars gets a full seat, anything else trades
  at $5k. Enabled shares seats add up to at most $80k (the tests check it). When a seat's capital changes,
  add a line to its `capital_log` so `tracking.py` scores each day at the size the bot really used.

## Before pushing code

- `python tests/test_bot.py` must pass. It replays a synthetic day through the real `run_day.py` and
  `bot.py` with a fake clock and broker (no keys needed), including failure scenarios.
- After any change to the bot, the signal code or the seats: run the `rehearsal` workflow
  (`gh api -X POST repos/kylemohundro-del/Trade-Bot/actions/workflows/rehearsal.yml/dispatches -f ref=main -f "inputs[days]=20"`).
  `rehearsal.py` replays recent real days through the live code with a fake broker, on the data the bot would
  really have had, and lists every trade that differs from the backtest in `results/rehearsal.md`. Zero errors,
  and every difference explained by the data feed, before the next open. The offline tests cannot catch feed
  problems: their IEX feed is a copy of the full-market feed.
- Research scripts have an offline mode (`--offline` or `--csv`) that writes to `/tmp`, never `results/`.
  Run it before launching a study on GitHub.
- Commit as `Kyle Mohundro <kylemohundro-del@users.noreply.github.com>` and end commit messages with the
  session's attribution lines.

## Research protocol

- **Pre-register.** Write the rules into the study's file before running it. Every variant tried counts
  as a trial in `results/research_ledger.md`, pass or fail.
- **Pick half** is data before 2024-05-01. **Unseen half** is after. Choices are made on the pick half only.
- **Luck bar.** With hundreds of trials, the best one looks good by chance. A variant survives only if
  its pick-half deflated Sharpe ratio is above 0.95 given all trials so far, and then holds a Sharpe of
  at least 1.0 on the unseen half at realistic costs and above 0 at harsh costs. `research_score.py` does
  the scoring and keeps the registry of every trial (`results/trials.csv`):
  `python research_score.py <study> <daily_returns.csv>` after each study, `--standings` for the table.
- **Harsh costs.** Shares: extra slippage on every buy and sell, +1 bp (0.01%) for an ETF, +3 bp for a
  single stock (`research_basket.py` prints both). A study may register its own in its file.
- **Data pitfalls already hit once.** Use split-adjusted prices for signals (`data.load_history`), raw
  prices for option strikes. Charge costs on shares actually traded. A single stock's spread is wider than an
  ETF's: judge stocks with slippage in basis points, not only cents per share. Backtests exit at 15:55,
  when the bot closes. A signal may only use prices up to its decision minute. Never fill at a stale quote.
  A daily-bar study that decides on the closing price and buys at that same price cannot be traded: re-price
  any daily lead on minute bars (decide and fill at 15:55) before believing it (the IBS lead fell from
  1.35 / 1.45 to 1.10 / 1.02). Dollar figures for the live setup use the bot's own size, min(4, 3 x 2% /
  volatility), never "1x returns times 3" (`research_checks.py --part outlook`).
- **Variants are not new strategies.** A trial that moves with a live seat's own backtest (correlation 0.7+)
  is labelled a variant of that seat (`copy_of` in `trials.csv`); it clears the luck bar by being a copy.
  Judge it against the seat's baseline in the study's own summary, on the pick half first, and check that
  the gain survives small changes to its settings and shows up on other funds.
- **Winners start small.** A strategy in its own right that clears both bars (a plain PASS in
  `python research_score.py --standings`) gets a small paper "probe" seat first ($5k), with Kyle's OK.
  Variants of live seats wait for the review in `results/february_review.md`.
- **Batches.** Several studies may run together when every rule in the batch is written into its file
  before any of them runs. Realism checks of an existing rule (late fills, extra costs, random-strategy
  nulls: Studies 45, 99, 100, zoo 7, zoo 8) add no trials. After 5,000 trials, more backtests on the same
  ten years mostly raise the bar; fresh paper data is worth more.
- SEC data (earnings dates, insider trades) cannot be downloaded from GitHub (HTTP 403). Kyle runs
  `~/Projects/trade-bot-sec/pull_sec.py` on his Mac; the output goes in `data_sec/` (Studies 134, 135, 137).
- Options (Studies 224-243, Dec 6): twenty option-pricing edges on QQQ and SPY at real minute quotes all fail
  (`results/opt20_summary.md`); the options seat earns from the QQQ signal, not from option prices. Options trade
  lists are scored with `--trades`; their Schwab-cost rows are the harsh test. Databento: about $1.40 per symbol-year
  of a full strike ladder.
- Order delay (`research_tickdelay.py`, Dec 7, trade-by-trade prices, 250 days, no trials): the roughly 20-second delay costs
  nothing measurable and sending at 5 seconds would not have helped (-$186 per 40 days, ±$558). Do not build faster orders on
  this evidence. The report can be rebuilt from `results/tick_delay_fills.csv` (`--rerender`).
- The 15:55 close-out (`research_closeout.py`, Dec 7, every close-out since 2016 on trade-by-trade prices, no trials): prices jump
  in the first second after 15:55:00, when Nasdaq stops taking market-on-close orders and starts publishing its closing imbalance
  (no jump before the cutoff moved there on Oct 29, 2018). The backtest fills just before the jump, the bot just after. Oct 2018
  to Dec 8, 2025: QQQ gets the backtest's price (-0.08 bp, ±0.45), SPY and XLK the same within luck, SMH 1.35 bp better (±0.74,
  confirmed), TSLA 2.61 bp worse (±1.07, confirmed) and 4 to 12 bp worse since 2024: about a third of TSLA's backtested profit
  in each of 2024, 2025 and 2026. All seats together: +$1 per 40 days. No rule change; February review, row 10.
- The 15:55 jump cannot be traded (Studies 244, 245, Dec 8; 44 trials, 5,084 on record): going with the first 3 seconds' move at
  15:55:05 on QQQ, SPY, XLK, SMH and on TSLA, AAPL, MSFT, NVDA, AMZN loses 1.4 to 5.3 bp a trade at real fills, on both halves, and
  makes zero at fills with no spread. The jump is over inside 3 seconds. Do not retry without a new reason.
- Real fill costs at the real bid and ask (Study 246, `results/quote_cost.md`, 250 days, no trials): QQQ's orders cost what the backtest
  charges (-0.25 bp left over, ±0.54), SPY, XLK and SMH the same within luck, and the TQQQ / SQQQ route costs less than its record
  charges (+0.02 bp, ±1.64, against 1.81). TSLA's orders cost 1.58 bp more than charged (±0.95): $143 per 40 days against $152 of
  backtested profit in those days, nearly all at the 15:55 close-out.
- Leads at real fills (Dec 8, no trials). The TSLA VWAP band rule does not hold (Study 247): since May 2024, 1.30 at the bar's close,
  0.99 with the 20-second delay alone, 0.43 at a real order; read its harsh row and the shadow test's harsh-cost column. The IBS
  tech-fund lead holds (Study 248): 1.10 / 1.07 / 0.94 with every order 3 seconds after 15:55:00. A minute-entry rule on a single
  stock needs a real-fill check (`research_bandfill.py` is the pattern) before it is believed.
- Small moves with resting orders (Studies 249 to 318, Dec 8, `research_small.py`, 412 trials, 5,496 on record, luck bar 1.29): limit
  orders for the live rule are worse on every seat (entries about -0.67 Sharpe, exits about -0.33: the best trades never come back to
  the limit, so market orders stay); wick-catching limits, stop orders on minute breakouts, clock straddles, cross-ticker leads and a
  fitted reader all lose; trims and reloads around the core earn less money (one QQQ trim lowers risk: February review row 3). The
  file's engine (limit, stop and trailing orders, 27-second market fills, measured spreads, half days by the calendar) is the one to
  reuse for minute-bar studies.
- Order flow from the trade tape (Studies 319 to 348, Dec 10, `research_flow.py`, 176 trials, 5,672 on record): `research_tape.py` read
  every QQQ trade since July 2020 into 5-second buckets of buys and sells (tick rule; big prints, sweeps, odd lots, retail-marked
  off-exchange prints, IEX alone), kept in the GitHub cache `tape-QQQ-`. As the live rule's entry filter flow beat the seat before May
  2024 on 2 of 58 versions, as an exit on 0 of 12; on its own 0 of 72 held 1.0; timing orders inside the minute changed nothing; going
  with a 15-second burst lost even 5 seconds late. The one lead (sweep flow over 30 minutes, 2.11 / 1.44 / 0.88 against the seat's
  2.06 / 1.11 / 0.48 at tape fills) fails at 15 and 60 minutes, is worth about $110 a month if real (t 0.6) and needs the $99 plan:
  February review row 8. The bot sees the full tape 15 minutes late; only IEX flow is free, and it did not help. Kyle's 100 are done.
- Half days: a volume test does not find them on QQQ or SPY (after-hours volume is too big). Use the calendar: July 3, December 24
  and the day after Thanksgiving, when they are trading days (`research_small.half_day`).
- Tick studies share `research_ticks.py` (`Tape`, `Prints`, `run_all`): full-market trades and quotes older than 15 minutes, free.
  Keep all tick runs together under about 170 requests a minute, newest days first, each with a stop time before 7:05 AM.
- The queue of studies is `results/research_queue.md`. Update the queue and the ledger after every study.

## Kyle's decisions (Dec 6, 2026)

- No real-time data plan ($99 a month): the free feed cost nothing in the 250-day rehearsal.
- No nightly research task. New studies run only when Kyle asks.
- The TSLA VWAP band probe seat waits for the February review.
- The repo stays public until real money goes in (private would cost about $70 a month in machine time).
- The shadow test runs with no end date (asked for by voice, Dec 6).

## Daily review (the 4:25 PM task), in this order

A standing scheduled task ("Daily paper-trading review (weekdays)", 4:25 PM New York time, a fresh session
each time) runs this. Do not create or re-arm per-day review reminders.


1. `git pull`. Start a same-day tracking run and wait for both of its jobs, `run` then `shadow` (full-market
   data is complete by 4:16 PM; started earlier, the shadow job leaves today out):
   `gh api -X POST repos/kylemohundro-del/Trade-Bot/actions/workflows/tracking.yml/dispatches -f ref=main`
2. Read `logs/report.md`, today's rows of `trades.csv`, `errors.csv`, `skips.csv`, `reconcile.csv`,
   `safety.csv`, `data_audit.csv`, `equity.csv`, then `results/tracking.md` (the tables, "What the fills cost" and
   today's orders), then the top and the "Checks" section of `results/shadow.md`.
3. Normal, not problems: `skips.csv` lines "pressure filter: no new long/short" (the QQQ filter working);
   trades with reason `vwap_exit` (the minute watcher); about 330 `watch.csv` rows per seat on a full day.
4. Problems: any `errors.csv` row (a few "watch pass took longer" rows a day are tolerable, more are not);
   a missed decision; a `reconcile.csv` or `safety.csv` row; fewer than 300 watch rows for a seat; a
   **differs** flag in tracking; a position open after 15:57; an order sent more than 60 seconds after its bar, or a
   "Fill-cost table failed" or "scoreboard could not be built" line. In `results/shadow.md`: a "through" date that is
   not today, "Problems this run" above 0, or past days whose numbers changed.
5. Report to Kyle in 3 to 5 lines: P&L by seat and total, what went wrong, what was fixed. The shadow test gets
   a line only on a reading day (40, 80, 120, 250) or when it has a problem: its daily tally is noise.
6. A bug fix: `python tests/test_bot.py`, then the rehearsal workflow, then push (after 4:10 PM).

Known small gaps, measured, not bugs: the morning and afternoon jobs change over at 12:30, so 1 to 3 minutes
go unwatched and an exit can land a few minutes after the backtest's; the options seat stops at 4 trades a
day while its replay allows 6; the free data feed moves about 1 shares trade in 6 (half of them the exit
minute, half an entry taken by one side only); on a half day (1 PM close; the next is Dec 24, 2026) the minute bars carry on
past 1 PM on after-hours trades, so the backtests, the tracking replay and the shadow test keep trading to 15:55 while the bot
is flat by 12:55: tracking can show backtest trades after 1 PM that the bot did not make (about 2 days a year).
`results/rehearsal.md` is overwritten by every rehearsal; the one-year run is kept in `rehearsal_250day.md`.

## Reporting to the owner

Lead with the result. Three to six short lines, plain words, real numbers, no jargon without a
few-word explanation, no em dashes. Say what broke and what was fixed. Do not recap unchanged things.
