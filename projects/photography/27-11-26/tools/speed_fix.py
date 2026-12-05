"""Load late what isn't needed early (6 Dec 2026). Idempotent.
- Menu photo (6918-mijdwd) and 'More to explore' share photos: loading=lazy.
- Dubsado form iframe: loading=lazy (its 1.7 MB + payment scripts load only near the form).
- ElevenLabs chat widget: loaded on first scroll/tap/key, or 6 s after load, version pinned (skips a redirect)."""
import re, glob, os
os.chdir(os.path.join(os.path.dirname(__file__), '..', 'rebuild'))
WIDGET_OLD = '<script src="https://unpkg.com/@elevenlabs/convai-widget-embed" async></script>'
WIDGET_NEW = ('<script>(function(){var d=0;function go(){if(d)return;d=1;var s=document.createElement("script");'
              's.src="https://unpkg.com/@elevenlabs/convai-widget-embed@0.30.0/dist/index.js";s.async=1;document.body.appendChild(s);}'
              '["scroll","pointerdown","keydown","touchstart"].forEach(function(e){addEventListener(e,go,{once:true,passive:true})});'
              'addEventListener("load",function(){setTimeout(go,6000)});})();</script>')
def lazy(tag):
    if 'loading=' in tag: return tag
    return tag.replace('<img', '<img loading="lazy" decoding="async"', 1)
n = {}
for f in glob.glob('*.html') + glob.glob('blog/*/index.html') + ['blog/index.html']:
    s = open(f).read(); o = s
    s = re.sub(r'<img\b[^>]*(6918-mijdwd|/img/share/)[^>]*>', lambda m: lazy(m.group(0)), s)
    s = re.sub(r'<iframe\b(?![^>]*loading=)([^>]*dubsado[^>]*)>', r'<iframe loading="lazy"\1>', s)
    s = s.replace(WIDGET_OLD, WIDGET_NEW)
    if s != o: open(f, 'w').write(s); n[f] = 1
print(len(n), 'pages changed')
