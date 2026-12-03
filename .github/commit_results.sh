#!/usr/bin/env bash
# Usage: commit_results.sh "label" file1 [file2 ...]
# Commits the given files (logs are trimmed and stored under results/) on top of the latest main.
# Safe when several jobs push at once: it re-fetches and retries.
set -u
label="$1"; shift
stage=$(mktemp -d)
for f in "$@"; do
  [ -f "$f" ] || continue
  case "$f" in
    *_log.txt) tail -n 80 "$f" > "$stage/$(basename "$f")" ;;
    *) cp "$f" "$stage/$(basename "$f")" ;;
  esac
done
[ -n "$(ls -A "$stage")" ] || { echo "nothing to commit"; exit 0; }
git config user.name "spy-bot"
git config user.email "spy-bot@users.noreply.github.com"
for i in 1 2 3 4 5; do
  git fetch -q origin main && git reset -q --hard origin/main
  mkdir -p results && cp "$stage"/* results/
  git add results
  git diff --cached --quiet && { echo "no changes"; exit 0; }
  git commit -q -m "$label results $(date -u +%F_%H%M)"
  git push -q origin HEAD:main && { echo "pushed"; exit 0; }
  sleep $((5 * i))
done
echo "could not push results"; exit 1
