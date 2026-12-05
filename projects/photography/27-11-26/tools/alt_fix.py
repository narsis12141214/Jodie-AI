"""Alt text for images with none or with a hyphenated file-name alt (5 Dec 2026).
Descriptions come from the photo file names, cleaned. Logos and frame graphics get alt="" (decorative)."""
import re, sys, os, collections
os.chdir(os.path.join(os.path.dirname(__file__), '..', 'rebuild'))
TYPO = {'lonodn': 'London', 'london': 'London', 'skyscrappers': 'skyscrapers', 'enagement': 'engagement', 'momemnt': 'moment',
        'st paul s': "St Paul's", 'westminster': 'Westminster', 'tower bridge': 'Tower Bridge', 'richmond park': 'Richmond Park',
        'greenwich': 'Greenwich', 'thames': 'Thames', 'big ben': 'Big Ben', 'hampstead': 'Hampstead', 'notting hill': 'Notting Hill',
        'covent garden': 'Covent Garden', 'soho': 'Soho', 'mayfair': 'Mayfair', 'kensington': 'Kensington', 'chelsea': 'Chelsea',
        'hadi photography': 'Hadi Photography', 'bigben': 'Big Ben', 'st dunstan': 'St Dunstan', 'indian': 'Indian', 'persian': 'Persian', 'iranian': 'Iranian', 'shard': 'Shard', 'thames': 'Thames', 'hyde park': 'Hyde Park', 'regent s park': "Regent's Park", 'leadenhall': 'Leadenhall', 'primrose hill': 'Primrose Hill', 'kew': 'Kew', 'hadi yazdani': 'Hadi Yazdani', 'uk': 'UK'}
DECOR = re.compile(r'logo|fitzgerald-frame|frame|icon|favicon|arrow|divider|signature', re.I)
def from_name(src):
    n = src.split('/')[-1].rsplit('.', 1)[0]
    n = re.sub(r'-(\d{2,4}w?|[a-z0-9]{6})$', '', n)            # size / random id
    n = re.sub(r'-(\d{2,4}w?|[a-z0-9]{6})$', '', n)
    n = re.sub(r'-\d+$', '', n)
    truncated = len(n) >= 84          # Showit cut long file names mid-word
    words = re.sub(r'[-_]+', ' ', n).strip()
    if truncated and ' ' in words: words = words.rsplit(' ', 1)[0]
    words = re.sub(r'\b(\d{3,5}x\d{3,5}|\d{3,5})\b', '', words).strip()
    if len(re.sub(r'[^a-z]', '', words.lower())) < 8: return None
    low = ' ' + words.lower() + ' '
    for a, b in TYPO.items(): low = re.sub(r'\b' + re.escape(a) + r'\b', b, low)
    t = re.sub(r'\s+', ' ', low).strip()
    t = t[0].upper() + t[1:]
    if len(t) > 120: t = t[:120].rsplit(' ', 1)[0]
    t = re.sub(r'\s+(of|the|in|at|and|with|a|an|for|to|on|as|is|by|during)$', '', t)
    return t
def fix(path):
    s = open(path).read(); out = collections.Counter(); samples = []
    def rep(m):
        tag = m.group(0); src = re.search(r'src="([^"]+)"', tag)
        if not src: return tag
        am = re.search(r'\salt="([^"]*)"', tag); cur = am.group(1) if am else None
        bad = cur is None or cur.strip() == '' or ('-' in cur and ' ' not in cur.strip()) or re.search(r'\w-\w+-\w+-\w', cur or '')
        if not bad: return tag
        if DECOR.search(src.group(1)):
            new = ''
        else:
            new = from_name(src.group(1))
            if new is None: out['skipped'] += 1; return tag
        if cur == '' and new == '': return tag
        out['decor' if new == '' else 'described'] += 1
        if new and len(samples) < 6: samples.append(new)
        new_attr = f' alt="{new}"'
        return re.sub(r'\salt="[^"]*"', new_attr, tag) if am else tag.replace('<img', '<img' + new_attr, 1)
    s2 = re.sub(r'<img\b[^>]*>', rep, s)
    if s2 != s: open(path, 'w').write(s2)
    print(path, dict(out)); [print('   ', x) for x in samples]
for p in sys.argv[1:]: fix(p)
