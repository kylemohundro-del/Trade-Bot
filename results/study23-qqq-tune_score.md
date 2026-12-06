# Luck-adjusted score: study23-qqq-tune

256 trials on record across all studies. The luckiest of 256 strategies with no edge at all would be expected to show a Sharpe near 0.99 over 8 years of pick data (more for shorter histories). A trial survives only if its luck-adjusted score (deflated Sharpe ratio) is above 0.95, and passes only if it then holds a Sharpe of 1.0 on the unseen half.

Survived the luck bar: 3 of 4. Passed: 1.

| Trial | Sharpe, pick half | Luck-adjusted score | Sharpe, unseen half | Unseen at harsh costs | Verdict |
|---|---|---|---|---|---|
| 23 B: every 60 minutes (real) | 1.61 | 0.99 | 1.51 | 1.08 | PASS |
| 23 A: every 15 minutes (real) | 1.60 | 0.99 | 0.90 | 0.22 | beat the luck bar, failed unseen |
| 23 C: band 0.8 (real) | 1.52 | 0.97 | 0.67 | 0.09 | beat the luck bar, failed unseen |
| 23 D: band 1.2 (real) | 1.40 | 0.94 | 1.04 | 0.48 | luck-level |
