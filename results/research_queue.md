# Research queue

One study at a time, back to back. Each study's rules are written into its file before it runs, every
variant is recorded as a trial (`python research_score.py <study> <daily_returns.csv>`, registry in
`trials.csv`), and the luck bar rises with the running total. Anything that clears both the luck bar and
the unseen half gets a $5k paper "probe" seat before it gets real size.

Trials on record: 189 (Studies 1 to 10). Study 13 adds 26.

**Status, Dec 6, 2026 (after the audit):** 5,000 trials on record. Nothing is queued. Studies 134, 135 and
137 wait for SEC data from Kyle's Mac (`~/Projects/trade-bot-sec/pull_sec.py`). A new idea now has to beat
a Sharpe near 1.28 on the older half, so more backtests on the same ten years mostly raise the bar. The
open questions and the evidence for each are in `february_review.md`; the 40-day paper test supplies the
fresh data. From Dec 7 every lead is also scored daily in the shadow test (`shadow.md`): registered rules
only, so no trials are added, and no study is needed to keep it running.

**Order delay, Dec 7 (no new trials):** the bot's order leaves about 22 seconds after the bar that triggered it (Alpaca's order records, `tracking.md`). On a year of trade-by-trade prices that delay cost nothing measurable, and sending at 5 seconds would not have helped (`tick_delay.md`). Faster orders are not worth building. The same check showed the 15:55 close-out lands just after a price jump the backtest does not see. Checked on every close-out since 2016 (`closeout_check.md`): QQQ still gets the backtest's price; TSLA gets 2.6 bp less a close-out (confirmed), 4 to 12 bp less since 2024; SMH gets 1.35 bp more (confirmed). February review, row 10. A study of closing TSLA at another minute is not queued: it runs only if Kyle asks.

**The 15:55 jump and three real-fill checks, Dec 8 (Studies 244 to 248; Kyle asked for five studies on Dec 7):** trading the jump fails. Going with the first 3 seconds' move after 15:55:00 loses 1.4 to 2.4 bp a trade on QQQ, SPY, XLK and SMH and 2.8 to 5.3 bp on TSLA, AAPL, MSFT, NVDA and AMZN at real fills, on both halves (44 trials, all luck-level; `jump_etf_summary.md`, `jump_stocks_summary.md`). At fills with no spread it makes zero: the jump is over inside 3 seconds. Three checks of rules on record, no new trials: at the real bid and ask QQQ's orders cost what the backtest charges (-0.25 bp left over, ±0.54) and the TQQQ / SQQQ route costs less than its record charges, while TSLA's orders cost 1.58 bp more (±0.95), $143 per 40 days against $152 of backtested profit in the same year, nearly all at the 15:55 close-out (`quote_cost.md`). The TSLA VWAP band lead does not hold at real fills: 1.30 since May 2024 at the bar's close, 0.43 at a real order (`band_fill_check.md`). The IBS tech-fund lead does hold: 1.10 / 1.07 / 0.94 with every order 3 seconds after 15:55:00 (`ibs_fill_check.md`). February review rows 4 to 7 and 10 carry the results. 5,084 trials on record. Nothing is queued. A minute-entry rule on a single stock now needs a real-fill check of this kind before it is believed.

**Small moves, Dec 8 (Studies 249 to 318; Kyle asked for 100 studies on catching small moves, with "if there's a big move to be had, it wouldn't be ideal to sell early"):** 70 studies, 412 trials, 0 pass (`research_small.py`, `small_*_summary.md`). New to the record: resting limit and stop orders with fills that go against the trade, trailing exits, other tickers a minute ahead. The live rule with limit orders is worse on every seat and every version (entries about -0.67 Sharpe, exits about -0.33): the best trades never come back to the limit. Catching wicks with resting orders loses on 53 of 60. Stop orders on minute breakouts lose on 51 of 60. Clock straddles and cross-ticker leads lose. A core position with trims and reloads earns less money on 26 of 30 versions; one version on QQQ (sell half 3 normal 30-minute moves up, once) has a higher Sharpe on all three counts and earns 3% to 8% less. Of the 302 strategies in their own right, 223 lose on both halves. 5,496 trials on record; the luck bar is 1.29. **Order flow from the tape, Dec 10 (Studies 319 to 348, the last 30 of the 100):** 176 trials, 0 pass (`research_flow.py`, `flow_summary.md`). `research_tape.py` read every QQQ trade from July 2020 to Dec 8, 2026 (1,618 days, 0 problems) into 5-second buckets of buys and sells. As an entry filter for the live QQQ rule, flow beat the seat before May 2024 on 2 of 58 versions; as an exit it was worse on all 12; on its own it lost on 38 of 72 in both halves and never held 1.0; timing the live rule's orders inside the minute changed nothing, and going with a 15-second burst lost at a 5-second and a 25-second delay. The one lead, sweep flow over 30 minutes as the entry filter (2.11 / 1.44 / 0.88 against 2.06 / 1.11 / 0.48), does not hold at 15 or 60 minutes, is worth about $110 a month if real (t 0.6) and needs the $99 a month real-time plan: February review row 8. All 100 studies: 588 trials, 0 pass. 5,672 trials on record. Nothing is queued. The tape's buckets stay in the GitHub cache `tape-QQQ-` for about a week after their last use. `research_small.py` holds an order-level engine (limit, stop, trailing, 27-second market fills, measured spreads, half days by the calendar) for any later minute-bar study.

**Options, Dec 6 (Studies 224 to 243):** twenty option-pricing strategies on QQQ and SPY at real minute quotes
(selling and buying premium at four times of day, weekly put spreads and condors, overnight and weekend
sales, daytime weekly straddles, implied-vs-realized switches, gamma scalping, a calendar, a skew trade, Fed
days): all 40 trials luck-level, 34 of 40 lose on the newer half. The options seat earns from the QQQ signal,
not from option prices. A new options study needs a reason these twenty do not cover. 5,040 trials on record.

**Batches of Dec 6 (Studies 61 to 83, then 84 to 133):** all twenty registered before any ran, so they run side by side.

**Priority (Kyle's standing rule, Dec 6, 2026):** every seat is watched every minute. The open problem is how
to read minute data, never how often to look. Minute-native rules for buying and selling come first in the queue.

| # | Study | Why it might work | Status |
|---|---|---|---|
| 9 | QQQ's intraday momentum (same rules) on QQQ's 10 biggest stocks: AAPL MSFT NVDA AMZN META GOOGL AVGO TSLA COST NFLX | QQQ's signal is our strongest; its biggest stocks drive it. Caveat: today's biggest stocks were picked with hindsight | done: TSLA passed (probe seat), NFLX close, the rest faded |
| 10 | Same momentum rule on heavily traded stocks, list rebuilt every January from the prior year only: the 10 and 5 most volatile of the 30 most traded, and the 10 most traded (`research_liquid.py`) | Study 9's winners were its most volatile names. If momentum lives where attention and speculation are highest, a rule can pick those names without hindsight. If it fails, TSLA was probably luck | done: FAIL, single-stock costs eat the edge; TSLA probably luck |
| 11 | The QQQ options seat with next-day (1DTE) options on the same signal | Slower time decay than same-day options. A variant of a winner, so it must clear the bar on its own | done: worse than same-day options |
| 12 | Hold momentum trades through the last five minutes (exit at the close instead of 15:55) on the 12 ETFs | Seen once in the Dec 5 audit: SMH's last five minutes were positive in both halves. Needs a closing-auction order type in the bot if it passes | done: no change (only QQQ beats luck either way) |
| 13 | Same intraday rules on liquid ETFs never tested: XLY XLV XLI XLP XLU XLB XLRE XLC SOXX IBB XBI KRE ARKK | More independent tries at the one signal that has worked. Run ahead of 11 and 12 because it needs no new code or paid data | done: FAIL; SOXX near miss (0.92 vs 0.95 bar) |
| 14 | Short-term reversal across the 50 largest US stocks (last week's losers, held a week) | Classic anomaly; costs are tiny on mega-caps. Rules written and tested offline (`research_reversal.py`, workflow `research-reversal.yml`) | done: FAIL, lost money in both halves |
| 15 | Intraday pairs: QQQ vs XLK and SMH, trade the spread back to normal | Different kind of edge (relative value), low correlation with momentum | done: FAIL, gaps widen instead of closing |
| 16 | Earnings-announcement drift on the 100 largest stocks | One of the most robust anomalies on record; needs a free earnings calendar first | replaced by Study 134 (dates from SEC filings; waiting on `pull_sec.py` run on Kyle's Mac) |
| 17 | Machine-learning model on QQQ intraday features, strict untouched holdout | Highest risk of fooling ourselves, so last | done as Study 136: FAIL (51% hit rate on unseen data) |
| 18 | Relative momentum: when two related ETFs drift apart during the day, bet the gap keeps widening (the opposite of Study 15) | Study 15 lost money on every pair in both halves, the mirror image of an edge. Caveat: chosen after seeing both halves, so it must also pass on data from 2026-12-06 on before any seat | done: FAIL |
| 19 | Intraday sector momentum: buy the 3 strongest sector funds since the open (or prior close), short the 3 weakest, hold to 15:55 (`research_sectors.py`) | Compares funds with each other, market neutral, so it should not move with the bot's signal | done: FAIL |
| 20 | The QQQ signal through TQQQ / SQQQ for a cash account (`research_tqqq.py`) | The real-money checklist's small-account route: same exposure with no margin and no shorting | done: usable; holds up better than QQQ shares at high costs |
| 21 | Filters on the QQQ strategy (volatility regime, 20-day trend) (`research_qqq_ext.py`) | The one strategy that works; a filter that holds up would improve the live seat directly | done: FAIL; trend filter worth watching on new data |
| 22 | QQQ strategy holding its last position overnight (`research_qqq_ext.py`) | Strong trend days often carry into the next morning | done: FAIL |
| 23 | QQQ strategy timing and band width (`research_qqq_tune.py`) | The paper reported other settings; each is a new trial | done: PASS for hourly; Kyle: review at the February paper-test review |
| 24 | Event drift without an earnings calendar: big move on big volume, trade its direction (`research_events.py`) | Post-earnings drift is one of the most robust anomalies on record; replaces Study 16's calendar problem | done: FAIL |
| 25 | 52-week-high momentum on the 50 most traded stocks (`research_events.py`) | Documented in many markets; monthly, so costs are low | done: FAIL |
| 26 | Month-end pension rebalancing, SPY vs TLT (`research_rebalance.py`) | Documented flow-driven effect (Harvey et al. 2023); daily, low turnover, unrelated to intraday momentum | done: FAIL |
| 27 | Momentum rules on 14 more ETFs: international, bonds, commodities (research-custom, tag etfs3) | More independent tries at the one signal that works, outside US tech | done: FAIL |
| 28 | QQQ same-day options with hourly decisions (`backtest_options.py --step 60`) | Hourly passed for shares by halving costs (Study 23); options pay more per trade | done: better than half-hourly on both halves; not beyond luck |
| 29 | Momentum across country ETFs, monthly (`research_countries.py`) | One of the most documented effects in finance; monthly, so costs barely matter | done: FAIL |
| 30 | QQQ strategy with SPY confirmation (`research_confirm.py`) | A broad-market second opinion may filter QQQ-only noise | done: no improvement |
| 31 | Monthly momentum across sector ETFs (`research_countries.py --universe sectors`) | Same documented effect, another universe | done: FAIL |
| 32 | Monthly momentum across asset classes (`research_countries.py --universe assets`) | Ranks assets against each other; Study 6 only tested each one's own trend | done: FAIL |
| 33 | Hourly momentum on the 12 ETFs (research-custom, step 60, tag etfs_h60) | Hourly beat half-hourly for QQQ by halving costs | done: only QQQ passes |
| 34 | Hourly momentum on the 10 largest stocks (research-custom, step 60, tag megacaps_h60) | Single stocks pay more per trade, so halving trades may matter more | done: only TSLA passes (hindsight list) |
| 35 | Short-term reversal on 25 large ETFs (`research_reversal.py --universe etfs`) | Reversal is documented for sector and index funds even where it fails on stocks | done: FAIL (positive since 2024; recheck on new data) |
| 36 | Pre-holiday effect on SPY (`research_holiday.py`) | Classic calendar anomaly; a handful of trades a year | done: FAIL |
| 37 | Where QQQ's edge comes from: time of day, each half of the entry rule, volume (`research_qqq_ablate.py`) | Knowing which piece carries the edge says what to protect and what could be dropped | done: the noise band carries the edge |
| 38 | Momentum on crypto-linked US securities: BITO IBIT COIN MSTR (research-custom, tag crypto_us) | Study 5's crypto momentum died on fees; these trade with stock-like costs | done: FAIL |
| 39 | Momentum on volatility ETFs (research-custom, tag vol_etfs) | Volatility products move in bursts; untested so far | done: FAIL |
| 40 | Leveraged-ETF rebalancing flow on big-move days (`research_levflow.py`) | A specific, documented reason for late-day momentum on big days | done: FAIL |
| 41 | The bot's momentum rule on stocks in play (`research_inplay.py`) | News days trend; Study 4's breakout on such stocks failed on costs, this uses the bot's own rule | done: FAIL |
| 42 | SPY same-day options with hourly decisions (`backtest_options.py --symbol SPY --step 60`) | Halving trades halves the option spreads paid | done: FAIL |
| 43 | Overnight and intraday persistence across large stocks (`research_overnight.py`) | Trades the hours the bot never holds; documented in a top journal | done: FAIL |
| 44 | Pairs trading on same-industry stocks, daily (`research_stockpairs.py`) | The original stat-arb strategy; days-to-weeks horizon, unlike Study 15 | done: FAIL |
| 45 | Fill-delay check for the QQQ seat (`research_delay.py`) | The edge is thin; a late fill could erase it | done: a 1-minute delay costs a quarter of the edge; watch tracking |
| 46 | Momentum on currency ETFs (research-custom, tag fx) | Currencies trend; untested asset class | done: FAIL |
| 47 | TQQQ / SQQQ with hourly decisions (`research_tqqq.py`, rerun) | The likely real-money setup, checked before it is needed | done: best real-money setup so far |
| 48 | Fill-delay check for hourly QQQ (`research_delay.py`, rerun) | Decides how much to trust the best real-money setup | done: hourly is just as sensitive to late fills |
| 49 | Fewer trades for QQQ: long only, one trade a day (`research_qqq_fewer.py`) | Costs are the edge's weak point | done: FAIL |
| 50 | Stop-loss, take-profit and add-to-winner rules for the QQQ options seat, checked every minute (`research_optexits.py`) | Watching every minute costs nothing; only a rule that fires trades | done: FAIL |
| 51 | QQQ shares seat: entries at the half-hour decisions as now, exits watched every minute (rule stops agreeing, VWAP cross, or a stop at 1x / 2x the normal 30-minute move) (`research_qqq_exits.py`) | Kyle's question: check often, trade only when a rule fires | done: VWAP-cross exit slightly better; February review |
| 52 | QQQ's rule checked every 5 minutes and every minute (research-custom, step 5 and 1) | Kyle's question: does constant monitoring of the entry rule beat half-hourly? | done: FAIL |
| 53 | QQQ watched every minute with a deadband: act only on a confirmed signal (held 5 or 15 minutes), or enter on the band and exit only on a VWAP cross (`research_qqq_minute.py`) | Kyle's point: constant monitoring plus a rule that ignores noise should beat checking every half hour | done: FAIL |
| 54 | Using every minute of QQQ data, smoothed: averaged price, minimum holds, narrower exit band (`research_qqq_minute2.py`) | Kyle's point: a rule that sees every minute should be able to beat a half-hour snapshot | done: FAIL |
| 55 | Minute-watched exits on SPY, XLK, SMH, TSLA (`research_qqq_exits.py --symbol`) | Decides which seats get the minute exit Monday | done: VWAP exit for SPY, XLK, TSLA (and QQQ); not SMH |
| 56 | QQQ hourly entries plus minute-watched VWAP exit (`research_qqq_exits.py --entry-step 60`) | Combines the two QQQ winners | done: FAIL |
| 57 | Options seat sells when QQQ crosses VWAP against the trade (`research_optexits.py --vwap`) | Kyle's watch-every-minute rule applied to the options seat with a signal-based exit | done: FAIL |
| 58 | Minute-native entry rules for QQQ: smoothed price, re-entry penalty, agreement with the half-hour signal (`research_qqq_minute3.py`) | Kyle's rule: decide every minute; the fix for noise is a better reading of it | done: FAIL |
| 59 | Option pricing filter for the QQQ options seat: buy only when the at-the-money straddle is cheap against QQQ's recent realized intraday move (and the opposite) | Kyle's question: use the options' own pricing and decay | done: FAIL as a filter; lead for sizing |
| 60 | More minute-native QQQ entries: volatility hysteresis, persistence 20/30 and 25/30 (`research_qqq_minute4.py`) | Kyle's rule; last designs on this question for now | done: FAIL |
| 61 | Options seat sizing by option price: bet more (for example 1.5x) when the at-the-money straddle is cheap against QQQ's recent moves, less (0.5x) when expensive, every signal still traded | Study 59: cheap-option trades earned more per dollar on both halves | done: FAIL |
| 62 | Minute VWAP exit from 15:31 to 15:54 as well (Studies 51 and 55 watched only up to the 15:30 decision) | The bot now watches those minutes; acting on them needs its own test | done: no; bot keeps acting to 15:30 |
| 63 | VWAP exit with a buffer (0.10 or 0.25 of a normal 30-minute move) (`research_batch.py`) | Most VWAP exits may be noise right at the line | done: no change (better since 2024 only) |
| 64 | VWAP exit only after 3 or 5 minutes on the wrong side (`research_batch.py`) | Same question, using time instead of distance | done: no change (better since 2024 only) |
| 65 | No VWAP exit in the first 10 minutes of a trade (`research_batch.py`) | New trades often wobble back across VWAP right after entry | done: FAIL |
| 66 | Minute re-entry after a VWAP exit, same side only (`research_batch.py`) | Kyle's every-minute rule applied to getting back in after a shake-out | done: FAIL |
| 67 | Add 50% to winners at +1 or +2 normal 30-minute moves (`research_batch.py`) | Kyle's question: increase the position when it works | done: FAIL |
| 68 | Choppiness filter: skip entries when price has crossed VWAP more than 4 or 8 times an hour (`research_batch.py`) | Trend days cross VWAP rarely; minute data shows chop as it happens | done: FAIL |
| 69 | Efficiency filter: entries only when today's path from the open is straighter than usual (`research_batch.py`) | A minute-native measure of trend quality | done: FAIL |
| 70 | Relative-volume filter on entries (`research_batch.py`) | Breakouts on heavy volume are said to hold better | done: FAIL |
| 71 | Buying-pressure filter: where minute bars close inside their range (`research_batch.py`) | Order-flow proxy from minute bars | done: LEAD (beats live on all three counts, mostly via fewer trades) |
| 72 | Size each trade by today's minute noise (`research_batch.py`) | Bet less on choppy days, more on calm ones | done: FAIL |
| 73 | Exit on a 5x volume minute against the position (`research_batch.py`) | Capitulation or news against the trade | done: FAIL |
| 74 | Market intraday momentum (Gao et al. 2018): first half hour predicts the last, SPY and QQQ (`research_batch.py`) | Published, widely cited, untested here | done: FAIL |
| 75 | Opening range breakout, 5, 15 and 30 minutes (Zarattini and Aziz 2023) (`research_batch.py`) | Same authors as the live rule; published strong results on QQQ | done: FAIL |
| 76 | Late-day VWAP reversion on SPY (`research_batch.py`) | The opposite of momentum on the fund where momentum is weak | done: FAIL |
| 77 | Gap fade at the open, QQQ and SPY (`research_batch.py`) | Classic open-auction effect | done: FAIL |
| 78 | Intraday seasonality (Heston et al. 2010): same half hour on recent days (`research_batch.py`) | Published effect from minute-level returns | done: FAIL |
| 79 | TQQQ / SQQQ hourly plus the minute VWAP exit (`research_batch.py`) | The likely real-money setup under Kyle's every-minute rule | done: FAIL |
| 80 | Noise band built from today's own minute volatility, re-read every minute (`research_batch.py`) | A minute-native reading of the live rule's core | done: FAIL |
| 81 | Study 71's buying-pressure filter on SPY, XLK, SMH, TSLA (`research_batch.py`) | Is the QQQ lead general? | done: holds since 2024 on all four; mixed before |
| 82 | Study 71's filter with a 16-minute lag (full-market data the bot can see) (`research_batch.py`) | Can the bot compute it from exact data? | done: FAIL, the edge is in the newest minutes |
| 83 | Study 71's filter on the bot's own data, IEX for the newest 15 minutes (`research_batch.py`) | What the bot will really trade | done: QQQ better on all counts; live on QQQ from Dec 7 |
| 84 | pressure window 15 and 60 minutes in place of 30 (2) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 85 | pressure threshold 0.55 / 0.45 in place of 0.5 (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 86 | pressure exit: also exit between decisions when the last 15 minutes' close location is below 0.3 (long) or above 0.7 (short) (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 87 | up-volume share in place of close location: share of the last 30 minutes' volume traded in minutes that closed up, above 0.5 for a long, below for a short (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 88 | VWAP slope: a long needs VWAP above its level 30 minutes ago, a short below (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: TIE |
| 89 | breakout strength: price beyond the band edge by at least 0.1 sigma30 (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 90 | band persistence: price beyond the band edge in at least 10 of the last 30 minutes (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 91 | range expansion: today's high-low range so far at least its 14-day average at the same minute (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 92 | gap agreement: longs only on days that opened above the prior close, shorts only below (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 93 | prior-day agreement: longs only after an up day, shorts only after a down day (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 94 | one entry per side per day (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 95 | after a losing trade, skip the next entry signal that day (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 96 | daily stop: no new entries once the day's closed trades are down one sigma30 in total (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 97 | hourly decisions (10:00 to 15:00) with the VWAP exit and pressure filter (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 98 | hourly decisions with the pressure filter, no minute exit (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 99 | realism: LIVE-Q with every fill 1, 2 and 5 minutes late (0) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: INFO |
| 100 | realism: LIVE-Q at +1, +2, +3 bp per side (0) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: INFO |
| 101 | Options seat with the QQQ buying-pressure filter on entries (`research_optexits.py --batch2`, K) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 102 | Options seat entries only 10:00 to 13:00 (`--batch2`, L) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 103 | Options seat held to 15:45 in place of 15:30 (`--batch2`, N) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 104 | Options seat entries only past the band by 0.1 of a normal 30-minute move (`--batch2`, O) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 105 | overnight hold: buy 15:55, sell 9:31. SPY, QQQ (2) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: LEAD, luck-level |
| 106 | IBS: buy 15:55 when (price - day low) / (day high - day low) < 0.2, sell next day 15:55. SPY, QQQ (2) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: LEAD, luck-level |
| 107 | RSI(2) below 10 and price above its 200-day average: buy 15:55; sell at a 15:55 with RSI(2) above 70 or after 5 days. SPY, QQQ (2) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: FAIL |
| 108 | turn of the month: hold from 15:55 on the last trading day of the month to 15:55 on the third trading day of the next. SPY, QQQ (2) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: FAIL |
| 109 | daily reversal: after a day down more than one 14-day daily std, buy 15:55, sell next day 15:55. SPY, QQQ (2) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: FAIL |
| 110 | overnight after up days: buy 15:55 only when the day rose from its open, sell 9:31. SPY, QQQ (2) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: FAIL |
| 111 | TQQQ / SQQQ with LIVE-Q's signal (half-hourly, VWAP exit, pressure), as Study 20 (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: INFO |
| 112 | TQQQ / SQQQ with hourly decisions and the pressure filter (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: INFO |
| 113 | minute autocorrelation: entries only when the last 30 one-minute returns are positively autocorrelated (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 114 | variance ratio: entries only when 5-minute returns since the open vary more than 5x the 1-minute ones (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 115 | minute trend: a long needs the average of the last 15 minute closes above the 15 before (short below) (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 116 | volume trend: entries only when the last 30 minutes' volume beats the 30 minutes before (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 117 | rejection wicks: no long if a bar in the last 5 minutes had an upper wick over twice its body and over 0.05% of price (short: lower wick) (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 118 | pressure from 5-minute bars (the last six) in place of 1-minute bars (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 119 | pressure from all bars since the open in place of the last 30 minutes (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NEAR TIE, slightly better |
| 120 | pressure exit at decisions: while holding, exit at a decision when the last 30 minutes' close location is below 0.3 (long) or above 0.7 (short) (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 121 | first breakout: the first minute (10:00 to 15:30) the band rule says a side, enter; VWAP exit; one trade a day. QQQ (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: FAIL |
| 122 | volatility breakout (Larry Williams): long the first minute price is above the open by half of yesterday's range, short below by half; flat 15:55; one trade a day. QQQ, SPY (2) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: LEAD, luck-level |
| 123 | prior-day high/low breakout: at half-hour decisions, long above yesterday's high and VWAP, short below yesterday's low and VWAP, else flat; minute VWAP exit. QQQ, SPY (2) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: FAIL |
| 124 | NR7: after a day with the narrowest range of the last 7, trade the first break of that day's high or low; flat 15:55. QQQ (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: FAIL |
| 125 | skip the whole day after LIVE-Q lost three days in a row (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 126 | morning reversal: at 10:00, if price is more than 2 sigma30 from the open, take the side back toward VWAP; exit at VWAP or 11:00. QQQ (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: FAIL |
| 127 | band from realized volatility: band = max/min(open, prior close) x (1 +/- 0.8 x s x sqrt(m)), s = mean over the previous 14 days of each day's std of 1-minute log returns (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: FAIL |
| 128 | late-day strength: at 15:30, long if the day's close location so far is above 0.8, short below 0.2; flat 15:55. QQQ (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NEVER FIRED |
| 129 | skip the day after a shock: yesterday's range over twice its 14-day average (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: LEAD |
| 130 | sector confirmation: QQQ entries only when SMH or XLK's own band rule says the same side then (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 131 | market pressure: the close location of SPY's bars in place of QQQ's (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 132 | pressure exit (86) in place of the VWAP exit (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 133 | size 1.5x when the previous decision's band rule said the same side (1) (`research_batch2.py`) | Batch of 50, registered before any ran; winners wait for the February review | done: NO |
| 134 | Post-earnings drift with real announcement times from SEC 8-K Item 2.02 filings: long the top 20% of announcement reactions, short the bottom 20%, hedged with SPY, hold 20 or 60 days (`research_earnings.py`) | One of the most documented anomalies; Study 24 had to guess the dates | blocked: SEC refuses downloads from GitHub's servers |
| 135 | Earnings announcement premium: long into the expected announcement date (a year after the same quarter), hedged (`research_earnings.py`) | Documented: stocks rise into scheduled announcements | blocked: SEC refuses downloads from GitHub's servers |
| 136 | Machine-learning model of QQQ's next half hour, walk-forward on the older half, one frozen model on the unseen half (`research_ml.py`) | Study 17: the strictest possible holdout | done: FAIL (52% hit rate, a coin flip) |
| 137 | Insiders buying their own stock (SEC Form 4 data sets), hedged, hold 20 or 60 days (`research_insiders.py`) | Documented; uses information prices do not show | blocked: SEC refuses downloads from GitHub's servers |
| 138 | Time-series momentum (Moskowitz, Ooi, Pedersen 2012) on PORT: month-end, each ETF long if its return over the lookback is positive, short if negative, inverse-volatility weights. Lookback 1, 3, 6, 12 months (4) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 139 | 200-day moving average: hold when the close is above it, cash below. SPY QQQ IWM EFA EEM TLT GLD (7) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 140 | Golden cross: hold while the 50-day average is above the 200-day. SPY QQQ (2) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 141 | Donchian channel on PORT, equal weight: long above the 20-day high, out below the 10-day low (short mirror); and 55-day / 20-day (2) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 142 | Dual momentum (Antonacci): month-end, hold SPY or EFA, whichever rose more over 12 months, or IEF if that one fell (1) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 143 | Risk parity: SPY, TLT, GLD at inverse 60-day volatility, month-end (1) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 144 | Volatility-managed exposure (Moreira and Muir 2017): weight = average past variance / last 21 days' variance, capped at 2. SPY QQQ (2) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 145 | IBS: hold to the next close after a close in the bottom 20% of the day's range. TEN (10) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: LEAD, luck-level |
| 146 | RSI(2) below 10 above the 200-day average, out when RSI(2) above 70 or after 5 days. TEN (10) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 147 | Bollinger reversion: buy a close below the 20-day mean minus 2 std, sell above the mean. TEN (10) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 148 | Overnight hold: buy the close, sell the next open. TEN (10) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 149 | Turn of the month: last trading day to the third of the next month. TEN (10) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 150 | ETF pairs: 60-day z-score of the log price ratio, enter beyond 2, exit at 0. SPY/QQQ XLE/USO GLD/SLV EWA/EWC (4) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 151 | Halloween effect (Bouman and Jacobsen 2002): hold November to April, cash May to October. SPY QQQ IWM EFA (4) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 152 | PORT portfolios of 145, 146, 147, 148, 149 (each signal at 1/30 weight) (5) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 153 | 50-day moving average trend on TLT GLD USO UNG FXE FXY UUP (7) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 154 | Volatility products: SVXY while above its 10-day average; VXX with the sign of its 5-day return (2) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 155 | Short TQQQ and SQQQ together (leveraged-ETF decay), half each, month-end rebalance, 5% a year borrow (1) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 156 | Sector 1-month reversal: month-end, long the 3 weakest of the 9 SPDR sectors, short the 3 strongest (1) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 157 | Calendar: IWM in January; the Santa rally (last 5 trading days of December and first 2 of January) on SPY, QQQ (3) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 158 | TQQQ while QQQ is above its 200-day average (1) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 159 | Low volatility: the 20 lowest 60-day volatility, hedged (1) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 160 | Betting against beta (Frazzini and Pedersen 2014): long 20 lowest 252-day beta, short 20 highest (1) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 161 | MAX effect (Bali, Cakici, Whitelaw 2011): long 10 lowest max daily return of the month, short 10 highest (1) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 162 | Idiosyncratic volatility (Ang et al. 2006): long 10 lowest 60-day residual volatility vs SPY, short 10 highest (1) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 163 | Momentum 12-1 (Jegadeesh and Titman): long top 10, short bottom 10; and long top 10 hedged (2) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 164 | Daily stock portfolios, hedged: IBS below 0.2; RSI(2) below 10 above the 200-day; every member overnight (3) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 165 | Tax-loss reversal: at the last close on or before Dec 20, long the 10 worst year-to-date, to Jan 31, hedged (1) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 166 | EMA 9/21 on minute closes with VWAP agreement: long while EMA9 > EMA21 and price > VWAP, short mirror (5) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 167 | Minute RSI(14): long below 20 when under VWAP, short above 80 when over VWAP, out at RSI 50 (5) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 168 | 5-minute Bollinger(20, 2) breakout, out when price crosses back through the 20-bar mean (5) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 169 | Opening range (15 minutes) breakout, VWAP exit, one trade a day. SPY XLK SMH TSLA (4) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 170 | Lunch fade: at 12:00, if price is more than one sigma30 from VWAP, take the side back; out at VWAP or 13:30 (5) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 171 | Power hour: at 15:00 take the side of the move since the open; flat 15:55 (5) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 172 | VWAP reversion all day: beyond 2 sigma30 from VWAP, fade; out at VWAP. QQQ XLK SMH TSLA (4) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 173 | First-hour range breakout (9:30 to 10:30 range), VWAP exit, one trade a day (5) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 174 | Gap and go: gap over half a daily std and the first 5 minutes move the same way: ride it, VWAP exit (5) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 175 | Semis lead QQQ: at half-hour decisions, long QQQ if SMH rose over the last 30 minutes and beat QQQ, short mirror (1) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 176 | Volatility breakout (Williams, Study 122) on XLK SMH TSLA (3) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 177 | Prior-day high/low breakout (Study 123) on XLK SMH TSLA (3) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 178 | VWAP band trend: enter beyond VWAP by one sigma30, out at VWAP; re-entries allowed (5) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: ONE PASS |
| 179 | Keltner breakout on 5-minute bars (EMA20 +/- 2 ATR20), out at the EMA (5) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 180 | MACD(12, 26, 9) on 5-minute bars: long above signal and zero, short below both (5) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 181 | Inside 30-minute bar breakout, VWAP exit (5) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 182 | Unconditional times: long QQQ 15:00 to 15:55; long QQQ 10:00 to 10:30; long SPY 15:00 to 15:55 (3) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 183 | Opening drive: first 15 minutes beyond 0.7 sigma30 from the open, go with it 9:45 to 10:30 (5) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 184 | LIVE-Q (the QQQ seat's rule: half-hour decisions, minute VWAP exit, buying-pressure filter) on AAPL MSFT NVDA AMZN META GOOGL AVGO NFLX AMD COST (10) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 185 | LIVE-Q on IWM DIA XLF XLE XLV (5) (`research_zoo2.py`) | Zoo 2: 200 new strategies, registered before any ran | done: FAIL |
| 186 | IBS neighborhood: thresholds, exits, trend filter, portfolio, 5-day hold (`research_zoo3.py`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: ROBUST LEAD |
| 187 | VWAP band trend on TSLA, settings nudged (`research_zoo3.py`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: FADES |
| 188 | Skip after a shock, settings nudged, and on the other seats (`research_zoo3.py`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: ROBUST LEAD |
| 189 | Volatility breakout on QQQ, settings nudged (`research_zoo3.py`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: MIXED |
| 190 | Overnight hold variants (`research_zoo3.py`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: FADES |
| 191 | Allocation across the live seats | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: INFO for the February review |
| 192 | LIVE-Q under 25 market conditions (`research_zoo3.py`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: NO CHANGE |
| 193 | VWAP band trend on 10 megacaps (`research_zoo3.py`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: FAIL |
| 194 | First-hour range breakout on 10 megacaps (`research_zoo3.py`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: FAIL |
| 195 | Prior-day high/low breakout on 10 megacaps (`research_zoo3.py`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: FAIL |
| 196 | IBS on 10 megacaps (`research_zoo3.py`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: FAIL |
| 197 | Overnight hold on 10 megacaps (`research_zoo3.py`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: FAIL |
| 198 | Three intraday rules on SOXX IWM DIA XLF XLE (`research_zoo3.py`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: FAIL |
| 199 | Options seat: five entry and exit changes (`research_optexits.py --batch3`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: NO CHANGE |
| 200 | LIVE-Q: 26 minute-data exits (`research_zoo3.py`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: NO CHANGE |
| 201 | LIVE-Q: 26 minute-data entry conditions (`research_zoo3.py`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: NO CHANGE |
| 202 | LIVE-Q: 10 sizing rules (`research_zoo3.py`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: NO CHANGE |
| 203 | The other shares seats with the pressure and shock rules (`research_zoo3.py`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: See 188 |
| 204 | TQQQ / SQQQ with the pressure and shock rules (`research_zoo3.py`) | Zoo 3: 225 tests of Claude's choosing, registered before any ran | done: INFO |
| 205 | IBS below 0.2 on 100 funds (`research_zoo4.py`) | Zoo 4: 1,000-test breadth check, registered before any ran | done: BROAD, SMALL |
| 206 | IBS below 0.3 on 100 funds (`research_zoo4.py`) | Zoo 4: 1,000-test breadth check, registered before any ran | done: BROAD, SMALL |
| 207 | RSI(2) on 100 funds (`research_zoo4.py`) | Zoo 4: 1,000-test breadth check, registered before any ran | done: MIXED |
| 208 | Bollinger reversion on 100 funds (`research_zoo4.py`) | Zoo 4: 1,000-test breadth check, registered before any ran | done: BROAD, SMALL |
| 209 | Three down closes on 100 funds (`research_zoo4.py`) | Zoo 4: 1,000-test breadth check, registered before any ran | done: MIXED |
| 210 | Overnight hold on 100 funds (`research_zoo4.py`) | Zoo 4: 1,000-test breadth check, registered before any ran | done: FAIL |
| 211 | Turn of the month on 100 funds (`research_zoo4.py`) | Zoo 4: 1,000-test breadth check, registered before any ran | done: BROAD, SMALL |
| 212 | 200-day trend on 100 funds (`research_zoo4.py`) | Zoo 4: 1,000-test breadth check, registered before any ran | done: BROAD, SMALL |
| 213 | Shock reversal on 100 funds (`research_zoo4.py`) | Zoo 4: 1,000-test breadth check, registered before any ran | done: MIXED |
| 214 | 20 portfolios of those effects by fund group (`research_zoo4.py`) | Zoo 4: 1,000-test breadth check, registered before any ran | done: LEAD HOLDS, below the luck bar |
| 215 | Shock skip and pressure filter on the live rule, 20 funds intraday (`research_zoo4.py`) | Zoo 4: 1,000-test breadth check, registered before any ran | done: SPLIT VERDICT across 20 funds |
| 216 | Buying-pressure filter on 40 more funds, three versions (`research_zoo5.py`) | Is the filter general? | done: STRONG BREADTH |
| 217 | Pressure filter window x threshold surface on the five live seats (`research_zoo5.py`) | Plateau or spike? | done: PLATEAU, NOT A SPIKE |
| 218 | Seven daily effects on 100 single stocks, plus five hedged stock portfolios (`research_zoo5.py`) | Do the fund effects carry to stocks? | done: FAIL ON STOCKS |
| 219 | Decision frequency (every 5 to 90 minutes) with and without the pressure filter, 60 funds (`research_zoo6.py`) | Kyle's standing rule: does filtering make frequent decisions work? | done: ANSWER TO THE STANDING-RULE QUESTION |
| 220 | The minute VWAP exit's breadth, 60 funds (`research_zoo6.py`) | Is the live exit general? | done: WARNING FOR THE LIVE EXIT |
| 221 | Shock skip and zoo 3's small QQQ wins across 60 funds (`research_zoo6.py`) | General or QQQ luck? | done: Shock skip across 54 funds |
| 222 | Pressure filter as confirmation for five other breakout rules, 32 funds (`research_zoo6.py`) | A general minute-data tool? | done: PRESSURE IS A GENERAL ENTRY CONFIRMATION for breakouts |
| 223 | Live rule, with pressure, with pressure and shock skip, 100 single stocks (`research_zoo6.py`) | Does it reach stocks? | done: FAIL ON STOCKS |
| zoo 7 | 5,000 execution checks: LIVE, LIVE-Q, hourly + pressure, LIVE-Q + shock skip on 50 funds at fill delays 0-5 minutes and slippage 0-3 bp (`research_zoo7.py`); no new trials | Where each edge breaks before real money | done: QQQ survives to about 1.8 bp; the small seats break at 0.5-1 bp; hourly is the most cost-robust |
| zoo 8 | 10,000 random null strategies: 8,000 against the QQQ seat (sign-flip and random timing), 2,000 against the IBS tech portfolio (`research_zoo8.py`); no new trials | Could the results be luck? | done: QQQ beats 99%+ of 8,000 random versions on both halves; IBS tech beats 98%+ |
| tick delay | Order delay on trade-by-trade prices: every fill of the live rules over 250 days, 1 to 60 seconds after its bar (`research_tickdelay.py`); no new trials | Kyle asked what the 20-second order delay costs (Dec 7 review of day 1) | done: THE DELAY STAYS |
| close-out | The 15:55 close-out on trade-by-trade prices, every close-out since 2016 (`research_closeout.py`); no new trials | Kyle asked (Dec 7) after the order-delay check saw TSLA's close-out 6.5 bp worse than the backtest's price over one year | done: TSLA CONFIRMED WORSE, SMH CONFIRMED BETTER, QQQ FINE |
| 244 | Go with the 15:55 jump on QQQ, SPY, XLK, SMH: read the first 3 seconds after 15:55:00, trade with it at 15:55:05, out at 15:56 or 15:59, on trade-by-trade prices since July 2020 (`research_jump.py --group etf`) | The close-out check found a jump the second Nasdaq starts publishing its closing imbalance; on the older half the price kept going a little afterwards | done: FAIL, 0 of 20; nothing is left after 3 seconds |
| 245 | The same on TSLA, AAPL, MSFT, NVDA, AMZN (`research_jump.py --group stocks`) | The jump is 2 to 4 times bigger on Nasdaq's biggest stocks | done: FAIL, 0 of 24; costs are bigger too |
| 246 | What real orders cost at the real bid and ask: every fill of the live rules and of the TQQQ / SQQQ route over 250 days (`research_quotecost.py`); no new trials | The backtests charge $0.0045 a share and the order-delay check priced fills from trades; a market order pays the quote | done: QQQ HOLDS, TQQQ / SQQQ HOLDS, TSLA DOES NOT |
| 247 | The TSLA VWAP band rule at real fills, every order since May 2023 on trade-by-trade prices (`research_bandfill.py`); no new trials | The lead is thin after 3 bp of costs and enters on minute bars: the question was what a real order pays | done: THE LEAD DOES NOT HOLD (1.30 becomes 0.43) |
| 248 | The IBS tech-fund lead with every 15:55 order priced after the 15:55:00 jump, since 2016 (`research_ibsfill.py`); no new trials | Both of its orders land on the jump the close-out check found | done: THE LEAD HOLDS (1.10 / 1.07 / 0.94) |
| 249-258 | The live rule with resting limit orders, in and out, one study per seat (`research_small.py`, groups A1 A2) | Every small-move test so far paid the market; a limit collects the spread | done: FAIL, 60 of 60 worse than the seat's own rule |
| 259-268 | Resting limit orders that catch a sudden move and sell the bounce, seven tickers and three conditions (B1 B2) | The bot cannot be fast; a resting order is already there | done: FAIL, 53 of 60 lose on both halves |
| 269-278 | A core position with trims, reloads and adds on dips (C1 C2) | Kyle: take the small moves and keep the big one | done: NO GAIN IN MONEY; one QQQ trim lowers risk |
| 279-288 | The first half hour: opening range by stop orders, first pullback and gap pullback by limit (D1 D2) | The bot starts at 10:00; the biggest minutes come before | done: FAIL, 0 of 64 |
| 289-298 | Other tickers a minute ahead: catch-up, breadth, no-confirmation, a fitted reader (E1 E2) | A leader's move might not be in the follower yet | done: FAIL, 0 of 58 |
| 299-308 | Stop orders on minute breakouts with trailing stops (F1 F2) | Get in while it breaks; a market order arrives a minute later | done: FAIL, 0 of 60 |
| 309-318 | The clock: straddles at 10:00, 11:30, 14:00, 15:00, lunch, half-hour marks, VWAP touches (G1 G2) | Known times when moves start | done: FAIL, 0 of 60 |
| 319-348 | Order flow from the trade-by-trade tape: who is buying and selling inside each minute, as the live rule's filter, exit and size, on its own, and inside the minute (`research_flow.py`, `research_tape.py`) | The pressure filter, a bar-based guess at order flow, is the one minute reading that worked | done: FAIL, 0 of 176; one sweep-flow lead inside luck that would need the $99 plan |
