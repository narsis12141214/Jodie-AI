#!/usr/bin/env python3
"""8 Dec 2026, Hadi's request: fix the gaps on every rewritten page. Appends verified rules to three stylesheets and bumps
their versions in the pages. Usage: ship_gaps.py [--dry]. Idempotent (guards on the dated comments)."""
import re, sys, os
DRY='--dry' in sys.argv
REB='/Users/hadi/Developer/Jodie-AI/projects/photography/27-11-26/rebuild'; D='/Users/hadi/Developer/Jodie-AI/projects/photography/08-12-26'
def bump(page, cssname, frm, to):
    p=f'{REB}/{page}'; h=open(p,encoding='utf-8').read(); old=f'{cssname}.css?v={frm}'; assert h.count(old)==1, (page, old, h.count(old))
    if not DRY: open(p,'w',encoding='utf-8').write(h.replace(old, f'{cssname}.css?v={to}'))
    print(f'{page}: {cssname}.css v{frm} -> v{to}')
def append(cssname, text, guard):
    p=f'{REB}/css/{cssname}.css'; c=open(p,encoding='utf-8').read(); assert guard not in c, f'{cssname}: already appended'
    if not DRY: open(p,'w',encoding='utf-8').write(c.rstrip('\n')+'\n\n'+text.strip('\n')+'\n')
    print(f'{cssname}.css: +{len(text)} chars')
home_phone=open(f'{D}/home-phone-gap-fixes.css').read()
elop_phone=open(f'{D}/elopement-phone-gap-fixes.css').read()
append('home', home_phone + """
/* 8 Dec 2026 desktop (Jodie): the second paragraph under the big words sat 68px lower than before the rewrite */
@media (min-width:768px){.sie-why-elope_7{top:calc(953*var(--u))}}
""", '8 Dec 2026 phone-layout gap corrections, homepage')
append('elopement-photography-london', elop_phone + """
/* 8 Dec 2026 (Jodie): five-facts strip on phones, the two longest facts ran off the right edge at 30u */
@media (max-width:767px){.sie-our-strengths_2-text,.sie-our-strengths_3-text,.sie-our-strengths_4-text,.sie-our-strengths_5-text,.sie-our-strengths_6-text{font-size:calc(26*var(--u))}}
/* 8 Dec 2026 (Jodie): links inside the dark How-it-works block and the three guide cards rendered dark on dark */
[class*="sie-our-approach-text_"] a,.sie-how-we-can-help_5-text a,.sie-how-we-can-help_8-text a,.sie-how-we-can-help_11-text a{color:inherit!important;text-decoration:underline;text-underline-offset:3px}
/* 8 Dec 2026 desktop (Jodie): the quote attribution sat 59px lower than before the rewrite */
@media (min-width:768px){.sie-large-quote_1{top:calc(233*var(--u))}}
""", '8 Dec 2026 phone-layout gap corrections, elopement page')
append('london-engagement-photographer', """
/* 8 Dec 2026 desktop (Jodie): the quote attribution sat 59px lower than before the rewrite */
@media (min-width:768px){.sie-large-quote_1{top:calc(233*var(--u))}}
""", 'quote attribution sat 59px lower')
bump('index.html','home',14,15); bump('elopement-photography-london.html','elopement-photography-london',11,12); bump('london-engagement-photographer.html','london-engagement-photographer',12,13)
print('DRY RUN' if DRY else 'APPLIED')
