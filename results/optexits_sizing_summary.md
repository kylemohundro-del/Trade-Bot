# Study 61: bet size by option price, QQQ options seat

Real QQQ same-day quotes 2022-11-14 to 2026-12-04; halves split at 2024-11-22. Hourly entries as the live seat; the contract is watched every minute in between. r = profit per dollar paid. Rules fixed before the run (top of research_optexits.py).

| Rule | Trades | Avg r, first half | Avg r, second half | Avg r, Schwab costs (second half) | Exits by the rule |
|---|---|---|---|---|---|
| base: Study 28 seat | 638 | +0.175 | +0.142 | +0.117 | 0% |
| J: 1.5x when options cheap, 0.5x when expensive | 638 | +0.172 | +0.093 | +0.074 | 0% |
