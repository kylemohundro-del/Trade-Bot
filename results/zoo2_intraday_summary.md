# Zoo 2, intraday: 78 strategies

Rules fixed before the run (top of research_zoo2.py). Split at 2024-05-01. Turnover = average daily change in position (daily) or orders a day (intraday).

| Strategy | Sharpe before May 2024 | Sharpe since | Since, harsh | Turnover |
|---|---|---|---|---|
| 166 EMA 9/21 + VWAP QQQ | -0.56 | -0.22 | nan | 26.21 |
| 166 EMA 9/21 + VWAP SPY | -1.28 | 0.10 | nan | 26.92 |
| 166 EMA 9/21 + VWAP XLK | -3.80 | -0.08 | nan | 26.71 |
| 166 EMA 9/21 + VWAP SMH | -0.74 | 0.10 | nan | 26.19 |
| 166 EMA 9/21 + VWAP TSLA | 0.71 | 0.89 | nan | 25.77 |
| 167 minute RSI(14) QQQ | -0.87 | -0.18 | -0.99 | 1.32 |
| 167 minute RSI(14) SPY | -0.41 | -0.49 | -1.63 | 1.37 |
| 167 minute RSI(14) XLK | -0.77 | -0.12 | -0.77 | 1.28 |
| 167 minute RSI(14) SMH | -0.70 | 0.36 | -0.14 | 1.35 |
| 167 minute RSI(14) TSLA | 0.06 | 0.02 | -1.01 | 1.17 |
| 168 5-min Bollinger breakout QQQ | 0.07 | 0.02 | -1.18 | 3.44 |
| 168 5-min Bollinger breakout SPY | -0.13 | 0.63 | -0.91 | 3.57 |
| 168 5-min Bollinger breakout XLK | -0.56 | -0.66 | -1.70 | 3.46 |
| 168 5-min Bollinger breakout SMH | 0.32 | -0.32 | -1.00 | 3.38 |
| 168 5-min Bollinger breakout TSLA | 0.78 | 0.17 | -1.20 | 3.36 |
| 169 15-min opening range SPY | 0.48 | 1.17 | 0.05 | 2.00 |
| 169 15-min opening range XLK | -0.03 | 0.53 | -0.04 | 1.99 |
| 169 15-min opening range SMH | 0.65 | 0.96 | 0.60 | 1.97 |
| 169 15-min opening range TSLA | 1.29 | 0.49 | -0.22 | 1.96 |
| 170 lunch fade QQQ | 0.45 | 0.27 | -0.36 | 0.70 |
| 170 lunch fade SPY | -0.23 | -0.49 | -1.26 | 0.62 |
| 170 lunch fade XLK | 0.23 | -0.50 | -0.95 | 0.68 |
| 170 lunch fade SMH | -0.29 | 0.33 | 0.03 | 0.63 |
| 170 lunch fade TSLA | -0.65 | 0.36 | -0.23 | 0.67 |
| 171 power hour QQQ | 0.70 | -0.23 | -1.35 | 2.00 |
| 171 power hour SPY | 0.35 | 0.05 | -1.33 | 2.00 |
| 171 power hour XLK | 0.30 | -0.59 | -1.50 | 1.99 |
| 171 power hour SMH | 0.46 | -0.86 | -1.53 | 1.99 |
| 171 power hour TSLA | 0.91 | -0.02 | -1.40 | 2.00 |
| 172 VWAP reversion all day QQQ | -0.99 | -0.33 | -0.73 | 1.23 |
| 172 VWAP reversion all day XLK | -1.11 | -0.77 | -1.08 | 1.18 |
| 172 VWAP reversion all day SMH | -1.06 | -0.09 | -0.28 | 0.99 |
| 172 VWAP reversion all day TSLA | -1.01 | -0.97 | -1.39 | 1.16 |
| 173 first-hour range breakout QQQ | 0.50 | 0.31 | -0.26 | 1.88 |
| 173 first-hour range breakout SPY | 0.40 | 1.01 | 0.14 | 1.92 |
| 173 first-hour range breakout XLK | 0.19 | 1.00 | 0.57 | 1.81 |
| 173 first-hour range breakout SMH | 0.74 | 0.92 | 0.62 | 1.75 |
| 173 first-hour range breakout TSLA | 1.84 | 0.48 | -0.13 | 1.66 |
| 174 gap and go QQQ | 0.88 | 1.10 | 0.80 | 0.33 |
| 174 gap and go SPY | 0.78 | 0.74 | 0.20 | 0.37 |
| 174 gap and go XLK | 1.09 | 0.66 | 0.36 | 0.35 |
| 174 gap and go SMH | 0.41 | -0.02 | -0.26 | 0.38 |
| 174 gap and go TSLA | 0.08 | -0.07 | -0.59 | 0.26 |
| 175 semis lead QQQ | -0.06 | -0.25 | -1.73 | 8.66 |
| 176 Williams breakout XLK | 0.84 | 1.48 | 1.19 | 1.43 |
| 176 Williams breakout SMH | 0.47 | 1.55 | 1.34 | 1.48 |
| 176 Williams breakout TSLA | 1.15 | 0.80 | 0.42 | 1.46 |
| 177 prior-day high/low breakout XLK | 0.24 | 0.69 | -0.18 | 3.29 |
| 177 prior-day high/low breakout SMH | 1.14 | 0.71 | 0.04 | 3.23 |
| 177 prior-day high/low breakout TSLA | 1.62 | 0.70 | -0.34 | 2.85 |
| 178 VWAP band trend QQQ | 1.03 | 0.48 | -0.37 | 3.57 |
| 178 VWAP band trend SPY | 0.60 | 0.94 | -0.19 | 3.60 |
| 178 VWAP band trend XLK | 0.05 | 0.67 | -0.02 | 3.55 |
| 178 VWAP band trend SMH | 0.93 | 0.16 | -0.30 | 3.25 |
| 178 VWAP band trend TSLA | 1.63 | 1.30 | 0.45 | 3.23 |
| 179 5-min Keltner breakout QQQ | 0.53 | 0.41 | -0.43 | 2.79 |
| 179 5-min Keltner breakout SPY | 0.61 | 1.10 | -0.09 | 2.80 |
| 179 5-min Keltner breakout XLK | -0.22 | 0.29 | -0.45 | 2.92 |
| 179 5-min Keltner breakout SMH | 0.40 | -0.19 | -0.69 | 3.02 |
| 179 5-min Keltner breakout TSLA | 0.62 | 0.75 | -0.14 | 2.48 |
| 180 5-min MACD QQQ | 0.10 | 0.19 | -1.83 | 8.62 |
| 180 5-min MACD SPY | 0.20 | 0.79 | -1.74 | 8.72 |
| 180 5-min MACD XLK | -0.59 | 0.12 | -1.54 | 8.59 |
| 180 5-min MACD SMH | 0.48 | 0.30 | -0.96 | 8.45 |
| 180 5-min MACD TSLA | 1.62 | 0.65 | -1.58 | 8.27 |
| 181 inside 30-min bar breakout QQQ | 0.44 | 0.20 | -0.58 | 2.16 |
| 181 inside 30-min bar breakout SPY | 0.58 | 0.40 | -0.82 | 2.10 |
| 181 inside 30-min bar breakout XLK | -0.29 | -0.04 | -0.81 | 2.24 |
| 181 inside 30-min bar breakout SMH | 0.60 | -0.41 | -0.97 | 2.35 |
| 181 inside 30-min bar breakout TSLA | 1.14 | -0.23 | -1.39 | 2.46 |
| 182 long QQQ 15:00 to 15:55 | -0.63 | -0.03 | -1.15 | 2.00 |
| 182 long QQQ 10:00 to 10:30 | -0.51 | -0.05 | -1.01 | 2.00 |
| 182 long SPY 15:00 to 15:55 | -0.71 | -0.46 | -1.84 | 2.00 |
| 183 opening drive QQQ | 0.43 | 1.41 | 0.92 | 0.93 |
| 183 opening drive SPY | 0.32 | -0.25 | -0.83 | 0.75 |
| 183 opening drive XLK | -0.15 | 0.50 | 0.11 | 1.00 |
| 183 opening drive SMH | 0.36 | -0.07 | -0.34 | 1.06 |
| 183 opening drive TSLA | -0.01 | 1.73 | 1.18 | 1.16 |
