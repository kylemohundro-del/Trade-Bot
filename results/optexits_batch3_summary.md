# Study 199: five entry and exit changes, QQQ options seat

Real QQQ same-day quotes 2022-11-14 to 2026-12-04; halves split at 2024-11-22. Hourly entries as the live seat; the contract is watched every minute in between. r = profit per dollar paid. Rules fixed before the run (top of research_optexits.py).

| Rule | Trades | Avg r, first half | Avg r, second half | Avg r, Schwab costs (second half) | Exits by the rule |
|---|---|---|---|---|---|
| base: Study 28 seat | 638 | +0.175 | +0.142 | +0.117 | 0% |
| P: skip the day after a shock | 601 | +0.198 | +0.141 | +0.115 | 0% |
| Q: low volatility only | 372 | +0.208 | +0.114 | +0.084 | 0% |
| R: entries at 10:00 and 11:00 | 394 | +0.139 | +0.189 | +0.168 | 0% |
| S: with the 10:00 side | 309 | +0.166 | +0.201 | +0.178 | 0% |
| T: sold at 15:00 | 577 | +0.126 | +0.098 | +0.076 | 0% |
