#!/usr/bin/env python3
"""Ship the homepage rewrite. Dry run by default (temp copy, report); --apply writes into rebuild/.
--with-faq keeps the copywriter's new FAQ section (default: stripped, pending a layout slot).
Usage: python3 projects/photography/06-12-26/ship_homepage.py [--apply] [--with-faq]"""
import os, re, sys, shutil, subprocess, datetime as dt
ROOT = '/Users/hadi/Developer/Jodie-AI'
SRC = f'{ROOT}/projects/photography/27-11-26/rebuild'
MOD = f'{ROOT}/projects/photography/06-12-26/copy-homepage.py'
SWAP = f'{ROOT}/projects/photography/27-11-26/tools/copy_swap.py'
APPLY = '--apply' in sys.argv; FAQ = '--with-faq' in sys.argv
TARGET = SRC if APPLY else '/private/tmp/claude-501/-Users-hadi-Developer-Jodie-AI/c1e7e74f-83a6-4d71-9c4e-7679ffa4dd4d/scratchpad/shipdry-home'
if not APPLY:
    if os.path.exists(TARGET): shutil.rmtree(TARGET)
    shutil.copytree(SRC, TARGET, symlinks=True, ignore=shutil.ignore_patterns('img', 'wp-content', 'fonts', 'node_modules', '.wrangler'))
log = []
page = f'{TARGET}/index.html'
out = subprocess.run([sys.executable, SWAP, page, MOD, page], capture_output=True, text=True); log.append('swap: ' + (out.stdout + out.stderr).strip())
s = open(page, encoding='utf-8').read()
if not FAQ:
    n = re.sub(r'<section id="faq-preview".*?</section>\s*', '', s, flags=re.S)
    log.append(f'FAQ section stripped: {n != s}'); s = n
# structured data: drop the hidden FAQPage, align the WebPage node with the new title and description, drop WebSite.potentialAction
import json, html as _html
TITLE = re.search(r'<title>(.*?)</title>', s).group(1); DESC = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
def fix_schema(m):
    d = json.loads(m.group(1)); g = d.get('@graph', [])
    g = [n for n in g if n.get('@type') != 'FAQPage']
    for n in g:
        if n.get('@type') == 'WebPage': n['name'] = _html.unescape(TITLE); n['description'] = _html.unescape(DESC)
        if n.get('@type') == 'WebSite': n.pop('potentialAction', None)
    d['@graph'] = g
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'
s2 = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix_schema, s, flags=re.S); log.append(f'schema cleaned: {s2 != s}'); s = s2
# press logo alts and empty photo alts (from file names, Hadi-confirmed subjects only where known)
ALTS = {'time-logo': 'TIME', 'airbnb-': 'Airbnb', 'wsj0246': 'The Wall Street Journal', 'forbes-': 'Forbes',
        'oakj5f': 'A couple photographed by their London elopement photographer at Tower Bridge',
        'th83hn': 'A couple getting married in front of a red phone box in west London',
        'x22zyr': 'A couple on their wedding day at Tower Bridge, London'}
for key, alt in ALTS.items():
    s, k = re.subn(r'(<img[^>]*' + re.escape(key) + r'[^>]*?)alt=""', lambda m: m.group(1) + 'alt="' + alt + '"', s)
    if k: log.append(f'alt filled ({key}): {k}')
blocked = s.count('BLOCKED'); log.append(f'BLOCKED markers left in page: {blocked}')
t = re.search(r'<title>(.*?)</title>', s).group(1); log.append(f'title: {t}')
open(page, 'w', encoding='utf-8').write(s)
# sitewide menu label and the link package (exact-match RAW entries, applied wherever they occur)
import glob, importlib.util
pages = sorted(set(glob.glob(f'{TARGET}/*.html') + glob.glob(f'{TARGET}/blog/**/index.html', recursive=True)))
LP = f'{ROOT}/projects/photography/06-12-26/copy-link-package.py'
raw = []; guide_title = guide_h1 = None
if os.path.exists(LP):
    spec = importlib.util.spec_from_file_location('lp', LP); lp = importlib.util.module_from_spec(spec); spec.loader.exec_module(lp)
    raw = list(getattr(lp, 'RAW', [])); guide_title = getattr(lp, 'GUIDE_TITLE', None); guide_h1 = getattr(lp, 'GUIDE_H1', None)
applied = {a[:40]: 0 for a, b in raw}; menu = 0; touched = set()
for pg in pages:
    t = open(pg, encoding='utf-8').read(); n = t.replace('ELOPEMENT / wedding photography', 'London elopement photography')
    if n != t: menu += 1
    for a, b in raw:
        if a in n: n = n.replace(a, b, 1); applied[a[:40]] += 1
    if 'london-wedding-photographer-how-to-choose' in pg and guide_title:
        n = re.sub(r'<title>[^<]*</title>', '<title>' + guide_title + '</title>', n, count=1)
        n = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + guide_title, n, count=1)
        n = re.sub(r'(<meta name="twitter:title" content=")[^"]*', r'\g<1>' + guide_title, n, count=1)
        if guide_h1: n = re.sub(r'(<h1[^>]*>)[^<]*', r'\g<1>' + guide_h1, n, count=1)
    if n != t: open(pg, 'w', encoding='utf-8').write(n); touched.add(pg)
log.append(f'menu label changed on {menu} pages; link-package entries applied: {applied}; guide retitled: {bool(guide_title)}')
missing = [k for k, v in applied.items() if v == 0]
if missing: log.append('LINK PACKAGE ENTRIES NOT FOUND: ' + '; '.join(missing))
sm = f'{TARGET}/sitemap.xml'; x = open(sm).read()
import datetime as _dt
for pg in touched:
    u = pg.replace(TARGET, '').replace('/index.html', '/').replace('.html', '')
    u = '' if u == '/index' else u
    x = re.sub(r'(<loc>https://www\.hadiphotographylondon\.com' + re.escape(u) + r'</loc><lastmod>)[^<]*', r'\g<1>' + _dt.date.today().isoformat(), x)
x = re.sub(r'(<loc>https://www\.hadiphotographylondon\.com</loc><lastmod>)[^<]*', r'\g<1>' + dt.date.today().isoformat(), x); open(sm, 'w').write(x)
log.append('sitemap lastmod set for /')
print(('APPLIED to rebuild/' if APPLY else 'DRY RUN in ' + TARGET) + '\n' + '\n'.join(log))
if APPLY and blocked: print('STOP: BLOCKED markers present; do not deploy.'); sys.exit(1)
