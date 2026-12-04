#!/usr/bin/env python3
"""Collect popular recent posts about Ahy's topics from Hacker News, Reddit, YouTube, X and LinkedIn.

Writes _editorial/research/YYYY-MM-DD.json (every item) and YYYY-MM-DD.md (ranked digest for the
weekly-content run). Read-only: it never posts, likes or logs in. X needs a one-time
`agent-reach login twitter` by the user; without it X is skipped and the digest says so.

  python3 scripts/research/collect.py            # all queries
  python3 scripts/research/collect.py --quick    # first 3 queries, for testing
"""
import json, math, os, re, subprocess, sys, time, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CFG = json.load(open(os.path.join(ROOT, "scripts/research/queries.json")))
OUT_DIR = os.path.join(ROOT, "_editorial/research")
NOW = datetime.now(timezone.utc)
SINCE = NOW - timedelta(days=CFG["days"])
N = CFG["per_platform"]
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
status = {}  # platform -> "ok" | reason


def reach(*args, timeout=120):
    try:
        r = subprocess.run(["agent-reach", *args], capture_output=True, text=True, timeout=timeout)
        return json.loads(r.stdout or "{}")
    except Exception as e:  # timeout, bad JSON, missing tool
        return {"ok": False, "error": {"code": "LOCAL", "message": str(e)[:200]}}


def get(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def parse_date(s):
    if not s:
        return None
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None


def hn(q):
    params = urllib.parse.urlencode({"query": q, "tags": "story", "hitsPerPage": 30,
                                     "numericFilters": f"created_at_i>{int(SINCE.timestamp())},points>10"})
    hits = json.loads(get("https://hn.algolia.com/api/v1/search?" + params))["hits"]
    hits.sort(key=lambda h: h["points"] + 2 * h["num_comments"], reverse=True)
    return [{"title": h["title"], "url": f"https://news.ycombinator.com/item?id={h['objectID']}",
             "link": h.get("url"), "published": h["created_at"],
             "metrics": {"points": h["points"], "comments": h["num_comments"]},
             "engagement": h["points"] + 2 * h["num_comments"]} for h in hits[:N]]


def reddit(q):
    d = reach("reddit", "search", q, "--limit", "15")
    if not d.get("ok"):
        raise RuntimeError(d.get("error", {}).get("code"))
    out = []
    for i in d["items"]:
        when = parse_date(i.get("published_at"))
        if when and when < SINCE:
            continue
        text = i.get("text") or ""
        replies = text.count("**u/")  # comments returned with the post: a rough discussion signal
        out.append({"title": i["title"], "url": i["url"], "published": i.get("published_at"),
                    "metrics": {"comments_seen": replies}, "engagement": replies})
    return out[:N]


def youtube(q):
    d = reach("youtube", "search", q, "--limit", str(N + 4))
    if not d.get("ok"):
        raise RuntimeError(d.get("error", {}).get("code"))
    out = []
    for i in d["items"]:
        raw = i.get("raw") or {}
        views = raw.get("view_count") or 0
        out.append({"title": i["title"], "url": i["url"], "published": i.get("published_at"),
                    "metrics": {"views": views, "likes": raw.get("like_count")},
                    "engagement": views / 100})  # 100 views ~ 1 HN-style point
    out.sort(key=lambda x: x["engagement"], reverse=True)
    return out[:N]


def x(q):
    d = reach("twitter", "search", q, "--limit", str(N + 6))
    if not d.get("ok"):
        raise RuntimeError(d.get("error", {}).get("code"))
    out = []
    for i in d["items"]:
        raw = i.get("raw") or {}
        when = parse_date(i.get("published_at"))
        if when and when < SINCE:
            continue
        num = lambda *ks: next((int(raw[k]) for k in ks if str(raw.get(k, "")).isdigit()), 0)
        likes, rts, replies = num("likes", "like_count", "favorite_count"), num("retweets", "retweet_count", "reposts"), num("replies", "reply_count")
        out.append({"title": (i.get("text") or i.get("title") or "")[:160].replace("\n", " "), "url": i["url"],
                    "author": i.get("author"), "published": i.get("published_at"),
                    "metrics": {"likes": likes, "reposts": rts, "replies": replies},
                    "engagement": likes + 3 * rts + 2 * replies})
    out.sort(key=lambda r: r["engagement"], reverse=True)
    return out[:N]


def linkedin(q):
    d = reach("web", "search", f"site:linkedin.com/posts {q}", "--limit", "20")
    if not d.get("ok"):
        raise RuntimeError(d.get("error", {}).get("code"))
    out = []
    fresh = [i for i in d["items"] if "linkedin.com/posts/" in (i.get("url") or "")
             and (parse_date(i.get("published_at")) or NOW) >= SINCE]
    for i in fresh[: CFG["linkedin_pages_per_query"]]:
        try:
            html = get(i["url"])
        except Exception:
            continue
        time.sleep(1.5)
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            try:
                ld = json.loads(block)
            except ValueError:
                continue
            if ld.get("@type") not in ("DiscussionForumPosting", "SocialMediaPosting"):
                continue
            stats = ld.get("interactionStatistic") or []
            stats = stats if isinstance(stats, list) else [stats]
            count = lambda kind: sum(s.get("userInteractionCount", 0) for s in stats if kind in str(s.get("interactionType")))
            when = parse_date(ld.get("datePublished"))
            if when and when < SINCE:
                break
            author = ld.get("author") or {}
            reactions, comments = count("LikeAction"), count("CommentAction")
            out.append({"title": (ld.get("headline") or ld.get("text") or i["title"])[:160].replace("\n", " "),
                        "url": i["url"], "author": author.get("name") if isinstance(author, dict) else None,
                        "published": ld.get("datePublished"),
                        "metrics": {"reactions": reactions, "comments": comments},
                        "engagement": reactions + 3 * comments})
            break
    out.sort(key=lambda r: r["engagement"], reverse=True)
    return out[:N]


def instagram_accounts():
    """Recent posts from the watchlist in queries.json. Instagram has no post search, so this runs once per account."""
    out = []
    for user in CFG.get("instagram_accounts", []):
        d = reach("instagram", "posts", user, "--limit", "12")
        if not d.get("ok"):
            msg = (d.get("error") or {}).get("message", "")
            raise RuntimeError("NEED_LOGIN" if "logged in" in msg else (d.get("error") or {}).get("code"))
        for i in d["items"]:
            raw = i.get("raw") or {}
            when = parse_date(i.get("published_at"))
            if when and when < SINCE:
                continue
            num = lambda *ks: next((int(raw[k]) for k in ks if str(raw.get(k, "")).isdigit()), 0)
            likes, comments = num("likes", "like_count", "likeCount"), num("comments", "comment_count", "commentCount")
            out.append({"title": (i.get("text") or i.get("title") or "")[:160].replace("\n", " "), "url": i["url"],
                        "author": user, "published": i.get("published_at"),
                        "metrics": {"likes": likes, "comments": comments}, "engagement": likes + 3 * comments,
                        "platform": "Instagram", "query": f"@{user}"})
    return out


PLATFORMS = {"Hacker News": hn, "Reddit": reddit, "YouTube": youtube, "X": x, "LinkedIn": linkedin, "Instagram": None}


def main():
    queries = CFG["queries"][:3] if "--quick" in sys.argv else CFG["queries"]
    items, ok, fails = [], {}, {}
    for q in queries:
        for name, fn in PLATFORMS.items():
            if fn is None:
                continue
            if "NEED_LOGIN" in status.get(name, "") or len(fails.get(name, [])) >= 2:
                continue  # stop after a login wall or two failures, rather than timing out on every query
            try:
                found = fn(q)
                ok[name] = ok.get(name, 0) + 1
            except Exception as e:
                status[name] = f"failed on {fails.setdefault(name, []).append(q) or len(fails[name])} queries, last error: {e}"
                if "NEED_LOGIN" in str(e):
                    status[name] = "skipped: NEED_LOGIN (run: agent-reach login twitter)"
                print(f"  {name}: {e}", file=sys.stderr)
                continue
            for it in found:
                it.update(platform=name, query=q)
            items += found
            print(f"{q[:40]:40} {name:12} {len(found)}", file=sys.stderr)

    if CFG.get("instagram_accounts"):
        try:
            found = instagram_accounts()
            items += found
            status["Instagram"] = f"ok ({len(CFG['instagram_accounts'])} accounts)"
        except Exception as e:
            status["Instagram"] = "skipped: NEED_LOGIN (run: agent-reach login instagram)" if "NEED_LOGIN" in str(e) else f"failed: {e}"
    else:
        status["Instagram"] = "no accounts listed in queries.json"

    # Score 0-100 within each platform (log scale), then weight by recency.
    for name in PLATFORMS:
        mine = [i for i in items if i["platform"] == name]
        top = max((math.log1p(i["engagement"]) for i in mine), default=0) or 1
        for i in mine:
            when = parse_date(i.get("published"))
            age = (NOW - when).days if when else None
            recency = 1.0 if age is None or age <= 14 else 0.85 if age <= 30 else 0.7 if age <= 60 else 0.55
            i["score"] = round(100 * math.log1p(i["engagement"]) / top * recency)
    for name in PLATFORMS:
        if name in ok and name not in status:
            status[name] = f"ok ({ok[name]} queries)"
        elif name in ok:
            status[name] = f"ok on {ok[name]} queries; " + status[name]
    seen, ranked = set(), []
    for i in sorted(items, key=lambda i: i["score"], reverse=True):
        if i["url"] not in seen:
            seen.add(i["url"]); ranked.append(i)

    os.makedirs(OUT_DIR, exist_ok=True)
    stamp = NOW.strftime("%Y-%m-%d")
    json.dump({"generated": NOW.isoformat(), "since": SINCE.isoformat(), "platforms": status, "items": ranked},
              open(os.path.join(OUT_DIR, f"{stamp}.json"), "w"), indent=1)
    lines = [f"# Social research digest, {stamp}", "",
             f"Posts from the last {CFG['days']} days. Score is 0-100 within each platform (log of engagement, weighted for recency).", "",
             "| Platform | Status |", "|---|---|"] + [f"| {p} | {status.get(p, 'not run')} |" for p in PLATFORMS] + [""]
    for q in queries + sorted({i["query"] for i in ranked if i["query"].startswith("@")}):
        rows = [i for i in ranked if i["query"] == q][:10]
        if not rows:
            continue
        lines += [f"## {q}", "", "| Score | Platform | Post | Engagement | Date |", "|---|---|---|---|---|"]
        for i in rows:
            m = ", ".join(f"{k} {v:,}" for k, v in i["metrics"].items() if isinstance(v, int))
            t = i["title"].replace("|", "/")[:110]
            lines.append(f"| {i['score']} | {i['platform']} | [{t}]({i['url']}) | {m} | {(i.get('published') or '')[:10]} |")
        lines.append("")
    open(os.path.join(OUT_DIR, f"{stamp}.md"), "w").write("\n".join(lines))
    print(f"Wrote _editorial/research/{stamp}.json and .md: {len(ranked)} posts. Platforms: {status}")


if __name__ == "__main__":
    main()
