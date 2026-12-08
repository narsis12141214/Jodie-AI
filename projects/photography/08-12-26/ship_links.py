#!/usr/bin/env python3
"""Second deploy: the engagement link package on three posts (L3, L4 + L4b, L5) from copy-deck-link-package.md.
Usage: python3 ship_links.py [--dry]. Exact-match edits only; each assert guards a single occurrence.
L6 (Anne post) is added when its deck section exists (see L6 block below)."""
import re, sys, os, json
DRY = '--dry' in sys.argv
REB = '/Users/hadi/Developer/Jodie-AI/projects/photography/27-11-26/rebuild'
DRY_OUT = '/private/tmp/claude-501/-Users-hadi-Developer-Jodie-AI/c1e7e74f-83a6-4d71-9c4e-7679ffa4dd4d/scratchpad/shipdry2'
def out(p):
    if not DRY: return p
    q = p.replace(REB, DRY_OUT); os.makedirs(os.path.dirname(q), exist_ok=True); return q
def edit(path, pairs):
    s = open(path, encoding='utf-8').read()
    for old, new, n in pairs:
        c = s.count(old); assert c == n, f'{os.path.basename(os.path.dirname(path))}: expected {n}, found {c}: {old[:70]!r}'
        s = s.replace(old, new)
    open(out(path), 'w', encoding='utf-8').write(s); print('edited', path.replace(REB + '/', ''), len(pairs), 'changes')
# L3 couples guide
p = f'{REB}/blog/london-couples-photography-everything-you-need-to-know-before-booking-a-shoot-2026-guide/index.html'
anchor3 = '<p><strong>Check their reviews &#8211; and read between the lines.</strong> Look for patterns: did clients feel relaxed? Did the photographer communicate well? Did they deliver on time? I&#8217;ve had couples come to me after being let down last minute by photographers who seemed credible on Instagram but had no track record of reliability. Professionalism matters just as much as artistic talent.</p>'
new3 = '<p>If you are weighing me up as your <a href="/london-engagement-photographer">couples photographer in London</a>, everything a session includes is set out on one page. Up to 90 minutes of photography, and 70 edited photographs chosen from 300 to 400 proofs.</p>'
edit(p, [(anchor3, anchor3 + '\n' + new3, 1)])
# L4 pre-wedding post (+ L4b one area; the "starts at £680" link to elopement pricing becomes plain text, the new paragraph carries the one link)
p = f'{REB}/blog/pre-wedding-photoshoot-london/index.html'
old4 = '<p>The first is as a standalone service. A 90-minute session <a href="/london-elopement-packages">starts at £680</a>. This covers one location and is suited to couples who want a proper portrait session without a wedding booking attached. Whether you are getting married elsewhere, working with a different wedding photographer, or simply want a set of images that capture where you are as a couple right now.</p>'
fixed4 = '<p>The first is as a standalone service. A 90-minute session starts at £680. This covers one area of London and is suited to couples who want a proper portrait session without a wedding booking attached. Whether you are getting married elsewhere, working with a different wedding photographer, or simply want a set of images that capture where you are as a couple right now.</p>'
new4 = '<p>If you want a <a href="/london-engagement-photographer">pre-wedding photographer in London</a> for a session on its own, everything it includes is set out on one page. You receive 70 edited photographs, chosen from 300 to 400 proofs.</p>'
edit(p, [(old4, fixed4 + '\n' + new4, 1)])
# L5 Yana and Roger post: title A everywhere, description, keywords, link sentence
p = f'{REB}/blog/london-couple-photographer/index.html'
T = 'Surprise Anniversary Shoot at Hampstead Pergola: Yana and Roger'
D = 'For their seventh year together, Yana planned a surprise for Roger: an autumn photoshoot at the Hampstead Pergola, among leaves of red, orange and gold.'
s = open(p, encoding='utf-8').read()
old_desc = 'On a crisp autumn morning in London, the golden sunlight creates a romantic backdrop for every moment captured by a London Couple Photographer.'
assert s.count(old_desc) == 3, s.count(old_desc)
s = s.replace(old_desc, D)
assert s.count('"keywords":"London Couple Photographer"') + s.count('"keywords": "London Couple Photographer"') == 1
s = s.replace('"keywords":"London Couple Photographer"', '"keywords":"anniversary photoshoot, Hampstead Pergola"').replace('"keywords": "London Couple Photographer"', '"keywords": "anniversary photoshoot, Hampstead Pergola"')
n_title = s.count('London Couple Photographer'); assert n_title == 8, n_title   # title, og:title, breadcrumb, WebPage name, headline, BlogPosting name, H1, comment-form field
s = s.replace('London Couple Photographer', T)
old5 = '<p>As a London couple and engagement photographer, I have a huge passion for capturing love stories. With every click of the camera, Roger and Yana&#8217;s love shone brighter than the autumn sun.</p>'
new5 = '<p>Most couples who book me as a <a href="/london-engagement-photographer">London engagement photographer</a> come to mark a new chapter. For Yana and Roger, the chapter was their seventh year together, and Yana wanted it photographed. With every click of the camera, Roger and Yana&#8217;s love shone brighter than the autumn sun.</p>'
assert s.count(old5) == 1
s = s.replace(old5, new5)
open(out(p), 'w', encoding='utf-8').write(s); print('edited blog/london-couple-photographer/index.html: title x9, description x3, keywords, link sentence')
# blog index card
p = f'{REB}/blog/index.html'
edit(p, [('London Couple Photographer', T, 3)])

# L6 Anne post: opening paragraph, title A everywhere (case and dash variants), description in three places, keywords
ANNE_TITLE = 'Old Royal Naval College Photoshoot: Anne, from the Netherlands'   # Hadi may switch to B: 'Anne at the Old Royal Naval College, Greenwich'
ANNE_DESC = 'Anne and her partner booked from the Netherlands in 2019. COVID moved the date more than once, then the session went ahead at the Old Royal Naval College.'
p = f'{REB}/blog/london-couple-engagement-photoshoot-anne/index.html'
s = open(p, encoding='utf-8').read()
kw = re.subn(r'"keywords":\s*"London couple engagement photoshoot"', '"keywords": "Old Royal Naval College photoshoot, Greenwich"', s, flags=re.I); s = kw[0]; assert kw[1] == 1, kw[1]
s, n = re.subn(r'London couple engagement photoshoot(?:\s*(?:-|–|&#8211;)\s*Anne)?', ANNE_TITLE, s, flags=re.I); assert n == 8, n
old_meta = '<meta name="description" content="">'; assert s.count(old_meta) == 1
s = s.replace(old_meta, f'<meta name="description" content="{ANNE_DESC}">')
og = f'<meta property="og:title" content="{ANNE_TITLE}" />'; assert s.count(og) == 1 and 'og:description' not in s
s = s.replace(og, og + f'\n<meta property="og:description" content="{ANNE_DESC}" />')
def add_desc(mm):
    d = json.loads(mm.group(1)); g = d.get('@graph', [d]); hit = 0
    for nnode in g:
        if nnode.get('@type') == 'BlogPosting' and 'description' not in nnode: nnode['description'] = ANNE_DESC; hit += 1
    assert hit == 1, hit
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, indent=2) + '</script>'
s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', add_desc, s, count=1, flags=re.S)
body_old = 'se-wpt-pc">\n<figure class="wp-block-gallery alignwide columns-1 is-cropped wp-block-gallery-1 '
assert s.count(body_old) == 1
para = '<p>Anne first booked this <a href="/london-engagement-photographer">couple photoshoot in London</a> in 2019: she and her partner were coming over from the Netherlands to celebrate their love. Then COVID hit, and restrictions moved the date more than once. When it could finally go ahead, I photographed the two of them at the Old Royal Naval College in Greenwich.</p>'
s = s.replace(body_old, 'se-wpt-pc">\n' + para + '\n<figure class="wp-block-gallery alignwide columns-1 is-cropped wp-block-gallery-1 ')
open(out(p), 'w', encoding='utf-8').write(s); print('edited blog/london-couple-engagement-photoshoot-anne/index.html: paragraph, title x8, description x3, keywords')
p = f'{REB}/blog/index.html'; s = open(out(p) if DRY and os.path.exists(out(p)) else p, encoding='utf-8').read()
s, n = re.subn(r'London couple engagement photoshoot(?:\s*(?:-|–|&#8211;)\s*Anne)?', ANNE_TITLE, s, flags=re.I); assert n == 3, n
open(out(p), 'w', encoding='utf-8').write(s); print('edited blog/index.html: Anne card x3')

# sitemap lastmod for the posts
sp = f'{REB}/sitemap.xml'; sm = open(sp, encoding='utf-8').read()
for slug in ['london-couples-photography-everything-you-need-to-know-before-booking-a-shoot-2026-guide', 'pre-wedding-photoshoot-london', 'london-couple-photographer', 'london-couple-engagement-photoshoot-anne']:
    sm, n = re.subn(r'(<loc>https://www\.hadiphotographylondon\.com/blog/' + slug + r'/</loc><lastmod>)[^<]*', r'\g<1>2026-12-08', sm); print('sitemap', slug, n)
open(out(sp), 'w', encoding='utf-8').write(sm)
print('DRY RUN ->', DRY_OUT if DRY else 'APPLIED to rebuild')
