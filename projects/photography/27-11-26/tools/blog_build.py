"""Render the blog index (2 pages) and every post from the captured Showit pages.
Each captured page carries its own Showit model in <script id="init_data">; it is pulled out
to site-capture/model/<slug>.json, the page goes through render.py, then finish.py.
Usage: blog_build.py <capture_dir> <out_dir>"""
import os, re, sys, json, glob, subprocess, html as H
cap, out = sys.argv[1:3]
out_site = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'rebuild')
here = os.path.dirname(os.path.abspath(__file__))
env = dict(os.environ, WP_MEDIA=f'{cap}/assets/wp')
COMMENT_MSG = """<p class="cform-msg" role="status" hidden></p><script>(function(){var q=/[?&]comment=(\\w+)/.exec(location.search);if(!q)return;
var t={sent:"Thank you. Your comment has been sent to Hadi.",missing:"Please add your comment, your name and a valid email address.",error:"Sorry, that did not go through. Please try again, or get in touch through the contact page."}[q[1]];if(!t)return;
var m=document.querySelector(".cform-msg");m.textContent=t;m.hidden=false;
addEventListener("load",function(){var l=document.querySelector(".sie-post-content-area_2");if(l)l.click();setTimeout(function(){var r=document.getElementById("respond");if(r)r.scrollIntoView({block:"center"});},400);});})()</script>"""

COMMENT_JS = '<script>(function(){var f=document.getElementById("commentform");if(!f)return;var s=function(){if(!f.ck.value)f.ck.value="h"+Date.now().toString(36);};f.addEventListener("focusin",s);f.addEventListener("keydown",s);})()</script>'

def add_comment_form(page, src, route):
    """The original WordPress comment form, posting to the site's own /api/comment, which emails Hadi."""
    m = re.search(r'<form action="[^"]*wp-comments-post\.php".*?</form>', src, re.S)
    if not m: return
    f = m.group(0)
    f = re.sub(r'<form action="[^"]*"', '<form action="/api/comment"', f)
    f = re.sub(r'<p class="comment-form-cookies-consent">.*?</p>', '', f, flags=re.S)
    f = re.sub(r"<input type='hidden'[^>]*>", '', f)
    title = re.search(r'<title>(.*?)</title>', src, re.S)
    title = re.sub(r'\s*\|.*$', '', title.group(1)).strip() if title else ''
    extra = (f'<input type="hidden" name="page" value="{route}"><input type="hidden" name="title" value="{H.escape(H.unescape(title), quote=True)}">'
             '<p class="cform-hp" aria-hidden="true"><label>Leave this empty <input type="text" name="website_url" tabindex="-1" autocomplete="off"></label></p><input type="hidden" name="ck" value="">')
    f = f.replace('</form>', extra + '</form>')
    h = open(page).read()
    h, n = re.subn(r'(<h3 id="reply-title" class="comment-reply-title">.*?</h3>)', lambda mm: mm.group(1) + f + COMMENT_JS + COMMENT_MSG, h, count=1, flags=re.S)
    if n: open(page, 'w').write(h)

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
    if slug.startswith('post-'):
        add_comment_form(page, src, route)
        if os.environ.get('COMMENTS') != 'on':   # until email sending is set up, keep the link that opens the form hidden
            with open(f'{out}/css/{slug}.css', 'a') as c: c.write('\n.sie-post-content-area_2{display:none}\n')
subprocess.run([sys.executable, f'{here}/finish.py', cap] + done, check=True)
