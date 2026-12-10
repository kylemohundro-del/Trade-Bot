# Order flow from the tape: 176 tests (Studies 319 to 348)

QQQ, 1,605 days from 2020-07-01 to 2026-12-08 (958 before 2024-05-01, 647 since). Rules fixed before the run (top of research_flow.py). Fills from the tape: the last on-exchange print before 30 seconds after the decision; $0.0045 a share and half the measured spread (0.16 bp); harsh adds 1 bp. A rule that reads lit, big, sweep, odd or retail flow needs the $99 a month real-time plan to trade; one that reads iex flow does not. The tape's last print before each minute's close is within 3 bp of the minute bar's close at 100.0% of minutes (worst day 2025-04-10: 99.2%); its shares are 0.89 times the minute bars' on the middle day.

| Test | Round trips a day | Sharpe before May 2024 | Sharpe since | Since, harsh |
|---|---|---|---|---|
| LIVE QQQ at tape fills (reference) | 0.90 | 2.06 | 1.11 | 0.48 |
| LIVE QQQ at Studies 249-318's bar fills, same days (reference) | nan | 2.14 | 1.17 | 0.54 |
| 319 live rule, lit flow over 15 min, in place of pressure | 0.78 | 1.92 | 1.37 | 0.82 |
| 319 live rule, lit flow over 15 min, with pressure | 0.72 | 1.79 | 1.25 | 0.72 |
| 319 live rule, lit flow over 30 min, in place of pressure | 0.79 | 1.77 | 1.17 | 0.62 |
| 319 live rule, lit flow over 30 min, with pressure | 0.73 | 1.73 | 1.26 | 0.75 |
| 319 live rule, lit flow over 60 min, in place of pressure | 0.75 | 1.66 | 0.98 | 0.45 |
| 319 live rule, lit flow over 60 min, with pressure | 0.69 | 1.62 | 1.14 | 0.65 |
| 320 live rule, big flow over 15 min, in place of pressure | 0.78 | 1.55 | 1.15 | 0.59 |
| 320 live rule, big flow over 15 min, with pressure | 0.71 | 1.56 | 1.33 | 0.82 |
| 320 live rule, big flow over 30 min, in place of pressure | 0.78 | 1.60 | 1.06 | 0.49 |
| 320 live rule, big flow over 30 min, with pressure | 0.72 | 1.41 | 1.18 | 0.67 |
| 320 live rule, big flow over 60 min, in place of pressure | 0.73 | 1.54 | 0.85 | 0.31 |
| 320 live rule, big flow over 60 min, with pressure | 0.66 | 1.43 | 0.94 | 0.43 |
| 321 live rule, sweep flow over 15 min, in place of pressure | 0.77 | 1.97 | 1.31 | 0.74 |
| 321 live rule, sweep flow over 15 min, with pressure | 0.72 | 1.99 | 1.06 | 0.52 |
| 321 live rule, sweep flow over 30 min, in place of pressure | 0.78 | 2.11 | 1.44 | 0.88 |
| 321 live rule, sweep flow over 30 min, with pressure | 0.72 | 2.16 | 1.33 | 0.81 |
| 321 live rule, sweep flow over 60 min, in place of pressure | 0.75 | 1.79 | 1.33 | 0.79 |
| 321 live rule, sweep flow over 60 min, with pressure | 0.70 | 1.68 | 1.37 | 0.87 |
| 322 live rule, with the odd flow over 15 min, in place of pressure | 0.73 | 1.86 | 1.01 | 0.49 |
| 322 live rule, against the odd flow over 15 min, in place of pressure | 0.67 | 1.48 | 1.30 | 0.64 |
| 322 live rule, with the odd flow over 30 min, in place of pressure | 0.74 | 1.79 | 1.14 | 0.63 |
| 322 live rule, against the odd flow over 30 min, in place of pressure | 0.62 | 1.65 | 1.09 | 0.42 |
| 322 live rule, with the odd flow over 60 min, in place of pressure | 0.70 | 1.76 | 0.96 | 0.47 |
| 322 live rule, against the odd flow over 60 min, in place of pressure | 0.59 | 1.27 | 1.04 | 0.39 |
| 323 live rule, with the retail flow over 15 min, in place of pressure | 0.68 | 1.97 | 0.84 | 0.25 |
| 323 live rule, against the retail flow over 15 min, in place of pressure | 0.70 | 1.45 | 1.07 | 0.50 |
| 323 live rule, with the retail flow over 30 min, in place of pressure | 0.68 | 1.62 | 0.98 | 0.36 |
| 323 live rule, against the retail flow over 30 min, in place of pressure | 0.68 | 1.59 | 0.83 | 0.28 |
| 323 live rule, with the retail flow over 60 min, in place of pressure | 0.63 | 1.98 | 0.79 | 0.21 |
| 323 live rule, against the retail flow over 60 min, in place of pressure | 0.65 | 1.37 | 0.90 | 0.35 |
| 324 live rule, iex flow over 15 min, in place of pressure | 0.76 | 1.70 | 0.81 | 0.25 |
| 324 live rule, iex flow over 15 min, with pressure | 0.68 | 1.48 | 0.98 | 0.47 |
| 324 live rule, iex flow over 30 min, in place of pressure | 0.77 | 2.03 | 0.96 | 0.41 |
| 324 live rule, iex flow over 30 min, with pressure | 0.70 | 1.86 | 1.01 | 0.49 |
| 324 live rule, iex flow over 60 min, in place of pressure | 0.74 | 1.61 | 1.13 | 0.58 |
| 324 live rule, iex flow over 60 min, with pressure | 0.68 | 1.48 | 1.08 | 0.57 |
| 325 live rule, lit, big and sweep all agree over 30 min, in place of pressure | 0.61 | 1.50 | 1.00 | 0.53 |
| 325 live rule, lit, big and sweep all agree over 30 min, with pressure | 0.57 | 1.25 | 1.01 | 0.57 |
| 325 live rule, two of lit, big, sweep agree over 30 min, in place of pressure | 0.79 | 1.87 | 1.15 | 0.59 |
| 325 live rule, two of lit, big, sweep agree over 30 min, with pressure | 0.73 | 1.89 | 1.21 | 0.69 |
| 326 live rule, lit flow over 30 min beyond 0.02, in place of pressure | 0.67 | 1.56 | 1.40 | 0.92 |
| 326 live rule, lit flow over 30 min beyond 0.02, with pressure | 0.63 | 1.43 | 1.42 | 0.97 |
| 326 live rule, lit flow over 30 min beyond 0.05, in place of pressure | 0.50 | 1.12 | 1.17 | 0.77 |
| 326 live rule, lit flow over 30 min beyond 0.05, with pressure | 0.47 | 1.25 | 1.23 | 0.86 |
| 326 live rule, lit flow over 30 min beyond 0.1, in place of pressure | 0.21 | 1.74 | 0.53 | 0.24 |
| 326 live rule, lit flow over 30 min beyond 0.1, with pressure | 0.20 | 1.71 | 0.59 | 0.32 |
| 327 live rule, also sell when lit flow over 5 min is against by 0.1 | 2.23 | 0.06 | 0.31 | -2.07 |
| 327 live rule, also sell when lit flow over 5 min is against by 0.2 | 1.65 | 1.27 | 0.60 | -0.73 |
| 327 live rule, also sell when lit flow over 5 min is against by 0.3 | 1.19 | 1.72 | 0.81 | -0.10 |
| 327 live rule, also sell when lit flow over 15 min is against by 0.1 | 1.59 | 1.61 | 0.73 | -0.53 |
| 327 live rule, also sell when lit flow over 15 min is against by 0.2 | 1.07 | 1.86 | 0.74 | -0.07 |
| 327 live rule, also sell when lit flow over 15 min is against by 0.3 | 0.92 | 2.01 | 1.06 | 0.42 |
| 328 live rule, also sell when big-print flow over 15 min is against by 0.2 | 2.15 | 0.66 | 0.68 | -1.43 |
| 328 live rule, also sell when big-print flow over 15 min is against by 0.4 | 1.84 | 1.22 | 0.52 | -1.16 |
| 328 live rule, also sell when sweep flow over 5 min is against by 0.2 | 1.80 | 0.93 | 0.98 | -0.49 |
| 328 live rule, also sell when sweep flow over 5 min is against by 0.4 | 1.07 | 1.97 | 0.86 | 0.07 |
| 328 live rule, also sell when big-print or sweep flow is against by 0.2 | 2.28 | -0.02 | 0.51 | -1.79 |
| 328 live rule, also sell when big-print or sweep flow is against by 0.4 | 1.87 | 1.15 | 0.44 | -1.30 |
| 329 live rule, a VWAP cross sells only if lit flow over 15 min is not with the position by 0 | 0.89 | 2.04 | 1.08 | 0.45 |
| 329 live rule, a VWAP cross sells only if lit flow over 15 min is not with the position by 0.05 | 0.90 | 2.06 | 1.09 | 0.47 |
| 329 live rule, a VWAP cross sells only if lit flow over 15 min is not with the position by 0.1 | 0.90 | 2.06 | 1.09 | 0.46 |
| 329 live rule, a VWAP cross sells only if lit flow over 30 min is not with the position by 0 | 0.88 | 2.10 | 0.96 | 0.35 |
| 329 live rule, a VWAP cross sells only if lit flow over 30 min is not with the position by 0.05 | 0.89 | 2.08 | 1.12 | 0.50 |
| 329 live rule, a VWAP cross sells only if lit flow over 30 min is not with the position by 0.1 | 0.90 | 2.06 | 1.10 | 0.48 |
| 330 live rule, half size when lit flow over 15 min is not on the entry's side | 0.90 | 1.92 | 1.15 | 0.58 |
| 330 live rule, half size when lit flow over 30 min is not on the entry's side | 0.90 | 1.96 | 1.18 | 0.62 |
| 330 live rule, half size when lit flow over 60 min is not on the entry's side | 0.90 | 1.94 | 1.09 | 0.54 |
| 330 live rule, half size when big flow over 15 min is not on the entry's side | 0.90 | 1.67 | 1.32 | 0.72 |
| 330 live rule, half size when big flow over 30 min is not on the entry's side | 0.90 | 1.84 | 1.29 | 0.68 |
| 330 live rule, half size when big flow over 60 min is not on the entry's side | 0.90 | 1.85 | 1.05 | 0.45 |
| 331 live rule, first half hour's lit flow beyond 0, with pressure | 0.52 | 1.34 | 0.40 | -0.05 |
| 331 live rule, first half hour's lit flow beyond 0.02, with pressure | 0.41 | 1.04 | 0.28 | -0.13 |
| 331 live rule, first half hour's big flow beyond 0, with pressure | 0.44 | 1.24 | 0.61 | 0.19 |
| 331 live rule, first half hour's big flow beyond 0.02, with pressure | 0.44 | 1.30 | 0.61 | 0.19 |
| 331 live rule, first half hour's sweep flow beyond 0, with pressure | 0.55 | 1.91 | 0.77 | 0.30 |
| 331 live rule, first half hour's sweep flow beyond 0.02, with pressure | 0.39 | 1.76 | 0.74 | 0.37 |
| 332 live rule, lit flow since the open, in place of pressure | 0.67 | 1.61 | 0.35 | -0.14 |
| 332 live rule, lit flow since the open, with pressure | 0.62 | 1.54 | 0.49 | 0.04 |
| 332 live rule, big flow since the open, in place of pressure | 0.50 | 1.13 | 0.61 | 0.12 |
| 332 live rule, big flow since the open, with pressure | 0.46 | 1.07 | 0.73 | 0.28 |
| 332 live rule, sweep flow since the open, in place of pressure | 0.70 | 1.67 | 0.88 | 0.35 |
| 332 live rule, sweep flow since the open, with pressure | 0.65 | 1.68 | 0.85 | 0.37 |
| 333 flow momentum, 5-min lit flow beyond 0.1, exit when the 15-min flow turns | 8.84 | -1.42 | -1.70 | -6.62 |
| 333 flow momentum, 5-min lit flow beyond 0.1, exit on a close through VWAP | 5.06 | 1.04 | 0.34 | -2.20 |
| 333 flow momentum, 5-min lit flow beyond 0.2, exit when the 15-min flow turns | 5.54 | -1.37 | -1.64 | -5.23 |
| 333 flow momentum, 5-min lit flow beyond 0.2, exit on a close through VWAP | 3.67 | 0.76 | -0.02 | -2.17 |
| 333 flow momentum, 5-min lit flow beyond 0.3, exit when the 15-min flow turns | 2.44 | -0.81 | -1.33 | -4.10 |
| 333 flow momentum, 5-min lit flow beyond 0.3, exit on a close through VWAP | 1.93 | 0.41 | -0.36 | -2.07 |
| 334 sweep burst, 3 times the average minute, hold 5 min | 0.21 | -0.45 | -0.64 | -2.30 |
| 334 sweep burst, 3 times the average minute, hold 30 min | 0.20 | -0.98 | -0.56 | -1.55 |
| 334 sweep burst, 3 times the average minute, hold to a close through VWAP | 0.18 | 0.55 | -0.70 | -1.43 |
| 334 sweep burst, 5 times the average minute, hold 5 min | 0.03 | -0.14 | -0.19 | -1.45 |
| 334 sweep burst, 5 times the average minute, hold 30 min | 0.03 | -0.14 | -0.87 | -1.24 |
| 334 sweep burst, 5 times the average minute, hold to a close through VWAP | 0.03 | -0.03 | -0.30 | -0.60 |
| 335 big-print burst, 3 times the average minute, hold 5 min | 4.20 | -1.52 | -1.18 | -8.32 |
| 335 big-print burst, 3 times the average minute, hold 30 min | 2.94 | -0.15 | -0.99 | -3.82 |
| 335 big-print burst, 3 times the average minute, hold to a close through VWAP | 2.34 | 0.99 | -0.30 | -2.08 |
| 335 big-print burst, 5 times the average minute, hold 5 min | 1.61 | -0.47 | -0.37 | -4.80 |
| 335 big-print burst, 5 times the average minute, hold 30 min | 1.33 | -0.06 | 0.42 | -1.40 |
| 335 big-print burst, 5 times the average minute, hold to a close through VWAP | 1.16 | 0.55 | 0.04 | -1.19 |
| 336 absorption, 15-min lit flow beyond 0.05 with no move, hold 15 min | 6.16 | -1.51 | -0.81 | -6.18 |
| 336 absorption, 15-min lit flow beyond 0.05 with no move, hold to a close through VWAP | 4.15 | 1.13 | -0.03 | -2.44 |
| 336 absorption, 15-min lit flow beyond 0.1 with no move, hold 15 min | 2.94 | -1.34 | -0.68 | -4.77 |
| 336 absorption, 15-min lit flow beyond 0.1 with no move, hold to a close through VWAP | 2.24 | 0.83 | -0.50 | -2.57 |
| 336 absorption, 15-min lit flow beyond 0.2 with no move, hold 15 min | 0.44 | 0.24 | -0.45 | -2.82 |
| 336 absorption, 15-min lit flow beyond 0.2 with no move, hold to a close through VWAP | 0.39 | 1.11 | -0.40 | -1.58 |
| 337 exhaustion, new 30-min extreme with 5-min lit flow 0 the other way, hold 15 min | 4.49 | -0.44 | -1.45 | -5.38 |
| 337 exhaustion, new 30-min extreme with 5-min lit flow 0 the other way, hold 30 min | 3.79 | -0.55 | -1.37 | -4.05 |
| 337 exhaustion, new 30-min extreme with 5-min lit flow 0.1 the other way, hold 15 min | 1.53 | -0.04 | -2.45 | -5.27 |
| 337 exhaustion, new 30-min extreme with 5-min lit flow 0.1 the other way, hold 30 min | 1.41 | -0.61 | -1.27 | -3.48 |
| 337 exhaustion, new 30-min extreme with 5-min lit flow 0.2 the other way, hold 15 min | 0.37 | -0.62 | -1.27 | -3.05 |
| 337 exhaustion, new 30-min extreme with 5-min lit flow 0.2 the other way, hold 30 min | 0.36 | -0.64 | -1.09 | -2.46 |
| 338 with retail flow over 30 min beyond 0.1, hold 30 min | 4.86 | -0.98 | -1.68 | -4.89 |
| 338 against retail flow over 30 min beyond 0.1, hold 30 min | 4.86 | -0.68 | 0.13 | -3.04 |
| 338 with retail flow over 30 min beyond 0.2, hold 30 min | 2.23 | 0.12 | -0.93 | -3.37 |
| 338 against retail flow over 30 min beyond 0.2, hold 30 min | 2.23 | -1.32 | -0.25 | -2.66 |
| 338 with retail flow over 30 min beyond 0.3, hold 30 min | 0.65 | -0.27 | 0.66 | -1.06 |
| 338 against retail flow over 30 min beyond 0.3, hold 30 min | 0.65 | -0.45 | -1.46 | -2.98 |
| 339 at 9:45, the open's lit flow beyond 0, to 15:55 | 1.00 | -0.55 | 0.57 | 0.21 |
| 339 at 9:45, the open's lit flow beyond 0, to a close through VWAP | 1.00 | -0.26 | 0.10 | -1.22 |
| 339 at 9:45, the open's lit flow beyond 0.02, to 15:55 | 0.89 | -0.66 | 0.69 | 0.37 |
| 339 at 9:45, the open's lit flow beyond 0.02, to a close through VWAP | 0.89 | -0.37 | -0.16 | -1.43 |
| 339 at 9:45, the open's lit flow beyond 0.05, to 15:55 | 0.71 | -0.94 | 0.76 | 0.49 |
| 339 at 9:45, the open's lit flow beyond 0.05, to a close through VWAP | 0.71 | -0.65 | 0.15 | -0.81 |
| 340 at 13:00, lunch's lit flow beyond 0, to 15:55 | 1.00 | -1.08 | 0.37 | -0.26 |
| 340 at 13:00, lunch's lit flow beyond 0, to a close through VWAP | 1.00 | 0.60 | 0.09 | -0.87 |
| 340 at 13:00, lunch's lit flow beyond 0.02, to 15:55 | 0.71 | -1.28 | 0.58 | 0.06 |
| 340 at 13:00, lunch's lit flow beyond 0.02, to a close through VWAP | 0.71 | 0.43 | 0.30 | -0.46 |
| 340 at 13:00, lunch's lit flow beyond 0.05, to 15:55 | 0.35 | -0.32 | 0.91 | 0.57 |
| 340 at 13:00, lunch's lit flow beyond 0.05, to a close through VWAP | 0.35 | 1.11 | 0.42 | -0.06 |
| 341 at 15:00, the last half hour's lit flow beyond 0, to 15:55 | 1.00 | 0.78 | -1.18 | -2.24 |
| 341 at 15:00, the last half hour's lit flow beyond 0.02, to 15:55 | 0.77 | 0.13 | -1.31 | -2.22 |
| 341 at 15:00, the last half hour's lit flow beyond 0.05, to 15:55 | 0.47 | 0.59 | -1.23 | -2.01 |
| 341 at 15:00, the last half hour's big flow beyond 0, to 15:55 | 1.00 | 0.82 | -1.09 | -2.15 |
| 341 at 15:00, the last half hour's big flow beyond 0.02, to 15:55 | 0.95 | 0.75 | -0.93 | -1.98 |
| 341 at 15:00, the last half hour's big flow beyond 0.05, to 15:55 | 0.88 | 0.91 | -0.74 | -1.78 |
| 342 at VWAP, 15-min lit flow beyond 0.05, hold 30 min | 2.16 | -0.41 | -0.18 | -2.29 |
| 342 at VWAP, 15-min lit flow beyond 0.05, hold until the 15-min flow turns | 2.45 | -0.77 | -0.14 | -2.64 |
| 342 at VWAP, 15-min lit flow beyond 0.1, hold 30 min | 1.31 | -0.41 | 0.25 | -1.68 |
| 342 at VWAP, 15-min lit flow beyond 0.1, hold until the 15-min flow turns | 1.40 | -0.38 | -0.03 | -1.79 |
| 342 at VWAP, 15-min lit flow beyond 0.2, hold 30 min | 0.29 | -0.22 | -0.67 | -1.82 |
| 342 at VWAP, 15-min lit flow beyond 0.2, hold until the 15-min flow turns | 0.29 | -0.40 | -0.56 | -1.84 |
| 343 one-minute lit flow beyond 0.3 on twice the shares, hold 1 min | 1.26 | -1.30 | -1.20 | -5.88 |
| 343 one-minute lit flow beyond 0.3 on twice the shares, hold 3 min | 1.16 | 0.05 | -1.00 | -4.79 |
| 343 one-minute lit flow beyond 0.3 on twice the shares, hold 5 min | 1.11 | -0.60 | -1.03 | -4.24 |
| 343 one-minute lit flow beyond 0.5 on twice the shares, hold 1 min | 0.26 | -0.30 | -1.41 | -4.65 |
| 343 one-minute lit flow beyond 0.5 on twice the shares, hold 3 min | 0.26 | 0.25 | -0.86 | -3.51 |
| 343 one-minute lit flow beyond 0.5 on twice the shares, hold 5 min | 0.25 | -0.10 | -0.54 | -2.87 |
| 344 fitted flow reader over 5 min, forecast above 1 x cost | 17.32 | -4.37 | -2.98 | -14.52 |
| 344 fitted flow reader over 5 min, forecast above 2 x cost | 4.17 | -1.99 | -0.92 | -7.41 |
| 344 fitted flow reader over 5 min, forecast above 3 x cost | 0.81 | -0.16 | -0.20 | -2.34 |
| 344 fitted flow reader over 15 min, forecast above 1 x cost | 10.63 | -3.17 | -0.07 | -6.08 |
| 344 fitted flow reader over 15 min, forecast above 2 x cost | 7.98 | -2.49 | -1.42 | -7.09 |
| 344 fitted flow reader over 15 min, forecast above 3 x cost | 4.97 | -1.84 | -0.07 | -4.77 |
| 345 live rule, fitted 30-min forecast on the entry's side, in place of pressure | 0.70 | 1.95 | 1.14 | 0.57 |
| 345 live rule, fitted 30-min forecast on the entry's side, with pressure | 0.62 | 1.66 | 1.32 | 0.80 |
| 345 live rule, fitted 30-min forecast beyond the round-trip cost, in place of pressure | 0.58 | 1.68 | 1.02 | 0.41 |
| 345 live rule, fitted 30-min forecast beyond the round-trip cost, with pressure | 0.50 | 1.60 | 1.17 | 0.59 |
| 346 live rule, entries on a small pullback, wait up to 30 s, 5 s delay | 0.90 | 1.93 | 1.12 | 0.49 |
| 346 live rule, entries on a small pullback, wait up to 30 s, 25 s delay | 0.90 | 2.07 | 1.10 | 0.47 |
| 346 live rule, entries on a small pullback, wait up to 60 s, 5 s delay | 0.90 | 1.93 | 1.12 | 0.49 |
| 346 live rule, entries on a small pullback, wait up to 60 s, 25 s delay | 0.90 | 2.08 | 1.10 | 0.47 |
| 346 live rule, entries on a small pullback, wait up to 120 s, 5 s delay | 0.90 | 1.93 | 1.12 | 0.49 |
| 346 live rule, entries on a small pullback, wait up to 120 s, 25 s delay | 0.90 | 2.08 | 1.10 | 0.47 |
| 347 15-second lit flow burst, hold 30 s, 5 s delay | 2.80 | -5.04 | -5.16 | -9.62 |
| 347 15-second lit flow burst, hold 30 s, 25 s delay | 2.74 | -5.02 | -4.35 | -9.80 |
| 347 15-second lit flow burst, hold 60 s, 5 s delay | 2.72 | -3.78 | -3.29 | -9.34 |
| 347 15-second lit flow burst, hold 60 s, 25 s delay | 2.67 | -3.08 | -3.42 | -9.10 |
| 347 15-second lit flow burst, hold 180 s, 5 s delay | 2.52 | -2.09 | -2.32 | -7.90 |
| 347 15-second lit flow burst, hold 180 s, 25 s delay | 2.50 | -1.89 | -2.23 | -8.05 |
| 348 live rule, exits on a small bounce, wait up to 30 s, 5 s delay | 0.90 | 2.08 | 1.10 | 0.47 |
| 348 live rule, exits on a small bounce, wait up to 30 s, 25 s delay | 0.90 | 2.03 | 1.08 | 0.45 |
| 348 live rule, exits on a small bounce, wait up to 60 s, 5 s delay | 0.90 | 2.08 | 1.10 | 0.47 |
| 348 live rule, exits on a small bounce, wait up to 60 s, 25 s delay | 0.90 | 2.03 | 1.08 | 0.46 |
| 348 live rule, exits on a small bounce, wait up to 120 s, 5 s delay | 0.90 | 2.08 | 1.10 | 0.47 |
| 348 live rule, exits on a small bounce, wait up to 120 s, 25 s delay | 0.90 | 2.03 | 1.08 | 0.46 |
