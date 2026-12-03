"""Rebuild a captured Showit page as plain HTML + CSS with no Showit engine.

Inputs (per page slug):  site-capture/html/<slug>.html   original server-rendered page
                         site-capture/model/<slug>.json  Showit's own page model
Output:                  <out>/<route>/index.html + <out>/css/<slug>.css

How the layout is reproduced
  Showit positions every element absolutely on a 1200px desktop canvas and a 320px mobile
  canvas, then scales the canvas with JavaScript. Here the same geometry is kept, but every
  px value is rewritten as calc(N * var(--u)), where --u is one canvas pixel:
      mobile   --u = 100vw / 320
      desktop  --u = min(1px, 100vw / 1200)
  so the page scales with pure CSS. Edge-locked elements and window-height blocks get
  override rules generated from the model.

Usage: render.py <capture_dir> <slug> <route> <out_dir>
"""
import re, json, sys, os, html as H

cap, slug, route, out = sys.argv[1:5]
src = open(f'{cap}/html/{slug}.html', encoding='utf-8', errors='replace').read()
model = json.load(open(f'{cap}/model/{slug}.json'))
BREAK = model.get('break', 768)
DW, MW = model['desktop']['w'], model['mobile']['w']
blocks = {b['slug']: b for b in model['blockData']}
els = {e['id']: e for e in model['elementData']}

# ---------------------------------------------------------------- images
IMG_W = [480, 960, 1600, 2400]
manifest = json.load(open(f'{cap}/assets/manifest.json')) if os.path.exists(f'{cap}/assets/manifest.json') else {}

def img_tag(key, alt, dw, mw, eager=False, cls='se-img'):
    """<img> with srcset from the local optimised set. dw/mw = element width in canvas px."""
    info = manifest.get(key)
    alt = H.escape(alt or '', quote=True)
    if not info:
        return f'<img class="{cls}" src="https://static.showit.co/1200/{key}" alt="{alt}" loading="lazy">'
    if info.get('raw'):  # svg / small png copied as-is
        return f'<img class="{cls}" src="/img/{info["raw"]}" alt="{alt}" loading="lazy" decoding="async">'
    srcset = ', '.join(f'/img/{info["base"]}-{w}.webp {w}w' for w in info['widths'])
    d_sz = f'min({dw}px, {dw / DW * 100:.1f}vw)' if dw else '100vw'
    m_sz = f'{(mw or MW) / MW * 100:.0f}vw'
    sizes = f'(min-width: {BREAK}px) {d_sz}, {m_sz}'
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    mid = info['widths'][min(1, len(info['widths']) - 1)]
    return (f'<img class="{cls}" src="/img/{info["base"]}-{mid}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{info["w"]}" height="{info["h"]}" alt="{alt}" {load} decoding="async">')

# ---------------------------------------------------------------- css
css_all = ''.join(re.findall(r'<style[^>]*>(.*?)</style>', src, re.S))
css_all = re.sub(r'/\*.*?\*/', '', css_all, flags=re.S)

def px(v):
    return re.sub(r'(-?\d*\.?\d+)px', lambda m: '0' if float(m.group(1)) == 0 else f'calc({m.group(1)}*var(--u))', v)

def fix_decl(sel, body):
    """Image elements are real <img> now, so background-* becomes object-*."""
    if sel.rstrip().endswith('.se-img') or ' .se-img' in sel:
        body = re.sub(r'background-repeat:[^;]*;?', '', body)
        body = body.replace('background-size:', 'object-fit:').replace('background-position:', 'object-position:')
    return body

font_faces, base_rules, d_rules, m_rules = [], [], [], []
for m in re.finditer(r'@font-face\s*\{[^}]*\}', css_all):
    ff = m.group(0)
    ff = re.sub(r"url\('?//static\.showit\.co/file/[\w-]+/\w+/([^')]+)'?\)", r"url('/fonts/\1') format('woff')", ff)
    font_faces.append(ff.rstrip('}') + 'font-display:swap;}')
rest = re.sub(r'@font-face\s*\{[^}]*\}', '', css_all)
# keyframes and other at-rules pass through untouched
at_rules = re.findall(r'@(?:-webkit-)?keyframes[^{]*\{(?:[^{}]*\{[^}]*\})*[^}]*\}', rest)
rest = re.sub(r'@(?:-webkit-)?keyframes[^{]*\{(?:[^{}]*\{[^}]*\})*[^}]*\}', '', rest)
# @media / @supports blocks (WordPress plugin styles) contain nested rules: pass them through whole
def _take_nested(t):
    keep, outp, i = [], [], 0
    for m in re.finditer(r'@(?:media|supports)[^{]*\{', t):
        if m.start() < i: continue
        d, k = 1, m.end()
        while k < len(t) and d:
            d += {'{': 1, '}': -1}.get(t[k], 0); k += 1
        outp.append(t[i:m.start()]); keep.append(t[m.start():k]); i = k
    outp.append(t[i:])
    return ''.join(outp), keep
rest, nested = _take_nested(rest)
at_rules += nested
for sel_raw, body in re.findall(r'([^{}]+)\{([^}]*)\}', rest):
    buckets = {'d': [], 'm': [], 'b': []}
    for sel in sel_raw.split(','):
        sel = sel.strip()
        if not sel: continue
        mm = re.match(r'^(?:html)?\.([dm])\b\s*(.*)$', sel)
        if mm:
            buckets[mm.group(1)].append(mm.group(2).strip() or 'html')
        else:
            buckets['b'].append(sel)
    for k, sels in buckets.items():
        if not sels: continue
        s = ', '.join(sels); b = fix_decl(s, body.strip())
        if not b: continue
        if k == 'b': base_rules.append(f'{s}{{{b}}}')
        elif k == 'd': d_rules.append(f'{s}{{{px(b)}}}')
        else: m_rules.append(f'{s}{{{px(b)}}}')

# ---- overrides generated from the model: edge locking + window-height blocks
# line elements carry their own rotation maths as data attributes in the markup
LINE = {}
for lm in re.finditer(r'data-sid="([^"]+)"[^>]*>\s*<svg class="se-line"><line([^>]*)>', src):
    at = dict(re.findall(r'data-([dm])-(widthoffset|heightoffset|rotation)="([^"]*)"', lm.group(2)) and
              [((l, k), float(v or 0)) for l, k, v in re.findall(r'data-([dm])-(widthoffset|heightoffset|rotation)="([^"]*)"', lm.group(2))])
    LINE[lm.group(1)] = at

def bg_pos(code):
    h = {'l': '0%', 'c': '50%', 'r': '100%'}.get((code or 'cm')[0], '50%')
    v = {'t': '0%', 'm': '50%', 'b': '100%'}.get((code or 'cm')[1:2], '50%')
    return f'{h} {v}'

def lock_rules(layout):
    out_r = []
    for e in model['elementData']:
        g = e.get(layout, {}); blk = blocks.get(e['blockId'], {}); bg = blk.get(layout, {})
        x, y, w, h = g.get('x', 0), g.get('y', 0), g.get('w', 0), g.get('h', 0)
        is_line = e['type'] == 'line'
        la = LINE.get(e['id'], {})
        rot = la.get((layout, 'rotation'), g.get('a', 0) if is_line else 0)
        wo = la.get((layout, 'widthoffset'), 0) if (is_line and rot) else 0
        ho = la.get((layout, 'heightoffset'), 0) if (is_line and rot) else 0
        lh = g.get('lockH') if layout == 'd' else None
        nature = bg.get('nature')
        lv = g.get('lockV') if nature in ('wH', 'dH') else None
        pv = 'var(--p)' if nature == 'wH' else None
        if is_line and lh and rot == 90: lh = {'rs': 'r', 'ls': 'l', 's': None}.get(lh, lh)
        if is_line and lv and rot == 0:  lv = {'ts': 't', 'bs': 'b', 's': None}.get(lv, lv)
        decl = []
        left = f'{x + wo}*var(--u)'; top = f'{y - ho}*var(--u)'
        if lh in ('l', 's', 'ls'): decl.append(f'left:calc({left} - var(--off))')
        elif lh == 'r':            decl.append(f'left:calc({left} + var(--off))')
        elif wo:                   decl.append(f'left:calc({left})')
        if lh == 's':              decl.append(f'width:calc({w}*var(--u) + 2*var(--off))')
        elif lh in ('ls', 'rs'):   decl.append(f'width:calc({w}*var(--u) + var(--off))')
        if nature == 'dH':
            if lv in ('b',):            decl.append(f'top:calc({top} + var(--dh, 0px))')
            elif ho:                    decl.append(f'top:calc({top})')
            if lv in ('s', 'bs', 'ts'): decl.append(f'height:calc({h}*var(--u) + var(--dh, 0px))')
        else:
            if lv in ('t', 's', 'ts'): decl.append(f'top:calc({top} - var(--p))')
            elif lv == 'b':            decl.append(f'top:calc({top} + var(--p))')
            elif ho:                   decl.append(f'top:calc({top})')
            if lv == 's':              decl.append(f'height:calc({h}*var(--u) + 2*var(--p))')
            elif lv in ('ts', 'bs'):   decl.append(f'height:calc({h}*var(--u) + var(--p))')
        if g.get('a') and not is_line: decl.append(f'transform:rotate({g["a"]}deg)')
        if decl: out_r.append(f'.sie-{e["id"]}{{{";".join(decl)}}}')
        t = g.get('trIn')
        if t: out_r.append(f'[data-tran="{e["id"]}"]{{--td:{float(t.get("d", .5) or .5):g}s;--tdl:{float(t.get("dl", 0) or 0):g}s}}')
    for b in model['blockData']:
        g = b.get(layout, {}); s = b['slug']; hgt = g.get('h', 0)
        if g.get('nature') == 'wH':
            out_r.append(f'.sib-{s}{{--p:max(0px, calc((100vh - {hgt}*var(--u))/2));height:max(100vh, calc({hgt}*var(--u)))}}')
            out_r.append(f'.sib-{s} > .ss > .sc, .sib-{s} > .ss-s > .sc, .sib-{s} > .sc{{height:calc({hgt}*var(--u));top:var(--p)}}')
        if g.get('nature') == 'dH':
            out_r.append(f'.sib-{s}{{height:calc({hgt}*var(--u) + var(--dh, 0px))}}')
            out_r.append(f'.sib-{s} > .ss > .sc, .sib-{s} > .ss-s > .sc, .sib-{s} > .sc{{height:100%}}')
        side = g.get('locking', {}).get('side')
        if side == 't':  out_r.append(f'.sib-{s}{{position:fixed;top:0;left:0;width:100%}}')
        if side == 'st': out_r.append(f'.sib-{s}{{position:sticky;top:calc({float(g["locking"].get("offset") or 0):g}*var(--u))}}')
        if b.get('visible') not in ('a', layout): out_r.append(f'.sib-{s}{{display:none}}')
        # background images, block level and per state
        for scope, cfg in [(f'.sib-{s} > .ss-bg', g)] + [(f'.sis-{s}_{st["slug"]}', st.get(layout, {})) for st in b.get('states', [])]:
            if cfg.get('bgMediaType') == 'image' and cfg.get('bgImage', {}).get('key'):
                r = [f'object-fit:{"contain" if cfg.get("bgScale") == "fit" else "cover"}', f'object-position:{bg_pos(cfg.get("bgPos"))}',
                     f'opacity:{float(cfg.get("bgOpacity", 100)) / 100:g}', 'display:block']
                out_r.append(f'{scope} > .sb-bg.bg-{layout}{{{";".join(r)}}}')
    return out_r

BASE = f"""
*,*::before,*::after{{box-sizing:border-box}}
html{{-webkit-text-size-adjust:100%;text-size-adjust:100%}}
body,h1,h2,h3,h4,h5,h6,p,nav,ul,ol,figure{{margin:0;padding:0;font-weight:inherit;font-size:inherit}}
body{{overflow-x:hidden}}
a{{color:inherit;text-decoration:none}}
img{{display:block;border:0}}
.sp{{position:relative;width:100%;overflow-x:clip}}
.sb{{position:relative;pointer-events:none}}
.ss-s,.ss{{position:absolute;inset:0;pointer-events:none}}
.ss{{opacity:0;visibility:hidden;transition:opacity .9s ease,visibility 0s .9s}}
.ss.sactive{{opacity:1;visibility:visible;transition:opacity .9s ease}}
.sc{{position:relative;height:100%;margin:0 auto;pointer-events:none;width:calc(var(--cw)*var(--u))}}
.se{{position:absolute;display:block;pointer-events:auto;outline:none}}
.se-t{{position:absolute;inset:0;background:transparent;border:0;padding:0;overflow:visible}}
.se-rc a{{text-decoration:underline}}
.se-img{{width:100%;height:100%;object-fit:cover;object-position:50% 50%}}
.se-icon,.se-line,.se-simple{{width:100%;height:100%}}
.se-img > img{{width:100%;height:100%;object-fit:cover;display:block}}
.se-wpt{{position:absolute;inset:0 0 auto 0;height:auto}}
.se-wpt img{{max-width:100%;height:auto}}
.se-wpt p,.se-wpt h2,.se-wpt h3,.se-wpt h4,.se-wpt ul,.se-wpt ol{{margin:0 0 1em}}
.se-wpt ul,.se-wpt ol{{padding-left:1.4em}}
.se-icon svg{{width:100%;height:100%;display:block}}
.se-line svg{{width:100%;height:100%;vertical-align:top}}
.se-pc{{cursor:pointer}}
.sg{{position:relative;width:100%;height:100%;overflow:hidden}}
.sg img{{position:absolute;inset:0;opacity:0;transition:opacity .75s ease}}
.sg img.on{{opacity:1}}
.stg{{position:relative;width:100%;padding:var(--tg)}}
.stg-item{{position:absolute;padding:var(--tg)}}
.stg-img{{width:100%;height:auto}}
.sb-bg{{position:absolute;inset:0;width:100%;height:100%;display:none;pointer-events:none}}
.sf{{position:relative;width:100%;height:100%;overflow:hidden;touch-action:pan-y}}
.sf-track{{display:flex;height:100%;gap:calc(16*var(--u));will-change:transform;transition:transform .6s cubic-bezier(.25,.1,.25,1)}}
.sf-cell{{height:100%;width:auto;flex:none;object-fit:cover}}
.js .tr{{opacity:0;transition:opacity var(--td,.5s) ease var(--tdl,0s)}}
.js .tr.in{{opacity:1}}
.js .tr-l,.js .tr-r,.js .tr-u,.js .tr-d{{opacity:1;transition:transform var(--td,1s) ease var(--tdl,0s)}}
.js .tr-l{{transform:translate3d(-100%,0,0)}}.js .tr-r{{transform:translate3d(100%,0,0)}}
.js .tr-u{{transform:translate3d(0,100vh,0)}}.js .tr-d{{transform:translate3d(0,-100vh,0)}}
.js .tr-l.in,.js .tr-r.in,.js .tr-u.in,.js .tr-d.in{{transform:none}}
@media (prefers-reduced-motion:reduce){{.js .tr,.js .tr-l,.js .tr-r,.js .tr-u,.js .tr-d{{opacity:1;transform:none;transition:none}}.sf-track,.sf-cell,.ss{{transition:none}}}}
:root{{--cw:{MW};--u:calc(100vw / {MW});--off:0px;--tg:calc(13.1*var(--u))}}
@media (min-width:{BREAK}px){{:root{{--cw:{DW};--tg:17.5px;--u:min(1px, calc(100vw / {DW}));--off:max(0px, calc((var(--vw,100vw) - {DW}px) / 2))}}}}
"""

css = '\n'.join(font_faces) + BASE + '\n'.join(base_rules) + '\n' + '\n'.join(at_rules)
css += f'\n@media (max-width:{BREAK - 1}px){{\n' + '\n'.join(m_rules + lock_rules('m')) + '\n}\n'
css += f'@media (min-width:{BREAK}px){{\n' + '\n'.join(d_rules + lock_rules('d')) + '\n}\n'

# ---------------------------------------------------------------- markup
def close_of(s, start, tag):
    """index just past the closing tag matching the open tag that begins at `start`."""
    depth, i = 0, start
    pat = re.compile(r'<(/?)%s\b[^>]*?(/?)>' % tag, re.S)
    for m in pat.finditer(s, start):
        if m.group(2): continue
        depth += -1 if m.group(1) else 1
        if depth == 0: return m.end()
    return len(s)

_i = src.find('<div id="si-sp"')
body = src[_i: close_of(src, _i, 'div')]
body = re.sub(r'<script\b.*?</script>', '', body, flags=re.S)
body = re.sub(r'<!--.*?-->', '', body, flags=re.S)
first_block = model['blockData'][0]['slug'] if model['blockData'] else ''
eager_blocks = {b['slug'] for b in model['blockData'][:4]}

# galleries first (they contain several <noscript><img>)
def do_galleries(s):
    for sid, e in els.items():
        if e['type'] != 'gallery': continue
        for m in list(re.finditer(r'<div[^>]*data-sid="%s"[^>]*>' % re.escape(sid), s)):
            a = m.end(); z = close_of(s, m.start(), 'div')
            inner_end = s.rfind('</div>', a, z)
            alts = dict(re.findall(r'static\.showit\.co/\w+/([^"]+)"[^>]*alt="([^"]*)"', s[a:inner_end]))
            imgs = ''.join(img_tag(i['key'], H.unescape(alts.get(i['key'], i.get('desc', ''))), e['d'].get('w'), e['m'].get('w'),
                                   cls='se-img' + (' on' if n == 0 else '')) for n, i in enumerate(e.get('imgs', [])))
            aa = (e.get('d', {}).get('g', {}) or {}).get('aa') or (e.get('m', {}).get('g', {}) or {}).get('aa') or ''
            if e.get('gal') == 'tile':
                cols_d, cols_m = e['d'].get('cols', 4), e['m'].get('cols', 2)
                cells = ''.join('<div class="stg-item">' + img_tag(i['key'], H.unescape(alts.get(i['key'], i.get('desc', ''))), round(e['d'].get('w', 1200) / cols_d), round(e['m'].get('w', 320) / cols_m), cls='stg-img') + '</div>' for i in e.get('imgs', []))
                s = s[:a] + f'<div class="stg" data-cols-d="{cols_d}" data-cols-m="{cols_m}">{cells}</div>' + s[inner_end:]
            elif e.get('gal') == 'sliding':
                cells = ''.join(img_tag(i['key'], H.unescape(alts.get(i['key'], i.get('desc', ''))), round(e['d'].get('h', 400) * i.get('ar', 1.5)), round(e['m'].get('h', 200) * i.get('ar', 1.5)), cls='sf-cell') for i in e.get('imgs', []))
                s = s[:a] + f'<div class="sf" data-aa="{aa}"><div class="sf-track">{cells}</div></div>' + s[inner_end:]
            else:
                s = s[:a] + f'<div class="sg" data-aa="{aa}">{imgs}</div>' + s[inner_end:]
            break
    return s
body = do_galleries(body)

# single graphics / svgs
def repl_img(m):
    sid = m.group(1); e = els.get(sid, {})
    key = (e.get('c') or {}).get('key')
    alt = H.unescape(m.group(3) or m.group(2) or '')
    if not key:
        return m.group(0)
    return img_tag(key, alt, e.get('d', {}).get('w'), e.get('m', {}).get('w'), eager=e.get('blockId') in eager_blocks and e.get('visible') != 'm')
body = re.sub(r'<div[^>]*data-img="([^"]+)"[^>]*>(?:<span role="img" aria-label="([^"]*)"></span>)?</div>'
              r'(?:<noscript><img[^>]*?alt="([^"]*)"[^>]*/?></noscript>)?', repl_img, body)
body = re.sub(r'<noscript>.*?</noscript>', '', body, flags=re.S)

# block and state background images
def bg_imgs(cfgs):
    t = ''
    for lay, cfg in cfgs:
        if cfg.get('bgMediaType') == 'image' and cfg.get('bgImage', {}).get('key'):
            t += img_tag(cfg['bgImage']['key'], '', DW if lay == 'd' else 0, MW, cls=f'sb-bg bg-{lay}').replace('alt=""', 'alt="" aria-hidden="true"')
    return t
for b in model['blockData']:
    s_ = b['slug']
    t = bg_imgs([('d', b.get('d', {})), ('m', b.get('m', {}))])
    if t:
        body = re.sub(r'(<div id="%s" data-bid="[^"]*" class="sb [^"]*"><div class="ss-s ss-bg">)' % re.escape(s_), lambda m: m.group(1) + t, body, count=1)
    for st in b.get('states', []):
        t = bg_imgs([('d', st.get('d', {})), ('m', st.get('m', {}))])
        if t:
            body = re.sub(r'(<div id="%s_%s" class="ss [^"]*">)' % (re.escape(s_), re.escape(st['slug'])), lambda m: m.group(1) + t, body, count=1)

# state links keep their behaviour, they must not navigate home
body = re.sub(r'<a href="#/"([^>]*data-state=)', r'<a href="#" role="button"\1', body)
body = re.sub(r'<a href="#/"([^>]*data-scrollto="(#[^"]+)")', r'<a href="\2"\1', body)

# click actions + entrance transitions from the model
def add_attr(s, sid, attr):
    return re.sub(r'(<(?:div|a)\b[^>]*data-sid="%s")' % re.escape(sid), lambda m: m.group(1) + ' ' + attr, s, count=0)
for sid, e in els.items():
    if e.get('pc'):
        body = add_attr(body, sid, "data-pc='%s'" % H.escape(json.dumps(e['pc']), quote=False).replace("'", '&#39;'))
def tr_wrap(m):
    sid = m.group(2); e = els.get(sid, {})
    t = e.get('d', {}).get('trIn') or e.get('m', {}).get('trIn') or {}
    cl = t.get('cl', 'fadeIn'); kind = ' tr-l' if cl == 'slideInLeft' else ' tr-r' if cl == 'slideInRight' else ' tr-u' if cl == 'slideInUp' else ' tr-d' if cl == 'slideInDown' else ''
    return f'<div class="{m.group(1)} tr{kind}" data-tran="{sid}">'
body = re.sub(r'<div class="(str-i[md](?: str-i[md])?)" data-tran="([^"]+)">', tr_wrap, body)
body = body.replace(' style="width:1200px"', '').replace('href="#/"', 'href="%s"' % (route.rstrip('/') or '/'))
body = re.sub(r'href="https?://(?:www\.)?hadiphotographylondon\.com(/[^"]*)?"', lambda m: f'href="{m.group(1) or "/"}"', body)

# WordPress content images: serve the rescued originals from the same /wp-content/uploads/ path
MEDIA = os.environ.get('WP_MEDIA', '')
have_media = set(os.listdir(MEDIA)) if MEDIA and os.path.isdir(MEDIA) else set()
def wp_img(m):
    tag = re.sub(r'\s(?:srcset|sizes)="[^"]*"', '', m.group(0))
    def fix(mm):
        rel = mm.group(1)
        if have_media and rel.replace('/', '__') not in have_media:
            base = re.sub(r'-\d+x\d+(\.[a-zA-Z]+)$', r'\1', rel)
            if base.replace('/', '__') in have_media: rel = base
        return 'src="/wp-content/uploads/' + rel + '"'
    tag = re.sub(r'src="https?://(?:www\.)?hadiphotographylondon\.com/wp-content/uploads/([^"]+)"', fix, tag)
    return tag if 'loading=' in tag else tag.replace('<img', '<img loading="lazy" decoding="async"', 1)
body = re.sub(r'<img\b[^>]*wp-content/uploads[^>]*>', wp_img, body)
body = re.sub(r'<form\b.*?</form>', '', body, flags=re.S)   # WordPress comment and search forms have no backend here

# block-level data the runtime needs: states auto-advance, scroll triggers
bmeta = {}
for b in model['blockData']:
    d = {}
    if b.get('ps'): d['ps'] = b['ps']
    for lay in ('d', 'm'):
        st = (b.get('stateTrans') or [{}])
        aav = b.get(lay, {}).get('aav')
        if aav: d.setdefault('aav', {})[lay] = aav
    if b.get('stateTrans'): d['st'] = b['stateTrans']
    dh = [l for l in ('d', 'm') if b.get(l, {}).get('nature') == 'dH']
    if dh: d['dh'] = dh
    if b.get('visible') in ('d', 'm'): d['vis'] = b['visible']
    par = {}
    for lay in ('d', 'm'):
        g = b.get(lay, {})
        if (g.get('locking') or {}).get('side'): continue
        for name, cfg in [('', g)] + [(st['slug'], st.get(lay, {}) if isinstance(st.get(lay), dict) else {}) for st in b.get('states', []) or []]:
            if cfg.get('bgMediaType') != 'image' or cfg.get('bgScale', 'cover') != 'cover': continue
            sc = cfg.get('bgScroll'); P = 1 if sc == 'f' else (.5 if sc == 'x' and lay == 'd' else 0)   # Showit: fixed, or half-speed parallax on desktop
            if P: par.setdefault(lay, {})[name] = P
    if par: d['par'] = par
    if d: bmeta[b['slug']] = d

# ---------------------------------------------------------------- head
def meta(pat):
    m = re.search(pat, src, re.S | re.I); return m.group(1).strip() if m else ''
title = re.sub(r'\s+', ' ', meta(r'<title>(.*?)</title>'))
desc = meta(r'<meta name="description" content="([^"]*)"')
canon = 'https://www.hadiphotographylondon.com' + ('' if route == '/' else route)
og = '\n'.join(re.findall(r'<meta property="og:[^>]*>', src))
ld = '\n'.join(re.findall(r'<script type="application/ld\+json"[^>]*>.*?</script>', src, re.S))
gfonts = meta(r'<link[^>]*href="(https://fonts\.googleapis\.com/css[^"]*)"')
eleven = re.search(r'<elevenlabs-convai[^>]*>\s*</elevenlabs-convai>', src)
dubsado = 'hello.dubsado.com' in body

head = f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
{og}
<link rel="icon" href="/img/favicon.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{H.escape(gfonts)}&display=swap">
<link rel="stylesheet" href="/css/{slug}.css">
<script>document.documentElement.classList.add('js')</script>
{ld}
<script async src="https://www.googletagmanager.com/gtag/js?id=G-7NB9D2XR7N"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","G-7NB9D2XR7N");</script>
</head>
<body>
"""
# phones get the widget's compact size: the full card covered most of the bottom of the screen
MOBILE_CHAT = '<script>if(matchMedia("(max-width:767px)").matches)document.querySelector("elevenlabs-convai").setAttribute("variant","compact")</script>'
foot = f"""
<script>window.__blocks={json.dumps(bmeta)}</script>
<script src="/js/site.js" defer></script>
{'<script src="https://cdnjs.cloudflare.com/ajax/libs/iframe-resizer/3.5.14/iframeResizer.min.js" defer></script><script>addEventListener("load",function(){if(window.iFrameResize)iFrameResize({checkOrigin:false,heightCalculationMethod:"taggedElement"},"iframe[src*=dubsado]")})</script>' if dubsado else ''}
{(eleven.group(0) + MOBILE_CHAT + '<script src="https://unpkg.com/@elevenlabs/convai-widget-embed" async></script>') if eleven else ''}
</body>
</html>
"""
dest = os.path.join(out, route.strip('/'))
os.makedirs(dest, exist_ok=True); os.makedirs(f'{out}/css', exist_ok=True)
page = head + body + foot
open(f'{dest}/index.html', 'w').write(page)
open(f'{out}/css/{slug}.css', 'w').write(css)
print(f'{route:42} html {len(page)//1024:4} KB (was {len(src)//1024} KB)   css {len(css)//1024} KB   blocks {len(blocks)}  elements {len(els)}')
