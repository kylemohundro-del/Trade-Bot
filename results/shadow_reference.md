# Shadow test: the frozen rules against the ledger

Each rule in `shadow.py`, run over 2016 to today the way its study ran it (full-market prices, the study's size and costs), beside the Sharpe on record for the registered trial it claims to be. Three numbers each: before May 2024 / since / since at harsh costs. A match means the shadow test scores the rule the ledger tested. Fingerprint 255337c36244.

| Rule | Registered trial | Shadow code | On record | |
|---|---|---|---|---|
| control: QQQ live rule | study71-pressure-filter / close location agrees (real) | 1.70 / 1.46 / 0.84 | 1.70 / 1.46 / 0.84 | matches |
| control: SPY live rule | study55-exits-spy / B: exit on a VWAP cross (real) | 1.42 / 0.81 / -0.20 | 1.42 / 0.81 / -0.20 | matches |
| control: XLK live rule | study55-exits-xlk / B: exit on a VWAP cross (real) | 0.99 / 0.97 / 0.39 | 0.99 / 0.97 / 0.39 | matches |
| control: SMH live rule | study55-exits-smh / B: exit on a VWAP cross (real) | 1.12 / 0.72 / 0.31 | 1.12 / 0.72 / 0.31 | matches |
| control: TSLA live rule | study55-exits-tsla / B: exit on a VWAP cross (real) | 1.70 / 1.24 / 0.43 | 1.70 / 1.24 / 0.97 | DIFFERS |
| SPY seat with the pressure filter | study81-pressure-other / SPY: close location agrees (real) | 1.41 / 1.04 / 0.13 | 1.41 / 1.04 / 0.13 | matches |
| XLK seat with the pressure filter | study81-pressure-other / XLK: close location agrees (real) | 1.15 / 1.04 / 0.52 | 1.15 / 1.04 / 0.52 | matches |
| SMH seat with the pressure filter | study81-pressure-other / SMH: close location agrees (real) | 1.04 / 0.81 / 0.43 | 1.04 / 0.81 / 0.43 | matches |
| TSLA seat with the pressure filter | study81-pressure-other / TSLA: close location agrees (real) | 1.62 / 1.46 / 0.70 | 1.62 / 1.46 / 0.70 | matches |
| QQQ seat, no trading the day after a shock day (range over 2x normal) | study129-skip-after-shock / skip after a 2x-range day (real) | 1.85 / 1.61 / 0.95 | 1.85 / 1.61 / 0.95 | matches |
| QQQ seat, no trading the day after a shock day (range over 1.5x normal) | study186-204-zoo3-leads-intraday / 188 shock 1.5x (real) | 1.88 / 1.74 / 1.12 | 1.88 / 1.74 / 1.12 | matches |
| QQQ seat on its old rule (no minute exit, no pressure filter) | study219-223-zoo6-freq-0 / 220 QQQ no minute exit (real) | 1.59 / 1.32 / 0.76 | 1.59 / 1.32 / 0.76 | matches |
| SPY seat without the minute exit | study219-223-zoo6-freq-0 / 220 SPY no minute exit (real) | 1.26 / 0.50 / -0.34 | 1.26 / 0.50 / -0.34 | matches |
| XLK seat without the minute exit | study219-223-zoo6-freq-0 / 220 XLK no minute exit (real) | 0.99 / 0.82 / 0.35 | 0.99 / 0.82 / 0.35 | matches |
| SMH seat without the minute exit | study219-223-zoo6-freq-1 / 220 SMH no minute exit (real) | 1.26 / 0.75 / 0.42 | 1.26 / 0.75 / 0.42 | matches |
| TSLA seat without the minute exit | study9-megacaps / TSLA momentum | 1.61 / 1.10 / 0.44 | 1.61 / 1.10 / n/a | matches |
| QQQ seat deciding hourly, pressure filter, no minute exit | study98-hourly-press / hourly + pressure (real) | 1.67 / 1.41 / 1.01 | 1.67 / 1.41 / 1.01 | matches |
| QQQ seat as paid real-time data would trade it | study71-pressure-filter / close location agrees (real) | 1.70 / 1.46 / 0.84 | 1.70 / 1.46 / 0.84 | matches |
| TSLA VWAP band rule, a $5k seat | study138-185-zoo2-intraday / 178 VWAP band trend TSLA (real) | 1.63 / 1.30 / 0.45 | 1.63 / 1.30 / 0.45 | matches |
| IBS on four tech funds, $5k, held overnight | audit file | 1.10 / 1.02 / 0.88 | 1.10 / 1.02 / 0.88 | matches |
| QQQ hourly signal through TQQQ / SQQQ, a $10k cash account | audit file | 1.14 / 1.28 / 1.01 | 1.14 / 1.28 / 1.01 | matches |

20 of 21 match.

## What the backtest says each lead is worth

At the bot's size on the shadow test's money, May 2024 to today, full-market pressure reading. Per day: the lead's dollars minus the live rule's (a new seat: its own dollars). The last column is how many trading days at that pace it takes for the total to stand 2.5 standard errors clear of zero.

| Lead | Per 40 days | A normal day's swing | Days before luck can be ruled out |
|---|---|---|---|
| SPY seat with the pressure filter | +$34 | $12 | 1,348 (about 5.3 years) |
| XLK seat with the pressure filter | +$4 | $21 | 229,028 (about 908.8 years) |
| SMH seat with the pressure filter | +$14 | $24 | 28,518 (about 113.2 years) |
| TSLA seat with the pressure filter | +$57 | $17 | 886 (about 3.5 years) |
| QQQ seat, no trading the day after a shock day (range over 2x normal) | -$521 | $687 | 17,360 (about 68.9 years) |
| QQQ seat, no trading the day after a shock day (range over 1.5x normal) | -$256 | $745 | 84,987 (about 337.2 years) |
| QQQ seat on its old rule (no minute exit, no pressure filter) | -$374 | $379 | 10,294 (about 40.8 years) |
| SPY seat without the minute exit | -$51 | $22 | 1,888 (about 7.5 years) |
| XLK seat without the minute exit | -$23 | $29 | 15,718 (about 62.4 years) |
| SMH seat without the minute exit | +$21 | $32 | 23,932 (about 95.0 years) |
| TSLA seat without the minute exit | -$22 | $40 | 31,800 (about 126.2 years) |
| QQQ seat deciding hourly, pressure filter, no minute exit | -$196 | $605 | 94,992 (about 377.0 years) |
| QQQ seat as paid real-time data would trade it | n/a | n/a | n/a: the same as the live rule on full-market prices (see results/rehearsal_250day.md) |
| TSLA VWAP band rule, a $5k seat | +$542 | $165 | 929 (about 3.7 years) |
| IBS on four tech funds, $5k, held overnight | +$152 | $59 | 1,528 (about 6.1 years) |
| QQQ hourly signal through TQQQ / SQQQ, a $10k cash account | +$458 | $142 | 957 (about 3.8 years) |
