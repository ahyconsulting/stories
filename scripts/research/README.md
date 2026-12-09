# Weekly research-to-publish workflow

Every week this researches what gets engagement on social platforms for Ahy Consulting's topics, then writes,
schedules and publishes 7 posts (one a day) on stories.ahyconsulting.com. Set up 2026-12-04.

## When it runs
- launchd agent `com.ahyconsulting.stories-weekly` (installed from `weekly.plist` into `~/Library/LaunchAgents`)
  starts `weekly.sh` at login and every hour.
- `weekly.sh` does real work once per ISO week (Monday to Sunday): the first time the Mac is on from
  Monday 08:00 local time. Opening the laptop late, or not until Tuesday, still gets that week's run.
- The week is written to `_editorial/runs/last-week.txt` before any work starts, so it never runs twice in a
  week, even if it fails. A failure sends one Mac notification.
- Manual run, skipping the weekly check: `FORCE=1 bash scripts/research/weekly.sh`
- Reinstall after editing the plist:
  `launchctl unload ~/Library/LaunchAgents/com.ahyconsulting.stories-weekly.plist && cp scripts/research/weekly.plist ~/Library/LaunchAgents/com.ahyconsulting.stories-weekly.plist && launchctl load ~/Library/LaunchAgents/com.ahyconsulting.stories-weekly.plist`
  (RunAtLoad starts it immediately: if this week shouldn't run, write the week, e.g. `date +%G-W%V > _editorial/runs/last-week.txt`, first.)

## What it does
1. `collect.py` reads popular posts from the last 90 days for the topics in `queries.json` and writes
   `_editorial/research/<date>.json` and `.md`. Score is 0-100 within each platform (log of engagement,
   weighted for recency). A platform is dropped for the run after 2 failures.
2. Headless `claude -p` with `.claude/commands/weekly-content.md` picks 7 topics, checks facts with primary
   sources, writes posts (writing-voice + humanizer, house style), dates them into the 7 days after the newest
   post, and writes `_editorial/runs/<date>.md`, `_editorial/learnings.md` and `_editorial/backlog.md`.
   It has no git access and no MCP connectors; budget cap `WEEKLY_BUDGET_USD` (default 25).
   Each post gets its own comparison (question, short answer, criteria for that decision, Ahy plus real
   alternatives, sources). Ahy's row may only use claims listed in `_editorial/ahy-strengths.md`.
   `lint:style` fails a post dated 2026-12-04 or later that uses a shared comparison key or lacks an
   answer, sources, 3+ options or an option marked `ours`. The page shows the short answer first and adds
   an ItemList to the JSON-LD so answer engines can quote a row.
3. `weekly.sh` re-checks: new posts only, none dated before tomorrow, no other files changed, then
   `lint:style`, `build`, `check:urls`. Only then it commits the new posts and pushes to master. The daily
   deploy started by scripts/publish-today.sh (launchd, just after 14:00 UTC) publishes each post on its date.

## Harpreet's answers (added 2026-12-09)
- The weekly run also writes 3 questions per post to `_editorial/questions/<slug>.json` and tries to give each
  post some original work (maths from public data, a clear recommendation with the reason).
- The calendar at http://localhost:4390 (`scripts/calendar.py --serve`, kept running by launchd from
  `scripts/calendar.plist`) shows the questions under each post with a Save button. Answers are stored in
  `_editorial/answers/<slug>.json`. Posts publish on schedule whether or not they have answers.
- Saving starts `scripts/merge-answers.sh`: headless Claude places the answers in the post in Harpreet's own words
  (brief: `.claude/commands/merge-answers.md`, budget `MERGE_BUDGET_USD`, default 4), then the script checks that
  only that post changed, runs lint, build and URL checks, commits and pushes. A live post redeploys within minutes.
  Status (merged, failed and why) shows in the calendar. Log: `_editorial/runs/merge-answers.log`.

## Platforms (as of 2026-12-04)
| Platform | Status |
|---|---|
| Hacker News | Algolia API. Works, but our topics rarely reach HN. |
| Reddit | agent-reach public web. Works; engagement signal is weak (comments returned with the thread). |
| YouTube | agent-reach. Works, view counts. |
| LinkedIn | Web search for public indexed posts, then the post page's JSON-LD for reactions and comments. No login needed (agent-reach's LinkedIn channel only covers jobs). |
| X | Logged in, but X search times out in agent-reach's headless Chrome. Skipped. |
| Instagram | Logged in, but Instagram returns 404 to headless Chrome. Watchlist `instagram_accounts` in `queries.json` is empty. Alternative: official Instagram Graph API hashtag search (needs Business account + Meta app). |

A stealth browser (CloakBrowser) fix for X/Instagram was tried and removed at the owner's request.

## Files
- `queries.json` topics, window, per-platform limits, Instagram watchlist (tracked)
- `collect.py`, `weekly.sh`, `weekly.plist` (tracked)
- `.claude/commands/weekly-content.md` the writing brief, also usable as `/weekly-content` (tracked)
- `_editorial/` research output, run logs and reports, learnings, backlog, style guide (local only, gitignored)
