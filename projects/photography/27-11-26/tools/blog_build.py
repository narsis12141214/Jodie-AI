"""Render the blog index (2 pages) and every post from the captured Showit pages.
Each captured page carries its own Showit model in <script id="init_data">; it is pulled out
to site-capture/model/<slug>.json, the page goes through render.py, then finish.py.
Usage: blog_build.py <capture_dir> <out_dir>"""
import os, re, sys, json, glob, subprocess
cap, out = sys.argv[1:3]
out_site = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'rebuild')
here = os.path.dirname(os.path.abspath(__file__))
env = dict(os.environ, WP_MEDIA=f'{cap}/assets/wp')
jobs = [('blog', '/blog/'), ('blog-page-2', '/blog/page/2/')]
for f in sorted(glob.glob(f'{cap}/html/post-*.html')):
    slug = os.path.basename(f)[:-5]
    jobs.append((slug, f'/blog/{slug[5:]}/'))
done = []
for slug, route in jobs:
    src = open(f'{cap}/html/{slug}.html', encoding='utf-8', errors='replace').read()
    m = re.search(r'<script id="init_data" type="application/json">\s*(\{.*?\})\s*</script>', src, re.S)
    json.dump(json.loads(m.group(1)), open(f'{cap}/model/{slug}.json', 'w'))
    subprocess.run([sys.executable, f'{here}/render.py', cap, slug, route, out], env=env, check=True)
    page = os.path.join(out, route.strip('/'), 'index.html')
    h = open(page).read()   # WordPress content styles (captions, columns, galleries) load before the page's own
    h = h.replace(f'<link rel="stylesheet" href="/css/{slug}.css">', f'<link rel="stylesheet" href="/css/wp-content.css">\n<link rel="stylesheet" href="/css/{slug}.css">', 1)
    # lighter WebP copies where one exists, as on the live pages
    h = re.sub(r'(src="/wp-content/uploads/[^"]+)\.(?:jpe?g|png)"',
               lambda m: f'{m.group(1)}.webp"' if os.path.exists(f'{out_site}{m.group(1)}.webp'.replace('src="', '')) else m.group(0), h)
    # the first picture on the page is above the fold: load it straight away
    h = re.sub(r'<img((?:(?!>).)*?/wp-content/uploads/(?:(?!>).)*?)loading="lazy"', r'<img\1fetchpriority="high"', h, count=1, flags=re.S)
    open(page, 'w').write(h)
    done.append(page)
    if slug.startswith('post-'):   # the comment form posted to WordPress, which is gone: hide the link that opens it
        with open(f'{out}/css/{slug}.css', 'a') as c: c.write('\n.sie-post-content-area_2{display:none}\n')
subprocess.run([sys.executable, f'{here}/finish.py', cap] + done, check=True)
