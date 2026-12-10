# Trade bot (paper only)

A bot that day-trades an Alpaca **paper** account by fixed rules, plus a research harness that hunts for
rules worth trading. No real money is at risk. Real money needs the owner's explicit go-ahead and a
separate review first.

## What it trades now

One signal: intraday momentum (Zarattini, Aziz, Barbon 2024). Every half hour from 10:00 to 15:30 ET the
bot compares the price with a "noise band" around the open and with the day's average price (VWAP). Above
both: long. Below both: short. Otherwise flat. Everything is closed by 15:55.

Between those decisions every seat is watched every minute (`watch.csv` logs price, VWAP, band and position
for each seat each minute). A seat sells the minute the price crosses back through VWAP against its position,
then waits for its next decision to buy again. Buys happen only at decisions. The minute exit acts from 10:00
to the last decision at 15:30, the window the studies tested.

The QQQ seat also reads its last 30 minute bars before each new entry (Studies 71, 81, 83): a new long needs
those bars to have closed in the upper half of their range on average (weighted by volume), a new short in the
lower half. On the bot's own data this beat the plain rule before and after May 2024 and at harsh costs, with
about 14% fewer orders. The other seats tested mixed, so they trade without it.

| Seat | What | Money | Why this size |
|---|---|---|---|
| `mom_qqq` | QQQ shares | $60,000 | The one ETF that passed every test: Sharpe 1.59 before May 2024, 1.32 since |
| `mom_tsla` | TSLA shares | $5,000 | New winner (Study 9): 1.61 before, 1.10 since. New winners start small |
| `mom_shares`, `mom_xlk`, `mom_smh` | SPY, XLK, SMH shares | $5,000 each | Did not clear the luck test. Kept small so their record continues |
| `mom_qqq_long_0dte` | Same-day QQQ call on a long signal, put on a short signal, decided hourly (10:00 to 15:00) | $10,000 bankroll, 8.75% per trade | Studies 7 and 28: about +14 cents per dollar risked on unseen data with hourly decisions. Still a test seat |

Shares seats are sized by recent volatility, up to 4 times their money (`SIZE_MULT` in `config.py`).
Sharpe is return per unit of risk. Above 1.0 is good, above 2.0 is rare.

## How a day runs

- GitHub Actions workflow `paper-trade.yml`, one run per trading day: `morning` job (10:00 to 12:30),
  `afternoon` job (13:00 to the 15:55 close-out), `safety` job (checks at 15:57 that nothing is left open),
  `tracking` job (compares paper with the backtest, `results/tracking.md`; counts from the test's first day, Dec 7,
  and sets every paper order beside the price that triggered it: "What the fills cost").
- GitHub's own scheduler is unreliable here, so a scheduled Claude task starts each day's run. By hand:
  `gh api -X POST repos/kylemohundro-del/Trade-Bot/actions/workflows/paper-trade.yml/dispatches -f ref=main`
- A run started before 8:30 ET, after the close, or on a holiday exits by itself.
- Research never runs while the bot trades: every research workflow refuses to start Monday to Friday
  between 7:55 and 16:10 New York time (`.github/market_guard.sh`), because it shares the bot's data limit.
- Logs are pushed after every decision: `logs/report.md` (scoreboard, counted from Dec 7), `logs/trades.csv`, `logs/decisions.csv`,
  `logs/errors.csv`, `logs/safety.csv`.

Safety nets: the bot closes any position it does not recognize; a retry loop and an independent job make
sure the account is flat at the close; a job that cannot reach the close hands the day to a fresh run or
closes everything; a 10% account drop halts trading (a breaker for malfunctions only); a stock
whose open looks like an unadjusted split is skipped that day. `python tests/test_bot.py` replays a
synthetic day through the real code, failures included, with no keys. It runs on every push.

## How strategies get in

1. Rules are written into the study's file before it runs. Nothing is tuned afterward.
2. History is cut in two. The **pick half** (before May 2024) is for choosing. The **unseen half** (since)
   is only for checking.
3. **Luck test.** With thousands of tries, the best one looks good by chance. Every trial ever run is on
   record in `results/trials.csv` (5,672 as of Dec 10, 2026), and a strategy must beat what the luckiest
   no-edge trial would show (`research_score.py`, deflated Sharpe above 0.95). Each trial is judged against
   the trials on record when it was scored; a new idea today has to beat a Sharpe near 1.28. Tweaks of a live
   seat are labelled variants: they are compared with that seat's baseline, not with the luck bar.
4. Then it must hold a Sharpe of 1.0 on the unseen half at realistic costs and stay above zero at harsh costs.
5. A winner gets a small paper seat first.

Results so far (`results/research_ledger.md` has every study, pass or fail):

| Study | Verdict |
|---|---|
| Momentum on 12 ETFs | QQQ passes. SPY, XLK, SMH positive but not beyond luck. The rest fail |
| Momentum on the 10 largest stocks | TSLA passes. NFLX close. List was picked with hindsight, so Study 10 retests the idea |
| Same-day options on the QQQ signal | Positive on both halves. Short history, so not yet beyond luck |
| Same-day options on the SPY signal | Fail |
| Last-30-minute momentum, opening-range breakout, crypto, volatility selling, cross-asset trend, overnight holds, 98 published rules | Fail |
| Dec 6 batches (Studies 61 to 223, about 4,500 trials) | One change went live: the QQQ pressure filter. It beat the plain rule on 44 of 60 funds before May 2024 and 46 since. Deciding more often than every 30 minutes lost on all 60 funds. 200 other strategies: nothing new beyond luck except a TSLA rule that is thin after costs |
| 20 options strategies on QQQ and SPY at real minute quotes (Studies 224-243): selling premium at four times of day, weekly put spreads, overnight and weekend sales, daytime straddles, gamma scalping, calendars, skew, Fed days | Fail: none clears the luck bar; 34 of 40 lose on the newer half. The best (SPY weekly put spread) earned 0.4 cents per dollar at risk |
| 10,000 random strategies against the QQQ seat (zoo 8) | The seat beat all 8,000 random versions before May 2024 and 99% since |
| QQQ seat at worse fills (zoo 7) | Since May 2024: 1.46 with perfect fills, 0.84 at 1 bp of extra cost per trade, gone near 1.8 bp with a one-minute delay |
| Trading the 15:55 price jump (Studies 244, 245): go with the first 3 seconds' move on four funds and five big stocks | Fail: all 44 trials lose on both halves, 1.4 to 5.3 bp a trade at real fills. The jump is over within 3 seconds |
| Catching small moves with resting orders (Studies 249 to 318, 412 trials): limit orders for the live rule, limit orders that catch a sudden move, a core position with trims and adds, the first half hour, other tickers a minute ahead, stop orders on minute breakouts, the clock | Fail: 0 of 412 pass. Limit orders make the live rule worse on every seat; 223 of the 302 new strategies lose on both halves. Selling part of a winner early earns less money |
| Order flow from QQQ's trade-by-trade tape since July 2020 (Studies 319 to 348, 176 trials): buys against sells as the live rule's entry filter, exit and size, on its own, and inside the minute | Fail: 0 of 176 pass. A flow filter beat the live rule before May 2024 on 2 of 58 versions; trading on flow alone never held up; reacting inside the minute changed nothing |
| Real-fill checks of rules on record (Studies 246 to 248, no new trials) | QQQ's orders cost what the backtest charges at the real bid and ask. The TSLA VWAP band lead does not survive real fills (1.30 since May 2024 becomes 0.43). The IBS tech-fund lead does (1.01 becomes 1.07) |

Goal math: +7% a week compounds to 33.7 times a year and needs a Sharpe near 2.65 at very high leverage.
The realistic target is beating the stock market. Each study reports how far its edge is from that.

## Paper test plan

- Restarted Monday Dec 7, 2026 (`TEST_START` in `config.py`): new seat sizes, hourly options decisions, and every
  seat watched every minute. The 40 trading days count from that day, to about Feb 3, 2027. Fixes for bugs
  only. No changes in response to paper results.
- Kyle's standing rule (Dec 6): "All seats, any seats, everything is looked at as frequently as possible."
  "Nothing stays on half hour decisions. Everything is minute. If there's an issue, it's with how we
  interpret the data, not with how frequently we view it."
- Dec 5, 2026: a full audit found two backtest bugs (stock splits were not adjusted in the signal data, and
  backtests exited at 16:00 while the bot exits at 15:55). After the fix and the luck test, seat sizes were
  set once from backtest evidence: QQQ up, SPY, XLK and SMH down, TSLA added small.
- Pending decision for the February review: Study 23 found hourly decisions beat half-hourly for QQQ (1.51 vs 1.32 since
  May 2024, mostly from lower costs). The live seat stays half-hourly until then.
- The minute VWAP exit tested better on QQQ, SPY, XLK and TSLA (Studies 51 and 55). It tested worse on SMH and on
  the options seat (Studies 55 and 57); those two run it anyway under the standing rule, and tracking scores
  every seat against a backtest of that exact rule.
- What 40 days can prove: the bot does what the backtest says. Pass per seat: daily correlation with the
  backtest of 0.8 or better, no more than 2 missed days, data differences on under 5% of decisions.
  A rehearsal on the last 250 real days (`results/rehearsal_250day.md`) already shows the live code doing
  that: 1,063 of 1,265 trades identical to the backtest, the rest shifted by the free data feed, no errors.
- What 40 days of this setup has looked like in the backtest, at the bot's real size
  (`results/outlook_40day.md`): the QQQ seat lost money in 1 stretch out of 5; a typical stretch made about
  $3,900, a bad one (1 in 10) lost about $2,000, the worst lost $6,100. With every seat and the options
  seat: typical +$9,200, bad -$4,900, worst -$19,100.
- What gets decided afterwards is already written down: `results/february_review.md`.
- The leads wait in a shadow test (`results/shadow.md`): 16 rules already on record, frozen on Dec 6, scored on
  every day from Dec 7 beside the live rule they would replace. No orders, no end date. Each rule was checked
  against its registered trial on ten years of real prices (21 of 21 match). It reads a lead only at day 40, 80,
  120 and 250, and only a difference bigger than luck counts. Honest limit: at the backtests' own pace the
  quickest lead needs about 3.7 years of fresh days to stand clear of luck, and half need more than ten. It
  catches a rule that breaks and keeps the record growing; it does not settle those questions.
- What 40 days cannot prove: that the edge is real. Forty days of results are mostly noise. The case for
  the edge rests on the backtest's unseen half plus however long paper trading continues.
- These strategies earn most of their profit on a handful of big trend days a year. Missing one costs a
  large share of the year, which is why the run must start every day.

## Before real money

1. The pattern day trader rule ended June 4, 2026. Margin accounts still need $2,000. Under that: a cash
   account, no shorting, and sale proceeds settle the next business day.
2. Start at half the paper size. Scale up only after 3 months of live results that track the backtest.
3. Stop and review if the live drawdown passes the backtest's worst drawdown.
4. Gains are short-term (taxed like income), and wash-sale rules apply. Keep the 1099-B and ask a CPA.

## Setup

1. Alpaca paper account and API keys. Databento key for option quotes (downloads are capped by
   `DATABENTO_BUDGET`).
2. GitHub > Settings > Secrets > Actions: `ALPACA_KEY`, `ALPACA_SECRET`, `DATABENTO_KEY`. Keys live only
   there. They are never printed, logged or committed.
3. Nobody trades by hand in the paper account. The bot closes positions it does not recognize.

## Files

| File | Job |
|---|---|
| `strategy.py`, `signals.py` | The signal, shared by the bot and every backtest |
| `bot.py`, `run_day.py`, `broker.py` | One decision; one trading day; orders |
| `config.py` | Seats and sizes |
| `backtest.py`, `backtest_options.py`, `sizing.py` | Shares backtest, options backtest on real quotes, bet sizing |
| `tracking.py`, `report.py` | Paper vs backtest; daily scoreboard |
| `rehearsal.py` | Replays recent real days through the live bot code with a fake broker; run before any bot change goes live |
| `shadow.py` | The shadow test: every lead scored on each new day beside the live rule, no orders (`results/shadow.md`) |
| `research_*.py` | Studies. `research_score.py` is the luck test and the trial registry |
| `results/` | Study output, `research_ledger.md`, `research_queue.md`, `trials.csv` |
| `CLAUDE.md` | Working rules for any Claude session in this repo |

## Known limits

- Free Alpaca data: live option quotes are approximate, so paper option fills are approximate. The tracking
  job re-prices each option trade from real quotes a day later.
- Free Alpaca data, shares: the newest 15 minutes of prices come from one exchange (IEX). In the 250-day
  rehearsal that moved 202 of 1,265 trades (99 a different exit minute, 103 an entry only one side took,
  often the same trade one decision earlier or later) and cost nothing: before trading costs
  the bot on the free feed made $6,582 more than the same bot with real-time full-market data ($99 a month),
  a gap that luck alone explains ($7,016 either way).
- Option history starts November 2022, so option results rest on about four years.
- QQQ's edge is thin per trade: it is gone if fills run about 2.4 hundredths of a percent worse than the
  backtest on every buy and sell. `results/tracking.md` measures that every day: the table "What the fills cost".
- A backtest that passes every test can still stop working. SPY's did.
- Fill timing matters (Study 45): filling one minute after each decision cuts QQQ's Sharpe since May 2024 from 1.32
  to 0.96. The bot's order leaves about 22 seconds after the bar (Alpaca's order records, in the tracking report).
  On a year of trade-by-trade prices that cost nothing measurable, and sending at 5 seconds would not have helped
  (`results/tick_delay.md`, Dec 7).
- The 15:55 close-out lands just after a price jump the backtest does not see: at 15:55:00 Nasdaq stops taking
  market-on-close orders and starts publishing its closing imbalance. On every close-out from October 2018 to December
  2025, priced from trade-by-trade data, QQQ still gets the backtest's price. TSLA gets 2.6 bp less a close-out, and 4 to
  12 bp less since 2024, about a third of its backtested profit in those years. SMH gets 1.35 bp more
  (`results/closeout_check.md`, February review row 10).
- At the real bid and ask over 250 past days (`results/quote_cost.md`, Dec 8), QQQ, SPY, XLK and SMH orders cost what the backtest
  charges, within luck. TSLA's cost 1.58 bp more (±0.95): about $143 per 40 days on its $5,000 seat, against $152 of backtested
  profit in those days, nearly all of it at the 15:55 close-out.
- For a small real-money account, the QQQ signal through TQQQ / SQQQ with hourly decisions held up best at high
  costs (Study 47: 1.31 since May 2024, 1.00 with 3 bp per side).
