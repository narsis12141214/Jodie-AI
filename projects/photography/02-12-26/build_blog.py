"""Build blog posts + blog index from the rescued WordPress API export.
Usage: build_blog.py <wp-rescue dir> <capture html dir> <rebuild dir>"""
import json, re, os, sys, html as H
from datetime import datetime
R, CAP, OUT = sys.argv[1:4]
posts = [json.loads(l) for l in open(f'{R}/posts.jsonl')]
media = {m['id']: m for m in (json.loads(l) for l in open(f'{R}/media.jsonl'))}
cats = {c['id']: c['name'] for c in (json.loads(l) for l in open(f'{R}/categories.jsonl'))}
have = set(os.listdir(f'{R}/media'))
SITE = 'https://www.hadiphotographylondon.com'

def local(url):
    m = re.search(r'/wp-content/uploads/(.+)$', url or '')
    if not m: return url
    rel = m.group(1)
    if rel.replace('/', '__') not in have:
        base = re.sub(r'-\d+x\d+(\.[a-zA-Z]+)$', r'\1', rel)
        if base.replace('/', '__') in have: rel = base
    return '/wp-content/uploads/' + rel

def clean(content):
    def img(m):
        t = re.sub(r'\s(?:srcset|sizes)="[^"]*"', '', m.group(0))
        t = re.sub(r'src="([^"]+)"', lambda s: f'src="{local(s.group(1))}"', t)
        return t if 'loading=' in t else t.replace('<img', '<img loading="lazy" decoding="async"', 1)
    c = re.sub(r'<img\b[^>]*>', img, content)
    c = re.sub(r'href="https?://(?:www\.)?hadiphotographylondon\.com(/[^"]*)?"', lambda m: f'href="{m.group(1) or "/"}"', c)
    return re.sub(r'<script\b.*?</script>', '', c, flags=re.S)

def head_from_capture(slug, fallback_title):
    p = f'{CAP}/post-{slug}.html'
    src = open(p, encoding='utf-8', errors='replace').read() if os.path.exists(p) else ''
    g = lambda pat: (re.search(pat, src, re.S | re.I).group(1).strip() if re.search(pat, src, re.S | re.I) else '')
    return {'title': re.sub(r'\s+', ' ', g(r'<title>(.*?)</title>')) or fallback_title,
            'desc': g(r'<meta name="description" content="([^"]*)"'),
            'og': '\n'.join(re.findall(r'<meta property="(?:og|article):[^>]*>', src)),
            'ld': '\n'.join(re.findall(r'<script type="application/ld\+json"[^>]*>.*?</script>', src, re.S))}

CSS = """
@font-face{font-family:'Times Now Light';src:url('/fonts/timesnow-light.woff') format('woff');font-display:swap}
@font-face{font-family:'Times Now Light Italic';src:url('/fonts/timesnow-lightitalic.woff') format('woff');font-display:swap}
@font-face{font-family:'Copperplate CC Heavy';src:url('/fonts/copperplatecc-heavy.woff') format('woff');font-display:swap}
*,*::before,*::after{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:#E5E3DC;color:rgba(36,24,19,.92);font:300 17px/1.7 'Roboto Slab',Georgia,serif}
a{color:inherit}img{max-width:100%;height:auto;display:block}
.bar{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:14px 24px;border-bottom:1px solid rgba(36,24,19,.25);position:sticky;top:0;background:#E5E3DC;z-index:5}
.bar img{height:54px;width:auto}.nav{display:flex;flex-wrap:wrap;gap:6px 22px}
.nav a,.lbl{font:400 12px/1.6 'Copperplate CC Heavy',Georgia,serif;letter-spacing:.1em;text-transform:uppercase;text-decoration:none;color:#241813}
.nav a.cta{background:#A27E54;color:#fff;padding:6px 12px}
.wrap{max-width:800px;margin:0 auto;padding:48px 20px 72px}
h1{font:400 clamp(32px,5vw,48px)/1.1 'Times Now Light',Georgia,serif;color:#241813;margin:10px 0 18px}
.meta{font-size:13px;color:#7a6d62;margin:0 0 28px}.hero{margin:0 0 36px}.hero img{width:100%}
.post h2{font:400 clamp(26px,3.6vw,34px)/1.15 'Times Now Light Italic',Georgia,serif;color:#241813;margin:1.8em 0 .6em;padding-top:.8em;border-top:1px solid rgba(36,24,19,.25)}
.post h3{font:400 22px/1.25 'Times Now Light',Georgia,serif;color:#241813;margin:1.5em 0 .5em}
.post p,.post ul,.post ol{margin:0 0 1.1em}.post ul,.post ol{padding-left:1.4em}.post a{color:#8F6E3A}
.post *{max-width:100%}.post img{height:auto}.post figure{margin:1.6em 0;width:auto!important}.post figcaption{font-size:13px;color:#7a6d62;margin-top:6px}.post table{width:100%;border-collapse:collapse;font-size:15px}.post td,.post th{border:1px solid rgba(36,24,19,.25);padding:8px}
.cta-box{margin:56px 0 0;padding:32px 24px;background:#241813;color:#E5E3DC;text-align:center}
.cta-box p{font:400 28px/1.2 'Times Now Light Italic',Georgia,serif;margin:0 0 16px}.cta-box a{display:inline-block;background:#A27E54;color:#fff;padding:10px 20px;text-decoration:none;font:400 12px 'Copperplate CC Heavy',Georgia,serif;letter-spacing:.1em;text-transform:uppercase}
footer{padding:28px 20px;text-align:center;font-size:13px;color:#7a6d62;border-top:1px solid rgba(36,24,19,.25)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:36px 28px;max-width:1160px;margin:0 auto;padding:40px 20px 72px}
.card{text-decoration:none;color:inherit;display:block}.card img{width:100%;aspect-ratio:3/2;object-fit:cover}
.card h2{font:400 24px/1.2 'Times Now Light',Georgia,serif;color:#241813;margin:12px 0 6px}.card p{font-size:14px;margin:0;color:#5c5048}
.intro{text-align:center;max-width:760px;margin:0 auto;padding:48px 20px 0}
"""
NAV = ('<header class="bar"><a href="/"><img src="/img/logo-dark.webp" alt="Hadi Photography London"></a><nav class="nav">'
       '<a href="/">Home</a><a href="/about">About</a><a href="/gallery">Portfolio</a><a href="/london-elopement-packages">Pricing</a>'
       '<a href="/blog/">Blog</a><a class="cta" href="/contact">Contact us</a></nav></header>')
FOOT = '<footer>Hadi Photography London · London elopement and wedding photographer · <a href="/contact">Get in touch</a></footer>'

def page(title, desc, canon, og, ld, body):
    return f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon}">
{og}
<link rel="icon" href="/img/favicon.png"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css?family=Roboto+Slab:300,400,700&display=swap"><link rel="stylesheet" href="/css/blog.css">
{ld}
</head><body>{NAV}{body}{FOOT}</body></html>"""

os.makedirs(f'{OUT}/css', exist_ok=True); open(f'{OUT}/css/blog.css', 'w').write(CSS)
cards = []
for p in sorted(posts, key=lambda x: x['date'], reverse=True):
    slug = p['slug']; hd = head_from_capture(slug, H.unescape(p['title']['rendered']))
    fm = media.get(p.get('featured_media')); fimg = local(fm['source_url']) if fm else ''
    falt = H.escape((fm or {}).get('alt_text', '') or H.unescape(p['title']['rendered']), quote=True)
    d = datetime.fromisoformat(p['date']); cat = ', '.join(cats.get(c, '') for c in p.get('categories', []))
    body = (f'<main class="wrap"><p class="lbl">{cat}</p><h1>{p["title"]["rendered"]}</h1>'
            f'<p class="meta">By Hadi Yazdani · <time datetime="{p["date"]}">{d.strftime("%-d %B %Y")}</time></p>'
            + (f'<figure class="hero"><img src="{fimg}" alt="{falt}" fetchpriority="high"></figure>' if fimg else '')
            + f'<article class="post">{clean(p["content"]["rendered"])}</article>'
            '<div class="cta-box"><p>Planning something in London?</p><a href="/contact">Begin with a message</a></div></main>')
    dest = f'{OUT}/blog/{slug}'; os.makedirs(dest, exist_ok=True)
    open(f'{dest}/index.html', 'w').write(page(hd['title'], hd['desc'], f'{SITE}/blog/{slug}/', hd['og'], hd['ld'], body))
    ex = re.sub(r'<[^>]+>', '', p['excerpt']['rendered']).strip()
    cards.append(f'<a class="card" href="/blog/{slug}/">' + (f'<img src="{fimg}" alt="{falt}" loading="lazy">' if fimg else '') + f'<h2>{p["title"]["rendered"]}</h2><p>{H.unescape(ex)[:170]}</p></a>')
src = open(f'{CAP}/blog.html', encoding='utf-8', errors='replace').read() if os.path.exists(f'{CAP}/blog.html') else ''
bt = re.search(r'<title>(.*?)</title>', src, re.S); bd = re.search(r'<meta name="description" content="([^"]*)"', src)
open(f'{OUT}/blog/index.html', 'w').write(page(re.sub(r'\s+', ' ', bt.group(1)).strip() if bt else 'Blog | Hadi Photography London', bd.group(1) if bd else '', f'{SITE}/blog/', '', '',
    '<div class="intro"><p class="lbl">Journal</p><h1>London elopement and wedding photography, written down</h1></div><main class="grid">' + ''.join(cards) + '</main>'))
print('posts built', len(posts), '| index built')
