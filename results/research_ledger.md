# Research ledger

Every strategy test goes here, pass or fail. The more versions we try, the more likely one looks good
by luck, so the count matters as much as the winners.

Pass gate for paper trading: Sharpe >= 1.0 on the unseen period at realistic costs, still positive at harsh costs.
Pass gate for real money: the above, plus 40+ paper trading days that track the backtest, then half-Kelly size.

| # | Date | Study | Versions tried | Unseen period | Result |
|---|---|---|---|---|---|
| 1 | 2026-12-01 | SPY noise-band + VWAP momentum, shares (paper rules) | 1 (+2 cost checks, VM 1.5) | May 2024 on | FAIL: Sharpe 0.30, CAGR 3.5% (was 1.86 before) |
| 2 | 2026-12-01 | Same signal via 0DTE long calls/puts and credit spreads | 32 (pick-half winner tested) | Nov 2024 on | FAIL: long $1,000 -> $9; spreads $1,000 -> $183 |
| 3 | 2026-12-02 | Same momentum rules + last-30-min momentum on 12 ETFs, equal-risk portfolio | 24 sleeves, 4 portfolios | May 2024 on | Last-30-min: FAIL on all 12 (dead since 2024). Momentum: 4 ETFs passed the first-half filter (SPY, QQQ, XLK, SMH); as an equal-risk portfolio unseen Sharpe 1.06 -> PASS to paper. QQQ alone 1.46 -> 1.33. |
| 4 | 2026-12-03 | 5-min ORB on top-20 Stocks in Play (paper rules) | 1 rule set x 3 cost tiers; run 2 adds 3 stop conventions | 2024 on | Run 1 FAIL: unseen Sharpe -1.66 realistic, -2.42 harsh. It also lost in the paper's own 2016-2023 sample (Sharpe -4.14 at the paper's costs vs 2.81 reported), so run 1 likely misreplicated: it counted any entry minute that touched the stop as a loss. Run 2 (three stop conventions, fresh equity per period) replicates the paper before slippage: 2016-2023 Sharpe 2.81 at commission only, 2024 on 3.00. With +5 bps per side, 2024 on falls to 0.79 (CAGR 25%, max DD -31%); with +15 bps, -3.60. All three stop conventions fail at realistic costs (worst case: half the trades stop out in the entry minute, -100% max DD). FAIL: the edge is smaller than realistic fill costs. |
| 5 | 2026-12-03 | Outside tech: Bitcoin and Ether as Alpaca allows (long or cash, 0.25% fee per side): daily trend (7/14/28-day momentum) and the bot's US-hours momentum | 2 rules x 2 coins (+ the pair), 3 fee tiers | May 2024 on | FAIL. Daily trend held before May 2024 (Sharpe 1.39 BTC, 1.49 ETH, 1.66 pair at 0.25% fees) and faded since (0.01, 0.29, 0.19). US-hours momentum dies on fees (-1.7 to -4.8; ETH long/short was 1.37 before fees). Adding any crypto seat leaves the account's Sharpe at 0.61-1.11 (1.05 without). |
| 6 | 2026-12-03 | Outside tech: SVXY only when the VIX curve slopes up; 12-month trend across GLD, TLT, IEF, DBC, EFA, EEM, UUP, VNQ; SPY held overnight | 3 rules, 2 cost tiers | May 2024 on | FAIL. SVXY when calm: 0.92 before, -0.06 since (worst week -34%). Cross-asset trend: 0.01 before, 0.86 since. SPY overnight: 0.27 before, 0.98 since (0.03 at harsh costs). The two that did well since were flat for the seven years before; adding them now would be choosing on the test data. |
| 7 | 2026-12-04 | QQQ 0DTE options on QQQ's momentum signal (held up since May 2024, unlike SPY's): same grid as row 2, long calls/puts and credit spreads | 32 (pick-half winner tested) | Nov 2024 on | running |
