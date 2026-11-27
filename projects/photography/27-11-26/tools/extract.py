"""Turn a captured Showit page into a blueprint: ordered sections, every element with
desktop + mobile geometry, text, links, images, plus SEO head data. Usage: extract.py <html> <out.json>"""
import re, json, sys, html as H

src = open(sys.argv[1], encoding='utf-8', errors='replace').read()
css = ''.join(re.findall(r'<style[^>]*>(.*?)</style>', src, re.S))

def rules(prefix):
    out = {}
    for sel, body in re.findall(r'\.%s \.([\w-]+) \{([^}]*)\}' % prefix, css):
        d = out.setdefault(sel, {})
        for kv in body.split(';'):
            if ':' in kv:
                k, v = kv.split(':', 1); d[k.strip()] = v.strip()
    return out
D, M = rules('d'), rules('m')

def meta(pat):
    m = re.search(pat, src, re.S | re.I); return H.unescape(m.group(1).strip()) if m else None

page = {
    'title': meta(r'<title>(.*?)</title>'),
    'description': meta(r'<meta name="description" content="([^"]*)"'),
    'canonical': meta(r'<link rel="canonical" href="([^"]*)"'),
    'og_image': meta(r'<meta property="og:image" content="([^"]*)"'),
    'robots': meta(r'<meta name="robots" content="([^"]*)"'),
    'blocks': [],
}

body = re.sub(r'<style.*?</style>|<script.*?</script>', '', src[src.find('<body'):], flags=re.S)
starts = [(m.start(), m.group(1)) for m in re.finditer(r'<div id="([^"]+)" data-bid="[^"]+" class="sb ', body)]
for i, (pos, bid) in enumerate(starts):
    chunk = body[pos: starts[i+1][0] if i+1 < len(starts) else len(body)]
    blk = {'id': bid, 'd': D.get('sib-'+bid, {}), 'm': M.get('sib-'+bid, {}), 'elements': []}
    for em in re.finditer(r'<(a|div)([^>]*?)data-sid="([^"]+)"([^>]*)>', chunk):
        sid = em.group(3); attrs = em.group(2) + em.group(4)
        end = chunk.find('data-sid="', em.end()); seg = chunk[em.end(): end if end > 0 else len(chunk)]
        el = {'sid': sid, 'd': D.get('sie-'+sid, {}), 'm': M.get('sie-'+sid, {})}
        href = re.search(r'href="([^"]*)"', attrs)
        if em.group(1) == 'a' and href: el['href'] = H.unescape(href.group(1))
        t = re.search(r'<(h[1-6]|p|nav|div)[^>]*class="se-t[^"]*"[^>]*>(.*?)</\1>', seg, re.S)
        if t:
            el['type'] = 'text'; el['tag'] = t.group(1)
            el['html'] = t.group(2).strip()
            el['text'] = H.unescape(re.sub(r'<[^>]+>', ' ', t.group(2))).strip()
            cls = re.search(r'class="(se-t[^"]*)"', seg).group(1)
            st = re.search(r'st-d-(\w+)', cls); el['style'] = st.group(1) if st else None
            el['d_text'] = D.get('sie-'+sid+'-text', {}); el['m_text'] = M.get('sie-'+sid+'-text', {})
        elif 'se-img' in seg[:400] or 'data-img' in seg[:400]:
            el['type'] = 'image'
            im = re.search(r'<img src="([^"]+)"[^>]*alt="([^"]*)"', seg)
            if im: el['src'] = im.group(1); el['alt'] = H.unescape(im.group(2))
        elif 'se-button' in seg[:500] or 'se-button' in attrs:
            el['type'] = 'button'; el['text'] = H.unescape(re.sub(r'<[^>]+>', ' ', seg[:600])).strip()[:80]
        elif 'se-icon' in seg[:300]:
            el['type'] = 'icon'; sv = re.search(r'<svg.*?</svg>', seg, re.S); el['svg'] = sv.group(0) if sv else None
        elif 'sg-' in seg[:600] or 'gallery' in seg[:600]:
            el['type'] = 'gallery'
            el['images'] = re.findall(r'<img[^>]*src="([^"]+)"', seg)
        elif '<iframe' in seg[:800] or 'se-embed' in seg[:300]:
            el['type'] = 'embed'; el['raw'] = seg[:1200]
        else:
            el['type'] = 'shape'
        if not el.get('href'):
            a = re.search(r'<a[^>]*href="([^"]*)"', seg[:300])
            if a: el['href'] = H.unescape(a.group(1))
        blk['elements'].append(el)
    page['blocks'].append(blk)

json.dump(page, open(sys.argv[2], 'w'), indent=1, ensure_ascii=False)
n = sum(len(b['elements']) for b in page['blocks'])
from collections import Counter
print(f"{sys.argv[1].split('/')[-1]:55} blocks {len(page['blocks']):3}  elements {n:4}  {dict(Counter(e['type'] for b in page['blocks'] for e in b['elements']))}")
