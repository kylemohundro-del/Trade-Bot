# SPY trade bot v1.1 (paper only)

One signal family, three ways to trade it, each with its own compounding bankroll in an Alpaca paper account.

## What changed from v1.0
Flaws fixed:
1. **Signal bug.** v1.0 re-entered on the band alone, which disabled the VWAP stop (the paper's Sharpe went from 0.61 to 1.24 with that stop). Now long only when price > band AND > VWAP, short only when < band AND < VWAP.
2. **Duplicate trades in winter.** The 3:45 backup run lands at 2:45 PM in EST and re-ran the 2:30 decision. Each decision now runs once.
3. **Unfilled orders were logged as trades.** Now unfilled orders are canceled, the ledger only records real fills, and missed entries retry at the next check.
4. **Spread fill prices were never read.** Alpaca only returns leg fills when asked for nested orders. Fixed.
5. **VWAP used IEX volume only** (a few % of the market). Now consolidated volume, with IEX for the last 15 minutes.
6. **Cherry-pick risk.** v1.0 would have let us choose the best variant after seeing all the data. Now walk-forward: pick on the first half, prove on the second.
7. **Alpaca 0DTE rules made explicit.** No new SPY 0DTE positions after 3:30 PM, auto-liquidation from 3:45 PM. Entries end at the 3:00 check, exits by the 3:30 check.

Strategy changes:
- No dollar cap. Each options seat compounds its own bankroll (starts at $1,000).
- Bet size = Kelly fraction from the backtest x `KELLY_MULT` (default 1.0, full Kelly), capped at 50% per trade.
- Options seats can run a stricter signal (VM 1.5). Long strikes tested 0 to $5 out of the money, spreads $0 to $2.
- The backtest picks the variant and the bet size. A seat that fails on unseen data drops to 2% probe size.

## Goal and the math behind it
Target: +7% a week. Compounded, that is 33.7x a year. A strategy's best possible long-run growth, at the
growth-optimal (Kelly) leverage, is Sharpe^2 / 2 per year, so +7% a week needs a Sharpe of about 2.65 run at
full Kelly leverage (often 10x or more). Every study reports "best-case weekly at Kelly" so we can see how far
each edge is from the target. Two ways to raise Sharpe: a stronger edge, or more independent edges at once
(N uncorrelated edges ~ sqrt(N) x the Sharpe). The research below goes after the second.

## Research protocol
1. Test published rules exactly as written first. No tuning.
2. The unseen period (after the paper's data) is never used to choose anything.
3. Every test is logged in `results/research_ledger.md`, pass or fail.
4. Paper trading only for strategies with unseen Sharpe >= 1.0 at realistic costs.
5. Real money only after 40+ paper days that track the backtest, at half-Kelly size.

Studies: `research_basket.py` (same rules on 12 ETFs + last-30-minute momentum, equal-risk portfolio) and
`research_orb.py` (5-minute opening range breakout on the 20 "Stocks in Play" each day).
Run both by editing `.github/run-research.txt`. Results land in `results/`.

## Paper test plan (decided before any paper results)
- Runs 40 trading days, to early February 2027. No rule changes mid-test; fixes for bugs only.
- What 40 days CAN prove: the bot does what the backtest says. Checked every Saturday by `tracking.py`
  (`results/tracking.md`) and every day by the data audit on the scoreboard. Pass: daily correlation with the
  backtest of 0.8 or better per seat, no more than 2 missed days, data audit differences under 5% of decisions.
- What 40 days CANNOT prove: that the edge is real. A Sharpe ratio measured over 40 days is uncertain by about
  plus or minus 2.5, so one good or bad stretch means little. The edge case rests on the backtest's unseen period
  plus however long paper trading continues.

## Before real money (checklist)
1. Account size decides the vehicle. The pattern day trader rule ended June 4, 2026, but margin accounts still
   need $2,000. Under that: cash account, no shorting, no margin, and sale proceeds settle the next business day.
2. Small-account route: run the QQQ signal through TQQQ (long signals) and SQQQ (short signals) for 3x without
   margin. Needs its own backtest first (queued below).
3. Size: start at half the paper size. Scale up only after 3 months of live results that track the backtest.
4. Kill switch: stop and review if live drawdown passes the backtest's worst drawdown.
5. Taxes: gains are short-term (taxed like income), and rebuying the same ETF within 30 days of a loss
   triggers wash-sale rules. Keep the broker's 1099-B and ask a CPA.

## Research queue (each one goes in the ledger, pass or fail)
1. Stocks-in-Play ORB (running). If it passes: live module plus real-time data ($99/month Alpaca, or Schwab's API).
2. TQQQ/SQQQ wrapper for the QQQ signal (the small-account route).
3. Overnight hold (close to next open) as a sleeve that never overlaps the intraday trades.

## The team
| Role | File | Job |
|---|---|---|
| Analyst | `strategy.py` | Noise-band + VWAP momentum, checks 10:00 to 15:30 on the half hour |
| Seats 1-4: Shares | `bot.py` | Momentum on SPY, QQQ, XLK, SMH, $20k each, vol-targeted at 3x the paper's size (`SIZE_MULT`, from Dec 4, 2026), capped at 4x per seat. Chosen by Study 1 on first-half data only; unseen Sharpe 1.06 as a group. |
| QQQ long 0DTE | `bot.py` | Buys an at-the-money QQQ call/put on QQQ's signal, 8.75% of a $10k bankroll per trade (half Kelly, Study 7). From Dec 7, 2026 |
| Seat 2: SPY long 0DTE | `bot.py` | Off since Dec 7, 2026 (failed walk-forward). Was: calls/puts on SPY's signal |
| Seat 3: SPY credit 0DTE | `bot.py` | Off since Dec 7, 2026 (failed walk-forward). Was: credit spreads on SPY's signal |
| Quant | `backtest.py`, `backtest_options.py`, `sizing.py` | 10-yr shares test, walk-forward options test, Kelly + Monte Carlo bet-size menu |
| Risk | `config.py` | Aggression knob, 50% per-trade ceiling, bust tracking, -10% account malfunction breaker |
| Scorekeeper | `report.py` | `logs/report.md`: bankrolls, busts, +100% days, -50% days, drawdown, data audit |
| Auditor | `tracking.py` | Saturdays: re-runs the backtest on the paper days and compares, seat by seat |
| Safety net | `bot.py` | Reconciles the ledger with the broker every run; recovers from a lost state file without duplicate trades |

## Setup
1. alpaca.markets: open the Paper account, generate API keys.
2. Public GitHub repo with these files. Settings > Secrets > Actions: `ALPACA_KEY`, `ALPACA_SECRET`.
3. Optional, recommended: databento.com account (new accounts get $125 free data credit), API key as secret `DATABENTO_KEY`.
   The options backtest then uses real minute bid/ask quotes from Nov 14, 2022 on (first month every weekday had SPY 0DTE),
   and stops before spending more than $100 (`DATABENTO_BUDGET` repo variable to change).
4. Actions > `backtest` > Run workflow (or edit `.github/run-backtest.txt`). Works with only the Databento key:
   SPY minute prices then come from Databento's Nasdaq feed (May 2018 on) instead of Alpaca. Read `results/options_summary.md`: every variant, the pick, the unseen-half result, and the bet-size menu.
5. `paper-trade` runs every market day and picks up `results/live_params.json` automatically.
   One long run per day (`run_day.py`, split into a morning and an afternoon job) instead of a cron job
   every 30 minutes, because GitHub's scheduler skips and delays crons. Several start times are listed;
   the first that fires runs the day. Logs are pushed after every decision.
   `check-alpaca` (edit `.github/run-check.txt`) verifies keys, account settings and data feeds.

## The aggression knob (`config.KELLY_MULT`)
| Setting | What it means |
|---|---|
| 0.5 | About 3/4 of max growth, much smaller drawdowns |
| 1.0 (default) | Fastest long-run growth. Expect deep drawdowns (about even odds of halving at some point) |
| 2.0 | Growth near zero. Big days and big losses cancel out |
| above 2.0 | The bankroll shrinks toward zero even if the strategy wins on average |

## Before real money
- The pattern day trader rule is gone since June 4, 2026. Margin accounts still need $2,000 minimum equity.
- Under $2,000 means a cash account: sale proceeds can't be reused until they settle the next business day.
- Gate per seat: positive on the unseen half of the backtest, 40+ paper trades, profit factor 1.3+, no busts.

## Data notes
- All prices are raw (not dividend-adjusted). The strategy is intraday only, and option strikes must match what SPY actually traded at.
- Databento SPY bars are Nasdaq prints: prices match the full market for SPY, volume (used for VWAP) is a slice of it.

## Known limits
- Free Alpaca data: live option quotes are approximate ("indicative"). Paper option fills are approximate.
- Without Databento, option history starts Feb 2024 (Alpaca). With it, Nov 2022, about 4 years total.
- Alpaca source: fills on 1-minute trade prints plus slippage. Databento source: fills at the minute's bid/ask.
- Kelly estimated from a backtest is usually too high, because the edge estimate is noisy. The unseen-half test is the check on that.
- GitHub's scheduler can run late or skip runs. A run up to 20 minutes late still acts on the missed check.
