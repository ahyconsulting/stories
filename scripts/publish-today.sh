#!/bin/bash
# Daily publish: once a post's date arrives (14:00 UTC, src/lib/posts.ts), ask GitHub to rebuild the site
# so the post goes live. launchd runs this every 10 minutes (scripts/publish-today.plist); it does nothing
# until 14:00 UTC, then starts one deploy per day. If the Mac was asleep or off, it runs on next wake/login.
# Uses the Mac's existing `gh` login (repo scope). GitHub's own cron in deploy.yml stays as a slow fallback.
set -uo pipefail
cd "$(dirname "$0")/.."
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:$PATH"
TODAY=$(date -u +%F)
STAMP=_editorial/runs/published-today.txt
[ "$(date -u +%H)" -ge 14 ] || exit 0                          # not 14:00 UTC yet
[ "$(cat "$STAMP" 2>/dev/null)" = "$TODAY" ] && exit 0         # already done today
ls src/content/posts/"$TODAY"-*.md >/dev/null 2>&1 || exit 0   # no post due today
mkdir -p _editorial/runs
if gh api -X POST repos/ahyconsulting/stories/actions/workflows/deploy.yml/dispatches -f ref=master >/dev/null; then
  echo "$TODAY" > "$STAMP"
  echo "$(date -u) deploy started for $TODAY" >> _editorial/runs/publish.log
else
  echo "$(date -u) deploy request failed for $TODAY; will retry" >> _editorial/runs/publish.log
fi
