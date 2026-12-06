# Study 50: when to sell and when to add, QQQ options seat

Real QQQ same-day quotes 2022-11-14 to 2026-12-04; halves split at 2024-11-22. Hourly entries as the live seat; the contract is watched every minute in between. r = profit per dollar paid. Rules fixed before the run (top of research_optexits.py).

| Rule | Trades | Avg r, first half | Avg r, second half | Avg r, Schwab costs (second half) | Exits by the rule |
|---|---|---|---|---|---|
| base: Study 28 seat | 638 | +0.175 | +0.142 | +0.117 | 0% |
| A: stop at -30% | 638 | +0.122 | +0.026 | +0.009 | 71% |
| B: stop at -50% | 638 | +0.163 | +0.112 | +0.074 | 46% |
| C: take profit at +50% | 638 | +0.017 | +0.035 | +0.016 | 50% |
| D: take profit at +100% | 638 | +0.090 | +0.057 | +0.034 | 34% |
| E: stop -50%, take profit +100% | 638 | +0.086 | +0.058 | +0.028 | 75% |
| F: add one contract at +50% | 638 | -0.012 | -0.052 | -0.077 | 0% |
