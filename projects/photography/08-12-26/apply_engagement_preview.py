#!/usr/bin/env python3
"""Apply the engagement copy module to a PREVIEW COPY by element id. Text only: the inner HTML of each
se-t element is replaced; tags, classes, ids and layout are untouched. A leading <b> wrapper and the
trailing run of <br> in each old element are kept (they set the box's look). Head: <title>, meta
description, og/twitter title and description. Link wrappers listed in HREF get the new href (attribute only).
Usage: python3 projects/photography/08-12-26/apply_engagement_preview.py
Reads 27-11-26/rebuild/london-engagement-photographer.html (never writes it); writes 08-12-26/preview/."""
import re, html, importlib.util, os
ROOT = '/Users/hadi/Developer/Jodie-AI/projects/photography'
SRC = f'{ROOT}/27-11-26/rebuild/london-engagement-photographer.html'
OUT = f'{ROOT}/08-12-26/preview/london-engagement-photographer.html'
spec = importlib.util.spec_from_file_location('c', f'{ROOT}/08-12-26/copy-engagement.py'); c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
h = open(SRC, encoding='utf-8').read()
new = dict(c.NEW); head = {k: new.pop(k) for k in ('@title', '@description')}
used = {k: 0 for k in new}
def rep(m):
    tag, attrs, sid, inner = m.group(1), m.group(2), m.group(3), m.group(4)
    if sid not in new: return m.group(0)
    used[sid] += 1
    body = new[sid]
    if inner.lstrip().startswith('<b>') and '<b>' not in body: body = f'<b>{body}</b>'
    tail = re.search(r'((?:<br\s*/?>|\s|&nbsp;)*)$', inner).group(1)
    tail = ''.join(re.findall(r'<br\s*/?>', tail)) or ''
    return f'<{tag}{attrs}>{body}{tail}</{tag}>'
h = re.sub(r'<(h[1-6]|p|div|span)(\s+class="se-t sie-(\S+?)-text[\s"][^>]*)>(.*?)</\1>', rep, h, flags=re.S)
T, D = html.escape(head['@title'], quote=False), html.escape(head['@description'], quote=True)
h = re.sub(r'<title>[^<]*</title>', f'<title>{T}</title>', h, count=1)
for pat in (r'(<meta name="description" content=")[^"]*', r'(<meta property="og:description" content=")[^"]*', r'(<meta name="twitter:description" content=")[^"]*'):
    h = re.sub(pat, lambda m: m.group(1) + D, h, count=1)
for pat in (r'(<meta property="og:title" content=")[^"]*', r'(<meta name="twitter:title" content=")[^"]*'):
    h = re.sub(pat, lambda m: m.group(1) + html.escape(head['@title'], quote=True), h, count=1)
for sid, href in getattr(c, 'HREF', []):
    h, n = re.subn(r'(<a href=")[^"]*("[^>]*class="sie-' + re.escape(sid) + r' se")', r'\g<1>' + href + r'\g<2>', h)
    print(f'href {sid} -> {href}: {n}')
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(h)
missing = [k for k, v in used.items() if v == 0]
print('swapped', sum(used.values()), 'elements;', len(new), 'ids in module')
if missing: print('NOT FOUND:', missing)
# old text left on the page (outside menu, footer, More to explore)
left = []
for m in re.finditer(r'<(h[1-6]|p|div|span)\s+class="se-t sie-(\S+?)-text[\s"][^>]*>(.*?)</\1>', h, re.S):
    sid = m.group(2)
    if sid.startswith(('menu-open', 'footer', 'more-to-explore', 'sticky-menu', 'top-menu')) or sid in new: continue
    t = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', m.group(3))).split())
    if t: left.append(f'{sid}: {t[:60]}')
print('unswapped text elements:', len(left)); [print(' ', x) for x in left]
