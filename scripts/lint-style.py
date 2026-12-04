#!/usr/bin/env python3
"""House-style check for new posts (the writing-voice rules in _editorial/style-guide.md).

Hard rules fail the check: em dashes, curly quotes, emojis, banned words and phrases.
Padding words are reported as warnings.

Usage:
  python3 scripts/lint-style.py              # every post dated on or after SINCE
  python3 scripts/lint-style.py FILE [...]   # specific files
"""
import re, sys, glob, os

SINCE = "2026-12-04"  # posts before this date predate the style rules
POSTS = "src/content/posts"

BANNED = [
    "delve", "tapestry", "holistic", "nuanced", "pivotal", "unwavering", "vibrant", "foster",
    "leverage", "leveraging", "leveraged", "synergy", "seamless", "seamlessly", "robust",
    "cutting-edge", "game-changer", "game changer", "transformative", "empower", "empowers",
    "empowering", "it's worth noting", "one might argue", "it is important to consider",
    "in today's world", "in today's fast-paced", "in conclusion", "to summarise", "to summarize",
    "furthermore", "moreover", "in addition to this", "don't hesitate to reach out",
    "excited to share", "humbled to", "blessed to",
]
# Humanizer skill (blader/humanizer, from Wikipedia "Signs of AI writing"): staged openers and sayings.
BANNED += [
    "let's dive", "let's explore", "let's break this down", "here's what you need to know",
    "here's the thing", "the thing is", "let's be honest", "real talk", "without further ado",
    "the real question", "at its core", "what really matters", "the heart of the matter",
    "let that sink in", "read that again", "that's the real win", "stands as a testament",
    "plays a key role", "evolving landscape", "the future looks bright", "nestled", "deep dive",
]
SOFT = ["ecosystem", "journey"]  # allowed only when literal
# Humanizer §12 overused AI words and §1 contrast frames: allowed, but each one should earn its place.
AIWORDS = [
    "additionally", "crucial", "enhance", "enhances", "showcase", "showcases", "landscape", "testament",
    "underscore", "underscores", "meticulous", "meticulously", "intricate", "garner", "quietly", "valuable",
    "actually", "interplay", "enduring", "bolstered", "highlight", "highlights", "align with",
    "not just", "not only", "not merely", "rather than", "serves as", "stands as", "boasts",
]
PADDING = ["truly", "really", "very", "quite", "essentially", "certainly", "definitely"]

EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF\U0001F900-\U0001F9FF️]")
CURLY = re.compile("[‘’“”]")


def files_to_check(args):
    if args:
        return args
    out = []
    for f in sorted(glob.glob(os.path.join(POSTS, "*.md"))):
        m = re.match(r"(\d{4})-(\d{1,2})-(\d{1,2})-", os.path.basename(f))
        if m and "%s-%02d-%02d" % (m[1], int(m[2]), int(m[3])) >= SINCE:
            out.append(f)
    return out


def check(path):
    errors, warnings = [], []
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        # skip URLs so slugs and link targets don't trigger word rules
        text = re.sub(r"https?://\S+", "", line)
        low = text.lower()
        if "—" in text:
            errors.append((n, "em dash"))
        if re.search(r"\s–\s", text):
            errors.append((n, "en dash used as a dash"))
        if CURLY.search(text):
            errors.append((n, "curly quote"))
        if EMOJI.search(text):
            errors.append((n, "emoji"))
        for w in BANNED:
            if re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", low):
                errors.append((n, f'banned: "{w}"'))
        for w in SOFT:
            if re.search(r"\b" + w + r"\b", low):
                warnings.append((n, f'"{w}" (fine only if literal)'))
        for w in AIWORDS:
            if re.search(r"\b" + re.escape(w) + r"\b", low):
                warnings.append((n, f'AI tell: "{w}"'))
        if re.search(r"^\s*[-*\d.]+\s*\*\*[^*]+[.:]\*\*", text):
            warnings.append((n, "bold label on a list item (humanizer §19)"))
        for w in PADDING:
            if re.search(r"\b" + w + r"\b", low):
                warnings.append((n, f'padding: "{w}"'))
    return errors, warnings


def check_comparison(path):
    """New posts need their own comparison: inline (not a shared key), with a short answer,
    at least 3 options, Ahy marked ours, sources and a checked date."""
    text = open(path, encoding="utf-8").read()
    fm = text.split("---", 2)[1] if text.startswith("---") else ""
    m = re.search(r"^comparison:(.*)$", fm, re.M)
    if not m:
        return ["no comparison"]
    if m[1].strip():
        return [f"comparison uses the shared set \"{m[1].strip()}\"; new posts write their own"]
    block = re.split(r"^\S", fm[m.end():], maxsplit=1, flags=re.M)[0]
    errs = []
    for key in ("title", "answer", "criteria", "options", "sources", "checked"):
        if not re.search(rf"^\s+{key}:", block, re.M):
            errs.append(f"comparison has no {key}")
    if len(re.findall(r"^\s+- name:", block, re.M)) < 3:
        errs.append("comparison needs at least 3 options")
    if not re.search(r"^\s+ours: true", block, re.M):
        errs.append("comparison has no option marked ours: true")
    return errs


def main():
    files = files_to_check(sys.argv[1:])
    failed = False
    for f in files:
        errors, warnings = check(f)
        errors += [(0, "comparison: " + e) for e in check_comparison(f)]
        for n, msg in errors:
            print(f"ERROR {f}:{n} {msg}")
        for n, msg in warnings:
            print(f"warn  {f}:{n} {msg}")
        failed |= bool(errors)
    print(f"Checked {len(files)} post(s): {'FAILED' if failed else 'OK'}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
