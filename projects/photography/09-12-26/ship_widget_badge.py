#!/usr/bin/env python3
"""9 Dec 2026. ElevenLabs widget: remove the "Powered by" badge.

ElevenLabs support (9 Dec) said the dashboard strips platform_settings.widget.disable_banner
on publish and the only route is the embed. But no released widget build (checked 0.30.0 and
0.31.1, the current latest) reads a `disable-banner` attribute; the badge renders from
`disable_banner` in the widget config the widget fetches from
GET https://api.elevenlabs.io/v1/convai/agents/<agent-id>/widget (public, CORS *).

So the page's loader now makes that same request itself, sets disable_banner to true, and hands
the result to the widget through its `override-config` attribute (the widget then skips its own
fetch, so the request count is unchanged). The per-attribute overrides (variant=compact on
phones) still apply on top. If the request fails or takes more than 2.5 s, the widget loads as
before (badge shown, nothing else lost). The `disable-banner="true"` attribute stays on the tag
for the day a widget build does read it.
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
REBUILD = ROOT / 'projects/photography/27-11-26/rebuild'
SRC = 'https://unpkg.com/@elevenlabs/convai-widget-embed@0.31.1/dist/index.js'

OLD = ('<script>(function(){var d=0;function go(){if(d)return;d=1;var s=document.createElement("script");'
       's.src="' + SRC + '";s.async=1;document.body.appendChild(s);}'
       '["scroll","pointerdown","keydown","touchstart"].forEach(function(e){addEventListener(e,go,{once:true,passive:true})});'
       'addEventListener("load",function(){setTimeout(go,6000)});})();</script>')

NEW = ('<script>(function(){var d=0;function go(){if(d)return;d=1;'
       'var el=document.querySelector("elevenlabs-convai"),id=el&&el.getAttribute("agent-id");'
       'function load(){var s=document.createElement("script");s.src="' + SRC + '";s.async=1;document.body.appendChild(s);}'
       'if(!el||!id||!window.fetch){load();return;}'
       'var t=setTimeout(function(){t=0;load();},2500);'
       'fetch("https://api.elevenlabs.io/v1/convai/agents/"+id+"/widget").then(function(r){return r.json()})'
       '.then(function(j){var c=j&&j.widget_config;if(c){c.disable_banner=true;el.setAttribute("override-config",JSON.stringify(c));}})'
       '.catch(function(){}).then(function(){if(t){clearTimeout(t);load();}});}'
       '["scroll","pointerdown","keydown","touchstart"].forEach(function(e){addEventListener(e,go,{once:true,passive:true})});'
       'addEventListener("load",function(){setTimeout(go,6000)});})();</script>')

# blog/page/2 loaded the widget eagerly with a bare script tag; it gets the same lazy loader.
OLD2 = '<script src="https://unpkg.com/@elevenlabs/convai-widget-embed@0.31.1" async></script>'

pages = sorted(p for p in REBUILD.rglob('*.html') if 'elevenlabs-convai' in p.read_text())
hits = [p for p in pages if OLD in p.read_text()]
hits2 = [p for p in pages if OLD2 in p.read_text()]
print(f'{len(pages)} pages carry the widget; {len(hits)} carry the lazy loader; {len(hits2)} the bare tag')
if len(pages) != 27 or len(hits) + len(hits2) != 27:
    sys.exit('ABORT: expected 27 covered')
if '--write' not in sys.argv:
    sys.exit('dry run; pass --write to apply')
for p in hits:
    s = p.read_text(); assert s.count(OLD) == 1; p.write_text(s.replace(OLD, NEW))
for p in hits2:
    s = p.read_text(); assert s.count(OLD2) == 1; p.write_text(s.replace(OLD2, NEW))
print('written')
