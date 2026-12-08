#!/usr/bin/env python3
"""Ship the engagement page rewrite (8 Dec 2026). Usage: python3 ship_engagement.py [--dry]
--dry writes everything to the scratch folder given in DRY_OUT instead of the rebuild, and prints what would change.
Steps: (1) preview -> rebuild page, with the fit-fix <style> moved into the stylesheet and the css version bumped;
(2) JSON-LD: WebPage name/description from the new title/meta, Service description from the new meta, FAQPage node removed
(FAQ rich results withdrawn 7 May 2026; the old node carried the old questions); (3) L1 homepage link re-point;
(4) L7 category-tag links to the four service pages; (5) sitemap lastmod. Deploy and IndexNow are separate commands."""
import re, sys, os, json, html, shutil
DRY = '--dry' in sys.argv
ROOT = '/Users/hadi/Developer/Jodie-AI/projects/photography'
REB = f'{ROOT}/27-11-26/rebuild'
PREV = f'{ROOT}/08-12-26/preview/london-engagement-photographer.html'
DRY_OUT = '/private/tmp/claude-501/-Users-hadi-Developer-Jodie-AI/c1e7e74f-83a6-4d71-9c4e-7679ffa4dd4d/scratchpad/shipdry'
def out(path):
    if not DRY: return path
    p = path.replace(REB, DRY_OUT); os.makedirs(os.path.dirname(p), exist_ok=True); return p
log = []
# 1. page + stylesheet
h = open(PREV, encoding='utf-8').read()
m = re.search(r'<style id="fit-fix">(.*?)</style>', h, re.S); assert m, 'no fit-fix block in the preview'
rules = m.group(1).strip()
h = h.replace(m.group(0), '')
assert h.count('london-engagement-photographer.css?v=11') == 1
h = h.replace('london-engagement-photographer.css?v=11', 'london-engagement-photographer.css?v=12')
css_path = f'{REB}/css/london-engagement-photographer.css'
css = open(css_path, encoding='utf-8').read()
assert '8 Dec 2026 fit fixes for the engagement rewrite' not in css, 'rules already appended'
css_new = css.rstrip('\n') + '\n\n/* 8 Dec 2026, engagement page rewrite (Jodie): the rules below were verified on the preview with fit_text, fit_blocks, fit_links and fit_gaps at 1440 and 412 against the live page. */\n' + rules + '\n'
# 2. JSON-LD
title = html.unescape(re.search(r'<title>(.*?)</title>', h, re.S).group(1).strip())
desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', h).group(1))
def fix_ld(mm):
    d = json.loads(mm.group(1)); g = d.get('@graph')
    if g is None: return mm.group(0)
    new_g = []
    for n in g:
        t = n.get('@type')
        if t == 'FAQPage': log.append('schema: FAQPage node removed'); continue
        if t == 'WebPage': n['name'] = title; n['description'] = desc; log.append('schema: WebPage name/description updated')
        if t == 'Service': n['description'] = desc; log.append('schema: Service description updated')
        new_g.append(n)
    d['@graph'] = new_g
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '</script>'
h = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix_ld, h, count=1, flags=re.S)
assert 'FAQPage' not in h
open(out(f'{REB}/london-engagement-photographer.html'), 'w', encoding='utf-8').write(h)
open(out(css_path), 'w', encoding='utf-8').write(css_new)
log.append(f'page written ({len(h)} bytes); stylesheet +{len(css_new)-len(css)} bytes; css v12')
# 3. L1 homepage
ip = f'{REB}/index.html'; ih = open(ip, encoding='utf-8').read()
old = '<a href="/blog/pre-wedding-photoshoot-london/">pre-wedding photoshoot in London</a>'
assert ih.count(old) == 1
ih = ih.replace(old, '<a href="/london-engagement-photographer">pre-wedding photoshoot in London</a>')
open(out(ip), 'w', encoding='utf-8').write(ih); log.append('L1: homepage pre-wedding link now points at the engagement page')
# 4. L7 tags
TAGS = {'couple photoshoot': '/london-engagement-photographer', 'Elopements': '/elopement-photography-london',
        'Portraits': '/portrait-photographer-london', 'Proposal': '/surprise-proposal-photographer-london'}
touched = []
for dp, dn, fn in os.walk(f'{REB}/blog'):
    for f in fn:
        if f != 'index.html': continue
        p = os.path.join(dp, f); s = open(p, encoding='utf-8').read(); s0 = s
        for tag, href in TAGS.items():
            s = s.replace(f'<a href="/blog/" rel="category tag">{tag}</a>', f'<a href="{href}" rel="category tag">{tag}</a>')
        if s != s0:
            open(out(p), 'w', encoding='utf-8').write(s); touched.append(p.replace(REB + '/', ''))
log.append(f'L7: category tags re-pointed in {len(touched)} files')
# 5. sitemap
sp = f'{REB}/sitemap.xml'; sm = open(sp, encoding='utf-8').read()
for loc in ['https://www.hadiphotographylondon.com/london-engagement-photographer', 'https://www.hadiphotographylondon.com/?']:
    sm, n = re.subn(r'(<loc>' + loc.replace('.', r'\.').replace('?', '/?') + r'</loc><lastmod>)[^<]*', r'\g<1>2026-12-08', sm); log.append(f'sitemap: {loc} lastmod -> 2026-12-08 ({n})')
for t in touched:
    loc = 'https://www.hadiphotographylondon.com/' + t.replace('index.html', '')
    sm, n = re.subn(r'(<loc>' + re.escape(loc) + r'</loc><lastmod>)[^<]*', r'\g<1>2026-12-08', sm)
open(out(sp), 'w', encoding='utf-8').write(sm)
print(('DRY RUN -> ' + DRY_OUT if DRY else 'SHIPPED to rebuild') + '\n' + '\n'.join(' - ' + x for x in log))
print(' - tag files:', ', '.join(touched))
