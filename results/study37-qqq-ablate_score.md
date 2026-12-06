# Luck-adjusted score: study37-qqq-ablate

300 trials on record across all studies. The luckiest of 300 strategies with no edge at all would be expected to show a Sharpe near 1.01 over 8 years of pick data (more for shorter histories). A trial survives only if its luck-adjusted score (deflated Sharpe ratio) is above 0.95, and passes only if it then holds a Sharpe of 1.0 on the unseen half.

Survived the luck bar: 1 of 4. Passed: 1.

| Trial | Sharpe, pick half | Luck-adjusted score | Sharpe, unseen half | Unseen at harsh costs | Verdict |
|---|---|---|---|---|---|
| C: band only, no VWAP condition (real) | 1.53 | 0.97 | 1.31 | 0.78 | PASS |
| B: afternoon only (real) | 1.25 | 0.81 | 0.72 | 0.21 | luck-level |
| D: high-volume days only (real) | 1.10 | 0.72 | 1.02 | 0.60 | luck-level |
| A: morning only (real) | 0.98 | 0.54 | 1.12 | 0.59 | luck-level |
