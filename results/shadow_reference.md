# Shadow test: the frozen rules against the ledger

Each rule in `shadow.py`, run over 2016 to 2026-12-04 (the last day the backtests saw) the way its study ran it: full-market prices, the study's size and costs. Beside it, the Sharpe on record for the registered trial it claims to be. Three numbers each: before May 2024 / since / since at harsh costs. A match means the shadow test scores the rule the ledger tested, so it adds no trials. Fingerprint 134ee37a2e7e.

| Rule | Registered trial | Shadow code | On record | |
|---|---|---|---|---|
| control: QQQ live rule | study71-pressure-filter / close location agrees (real) | 1.70 / 1.46 / 0.84 | 1.70 / 1.46 / 0.84 | matches |
| control: SPY live rule | study55-exits-spy / B: exit on a VWAP cross (real) | 1.42 / 0.81 / -0.20 | 1.42 / 0.81 / -0.20 | matches |
| control: XLK live rule | study55-exits-xlk / B: exit on a VWAP cross (real) | 0.99 / 0.97 / 0.39 | 0.99 / 0.97 / 0.39 | matches |
| control: SMH live rule | study55-exits-smh / B: exit on a VWAP cross (real) | 1.12 / 0.72 / 0.31 | 1.12 / 0.72 / 0.31 | matches |
| control: TSLA live rule | study55-exits-tsla / B: exit on a VWAP cross (real) | 1.70 / 1.24 / 0.97 | 1.70 / 1.24 / 0.97 | matches |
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
| IBS on four tech funds, $5k, held overnight | Dec 6 audit / Study 47 files | 1.10 / 1.02 / 0.88 | 1.10 / 1.02 / 0.88 | matches |
| QQQ hourly signal through TQQQ / SQQQ, a $10k cash account | Dec 6 audit / Study 47 files | 1.14 / 1.28 / 1.01 | 1.14 / 1.28 / 1.01 | matches |

**21 of 21 match.** (The TSLA control's harsh number is compared at 1 bp, the cost Study 55 used before single stocks moved to 3 bp.)

## What the backtest says each lead is worth, and how long fresh days would take to show it

At the bot's size on the shadow test's money, May 2024 to 2026-12-04, full-market pressure reading. "Return per unit of risk" is the Sharpe of the daily dollars. "Risk scale" is the live rule's daily swing divided by the lead's: the frozen number in `shadow.py` / the number measured here. The difference is the lead's dollars times its risk scale, minus the live rule's (a new seat: its own dollars). The last column: trading days at that pace before the total stands 2.5 standard errors clear of zero, which is what a reading needs.

| Lead | Lead per 40 days | Live rule per 40 days | Return per unit of risk: lead / live rule | Risk scale: frozen / measured | Difference at the same risk, per 40 days | A normal day's swing in it | Days to a verdict |
|---|---|---|---|---|---|---|---|
| SPY seat with the pressure filter | +$153 | +$119 | 0.93 / 0.72 | 1.00 / 1.014 DIFFERS | +$34 | $12 | 1,348 (5.3 years) |
| XLK seat with the pressure filter | +$233 | +$228 | 0.94 / 0.89 | 1.00 / 1.035 DIFFERS | +$4 | $21 | 229,028 (909 years) |
| SMH seat with the pressure filter | +$205 | +$191 | 0.80 / 0.72 | 1.00 / 1.038 DIFFERS | +$14 | $24 | 28,518 (113 years) |
| TSLA seat with the pressure filter | +$413 | +$356 | 1.46 / 1.24 | 1.00 / 1.016 DIFFERS | +$57 | $17 | 886 (3.5 years) |
| QQQ seat, no trading the day after a shock day (range over 2x normal) | +$3,662 | +$4,183 | 1.64 / 1.48 | 1.00 / 1.263 DIFFERS | -$521 | $687 | 17,360 (69 years) |
| QQQ seat, no trading the day after a shock day (range over 1.5x normal) | +$3,928 | +$4,183 | 1.86 / 1.48 | 1.00 / 1.337 DIFFERS | -$256 | $745 | 84,987 (337 years) |
| QQQ seat on its old rule (no minute exit, no pressure filter) | +$3,809 | +$4,183 | 1.34 / 1.48 | 1.00 / 0.996 ok | -$374 | $379 | 10,294 (41 years) |
| SPY seat without the minute exit | +$68 | +$119 | 0.39 / 0.72 | 1.00 / 0.940 DIFFERS | -$51 | $22 | 1,888 (7.5 years) |
| XLK seat without the minute exit | +$206 | +$228 | 0.77 / 0.89 | 1.00 / 0.962 DIFFERS | -$23 | $29 | 15,718 (62 years) |
| SMH seat without the minute exit | +$211 | +$191 | 0.77 / 0.72 | 1.00 / 0.961 DIFFERS | +$21 | $32 | 23,932 (95 years) |
| TSLA seat without the minute exit | +$334 | +$356 | 1.10 / 1.24 | 1.00 / 0.947 DIFFERS | -$22 | $40 | 31,800 (126 years) |
| QQQ seat deciding hourly, pressure filter, no minute exit | +$3,987 | +$4,183 | 1.51 / 1.48 | 1.00 / 1.071 DIFFERS | -$196 | $605 | 94,992 (377 years) |
| QQQ seat as paid real-time data would trade it | +$4,183 | +$4,183 | 1.48 / 1.48 | 1.00 / 1.000 ok | n/a | n/a | n/a: the same as the live rule on full-market prices (see results/rehearsal_250day.md) |
| TSLA VWAP band rule, a $5k seat | +$542 | new seat | 1.30 | n/a | +$542 | $165 | 929 (3.7 years) |
| IBS on four tech funds, $5k, held overnight | +$152 | new seat | 1.02 | n/a | +$152 | $59 | 1,528 (6.1 years) |
| QQQ hourly signal through TQQQ / SQQQ, a $10k cash account | +$458 | new seat | 1.28 | n/a | +$458 | $142 | 957 (3.8 years) |

## The scoreboard's rows

| Row | Difference at the same risk, per 40 days | A normal day's swing in it | Days to a verdict |
|---|---|---|---|
| Pressure filter on the SPY, XLK, SMH and TSLA seats | +$109 | $41 | 1,424 (5.7 years) |
| QQQ seat sits out the day after a shock day (range over 2x normal) | -$521 | $687 | 17,360 (69 years) |
| The same with a shock set at 1.5x normal | -$256 | $745 | 84,987 (337 years) |
| SPY, XLK, SMH and TSLA seats without the minute exit | -$75 | $74 | 9,711 (39 years) |
| QQQ seat on its old rule (no minute exit, no pressure filter) | -$374 | $379 | 10,294 (41 years) |
| QQQ seat deciding hourly, pressure filter, no minute exit | -$196 | $605 | 94,992 (377 years) |
| TSLA VWAP band rule, a $5k seat | +$542 | $165 | 929 (3.7 years) |
| IBS on four tech funds, $5k, held overnight | +$152 | $59 | 1,528 (6.1 years) |
| QQQ seat as paid real-time data would trade it | n/a | n/a | n/a: the same as the live rule on full-market prices (see results/rehearsal_250day.md) |
| For real money later: QQQ hourly through TQQQ / SQQQ, $10k cash | +$458 | $142 | 957 (3.8 years) |
