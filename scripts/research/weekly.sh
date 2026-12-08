#!/bin/bash
# Weekly research -> write -> publish run. launchd starts it at login and hourly; it runs once per ISO week,
# the first time the Mac is on from Monday 08:00 local (see weekly.plist). By hand: FORCE=1 bash scripts/research/weekly.sh
# 1. collect.py gathers popular posts from HN, Reddit, YouTube, X and LinkedIn.
# 2. Claude (headless, limited tools, no git, no MCP) picks 7 topics and writes 7 dated posts.
# 3. This script re-checks lint, build and URLs, commits ONLY new files in src/content/posts, and pushes.
#    scripts/publish-today.sh (launchd) starts a deploy after 14:00 UTC on each post's date.
set -uo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$REPO"
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:$PATH"
source "$HOME/.nvm/nvm.sh" >/dev/null && nvm use 24 >/dev/null
TODAY=$(date -u +%F)
WEEK=$(date +%G-W%V)            # ISO week, Monday to Sunday, local time
STAMP=_editorial/runs/last-week.txt
mkdir -p _editorial/runs
# launchd starts this at login and every hour. Run once per week: from Monday 08:00 local time
# onwards, the first time the Mac is on. FORCE=1 bypasses the check.
if [ "${FORCE:-0}" != 1 ]; then
  [ "$(cat "$STAMP" 2>/dev/null)" = "$WEEK" ] && exit 0
  [ "$(date +%u)" = 1 ] && [ "$(date +%H)" -lt 8 ] && exit 0
fi
mkdir /tmp/stories-weekly.lock 2>/dev/null || exit 0   # another run is in progress
trap 'rmdir /tmp/stories-weekly.lock' EXIT
echo "$WEEK" > "$STAMP"   # marked before any work: one run per week, even if it fails (failures notify once)
for i in $(seq 1 20); do curl -s -o /dev/null --max-time 5 https://github.com && break; sleep 30; done
LOG="_editorial/runs/$TODAY.log"
exec >>"$LOG" 2>&1
echo "=== weekly run $(date -u) for $WEEK ==="
fail() { echo "STOPPED: $*"; osascript -e "display notification \"$*\" with title \"Stories weekly run stopped\"" 2>/dev/null; exit 1; }

[ -z "$(git status --porcelain -- src scripts package.json)" ] || fail "uncommitted changes in src/scripts; run skipped"
git fetch -q origin master && git merge -q --ff-only origin/master || fail "could not fast-forward to origin/master"

python3 scripts/research/collect.py || fail "research collection failed"

BEFORE=$(ls src/content/posts)
claude -p "$(cat .claude/commands/weekly-content.md)" \
  --strict-mcp-config --max-budget-usd "${WEEKLY_BUDGET_USD:-25}" \
  --allowedTools Read Write Edit Glob Grep WebSearch WebFetch Skill \
    "Bash(npm run lint:style)" "Bash(npm run build)" "Bash(date:*)" "Bash(ls:*)" \
  --disallowedTools "Bash(git:*)" || echo "claude exited non-zero; checking what it wrote"

NEW=$(comm -13 <(echo "$BEFORE") <(ls src/content/posts))
[ -n "$NEW" ] || fail "no new posts were written"
echo "New posts:"; echo "$NEW"
TOMORROW=$(date -u -v+1d +%F)
for f in $NEW; do [[ "${f:0:10}" > "$TOMORROW" || "${f:0:10}" == "$TOMORROW" ]] || fail "$f is dated before tomorrow"; done
OTHER=$(git status --porcelain -- . ':!src/content/posts' | grep -v '^?? _editorial' || true)
[ -z "$OTHER" ] || fail "run changed files outside src/content/posts: $OTHER"

find . -name data-store.json -not -path './.git/*' -delete
npm run lint:style && npm run build && npm run check:urls || fail "checks failed; posts left uncommitted for review"

for f in $NEW; do git add "src/content/posts/$f"; done
git commit -q -m "Weekly posts from social research, $TODAY

$(for f in $NEW; do echo "- $f"; done)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" || fail "commit failed"
GIT_SSH_COMMAND="ssh -i $HOME/.ssh/id_ed25519_github -o IdentitiesOnly=yes" \
  git push -q git@github.com:ahyconsulting/stories.git HEAD:master HEAD:astro-migration || fail "push failed"
python3 scripts/calendar.py >/dev/null
echo "Published schedule for: $(echo $NEW | tr '\n' ' ')"
osascript -e "display notification \"7 posts scheduled. Report in _editorial/runs/$TODAY.md\" with title \"Stories weekly run done\"" 2>/dev/null
