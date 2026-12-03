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
| 4 | 2026-12-03 | 5-min ORB on top-20 Stocks in Play (paper rules) | 1 rule set x 3 cost tiers; run 2 adds 3 stop conventions | 2024 on | Run 1 FAIL: unseen Sharpe -1.66 realistic, -2.42 harsh. It also lost in the paper's own 2016-2023 sample (Sharpe -4.14 at the paper's costs vs 2.81 reported), so run 1 likely misreplicated: it counted any entry minute that touched the stop as a loss. Run 2 (three stop conventions, fresh equity per period): running |
