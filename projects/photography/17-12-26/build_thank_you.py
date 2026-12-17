#!/usr/bin/env python3
"""Build rebuild/thank-you.html and rebuild/css/thank-you.css from the contact page.

The contact form (Dubsado) redirects to /thank-you after submit; the page was lost in the
3 Dec rebuild. Frame = contact.html minus the form block, intro texts replaced, one new
element (intro_5) with the three guide links. noindex, not in the sitemap.
Texts come from the Copywriter's deck (projects/photography/17-12-26/copy-deck-thank-you.md).
Run: python3 projects/photography/17-12-26/build_thank_you.py   (from the repo root)
"""
import re, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
REB = ROOT / 'projects/photography/27-11-26/rebuild'
SRC = REB / 'contact.html'
OUT = REB / 'thank-you.html'
CSS_SRC = REB / 'css/contact.css'
CSS_OUT = REB / 'css/thank-you.css'
CSS_VER = 3

# ---- texts (deck) ----------------------------------------------------------
TITLE = 'Thank you | Hadi Photography London'
HEADING = 'Your message has reached me'
PARAGRAPH_HTML = ('Thank you for writing to me about your plans. I will reply to you personally within 24 to 48 hours. '
                  'It can land in spam or promotions, so please look there too. If nothing has arrived by then, write to me directly at '
                  '<a href="mailto:hello@hadiphotographylondon.com">hello@hadiphotographylondon.com</a>.')
LEAD_IN = 'Three guides to read while you wait:'
LINKS = [
    ('/blog/london-couples-photography-everything-you-need-to-know-before-booking-a-shoot-2026-guide/', 'London couples photography'),
    ('/blog/london-elopement-photographer-the-complete-guide-to-eloping-in-london-2026/', 'How to elope in London'),
    ('/blog/london-wedding-photographer-how-to-choose-the-right-one-for-your-day-2026-guide/', 'How to choose a wedding photographer'),
]
# ---- geometry (layout units; phone block first, desktop second) -----------
PHONE = dict(h4=130, top4=140, top3=329, top=499, height=120, block=640)   # stack lifted: the contact page's 349u void above the heading is the hidden logo's space
DESK = dict(top=398, height=120, block=535)      # intro_3 ends at 383 on desktop

def build_html():
    s = SRC.read_text(encoding='utf-8')
    # 1. drop the form block
    a = s.index('<div id="get-in-touch" data-bid="get-in-touch"')
    b = s.index('<div id="more-to-explore"')
    s = s[:a] + s[b:]
    # 2. intro texts
    s = re.sub(r'(<p class="se-t sie-intro_3-text[^"]*">).*?(</p>)', lambda m: m.group(1) + PARAGRAPH_HTML + m.group(2), s, count=1, flags=re.S)
    s = re.sub(r'(<p class="se-t sie-intro_4-text[^"]*">).*?(</p>)', lambda m: m.group(1) + HEADING + m.group(2), s, count=1, flags=re.S)
    # 3. new element after intro_4
    links = '<br>'.join('<a href="%s">%s</a>' % (h, t) for h, t in LINKS)
    el5 = ('<div data-sid="intro_5" class="sie-intro_5 se"><p class="se-t sie-intro_5-text st-m-paragraph st-d-paragraph se-rc">'
           + LEAD_IN + '<br>' + links + '</p></div>')
    i4 = s.index('<div data-sid="intro_4"')
    close = s.index('</p></div>', i4) + len('</p></div>')
    s = s[:close] + el5 + s[close:]
    # 4. head
    s = re.sub(r'<title>[^<]*</title>', '<title>%s</title>' % TITLE, s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">\s*', '', s, count=1)
    s = s.replace('<link rel="canonical" href="https://www.hadiphotographylondon.com/contact">',
                  '<link rel="canonical" href="https://www.hadiphotographylondon.com/thank-you"><meta name="robots" content="noindex">')
    assert 'name="robots"' in s, 'canonical line not found'
    s = re.sub(r'/css/contact\.css\?v=\d+', '/css/thank-you.css?v=%d' % CSS_VER, s)
    # 5. structured data: ContactPage -> WebPage for this URL
    def fix_ld(m):
        t = m.group(1)
        try:
            d = json.loads(t)
        except Exception:
            return m.group(0)
        items = d if isinstance(d, list) else [d]
        for it in items:
            for x in it.get('@graph', [it]):
                if x.get('@type') == 'ContactPage':
                    x['@type'] = 'WebPage'; x['name'] = TITLE
                    x['url'] = 'https://www.hadiphotographylondon.com/thank-you'
                    for k in ('description',):
                        x.pop(k, None)
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix_ld, s, flags=re.S)
    OUT.write_text(s, encoding='utf-8')
    return len(s)

def build_css():
    c = CSS_SRC.read_text(encoding='utf-8')
    add = f'''
/* thank-you page (17 Dec 2026): form block removed, intro_5 added, block heights follow */
@media (max-width:767px){{
.sib-intro{{height:calc({PHONE['block']}*var(--u));}}
.sie-intro_4{{left:calc(15*var(--u));top:calc({PHONE['top4']}*var(--u));width:calc(276*var(--u));height:calc({PHONE['h4']}*var(--u));}}
.sie-intro_3{{left:calc(15*var(--u));top:calc({PHONE['top3']}*var(--u));width:calc(260*var(--u));height:calc(152*var(--u));}}
.sie-intro_5{{left:calc(15*var(--u));top:calc({PHONE['top']}*var(--u));width:calc(276*var(--u));height:calc({PHONE['height']}*var(--u));}}
.sie-intro_5-text{{color:rgba(214,205,183,1);font-size:calc(14*var(--u));text-align:left;}}
.sie-intro_3-text.se-rc a,.sie-intro_5-text.se-rc a{{color:rgba(214,205,183,1);}}
}}
@media (min-width:768px){{
.sib-intro{{height:calc({DESK['block']}*var(--u));}}
.sie-intro_5{{left:calc(16*var(--u));top:calc({DESK['top']}*var(--u));width:calc(586*var(--u));height:calc({DESK['height']}*var(--u));}}
.sie-intro_5-text{{color:rgba(36,24,19,1);font-size:calc(16*var(--u));text-align:left;}}
}}
.sie-intro_3-text a,.sie-intro_5-text a{{color:inherit;text-decoration:underline;text-underline-offset:0.15em;}}
'''
    CSS_OUT.write_text(c + add, encoding='utf-8')
    return len(c) + len(add)

if __name__ == '__main__':
    print('html bytes', build_html()); print('css bytes', build_css()); print('wrote', OUT, 'and', CSS_OUT)
