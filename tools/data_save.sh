#!/usr/bin/env bash
# Queue 100 (T256): commit + push what a pull wrote under snapshots/ (and results/, if any) to the data branch,
# then squash the branch to one commit when the last squash is 7+ days old, so its history never piles up.
# Usage: tools/data_save.sh "<commit message>". The runner owns results/corgan + results/statengine and pushes those itself.
set -euo pipefail
cd "$(dirname "$0")/../.data"
MSG="$1"; WHO="${GIT_NAME:-zack-pull[bot]}"
git config user.name "$WHO"; git config user.email "zack-pull@users.noreply.github.com"
git add -A
if git diff --cached --quiet; then echo "data: nothing new"; else
  git commit -q -m "$MSG"
  ok=0; for i in 1 2 3 4 5; do
    git push -q origin HEAD:data && { ok=1; break; }
    # runner pushed results meanwhile (or the branch was squashed): take the new tip, re-add only our snapshots
    sleep 5; git fetch -q --depth 1 origin data; git reset -q FETCH_HEAD; git add -A snapshots; git diff --cached --quiet && { ok=1; break; }; git commit -q -m "$MSG"
  done
  [ $ok = 1 ] || { echo "::error::data branch push failed"; exit 1; }
fi
last=$(cat SQUASHED 2>/dev/null || echo 1970-01-01)
if [ $(( ($(date -u +%s) - $(date -u -d "$last" +%s)) / 86400 )) -ge 7 ]; then
  tip=$(git rev-parse HEAD); today=$(date -u +%F)
  echo "$today" > SQUASHED
  git checkout -q --orphan squash; git add -A; git commit -q -m "data squash $today (weekly, queue 100): history before this is dropped"
  if git push -q --force-with-lease=data:"$tip" origin HEAD:data; then echo "data: squashed to one commit ($today)"
  else echo "::warning::data squash skipped (branch moved during the squash), next pull retries"; fi
fi
