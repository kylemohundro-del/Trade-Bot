#!/usr/bin/env bash
# Research is held while the paper bot trades. It shares two things with the bot:
#   1. the Alpaca data limit (200 requests a minute): a study that downloads history can starve the bot's
#      own price requests (Dec 6: research batches alone hit "too many requests" again and again);
#   2. GitHub's limit of 20 jobs at once: the bot's afternoon and safety jobs need a free machine at 12:30.
# Blocked: Monday to Friday, 7:55 to 16:10 New York time (a study started before the open can still be
# downloading at 10:00). Override for one small urgent job: set the repository variable
# RESEARCH_IN_MARKET_HOURS to "yes", run it, and delete the variable again.
now=$(TZ=America/New_York date +%u%H%M)
dow=${now:0:1}
hm=$((10#${now:1}))
if [ "${ALLOW:-}" != "yes" ] && [ "$dow" -le 5 ] && [ "$hm" -ge 755 ] && [ "$hm" -lt 1610 ]; then
  echo "::error::Held: research does not run Monday to Friday 7:55-16:10 New York time, so it cannot starve the paper bot. Start it after 4:10 PM ET."
  exit 1
fi
echo "outside market hours ($(TZ=America/New_York date '+%a %H:%M') New York): ok"
