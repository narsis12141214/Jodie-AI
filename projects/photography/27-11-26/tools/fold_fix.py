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
        imgs = [x for x in views[n] if x['area'] > 60000 and not x['src'].endswith('.svg') and 'logo' not in x['src']]
        vis |= {(key(x['src']), x.get('cls', '')) for x in imgs}
        if imgs: top.add((key(imgs[0]['src']), imgs[0].get('cls', '')))
    s = open(f).read()
    seen = set()
    def rep(m):
        t = m.group(0); src = re.search(r'src="([^"]+)"', t)
        if not src: return t
        c = re.search(r'class="[^"]*\b(bg-[md])\b', t); k = (key(src.group(1)), c.group(1) if c else '')
        t = re.sub(r'\s*fetchpriority="[^"]*"', '', t)
        if k in vis and k not in seen:
            seen.add(k)
            # phone/desktop background pairs stay lazy: the hidden copy then never downloads,
            # the shown copy still loads as soon as layout puts it on screen
            if not k[1]: t = re.sub(r'\s*loading="lazy"', '', t)
            if k in top: t = t.replace('<img', '<img fetchpriority="high"', 1)
        return t
    s2 = re.sub(r'<img\b[^>]*>', rep, s)
    # phone/desktop background pairs on first screen: preload only the matching copy
    s2 = re.sub(r'<link data-fold [^>]*>\n?', '', s2)
    links = []
    for k in sorted(vis):
        if not k[1]: continue
        m = re.search(r'<img\b(?=[^>]*class="[^"]*\b' + k[1] + r'\b)(?=[^>]*src="' + re.escape(k[0]) + r'-\d+\.webp")[^>]*>', s2)
        if not m: continue
        t = m.group(0); g = lambda a: (re.search(a + r'="([^"]*)"', t) or [None, ''])[1]
        media = '(max-width:767px)' if k[1] == 'bg-m' else '(min-width:768px)'
        links.append(f'<link data-fold rel="preload" as="image" fetchpriority="high" media="{media}" href="{g("src")}" imagesrcset="{g("srcset")}" imagesizes="{g("sizes")}">\n')
    if links: s2 = s2.replace('</head>', ''.join(links) + '</head>', 1)
    # first-screen slideshow: the showing slide loads first, the other slides wait
    if f == 'index.html':
        def slide(m):
            t = re.sub(r'\s*fetchpriority="[^"]*"', '', m.group(0))
            if 'hgo8gt' in t: return t.replace('<img', '<img fetchpriority="high"', 1)
            t = t.replace('<img', '<img fetchpriority="low"', 1)
            return t if 'loading=' in t else t.replace('<img', '<img loading="lazy"', 1)
        s2 = re.sub(r'<img\b[^>]*(hgo8gt|vyr7bh|wuskvt|z4axep)-960[^>]*class="se-img[^"]*"[^>]*>|<img\b[^>]*class="se-img[^"]*"[^>]*(hgo8gt|vyr7bh|wuskvt|z4axep)-960[^>]*>', slide, s2)
    if s2 != s: open(f, 'w').write(s2)
    print(url, 'visible', len(vis), 'priority', len(top))
