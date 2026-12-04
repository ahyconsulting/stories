#!/usr/bin/env python3
"""Write _editorial/calendar.md: which post publishes when, from the posts' own filenames and front matter.

Posts publish at PUBLISH_HOUR_UTC on their date (see src/lib/posts.ts). Run after adding or moving a post:
  python3 scripts/calendar.py
"""
import glob, os, re
from datetime import datetime, timedelta, timezone

PUBLISH_HOUR_UTC = 14  # keep in sync with src/lib/posts.ts
SINCE = "2026-12-01"
IST = timezone(timedelta(hours=5, minutes=30))
OUT = "_editorial/calendar.md"


def us_eastern(dt):
    # US DST: second Sunday in March to first Sunday in November
    y = dt.year
    mar = datetime(y, 3, 8, 7, tzinfo=timezone.utc)
    start = mar + timedelta(days=(6 - mar.weekday()) % 7)
    nov = datetime(y, 11, 1, 6, tzinfo=timezone.utc)
    end = nov + timedelta(days=(6 - nov.weekday()) % 7)
    off, name = (-4, "EDT") if start <= dt < end else (-5, "EST")
    return dt.astimezone(timezone(timedelta(hours=off))), name


rows, now = [], datetime.now(timezone.utc)
for f in sorted(glob.glob("src/content/posts/*.md")):
    m = re.match(r"(\d{4})-(\d{1,2})-(\d{1,2})-(.+)\.md$", os.path.basename(f))
    if not m:
        continue
    day = "%s-%02d-%02d" % (m[1], int(m[2]), int(m[3]))
    if day < SINCE:
        continue
    text = open(f, encoding="utf-8").read()
    title = re.search(r'^title:\s*"?(.*?)"?\s*$', text, re.M)[1]
    draft = re.search(r"^draft:\s*true", text, re.M)
    pub = datetime(int(m[1]), int(m[2]), int(m[3]), PUBLISH_HOUR_UTC, tzinfo=timezone.utc)
    exact = re.search(r"^date:\s*(\d{4}-\d\d-\d\dT\d\d:\d\d(?::\d\d)?Z)", text, re.M)
    if exact:  # a date with a time publishes at that exact time
        pub = datetime.fromisoformat(exact[1].replace("Z", "+00:00"))
    et, etname = us_eastern(pub)
    status = "draft (not scheduled)" if draft else ("live" if pub <= now else "scheduled")
    rows.append(f"| {day} | {et:%-I:%M %p} {etname} / {pub.astimezone(IST):%-I:%M %p} IST | {status} | [{title}](https://stories.ahyconsulting.com/{m[4]}/) | `{os.path.basename(f)}` |")

os.makedirs("_editorial", exist_ok=True)
with open(OUT, "w", encoding="utf-8") as o:
    o.write(f"# Publishing calendar\n\nGenerated {now:%Y-%m-%d %H:%M} UTC by `python3 scripts/calendar.py`. Don't edit by hand: "
            "to move a post, rename its file to the new date and rerun.\n\n"
            f"Each post goes live at {PUBLISH_HOUR_UTC}:00 UTC on its date. GitHub Actions rebuilds the site daily at "
            f"{PUBLISH_HOUR_UTC}:05 UTC; scheduled runs can start a few minutes to an hour late.\n\n"
            "| Date | Goes live | Status | Post | File |\n|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
print(open(OUT).read())
