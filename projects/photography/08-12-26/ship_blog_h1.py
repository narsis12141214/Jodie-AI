#!/usr/bin/env python3
"""Blog post headings on phones: 28u instead of 36u (long titles ran to 6 or 7 lines). Appends one phone rule to each
post's stylesheet and bumps its version in the post. Usage: ship_blog_h1.py [--dry]"""
import re, os, sys, glob
DRY='--dry' in sys.argv
REB='/Users/hadi/Developer/Jodie-AI/projects/photography/27-11-26/rebuild'
RULE="\n/* 8 Dec 2026 (Jodie, Hadi's request): post heading on phones sized so long titles hold four to five lines instead of seven */\n@media (max-width:767px){.sie-post-header_3-text{font-size:calc(28*var(--u))}}\n"
n=0
for post in sorted(glob.glob(f'{REB}/blog/*/index.html')):
    h=open(post,encoding='utf-8').read()
    m=re.search(r'css/(post-[\w-]+)\.css\?v=(\d+)',h)
    if not m: print('no post css:',post); continue
    cssname,v=m.group(1),int(m.group(2)); cssp=f'{REB}/css/{cssname}.css'; c=open(cssp,encoding='utf-8').read()
    if 'post heading on phones sized' in c: print('already:',cssname); continue
    assert c.count('.sie-post-header_3-text{font-size:calc(36*var(--u))')==1, cssname
    h2=h.replace(f'css/{cssname}.css?v={v}',f'css/{cssname}.css?v={v+1}')
    assert h2!=h
    if not DRY:
        open(cssp,'w',encoding='utf-8').write(c.rstrip('\n')+'\n'+RULE); open(post,'w',encoding='utf-8').write(h2)
    n+=1; print(('DRY ' if DRY else '')+f'{cssname}: v{v} -> v{v+1}')
print('posts:',n)
