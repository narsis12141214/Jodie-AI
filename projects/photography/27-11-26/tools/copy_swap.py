"""Swap visible text in a rebuilt page by matching the old text of each element.
Usage: copy_swap.py <page.html> <copy_module.py> <out.html> [--preview]
copy module defines NEW = [(old_text_prefix, new_html), ...]. Every prefix must match at least once."""
import re, sys, html, importlib.util
page, mod, out = sys.argv[1:4]
spec = importlib.util.spec_from_file_location("c", mod); c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
h = open(page).read()
norm = lambda s: ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', s)).split())
used = {p: 0 for p, _ in c.NEW}
def rep(m):
    tag, attrs, inner = m.group(1), m.group(2), m.group(3)
    t = norm(inner)
    for p, new in c.NEW:
        if t.startswith(norm(p)):
            used[p] += 1
            bold = inner.lstrip().startswith('<b>')
            body = f'<b>{new}</b>' if bold else new
            return f'<{tag}{attrs}>{body}<br></{tag}>'
    return m.group(0)
h = re.sub(r'<(h[1-6]|p|div)(\s+class="se-t [^"]*"[^>]*)>(.*?)</\1>', rep, h, flags=re.S)
for p, n in used.items():
    if not n: print("NO MATCH:", p[:60])
for old, new in getattr(c, "RAW", []):
    if old not in h: print("RAW NO MATCH:", old[:60])
    h = h.replace(old, new)
if '--preview' in sys.argv:
    h = h.replace('<head>', '<head><base href="https://www.hadiphotographylondon.com/">', 1)
open(out, 'w').write(h)
print("swapped", sum(used.values()), "elements")
