"""Turn the rescued full-size images into responsive WebP sets and write a manifest
keyed by Showit asset key, so the renderer can build srcset attributes.
Usage: optimise_images.py <capture_dir> <out_dir>"""
import os, sys, json, re, shutil
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
Image.MAX_IMAGE_PIXELS = None

cap, out = sys.argv[1:3]
src_dir = f'{cap}/assets/img'; os.makedirs(f'{out}/img', exist_ok=True)
WIDTHS = [480, 960, 1600, 2400]

# asset key -> local file. Keys come from every page model.
keys = set()
def walk(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == 'key' and isinstance(v, str) and '/' in v: keys.add(v)
            else: walk(v)
    elif isinstance(o, list):
        for x in o: walk(x)
for f in os.listdir(f'{cap}/model'):
    walk(json.load(open(f'{cap}/model/{f}')))

def slugify(name):
    base = os.path.splitext(name)[0].lower()
    return re.sub(r'[^a-z0-9]+', '-', base).strip('-')[:90]

def one(key):
    kid, acct, name = key.split('/', 2)
    path = f'{src_dir}/{kid}__{name}'
    if not os.path.exists(path): return key, None
    ext = os.path.splitext(name)[1].lower()
    base = f'{slugify(name)}-{kid[:6].lower().replace("_", "x").replace("-", "x")}'
    if ext == '.svg':
        shutil.copy(path, f'{out}/img/{base}.svg'); return key, {'raw': f'{base}.svg'}
    try:
        im = Image.open(path)
    except Exception:
        return key, None
    w, h = im.size
    if ext == '.png' and w <= 900:   # logos and marks: keep lossless, they are tiny
        im.save(f'{out}/img/{base}.webp', 'WEBP', lossless=True, method=6)
        return key, {'raw': f'{base}.webp', 'w': w, 'h': h}
    im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
    widths = [x for x in WIDTHS if x < w] or []
    if not widths or w - widths[-1] > 200: widths.append(min(w, 2400))
    for tw in widths:
        dst = f'{out}/img/{base}-{tw}.webp'
        if os.path.exists(dst): continue
        r = im if tw == w else im.resize((tw, round(h * tw / w)), Image.LANCZOS)
        r.save(dst, 'WEBP', quality=80, method=5)
    return key, {'base': base, 'widths': widths, 'w': w, 'h': h}

with ThreadPoolExecutor(6) as ex:
    res = dict(ex.map(one, sorted(keys)))
missing = [k for k, v in res.items() if not v]
json.dump({k: v for k, v in res.items() if v}, open(f'{cap}/assets/manifest.json', 'w'), indent=1)
total = sum(os.path.getsize(f'{out}/img/{f}') for f in os.listdir(f'{out}/img'))
print(f'keys {len(keys)}  optimised {len(res) - len(missing)}  missing {len(missing)}  output {total / 1e6:.1f} MB in {len(os.listdir(out + "/img"))} files')
if missing: print('MISSING:', missing[:8])
