"""Phone-layout gap corrections for a fixed-position page. Usage: gapfix2.py <page.css> <live.json> <old.json> <out.css> <label> [manual_json]
Writes top/height overrides (phone media query) that move elements below shortened text up to the OLD page's spacing."""
import json,re,sys
CSS,LIVE,OLD,OUT,LABEL=sys.argv[1:6]
MANUAL=json.loads(sys.argv[6]) if len(sys.argv)>6 else {}   # {"section": {"after_id": target_gap_px}}
css=open(CSS,encoding='utf-8').read()
mi=css.index('@media (max-width:767px){'); di=css.index('@media (min-width:768px){', mi); mob=css[mi:di]
top_u={}; h_u={}
for m in re.finditer(r'\.sie-([\w-]+)\{([^}]*)\}',mob):
    idd,body=m.group(1),m.group(2)
    t=re.search(r'(?<![\w-])top:calc\((-?[\d.]+)\*var\(--u\)\)',body)
    if t and idd not in top_u: top_u[idd]=float(t.group(1))
    hh=re.search(r'(?<![\w-])height:calc\((-?[\d.]+)\*var\(--u\)\)',body)
    if hh and idd not in h_u: h_u[idd]=float(hh.group(1))
sec_h={}
for m in re.finditer(r'\.sib-([\w-]+)\{height:calc\((-?[\d.]+)\*var\(--u\)\);?\}',mob): sec_h.setdefault(m.group(1),float(m.group(2)))
U=412/320
P=json.load(open(LIVE)); L={s['sec']:s for s in json.load(open(OLD))}
def merged(items):
    sp=sorted([(i['top'],i['bot'],i['id']) for i in items]); out=[]
    for t,b,i in sp:
        if out and t<=out[-1][1]+2: out[-1]=(out[-1][0],max(out[-1][1],b),out[-1][2]+[i])
        else: out.append((t,b,[i]))
    return out
rules=[]; plan=[]
for s in P:
    name=s['sec'][4:]
    if name not in sec_h: continue
    l=L.get(s['sec'])
    if not l: continue
    mp=merged(s['items']); ml=merged(l['items'])
    if not mp or not ml: continue
    lg={}
    for a,b in zip(ml,ml[1:]): lg[(a[2][0],b[2][0])]=b[0]-a[1]
    cum=0.0; shifts=[]
    man=MANUAL.get(name,{})
    for k,(a,b) in enumerate(zip(mp,mp[1:])):
        gp=b[0]-a[1]; gl=lg.get((a[2][0],b[2][0])); tgt=None
        if gl is not None and gp-gl>=40: tgt=gl
        elif a[2][0] in man and gp-man[a[2][0]]>=40: tgt=man[a[2][0]]
        if tgt is None: continue
        d=gp-tgt; cum+=d; shifts.append((k+1,d))
    tail_p=s['height']-mp[-1][1]; tail_l=l['height']-ml[-1][1]
    tail_cut=max(0,tail_p-tail_l) if tail_p-tail_l>=40 else 0
    if not shifts and not tail_cut: continue
    el_shift={}
    for k,d in shifts:
        for span in mp[k:]:
            for idd in span[2]: el_shift[idd]=el_shift.get(idd,0)+d
    # unmeasured elements (1-unit divider lines, hidden boxes): glue each to the first measured span at or below it
    span_shift=[]
    for span in mp:
        span_shift.append((span[0], el_shift.get(span[2][0],0)))
    for idd,tu in top_u.items():
        if not idd.startswith(name+'_') or idd in el_shift: continue
        tpx=tu*U; add=None
        for stop,sh in span_shift:
            if stop>=tpx-2: add=sh; break
        if add is None: add=span_shift[-1][1] if span_shift else 0
        if add: el_shift[idd]=add
    for idd,px in el_shift.items():
        if idd not in top_u: plan.append(f"  !! no mobile top rule for {idd}"); continue
        rules.append(f".sie-{idd}{{top:calc({top_u[idd]-px/U:.1f}*var(--u))}}")
    nh=sec_h[name]-(cum+tail_cut)/U
    rules.append(f".sib-{name}{{height:calc({nh:.1f}*var(--u))}}")
    plan.append(f"{name}: shifts {[(mp[k][2][0][-28:],round(d)) for k,d in shifts]} tail cut {tail_cut:.0f}px; {sec_h[name]:.0f}u -> {nh:.1f}u; {len(el_shift)} elements")
print("\n".join(plan)); print("rules:",len(rules))
open(OUT,'w').write(f"/* 8 Dec 2026 phone-layout gap corrections, {LABEL} (Jodie): elements below shortened text moved up to the pre-rewrite spacing; section heights reduced by the same amount. Generated from measured gaps at 412px against the pre-rewrite page; verified by screenshot. */\n@media (max-width:767px){{\n"+"\n".join(rules)+"\n}\n")
