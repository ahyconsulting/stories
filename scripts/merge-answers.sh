#!/bin/bash
# Merge Harpreet's answers (saved from the calendar at http://localhost:4390) into their posts.
# For each _editorial/answers/<slug>.json with status "pending": headless Claude edits that one post
# (brief: .claude/commands/merge-answers.md), then this script checks lint, build and URLs, commits only that
# post, and pushes. A push to master deploys the site, so a live post updates within a few minutes.
# Started by the calendar server after each save. By hand: bash scripts/merge-answers.sh
# Test without committing: DRY_RUN=1 bash scripts/merge-answers.sh (saves the diff, restores the post)
set -uo pipefail
cd "$(dirname "$0")/.."
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:$PATH"
source "$HOME/.nvm/nvm.sh" >/dev/null && nvm use 24 >/dev/null
mkdir /tmp/stories-merge.lock 2>/dev/null || { touch /tmp/stories-merge.again; exit 0; }   # running: rerun after
trap 'rmdir /tmp/stories-merge.lock' EXIT
mkdir -p _editorial/runs
exec >>_editorial/runs/merge-answers.log 2>&1

# status <slug> <status> [key=value ...]: update the answers file
status() {
  python3 - "$@" <<'EOF'
import json, sys, datetime
slug, st, *kv = sys.argv[1:]
p = f"_editorial/answers/{slug}.json"
d = json.load(open(p))
d["status"] = st
for x in kv:
    k, v = x.split("=", 1); d[k] = v
if st == "merged":
    d["merged_at"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
json.dump(d, open(p, "w"), indent=2, ensure_ascii=False)
EOF
}
notify() { osascript -e "display notification \"$1\" with title \"Stories: your answers\"" 2>/dev/null; }

while :; do
  rm -f /tmp/stories-merge.again
  for a in _editorial/answers/*.json; do
    [ -e "$a" ] || continue
    slug=$(basename "$a" .json)
    [ "$(python3 -c "import json,sys;print(json.load(open(sys.argv[1])).get('status'))" "$a")" = pending ] || continue
    post=$(ls src/content/posts/*-"$slug".md 2>/dev/null | head -1)
    echo "=== $(date -u) merging answers into $slug"
    if [ -z "$post" ]; then status "$slug" failed "error=No post file for this slug."; continue; fi
    if [ -n "$(git status --porcelain --untracked-files=no -- src scripts package.json)" ]; then
      status "$slug" failed "error=The repo has uncommitted changes in src or scripts, so nothing was merged."; notify "Merge skipped: uncommitted changes"; continue
    fi
    git fetch -q origin master && git merge -q --ff-only origin/master || {
      status "$slug" failed "error=Could not update from GitHub."; notify "Merge failed: could not update from GitHub"; continue; }
    status "$slug" merging
    BEFORE=$(git status --porcelain --untracked-files=all -- . ':!_editorial' ":!$post")
    rm -f "_editorial/answers/$slug.note.txt"
    claude -p "$(cat .claude/commands/merge-answers.md)

Post file: $post
Answers file: $a
Write your one-line note to: _editorial/answers/$slug.note.txt" \
      --strict-mcp-config --max-budget-usd "${MERGE_BUDGET_USD:-4}" \
      --allowedTools Read Edit Write Glob Grep Skill "Bash(npm run lint:style)" "Bash(npm run build)" \
      --disallowedTools "Bash(git:*)" || echo "claude exited non-zero; checking what it changed"

    CHANGED=$(git status --porcelain -- "$post")
    AFTER=$(git status --porcelain --untracked-files=all -- . ':!_editorial' ":!$post")
    OTHER=$(comm -13 <(printf '%s\n' "$BEFORE" | sort) <(printf '%s\n' "$AFTER" | sort) | sed '/^$/d')
    if [ -n "$OTHER" ]; then
      git checkout -q -- src scripts 2>/dev/null
      printf '%s\n' "$OTHER" | sed -n 's/^?? //p' | while read -r f; do rm -rf -- "$f"; done
      status "$slug" failed "error=The merge changed files other than the post, so it was undone."; notify "Merge undone for $slug"; continue
    fi
    if [ -z "$CHANGED" ]; then status "$slug" failed "error=The post was not changed."; continue; fi
    find . -name data-store.json -not -path './.git/*' -delete
    if ! { npm run lint:style && npm run build && npm run check:urls; }; then
      git checkout -q -- "$post"
      status "$slug" failed "error=Lint, build or URL checks failed after the merge, so it was undone. Details in _editorial/runs/merge-answers.log."
      notify "Merge failed checks for $slug"; continue
    fi
    if [ "${DRY_RUN:-0}" = 1 ]; then
      git diff --stat -- "$post"; git diff -- "$post" > "_editorial/answers/$slug.dryrun.diff"; git checkout -q -- "$post"
      status "$slug" draft "note=Dry run: diff saved to _editorial/answers/$slug.dryrun.diff, post left unchanged."; continue
    fi
    git add "$post"
    git commit -q -m "Add Harpreet's own experience to $slug

Answers given in the content calendar, merged in Harpreet's own words.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" || { status "$slug" failed "error=Commit failed."; continue; }
    if GIT_SSH_COMMAND="ssh -i $HOME/.ssh/id_ed25519_github -o IdentitiesOnly=yes" \
        git push -q git@github.com:ahyconsulting/stories.git HEAD:master HEAD:astro-migration; then
      note=$(head -c 400 "_editorial/answers/$slug.note.txt" 2>/dev/null | tr '\n' ' ')
      status "$slug" merged "commit=$(git rev-parse --short HEAD)" "note=$note"
      notify "Your answers are in $slug"
    else
      status "$slug" failed "error=Committed locally but the push failed. Run the push by hand."; notify "Push failed for $slug"
    fi
  done
  [ -e /tmp/stories-merge.again ] || break
done
python3 scripts/calendar.py >/dev/null
