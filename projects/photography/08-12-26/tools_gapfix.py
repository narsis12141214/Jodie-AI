import json,re,sys
CSS='/Users/hadi/Developer/Jodie-AI/projects/photography/27-11-26/rebuild/css/london-engagement-photographer.css'
css=open(CSS,encoding='utf-8').read()
# mobile block = first @media (max-width:767px){ ... } up to the desktop @media (min-width:768px){ at line ~1498
mi=css.index('@media (max-width:767px){'); di=css.index('@media (min-width:768px){', mi)
mob=css[mi:di]
top_u={}; h_u={}
for m in re.finditer(r'\.sie-([\w-]+)\{([^}]*)\}',mob):
    idd,body=m.group(1),m.group(2)
    t=re.search(r'(?<![\w-])top:calc\((-?[\d.]+)\*var\(--u\)\)',body)
    if t and idd not in top_u: top_u[idd]=float(t.group(1))
    hh=re.search(r'(?<![\w-])height:calc\((-?[\d.]+)\*var\(--u\)\)',body)
    if hh and idd not in h_u: h_u[idd]=float(hh.group(1))
sec_h={}
for m in re.finditer(r"\.sib-([\w-]+)\{height:calc\((-?[\d.]+)\*var\(--u\)\);?\}",mob):
    sec_h.setdefault(m.group(1),float(m.group(2)))
U=412/320
P=json.load(open('gaps_p412.json')); L={s['sec']:s for s in json.load(open('gaps_l412.json'))}
def merged(items):
    sp=sorted([(i['top'],i['bot'],i['id']) for i in items]); out=[]
    for t,b,i in sp:
        if out and t<=out[-1][1]+2: out[-1]=(out[-1][0],max(out[-1][1],b),out[-1][2]+[i])
        else: out.append((t,b,[i]))
    return out
rules=[]; plan=[]
SKIP_PREFIX=('the-process-0',)  # sticky stacked steps: leave
MANUAL_SHIFT={('how-we-can-help','how-we-can-help_0'):102}
MANUAL_TARGET={('large-quote','large-quote_0','large-quote_1'):26, ('our-approach-sticky','our-approach-sticky_2','our-approach-sticky_3'):20}
for s in P:
    name=s['sec'][4:]
    if name.startswith(SKIP_PREFIX) or name not in sec_h: continue
    l=L.get(s['sec']); 
    if not l: continue
    mp=merged(s['items']); ml=merged(l['items'])
    if not mp or not ml: continue
    # live gaps keyed by (first id of a, first id of b)
    lg={}
    for a,b in zip(ml,ml[1:]): lg[(a[2][0],b[2][0])]=b[0]-a[1]
    cum=0.0; shifts=[]  # (index of span to start shifting, px)
    for k,(a,b) in enumerate(zip(mp,mp[1:])):
        gp=b[0]-a[1]; key=(a[2][0],b[2][0]); gl=lg.get(key)
        tgt=None
        if gl is not None and gp-gl>=40: tgt=gl
        elif (name,a[2][0],b[2][0]) in MANUAL_TARGET and gp-MANUAL_TARGET[(name,a[2][0],b[2][0])]>=40: tgt=MANUAL_TARGET[(name,a[2][0],b[2][0])]
        extra=MANUAL_SHIFT.get((name,b[2][0]),0)
        if tgt is None and not extra: continue
        d=(gp-tgt if tgt is not None else 0)+extra; cum+=d
        for span in mp[k+1:]:
            pass
        shifts.append((k+1,d))
    # tail
    tail_p=s['height']-mp[-1][1]; tail_l=l['height']-ml[-1][1]
    tail_cut=max(0,tail_p-tail_l) if tail_p-tail_l>=40 else 0
    if not shifts and not tail_cut: continue
    # per element cumulative shift
    el_shift={}
    for k,d in shifts:
        for span in mp[k:]:
            for idd in span[2]: el_shift[idd]=el_shift.get(idd,0)+d
    for idd,tu in top_u.items():
        if not idd.startswith(name+'_') or idd in el_shift: continue
        tpx=tu*U; add=0
        for k,d in shifts:
            if tpx>=mp[k][0]+2: add+=d
        if add: el_shift[idd]=add; plan.append(f"    + unmeasured {idd} (h {h_u.get(idd)}u) shifted {add:.0f}px")
    for idd,px in el_shift.items():
        if idd not in top_u: plan.append(f"  !! no mobile top rule for {idd} (shift {px:.0f}px skipped)"); continue
        nu=top_u[idd]-px/U
        rules.append(f".sie-{idd}{{top:calc({nu:.1f}*var(--u))}}")
    total=cum+tail_cut
    nh=sec_h[name]-total/U
    rules.append(f".sib-{name}{{height:calc({nh:.1f}*var(--u))}}")
    plan.append(f"{name}: shifts {[(mp[k][2][0],round(d)) for k,d in shifts]} tail cut {tail_cut:.0f}px; section {sec_h[name]:.0f}u -> {nh:.1f}u; {len(el_shift)} elements moved")
rules.append(".sie-brand-bio_4{top:calc(%.1f*var(--u))} /* the line under a one-line label: 25px closer than the shifted position */" % (top_u["brand-bio_4"]-47/U-25/U))
rules.append(".sie-couples-celebrating-anniversary-milestone_0{height:calc(295*var(--u))} /* dark panel: the paragraph is 116px shorter at 412 */")
rules.append(".sib-couples-celebrating-anniversary-milestone{height:calc(611*var(--u))}")
plan.append("couples-celebrating-anniversary-milestone: manual, panel 380u -> 295u, section 696u -> 611u")
print("\n".join(plan))
open('gapfix.css','w').write("/* 8 Dec 2026 phone-layout gap corrections after the engagement rewrite (Jodie): elements below shortened text moved up to the live page's spacing; section heights reduced by the same amount. Generated from measured gaps at 412px against the live page. */\n@media (max-width:767px){\n"+"\n".join(rules)+"\n}\n")
print("rules:",len(rules))
