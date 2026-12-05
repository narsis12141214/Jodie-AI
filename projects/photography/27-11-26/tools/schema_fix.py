"""One business, one person, referenced everywhere (5 Dec 2026).
- Homepage holds the full business node; every other page carries the same short stub with the same @id.
- No self-awarded aggregateRating anywhere (Google: self-serving reviews not eligible for LocalBusiness).
- Blog posts: BlogPosting, author = Hadi (#person-hadi), publisher = the business. Old Rank Math nodes dropped.
- About / Contact / Portrait get page schema; Contact and blog index get an h1.
Idempotent: run again safely."""
import re, json, glob, html, os
os.chdir(os.path.join(os.path.dirname(__file__), '..', 'rebuild'))
B = 'https://www.hadiphotographylondon.com'
BIZ, PER, WEB = B + '/#business', B + '/#person-hadi', B + '/#website'
LOGO = B + '/img/logo-500-alwyjy.webp'
WSJ = {"@type": "NewsArticle", "headline": "A Hilariously Awkward Way to See London: Pose for a Personal Photo Shoot",
       "publisher": {"@type": "Organization", "name": "The Wall Street Journal"}, "datePublished": "2023-01-26",
       "url": "https://www.wsj.com/articles/a-hilariously-awkward-way-to-see-london-pose-for-a-personal-photo-shoot-11674753301"}
GBP = "https://www.google.com/search?kgmid=/g/11jfqvx4sb"  # Business Profile (Knowledge Graph id), from Hadi 5 Dec
SOCIAL = ["https://www.instagram.com/hadyyazdani", "https://www.facebook.com/hadiyazdaniphotography", "https://www.pinterest.com/hadiyazdaniphotography"]
BIZ_STUB = {"@type": ["LocalBusiness", "PhotographyBusiness"], "@id": BIZ, "name": "Hadi Photography London", "url": B + "/",
            "logo": LOGO, "image": LOGO, "telephone": "+447444946465", "email": "hello@hadiphotographylondon.com",
            "address": {"@type": "PostalAddress", "streetAddress": "9 Hammersmith Road", "addressLocality": "London",
                        "postalCode": "W14 8XJ", "addressCountry": "GB"}, "priceRange": "£680–£4200", "sameAs": SOCIAL + [GBP], "hasMap": GBP}
PER_FULL = {"@type": "Person", "@id": PER, "name": "Hadi Yazdani", "jobTitle": "Photographer", "url": B + "/about",
            "worksFor": {"@id": BIZ}, "sameAs": SOCIAL[:2], "subjectOf": WSJ,
            "knowsAbout": ["Wedding photography", "Elopement photography", "Documentary photography", "Photojournalism", "Portrait photography"]}
PER_STUB = {"@type": "Person", "@id": PER, "name": "Hadi Yazdani", "url": B + "/about"}
WEB_STUB = {"@type": "WebSite", "@id": WEB, "url": B + "/", "name": "Hadi Photography London", "publisher": {"@id": BIZ}, "inLanguage": "en-GB"}
LD = re.compile(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', re.S)

def unesc(o):
    if isinstance(o, str): return html.unescape(o).strip()
    if isinstance(o, list): return [unesc(x) for x in o]
    if isinstance(o, dict): return {k: unesc(v) for k, v in o.items()}
    return o

def remap(o):
    """Point old Rank Math ids at the canonical ones."""
    if isinstance(o, list): return [remap(x) for x in o]
    if isinstance(o, dict):
        if set(o) <= {'@id', 'name'} and '@id' in o:
            i = o['@id']
            if i.endswith('#organization') or i.endswith('#place'): return {"@id": BIZ}
            if i.endswith('#author'): return {"@id": PER}
            if i.endswith('#website'): return {"@id": WEB}
        return {k: remap(v) for k, v in o.items()}
    return o

def types(i):
    t = i.get('@type', []); return t if isinstance(t, list) else [t]

def is_biz(i): return any(t in ('LocalBusiness', 'Organization', 'PhotographyBusiness', 'ProfessionalService', 'Place') for t in types(i))

def script(graph):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1) + '</script>'

def items_of(s):
    out = []
    for b in LD.findall(s):
        d = unesc(json.loads(b))
        for i in (d.get('@graph', [d]) if isinstance(d, dict) else d):
            i.pop('@context', None); out.append(i)
    return out

def put(path, s, graph):
    s2 = LD.sub('', s)
    s2 = s2.replace('</head>', script(graph) + '\n</head>', 1)
    if s2 != s: open(path, 'w').write(s2); return True
    return False

def h1(s, text):
    if re.search(r'<h1\b', s): return s
    tag = f'<h1 style="position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0">{text}</h1>'
    return re.sub(r'(<body[^>]*>)', r'\1' + tag, s, count=1)

def service(page, name, stype, desc, price):
    return {"@type": "Service", "@id": f"{B}/{page}#service", "name": name, "serviceType": stype, "description": desc,
            "provider": {"@id": BIZ}, "areaServed": {"@type": "City", "name": "London"},
            "offers": {"@type": "Offer", "price": price, "priceCurrency": "GBP", "description": "Starting price"}}

changed = []
# Homepage: full node, minus rating, plus person with WSJ
s = open('index.html').read(); it = items_of(s); g = []
for i in it:
    if BIZ == i.get('@id'):
        i.pop('aggregateRating', None); i['email'] = "hello@hadiphotographylondon.com"; i['sameAs'] = SOCIAL + [GBP]; i['hasMap'] = GBP
        i['description'] = "London wedding and elopement photographer working in a documentary style. Weddings, elopements, proposals, engagement, pre-wedding and couples photography, plus portraits, fashion and personal branding, across London."
    if types(i) == ['Person']: i = PER_FULL
    g.append(i)
if put('index.html', s, g): changed.append('index.html')

# Service pages that carried their own business copies
SERV = {
 'london-elopement-packages.html': None,
 'london-engagement-photographer.html': service('london-engagement-photographer', 'London Engagement Photography', 'Engagement and couples photography', 'Engagement, pre-wedding and couples photography across London, in a documentary style.', '680.00'),
 'elopement-photography-london.html': service('elopement-photography-london', 'London Elopement Photography', 'Elopement photography', 'Elopement photography in London, from the ceremony to portraits across the city, in a documentary style.', '1400.00'),
 'surprise-proposal-photographer-london.html': service('surprise-proposal-photographer-london', 'Surprise Proposal Photography London', 'Proposal photography', 'Surprise proposal photography in London: the question, the answer and the time together afterwards.', '680.00'),
 'portrait-photographer-london.html': service('portrait-photographer-london', 'Portrait Photography London', 'Portrait photography', 'Portrait sessions on location in London, including fashion and personal branding.', '350.00'),
}
for f, svc in SERV.items():
    s = open(f).read(); keep = []
    for i in items_of(s):
        if is_biz(i) or types(i) == ['Service']: continue
        keep.append(remap(i))
    g = [BIZ_STUB] + ([svc] if svc else []) + keep
    if put(f, s, g): changed.append(f)

# About, Contact
s = open('about.html').read()
g = [BIZ_STUB, PER_FULL, {"@type": "AboutPage", "@id": B + "/about#webpage", "url": B + "/about", "name": "About Hadi Photography London", "isPartOf": {"@id": WEB}, "about": {"@id": BIZ}, "mainEntity": {"@id": PER}}, WEB_STUB]
if put('about.html', s, g): changed.append('about.html')
s = h1(open('contact.html').read(), 'Contact Hadi Photography London')
g = [BIZ_STUB, {"@type": "ContactPage", "@id": B + "/contact#webpage", "url": B + "/contact", "name": "Contact Hadi Photography London", "isPartOf": {"@id": WEB}, "about": {"@id": BIZ}}, WEB_STUB]
if put('contact.html', s, g) or True: changed.append('contact.html')

# Blog index + posts
for f in ['blog/index.html'] + sorted(glob.glob('blog/*/index.html')):
    s = open(f).read()
    if f == 'blog/index.html': s = h1(s, 'Hadi Photography London Blog')
    g = [BIZ_STUB, PER_STUB, WEB_STUB]
    for i in items_of(s):
        if is_biz(i) or types(i) in (['WebSite'], ['Person']): continue
        i = remap(i)
        if types(i)[0] in ('NewsArticle', 'Article', 'BlogPosting'):
            i['@type'] = 'BlogPosting'; i['author'] = {"@id": PER}; i['publisher'] = {"@id": BIZ}
        if 'inLanguage' in i: i['inLanguage'] = 'en-GB'
        g.append(i)
    if put(f, s, g): changed.append(f)
print(len(changed), 'files written')
