"""Photos visible when a page opens load first (6 Dec 2026). Input: tools/fold.json, measured in Chrome
at 412x823 (phone) and 1440x900 (desktop). Visible photos: eager; the largest on each of phone/desktop:
fetchpriority=high. Every other image: no fetchpriority (the menu photo had it). Idempotent."""
import re, json, os
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(here, '..', 'rebuild'))
fold = json.load(open(os.path.join(here, 'fold.json')))
FILES = {'/': 'index.html', '/blog/': 'blog/index.html'}
key = lambda src: re.sub(r'-(480|960|1600|2400)\.webp$', '', src.split('?')[0])
for url, views in fold.items():
    f = FILES.get(url, url.strip('/') + '.html')
    vis, top = set(), set()
    for n in ('m', 'd'):
        imgs = [x for x in views[n] if x['area'] > 50000 and not x['src'].endswith('.svg') and 'logo' not in x['src']]
        vis |= {key(x['src']) for x in imgs}
        if imgs: top.add(key(imgs[0]['src']))
    s = open(f).read()
    def rep(m):
        t = m.group(0); src = re.search(r'src="([^"]+)"', t)
        if not src: return t
        k = key(src.group(1))
        t = re.sub(r'\s*fetchpriority="[^"]*"', '', t)
        if k in vis:
            t = re.sub(r'\s*loading="lazy"', '', t)
            if k in top: t = t.replace('<img', '<img fetchpriority="high"', 1)
        return t
    s2 = re.sub(r'<img\b[^>]*>', rep, s)
    if s2 != s: open(f, 'w').write(s2)
    print(url, 'visible', len(vis), 'priority', len(top))
