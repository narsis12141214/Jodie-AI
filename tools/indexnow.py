"""Tell Bing (and other IndexNow engines) that pages changed.
Usage: python3 tools/indexnow.py            -> submits every URL in the sitemap
       python3 tools/indexnow.py URL [URL]  -> submits just those
Run after any deploy that changes page content."""
import json, re, subprocess, sys, pathlib
KEY = 'cfb2247741f1b4e26b905b89b1320808'  # public by design; file lives at site root
HOST = 'www.hadiphotographylondon.com'
SITEMAP = pathlib.Path(__file__).parent.parent / 'projects/photography/27-11-26/rebuild/sitemap.xml'
urls = sys.argv[1:] or re.findall(r'<loc>([^<]+)', SITEMAP.read_text())
body = json.dumps({'host': HOST, 'key': KEY, 'keyLocation': f'https://{HOST}/{KEY}.txt', 'urlList': urls})
code = subprocess.run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}', '-X', 'POST',
    'https://api.indexnow.org/indexnow', '-H', 'Content-Type: application/json; charset=utf-8',
    '--data', body], capture_output=True, text=True).stdout
print(f'{len(urls)} URLs submitted, HTTP {code} (200/202 = accepted)')
