"""List the visible text elements of a rebuilt page: element id, tag, word count, text. Usage: python3 tools/els.py <page.html>"""
import re,sys,html
h=open(sys.argv[1]).read()
seen={}
for m in re.finditer(r'<(h[1-6]|p|div|span)\s+class="se-t sie-([\w-]+?)-text[^"]*"[^>]*>(.*?)</\1>',h,re.S):
    tag,sid,inner=m.groups()
    t=' '.join(html.unescape(re.sub(r'<[^>]+>',' ',inner)).split())
    if not t: continue
    k=(sid,t)
    if k in seen: continue
    seen[k]=1
    print(f'{sid}\t{tag}\t{len(t.split())}w\t{t}')
