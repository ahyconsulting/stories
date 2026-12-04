"""Merge an enrichment batch (JSON) into post front matter.

Usage: python3 scripts/apply-enrichment.py batch.json
Batch format: { "<filename prefix>": { "description", "summary", "key_points": [], "faq": [{q,a}],
                 "comparison": "<key>", "fixes": [[old, new], ...] } }
Adds updated: and a page-history entry. Strings are written as JSON-quoted YAML, which is valid YAML.
"""
import json, os, re, sys

D = 'src/content/posts'
TODAY = '2026-12-04'
FIELDS = ['description', 'summary', 'key_points', 'faq', 'comparison', 'updated', 'changes']
q = lambda s: json.dumps(s, ensure_ascii=False)

def block(e, fixed):
    out = []
    for k in ['description', 'summary']:
        if e.get(k): out.append(f'{k}: {q(e[k])}')
    if e.get('key_points'):
        out.append('key_points:'); out += [f'  - {q(x)}' for x in e['key_points']]
    if e.get('faq'):
        out.append('faq:')
        for x in e['faq']: out += [f'  - q: {q(x["q"])}', f'    a: {q(x["a"])}']
    if e.get('comparison'): out.append(f'comparison: {e["comparison"]}')
    note = 'Added a summary, frequently asked questions and a comparison.'
    if fixed: note += ' Corrected typos and formatting.'
    out += [f'updated: {TODAY}', 'changes:', f'  - date: {TODAY}', f'    note: {q(note)}']
    return '\n'.join(out)

def strip_fields(fm):
    lines, keep, skip = fm.split('\n'), [], False
    for ln in lines:
        m = re.match(r'^([A-Za-z_]+):', ln)
        if m: skip = m.group(1) in FIELDS
        elif ln.strip() == '': skip = False
        if not skip: keep.append(ln)
    return '\n'.join(keep).rstrip('\n')

batch = json.load(open(sys.argv[1]))
files = os.listdir(D)
for prefix, e in batch.items():
    match = [f for f in files if f.startswith(prefix)]
    if len(match) != 1: sys.exit(f'{prefix}: {len(match)} matches')
    p = f'{D}/{match[0]}'
    s = open(p).read()
    _, fm, body = s.split('---', 2)
    for old, new in e.get('fixes', []):
        if old not in body:
            if new in body: continue  # already applied
            print(f'WARN {prefix}: fix not found: {old[:60]}'); continue
        body = body.replace(old, new)
    fm = strip_fields(fm)
    open(p, 'w').write(f'---{fm}\n{block(e, bool(e.get("fixes")))}\n---{body}')
    print('ok', match[0])
