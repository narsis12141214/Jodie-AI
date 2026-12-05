"""Homepage preferred images for Google (Hadi's picks, 5 Dec 2026). Idempotent; re-run after schema_fix.py."""
import re, json
B = "https://www.hadiphotographylondon.com"
PICKS = [
 ("couple-posing-for-london-wedding-photographer-after-getting-married-at-old-marylebone-town-frhsah-1600.webp", "Couple after getting married at Old Marylebone Town Hall, London"),
 ("couple-posing-for-london-elopement-photographer-during-their-wedding-photography-in-front--bgdalt-1600.webp", "Couple on their London elopement day"),
 ("london-elopement-photographer-hadi-photography-2620-3at3km-1600.webp", "London elopement photographed by Hadi Photography"),
 ("london-elopement-wedding-photographer-bickingham-palace-titi-kusdyz-1440.webp", "Wedding couple near Buckingham Palace, London"),
 ("couple-in-alternative-wedding-dress-dancing-with-iconic-tower-bridge-in-teh-background-wmosxw-1600.webp", "Couple dancing with Tower Bridge in the background"),
]
imgs = [{"@type": "ImageObject", "url": f"{B}/img/{f}", "caption": c} for f, c in PICKS]
p = "rebuild/index.html"
h = open(p).read()
h = re.sub(r'(<meta property="og:image" content=")[^"]*', r'\g<1>' + imgs[0]["url"], h)
h = re.sub(r'<meta name="twitter:image"[^>]*>', '', h)
h = h.replace('<meta name="twitter:card" content="summary_large_image">',
              f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{imgs[0]["url"]}">', 1)
def fix(m):
    d = json.loads(m.group(1))
    for n in d.get("@graph", []):
        if n.get("@id") == B + "/#webpage":
            n["primaryImageOfPage"] = imgs[0]
            n["image"] = imgs
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'
h = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, h, flags=re.S)
open(p, "w").write(h)
print("ok")
