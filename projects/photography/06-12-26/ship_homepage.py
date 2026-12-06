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
blocked = s.count('BLOCKED'); log.append(f'BLOCKED markers left in page: {blocked}')
t = re.search(r'<title>(.*?)</title>', s).group(1); log.append(f'title: {t}')
open(page, 'w', encoding='utf-8').write(s)
sm = f'{TARGET}/sitemap.xml'; x = open(sm).read()
x = re.sub(r'(<loc>https://www\.hadiphotographylondon\.com</loc><lastmod>)[^<]*', r'\g<1>' + dt.date.today().isoformat(), x); open(sm, 'w').write(x)
log.append('sitemap lastmod set for /')
print(('APPLIED to rebuild/' if APPLY else 'DRY RUN in ' + TARGET) + '\n' + '\n'.join(log))
if APPLY and blocked: print('STOP: BLOCKED markers present; do not deploy.'); sys.exit(1)
