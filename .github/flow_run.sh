#!/usr/bin/env bash
# The last job of research-tape.yml runs this from main as it stands when the tape has been read:
# Studies 319-348 (rules at the top of research_flow.py, committed before the tape was finished).
set -u
python research_flow.py --selftest || { echo "self-test failed: nothing run"; exit 1; }
python -u research_flow.py --all 2>&1 | tee flow_log.txt
bash .github/commit_results.sh "flow" results/flow_summary.md results/flow_daily_returns.csv flow_log.txt
