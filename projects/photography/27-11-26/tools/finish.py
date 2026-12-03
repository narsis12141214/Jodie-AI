"""Bring a freshly rendered page level with the live files.
Applies the fixes that were first patched by hand into the live pages:
  - each embed's <style> scoped to its own element (.sie-<sid>), so shared class names
    such as .fitz-btn-1 no longer let the last embed on a page restyle all the others
  - share/schema images moved off static.showit.co onto the site's own /img files
  - embed pictures that point at the live domain served from the site's own /img
  - cache-busting versions on the page stylesheet and site.js
Usage: finish.py <capture_dir> <page.html> [...]"""
import re, sys, json, os
cap = sys.argv[1]
manifest = json.load(open(f'{cap}/assets/manifest.json'))
CSS_V, JS_V = '11', '13'
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'rebuild')

def scope_css(css, pre):
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0: out.append(css[i:]); break
        sel = css[i:j]; s = sel.strip()
        # matching close brace
        d, k = 1, j + 1
        while k < n and d:
            d += {'{': 1, '}': -1}.get(css[k], 0); k += 1
        inner = css[j + 1:k - 1]
        if s.startswith('@media') or s.startswith('@supports'):
            out.append(sel + '{' + scope_css(inner, pre) + '}')
        elif s.startswith('@'):
            out.append(sel + '{' + inner + '}')
        else:
            sels = ','.join(x if not x.strip() else
                            (pre if x.strip() in ('html', 'body', ':root') else pre + ' ' + x.strip())
                            for x in s.split(','))
            out.append('\n' + sels + ' {' + inner + '}')
        i = k
    return ''.join(out)

def scope_embeds(html):
    res, pos = [], 0
    for m in re.finditer(r'<style\b[^>]*>(.*?)</style>', html, re.S):
        sid = None
        for t in re.finditer(r'class="sie-([^" ]+)', html[:m.start()]): sid = t.group(1)
        if not sid: continue
        res.append(html[pos:m.start()] + m.group(0).replace(m.group(1), scope_css(m.group(1), '.sie-' + sid)))
        pos = m.end()
    return ''.join(res) + html[pos:]

def showit_to_local(m, prefer_webp=False):
    key = m.group(1)
    info = manifest.get(key)
    if not info:
        name = key.rsplit('/', 1)[-1]
        for ext in (('.webp', '') if prefer_webp else ('', '.webp')):
            for cand in (name.rsplit('.', 1)[0] + ext,):
                if ext and os.path.exists(f'{SITE}/img/share/{cand}'): return f'https://www.hadiphotographylondon.com/img/share/{cand}'
        if os.path.exists(f'{SITE}/img/share/{name}'): return f'https://www.hadiphotographylondon.com/img/share/{name}'
        return m.group(0)
    if info.get('raw'): return f'https://www.hadiphotographylondon.com/img/{info["raw"]}'
    w = max([x for x in info['widths'] if x <= 1600] or info['widths'][:1])
    return f'https://www.hadiphotographylondon.com/img/{info["base"]}-{w}.webp'

for path in sys.argv[2:]:
    h = open(path).read()
    head, sep, body = h.partition('<body>')
    head = re.sub(r'https?://static\.showit\.co/(?:file|\d+)/([^"\s]+)', showit_to_local, head)
    body = scope_embeds(body)
    body = re.sub(r'https?://static\.showit\.co/(?:file|\d+)/([^"\s]+)', lambda m: showit_to_local(m, True), body)
    h = head + sep + body
    h = re.sub(r'(src|srcset)="https?://www\.hadiphotographylondon\.com/img/', r'\1="/img/', h)
    h = re.sub(r'(href="/css/[^"?]+\.css)"', rf'\1?v={CSS_V}"', h)
    h = h.replace('src="/js/site.js"', f'src="/js/site.js?v={JS_V}"')
    open(path, 'w').write(h)
    print('finished', path)
