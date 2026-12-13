#!/usr/bin/env python3
"""Publishing calendar for stories.ahyconsulting.com, with a place to add Harpreet's own answers to each post.

  python3 scripts/calendar.py          write _editorial/calendar.md and _editorial/calendar.html
  python3 scripts/calendar.py --serve  serve the calendar at http://localhost:4390 (launchd keeps this running,
                                       see scripts/calendar.plist). Saving answers there writes
                                       _editorial/answers/<slug>.json and starts scripts/merge-answers.sh.

Questions per post live in _editorial/questions/<slug>.json ({"questions": ["...", ...]}), written by the
weekly run. Posts publish at PUBLISH_HOUR_UTC on their date (see src/lib/posts.ts).
"""
import os, sys
# This file is named calendar.py, which would shadow the standard library's calendar module (used by http.server)
sys.path = [p for p in sys.path if os.path.abspath(p or ".") != os.path.dirname(os.path.abspath(__file__))]
import glob, html, json, re, subprocess
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
PUBLISH_HOUR_UTC = 14  # keep in sync with src/lib/posts.ts
SINCE = "2026-12-01"
PORT = 4390
IST = timezone(timedelta(hours=5, minutes=30))
QDIR, ADIR = "_editorial/questions", "_editorial/answers"
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,150}$")


def us_eastern(dt):
    # US DST: second Sunday in March to first Sunday in November
    y = dt.year
    mar = datetime(y, 3, 8, 7, tzinfo=timezone.utc)
    start = mar + timedelta(days=(6 - mar.weekday()) % 7)
    nov = datetime(y, 11, 1, 6, tzinfo=timezone.utc)
    end = nov + timedelta(days=(6 - nov.weekday()) % 7)
    off, name = (-4, "EDT") if start <= dt < end else (-5, "EST")
    return dt.astimezone(timezone(timedelta(hours=off))), name


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def posts():
    now, items = datetime.now(timezone.utc), []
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
        slug = m[4]
        items.append({
            "day": day, "slug": slug, "title": title, "file": os.path.basename(f),
            "when": f"{et:%-I:%M %p} {etname} / {pub.astimezone(IST):%-I:%M %p} IST",
            "status": "draft (not scheduled)" if draft else ("live" if pub <= now else "scheduled"),
            "url": f"https://stories.ahyconsulting.com/{slug}/",
            "path": f,
            "questions": (load(f"{QDIR}/{slug}.json") or {}).get("questions", []),
            "answers": load(f"{ADIR}/{slug}.json"),
        })
    return items


INPUT_LABEL = {None: "add your answers", "pending": "saved, merging into the post", "merging": "merging into the post",
               "merged": "merged", "failed": "merge failed", "draft": "saved, not merged yet"}


def write_md(items):
    now = datetime.now(timezone.utc)
    rows = [f"| {p['day']} | {p['when']} | {p['status']} | [{p['title']}]({p['url']}) | "
            f"{INPUT_LABEL[(p['answers'] or {}).get('status')] if p['questions'] else ''} | `{p['file']}` |" for p in items]
    with open("_editorial/calendar.md", "w", encoding="utf-8") as o:
        o.write(f"# Publishing calendar\n\nGenerated {now:%Y-%m-%d %H:%M} UTC by `python3 scripts/calendar.py`. Don't edit by hand: "
                "to move a post, rename its file to the new date and rerun. Add your answers at http://localhost:4390\n\n"
                f"Each post goes live at {PUBLISH_HOUR_UTC}:00 UTC on its date.\n\n"
                "| Date | Goes live | Status | Post | Your input | File |\n|---|---|---|---|---|---|\n" + "\n".join(rows) + "\n")


def render(items, served):
    now = datetime.now(timezone.utc)
    e = html.escape
    def row(p):
        cell = answer_form(p)
        # Live posts open the live site; anything not live yet opens the local preview
        href, tgt = (p["url"], ' target="_blank" rel="noopener"') if p["status"] == "live" else (f'/preview/{p["slug"]}', "")
        if not served and p["status"] != "live":
            href = f'http://localhost:{PORT}/preview/{p["slug"]}'
        return (f'<tr class="{p["status"].split()[0]}"><td>{p["day"]}</td><td>{p["when"]}</td>'
                f'<td><span class="pill">{p["status"]}</span></td>'
                f'<td><a href="{href}"{tgt}>{e(p["title"])}</a>'
                f'{"" if p["status"] == "live" else " <span class=preview-tag>preview</span>"}{cell}</td>'
                f'<td><code>{p["file"]}</code></td></tr>')

    # Upcoming first, next to go live at the top; published below, newest first
    upcoming = sorted((p for p in items if p["status"] != "live"), key=lambda p: (p["day"], p["when"]))
    published = sorted((p for p in items if p["status"] == "live"), key=lambda p: p["day"], reverse=True)
    head = '<table><thead><tr><th>Date</th><th>Goes live</th><th>Status</th><th>Post</th><th>File</th></tr></thead><tbody>'
    def table(rows, empty):
        return head + "".join(map(row, rows)) + "</tbody></table>" if rows else f'<p>{empty}</p>'
    sections = (f'<h2 id="upcoming">Upcoming ({len(upcoming)})</h2>'
                + table(upcoming, "Nothing scheduled. The weekly run adds next week's posts.")
                + f'<h2 id="published">Published ({len(published)})</h2>'
                + table(published, "Nothing published yet."))
    note = ("" if served else
            '<p class="warn">Opened as a file, so answers can\'t be saved. Open <a href="http://localhost:4390">http://localhost:4390</a> instead.</p>')
    return page("Stories publishing calendar", f"""
<h1>Stories publishing calendar</h1>
<p>Generated {now:%d %b %Y, %H:%M} UTC. Each post goes live at {PUBLISH_HOUR_UTC}:00 UTC on its date. To move a post, rename its file to the new date.
Live posts open on the live site. Posts that aren't live yet open a local preview, so you can read them before they go out.
Open "add your answers" under a post to add your own experience to it.</p>{note}
{sections}""")


def answer_form(p, open_=False):
    e = html.escape
    a = p["answers"] or {}
    st = a.get("status")
    cell = ""
    if p["questions"]:
        prev = a.get("answers", [])
        qs = "".join(
            f'<label>{i + 1}. {e(q)}<textarea name="a{i}" rows="4">{e(prev[i] if i < len(prev) else "")}</textarea></label>'
            for i, q in enumerate(p["questions"]))
        msg = ""
        if st == "merged":
            msg = f'<p class="msg ok">Merged {e(a.get("merged_at", ""))}. {e(a.get("note", ""))}</p>'
        elif st == "failed":
            msg = f'<p class="msg bad">Merge failed: {e(a.get("error", ""))} Save again to retry.</p>'
        elif st in ("pending", "merging"):
            msg = '<p class="msg">Saved. Merging into the post now; this takes a few minutes. Reload to check.</p>'
        live = ("This post is live. Saving updates it and redeploys the site."
                if p["status"] == "live" else "Saving adds your answers before the post goes live.")
        cell = (f'<details{" open" if st == "failed" or open_ else ""}><summary class="in-{st or "none"}">{INPUT_LABEL[st]}</summary>'
                f'<form data-slug="{p["slug"]}"><p class="hint">Two or three rough lines each, in your own words. '
                f'Skip any question you like. {live}</p>{qs}{msg}'
                f'<button type="submit">Save and merge</button> <span class="saving"></span></form></details>')
    return cell


def page(title, content):
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><title>{html.escape(title)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
body{{font:16px/1.5 -apple-system,system-ui,sans-serif;color:#0b0c0c;margin:2rem auto;max-width:76rem;padding:0 1rem}}
h1{{margin:0 0 .25rem}} h2#upcoming,h2#published{{margin:2rem 0 .5rem}} p{{color:#505a5f;margin:.25rem 0 1rem}}
table{{border-collapse:collapse;width:100%}} th,td{{text-align:left;padding:.6rem .75rem;border-bottom:1px solid #b1b4b6;vertical-align:top}}
th{{font-size:.9rem;color:#505a5f}} td:first-child{{white-space:nowrap;font-weight:600}} td:nth-child(2){{white-space:nowrap}}
a{{color:#0f4c81}} code{{font-size:.8rem;color:#505a5f}}
.pill{{display:inline-block;padding:.1rem .5rem;font-size:.85rem;font-weight:600;border-radius:3px;background:#e8f1f8;color:#0f4c81}}
tr.live .pill{{background:#cce2d8;color:#005a30}} tr.draft .pill{{background:#f3f2f1;color:#505a5f}}
details{{margin-top:.5rem}} summary{{cursor:pointer;font-size:.9rem;font-weight:600;color:#0f4c81}}
summary.in-merged{{color:#005a30}} summary.in-failed{{color:#d4351c}} summary.in-pending,summary.in-merging{{color:#8a5a00}}
label{{display:block;margin:.75rem 0;font-size:.95rem}}
textarea{{display:block;width:100%;box-sizing:border-box;margin-top:.3rem;font:inherit;padding:.5rem;border:2px solid #0b0c0c}}
button{{font:inherit;font-weight:600;background:#0f4c81;color:#fff;border:0;padding:.5rem 1rem;cursor:pointer}}
.hint{{font-size:.9rem}} .msg{{font-size:.9rem;color:#8a5a00}} .ok{{color:#005a30}} .bad{{color:#d4351c}}
.warn{{background:#fff4d6;padding:.6rem .8rem;color:#0b0c0c}}
.preview-tag{{font-size:.75rem;font-weight:600;color:#505a5f;border:1px solid #b1b4b6;padding:0 .3rem;margin-left:.3rem;border-radius:3px}}
.crumb{{margin:0 0 1rem}} .banner{{background:#fff4d6;color:#0b0c0c;padding:.75rem 1rem;max-width:44rem}}
.post,.answers{{max-width:44rem}} .post h1{{font-size:2rem;line-height:1.2;margin:1.5rem 0 .5rem}}
.lede{{font-size:1.2rem;color:#0b0c0c}} .post h2{{margin-top:2rem}}
.prose p,.prose li,.post>p{{color:#0b0c0c;font-size:1.1rem;line-height:1.6}} .prose table{{margin:1rem 0}}
.prose img{{max-width:100%}} .prose blockquote{{border-left:4px solid #b1b4b6;margin:1rem 0;padding-left:1rem}}
.box{{background:#f3f2f1;padding:1rem 1.25rem;margin:1rem 0}} .box h2{{margin:0 0 .5rem;font-size:1.2rem}} .box p,.box li{{color:#0b0c0c}}
.scroll{{overflow-x:auto}} table.cmp{{font-size:.9rem;min-width:40rem}}
.book{{background:#e7f0f8;border-left:5px solid #0f4c81;padding:1rem 1.25rem;margin-top:2rem}} .book span{{color:#505a5f;font-size:.85rem}}
.meta{{font-size:.95rem}} .answers{{border-top:3px solid #0f4c81;margin-top:2.5rem;padding-top:1rem}}
</style>
{content}
<script>
document.querySelectorAll('form[data-slug]').forEach(f => f.addEventListener('submit', async ev => {{
  ev.preventDefault();
  const s = f.querySelector('.saving'); s.textContent = 'Saving...';
  const answers = [...f.querySelectorAll('textarea')].map(t => t.value.trim());
  if (!answers.some(Boolean)) {{ s.textContent = 'Write at least one answer first.'; return; }}
  try {{
    const r = await fetch('/answer', {{method: 'POST', headers: {{'Content-Type': 'application/json'}},
      body: JSON.stringify({{slug: f.dataset.slug, answers}})}});
    const j = await r.json();
    s.textContent = r.ok ? 'Saved. Merging into the post now; reload in a few minutes to check.' : ('Not saved: ' + j.error);
  }} catch (e) {{ s.textContent = 'Not saved: the calendar server is not running.'; }}
}}));
</script>
</html>"""


def node_bin():
    found = sorted(glob.glob(os.path.expanduser("~/.nvm/versions/node/v24*/bin/node")))
    return found[-1] if found else "node"


def render_preview(p):
    """Local reading copy of a post that isn't live yet. Same text as the site, simpler layout."""
    e = html.escape
    try:
        out = subprocess.run([node_bin(), "scripts/preview-post.mjs", p["path"]], capture_output=True, text=True, timeout=30)
        doc = json.loads(out.stdout)
    except Exception:
        return page("Preview failed", f'<p><a href="/">Back to the calendar</a></p><h1>Preview failed</h1>'
                    f'<pre>{e((locals().get("out") and out.stderr) or "Could not run scripts/preview-post.mjs")[-2000:]}</pre>')
    d = doc["data"]
    parts = [f'<p class="crumb"><a href="/">&larr; Back to the calendar</a></p>',
             f'<p class="banner">Local preview, not live. <b>{e(p["status"])}</b>, goes live {e(p["day"])} at {e(p["when"])}. '
             f'Reading the file <code>{e(p["file"])}</code> as it is now. Your answers form is at the end.</p>',
             f'<article class="post"><h1>{e(d.get("title", p["title"]))}</h1>']
    if d.get("description"):
        parts.append(f'<p class="lede">{e(d["description"])}</p>')
    if d.get("summary") or d.get("key_points"):
        kp = "".join(f"<li>{e(k)}</li>" for k in d.get("key_points") or [])
        parts.append('<section class="box"><h2>Summary</h2>' + (f'<p>{e(d["summary"])}</p>' if d.get("summary") else "")
                     + (f"<h3>Key points</h3><ul>{kp}</ul>" if kp else "") + "</section>")
    parts.append(f'<div class="prose">{doc["html"]}</div>')
    if d.get("methodology"):
        parts.append(f'<h2>How we measured</h2><p>{e(d["methodology"])}</p>')
    c = d.get("comparison")
    if c:
        crit = c.get("criteria", [])
        head = "".join(f"<th>{e(x)}</th>" for x in crit)
        rows = "".join(f'<tr><th>{e(o.get("name", ""))}{" (us)" if o.get("ours") else ""}</th>'
                       + "".join(f"<td>{e(str(v))}</td>" for v in o.get("values", [])) + "</tr>"
                       for o in c.get("options", []))
        parts.append(f'<h2>{e(c.get("title", "Comparison"))}</h2>' + (f'<p>{e(c["answer"])}</p>' if c.get("answer") else "")
                     + f'<div class="scroll"><table class="cmp"><thead><tr><th></th>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
    if d.get("faq"):
        parts.append("<h2>Frequently asked questions</h2>" + "".join(
            f'<h3>{e(x.get("q", ""))}</h3><p>{e(x.get("a", ""))}</p>' for x in d["faq"]))
    parts.append('<p class="book">Feel free to reach out to me if you need help with your project, using this link. '
                 '<span>(The live post shows this as the booking box.)</span></p>')
    if d.get("share_caption"):
        parts.append(f'<p class="meta"><b>Share caption:</b> {e(d["share_caption"])}</p>')
    parts.append("</article>")
    parts.append('<section class="answers"><h2>Your thoughts on this post</h2>' + (
        answer_form(p, open_=True) if p["questions"] else
        f'<p>No questions were written for this post, so there is no answers form. '
        f'To change it, tell Claude what to add or edit in <code>{e(p["file"])}</code>.</p>') + "</section>")
    return page(f'Preview: {d.get("title", p["title"])}', "".join(parts))


def write_all():
    items = posts()
    os.makedirs("_editorial", exist_ok=True)
    write_md(items)
    with open("_editorial/calendar.html", "w", encoding="utf-8") as o:
        o.write(render(items, served=False))
    return items


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="text/html; charset=utf-8"):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = self.path.split("?")[0]
        m = re.match(r"^/preview/([a-z0-9-]+)/?$", path)
        if m:
            p = next((x for x in posts() if x["slug"] == m[1]), None)
            if not p:
                return self._send(404, "No post with that slug", "text/plain")
            if p["status"] == "live":  # live posts always go to the live site
                self.send_response(302)
                self.send_header("Location", p["url"])
                self.end_headers()
                return
            return self._send(200, render_preview(p))
        if path not in ("/", "/index.html"):
            return self._send(404, "Not found", "text/plain")
        self._send(200, render(posts(), served=True))

    def do_POST(self):
        if self.path != "/answer":
            return self._send(404, '{"error":"not found"}', "application/json")
        # Same-origin only: refuse requests from other sites open in the browser
        origin = self.headers.get("Origin", "")
        if origin and origin not in (f"http://localhost:{PORT}", f"http://127.0.0.1:{PORT}"):
            return self._send(403, '{"error":"wrong origin"}', "application/json")
        try:
            n = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(min(n, 100_000)))
            slug, answers = body["slug"], body["answers"]
            assert isinstance(slug, str) and SLUG_RE.match(slug)
            assert isinstance(answers, list) and all(isinstance(x, str) and len(x) < 8000 for x in answers)
        except Exception:
            return self._send(400, '{"error":"bad request"}', "application/json")
        q = load(f"{QDIR}/{slug}.json")
        if not q or not glob.glob(f"src/content/posts/*-{slug}.md"):
            return self._send(404, '{"error":"no questions for this post"}', "application/json")
        os.makedirs(ADIR, exist_ok=True)
        record = {"slug": slug, "questions": q.get("questions", []), "answers": answers[:len(q.get("questions", []))],
                  "status": "pending", "saved_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}
        with open(f"{ADIR}/{slug}.json", "w", encoding="utf-8") as o:
            json.dump(record, o, indent=2, ensure_ascii=False)
        subprocess.Popen(["/bin/bash", "scripts/merge-answers.sh"], stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, start_new_session=True)
        self._send(200, '{"ok":true}', "application/json")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    if "--serve" in sys.argv:
        print(f"Calendar at http://localhost:{PORT}")
        ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
    else:
        write_all()
        print(open("_editorial/calendar.md").read())
        print("Wrote _editorial/calendar.html. To add answers, open http://localhost:4390")
