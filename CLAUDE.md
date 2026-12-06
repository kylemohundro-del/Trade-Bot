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

## How it runs

- Market data and keys are reachable only from GitHub Actions. Run studies and checks there
  (`workflow_dispatch`), not in the session's own shell.
- `paper-trade.yml` runs one trading day: jobs `morning` (10:00 to 12:30 ET), `afternoon` (13:00 to the
  15:55 close-out), `safety` (independent check at 15:57 that the account is flat) and `tracking`
  (paper vs backtest for every day so far, written to `results/tracking.md`).
- GitHub's own cron is unreliable here (events arrive hours late or never). Start a day with:
  `gh api -X POST repos/kylemohundro-del/Trade-Bot/actions/workflows/paper-trade.yml/dispatches -f ref=main`
  The run exits by itself on a non-trading day, before 9:00 ET, or after the close. A second run started
  the same day waits in line and exits. Check for a run first:
  `gh api "repos/kylemohundro-del/Trade-Bot/actions/workflows/paper-trade.yml/runs?per_page=5"`
- Live logs: `logs/` (`decisions.csv`, `trades.csv`, `errors.csv`, `safety.csv`, `skips.csv`,
  `reconcile.csv`, `data_audit.csv`, `equity.csv`, `report.md`, `state.json`).
  Study output: `results/`.
- Settings: `config.py` (seats, sizes). Signal: `strategy.py` + `signals.py` (shared by bot and backtests).

## Before pushing code

- `python tests/test_bot.py` must pass. It replays a synthetic day through the real `run_day.py` and
  `bot.py` with a fake clock and broker (no keys needed), including failure scenarios.
- Research scripts have an offline mode (`--offline` or `--csv`) that writes to `/tmp`, never `results/`.
  Run it before launching a study on GitHub.
- Commit as `Kyle Mohundro <kylemohundro-del@users.noreply.github.com>` and end commit messages with the
  session's attribution lines.

## Research protocol

- **Pre-register.** Write the rules into the study's file before running it. Every variant tried counts
  as a trial in `results/research_ledger.md`, pass or fail.
- **Pick half** is data before 2024-05-01. **Unseen half** is after. Choices are made on the pick half only.
- **Luck bar.** With hundreds of trials, the best one looks good by chance. A variant survives only if
  its pick-half deflated Sharpe ratio is above 0.95 given all trials so far (`research_zoo.py` has the
  code), and then holds a Sharpe of at least 1.0 on the unseen half at realistic costs and above 0 at
  harsh costs.
- **Data pitfalls already hit once.** Use split-adjusted prices for signals (`data.load_history`), raw
  prices for option strikes. Charge costs on shares actually traded. Backtests exit at 15:55, when the
  bot closes. A signal may only use prices up to its decision minute. Never fill at a stale quote.
- **Winners start small.** A strategy that clears both bars gets a small paper "probe" seat first.
- The queue of studies is `results/research_queue.md`. One study at a time, then update the queue and
  the ledger.

## Reporting to the owner

Lead with the result. Three to six short lines, plain words, real numbers, no jargon without a
few-word explanation, no em dashes. Say what broke and what was fixed. Do not recap unchanged things.
