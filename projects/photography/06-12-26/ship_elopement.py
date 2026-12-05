#!/usr/bin/env python3
"""Ship the elopement page rewrite and its supporting link changes. Dry run by default (works on a temp copy and reports);
--apply writes into projects/photography/27-11-26/rebuild/. Deploy, IndexNow and Search Console are separate steps.
Usage: python3 projects/photography/06-12-26/ship_elopement.py [--apply]"""
import os, re, sys, shutil, glob, html, datetime as dt, importlib.util, subprocess
ROOT = '/Users/hadi/Developer/Jodie-AI'
SRC = f'{ROOT}/projects/photography/27-11-26/rebuild'
MOD = f'{ROOT}/projects/photography/06-12-26/copy-elopement-v2.py'
SWAP = f'{ROOT}/projects/photography/27-11-26/tools/copy_swap.py'
APPLY = '--apply' in sys.argv
TARGET = SRC if APPLY else '/private/tmp/claude-501/-Users-hadi-Developer-Jodie-AI/c1e7e74f-83a6-4d71-9c4e-7679ffa4dd4d/scratchpad/shipdry'
if not APPLY:
    if os.path.exists(TARGET): shutil.rmtree(TARGET)
    shutil.copytree(SRC, TARGET, symlinks=True, ignore=shutil.ignore_patterns('img', 'wp-content', 'fonts', 'node_modules', '.wrangler'))
TODAY = dt.date.today().isoformat()
TITLE = 'London Elopement Photographer, Documentary in Style | Hadi'
DESC = 'London elopement photographer for modern couples travelling in from abroad. Planned with you, photographed in a documentary style. From £1,400.'
EP = '/elopement-photography-london'
log = []
def rw(path, fn):
    s = open(path, encoding='utf-8').read(); n = fn(s)
    if n != s: open(path, 'w', encoding='utf-8').write(n); return True
    return False

# 1. page text via the swap tool
page = f'{TARGET}/elopement-photography-london.html'
out = subprocess.run([sys.executable, SWAP, page, MOD, page], capture_output=True, text=True); log.append('swap: ' + out.stdout.strip() + out.stderr.strip())

# 2. head tags
def head(s):
    s = re.sub(r'<title>[^<]*</title>', f'<title>{html.escape(TITLE)}</title>', s, count=1)
    s = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + html.escape(DESC, quote=True), s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + html.escape(TITLE, quote=True), s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + html.escape(DESC, quote=True), s, count=1)
    s = re.sub(r'(<meta name="twitter:title" content=")[^"]*', r'\g<1>' + html.escape(TITLE, quote=True), s, count=1)
    s = re.sub(r'(<meta name="twitter:description" content=")[^"]*', r'\g<1>' + html.escape(DESC, quote=True), s, count=1)
    return s
log.append(f'head tags: {rw(page, head)}')

# 3. hero heading sizes
css = f'{TARGET}/css/elopement-photography-london.css'
def cssfix(s):
    s = s.replace(".sie-hero_2-text{color:rgba(229,227,220,1);text-transform:uppercase;font-size:calc(44*var(--u))", ".sie-hero_2-text{color:rgba(229,227,220,1);text-transform:uppercase;font-size:calc(33*var(--u))")
    s = s.replace(".sie-hero_2-text{color:rgba(229,227,220,1);text-transform:uppercase;font-size:calc(102*var(--u))", ".sie-hero_2-text{color:rgba(229,227,220,1);text-transform:uppercase;font-size:calc(76*var(--u))")
    return s
log.append(f'css hero sizes: {rw(css, cssfix)}')

# 4. sitewide: footer_13 href + the two shared lines
spec = importlib.util.spec_from_file_location('c', MOD); c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
shared = [(o, n) for o, n in c.NEW if o.startswith('Intentional, artful') or o.startswith('Artful, cinematic')]
norm = lambda s: ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', s)).split())
def sitewide(s):
    s = s.replace('<a href="/" target="_self" class="sie-footer_13 se"', f'<a href="{EP}" target="_self" class="sie-footer_13 se"')
    def rep(m):
        tag, attrs, inner = m.group(1), m.group(2), m.group(3); t = norm(inner)
        for o, n in shared:
            if t.startswith(norm(o)): return f'<{tag}{attrs}>{n}<br></{tag}>'
        return m.group(0)
    return re.sub(r'<(h[1-6]|p|div)(\s+class="se-t [^"]*"[^>]*)>(.*?)</\1>', rep, s, flags=re.S)
pages = sorted(set(glob.glob(f'{TARGET}/*.html') + glob.glob(f'{TARGET}/blog/**/index.html', recursive=True)))
changed = sum(rw(p, sitewide) for p in pages); log.append(f'sitewide footer link + shared lines: {changed} of {len(pages)} pages')

# 5. in-body links
edits = {
 f'{TARGET}/blog/best-places-to-elope-in-london-2026-guide/index.html': [('<a href="/">London elopement and wedding photographer</a>', f'<a href="{EP}">London elopement photographer</a>')],
 f'{TARGET}/blog/micro-wedding-photographer-london/index.html': [('<a href="/">elopement</a>', f'<a href="{EP}">London elopement photography</a>')],
 f'{TARGET}/blog/london-wedding-photographer-how-to-choose-the-right-one-for-your-day-2026-guide/index.html': [('<a href="/">elopement photographer</a>', f'<a href="{EP}">London elopement photographer</a>')],
 f'{TARGET}/blog/london-elopement-photographer-the-complete-guide-to-eloping-in-london-2026/index.html': [('<a href="_wp_link_placeholder" data-wplink-edit="true">elopement photography experience →</a>', f'<a href="{EP}">elopement photography experience</a>')],
}
for p, pairs in edits.items():
    def f(s, pairs=pairs):
        for a, b in pairs:
            if a not in s: log.append(f'  MISSING in {os.path.basename(os.path.dirname(p))}: {a[:60]}')
            s = s.replace(a, b, 1)
        return s
    log.append(f'link {os.path.basename(os.path.dirname(p))}: {rw(p, f)}')
# pricing page image link (anchor found by alt text)
pp = f'{TARGET}/london-elopement-packages.html'
def pricing(s):
    return re.sub(r'<a href="/"([^>]*)>((?:(?!</a>).){0,600}?London Elopement Photographer Cost(?:(?!</a>).){0,300}</a>)', r'<a href="' + EP + r'"\1>\2', s, count=1, flags=re.S)
log.append(f'pricing image link: {rw(pp, pricing)}')

# 6. gallery title
g = f'{TARGET}/gallery.html'
def gal(s):
    s = s.replace('<title>London Elopement Photography Gallery | Hadi Photography</title>', '<title>Wedding and Elopement Photography Gallery | Hadi Photography</title>')
    return s.replace('content="London Elopement Photography Gallery | Hadi Photography"', 'content="Wedding and Elopement Photography Gallery | Hadi Photography"')
log.append(f'gallery title: {rw(g, gal)}')

# 7. sitemap lastmod
sm = f'{TARGET}/sitemap.xml'
touched = ['/elopement-photography-london', '/gallery', '/london-elopement-packages', '/blog/best-places-to-elope-in-london-2026-guide/', '/blog/micro-wedding-photographer-london/', '/blog/london-wedding-photographer-how-to-choose-the-right-one-for-your-day-2026-guide/', '/blog/london-elopement-photographer-the-complete-guide-to-eloping-in-london-2026/']
def smap(s):
    for u in touched:
        s = re.sub(r'(<loc>https://www\.hadiphotographylondon\.com' + re.escape(u) + r'</loc><lastmod>)[^<]*', r'\g<1>' + TODAY, s)
    return s
log.append(f'sitemap lastmod: {rw(sm, smap)}')
print(('APPLIED to rebuild/' if APPLY else 'DRY RUN in ' + TARGET) + '\n' + '\n'.join(log))
