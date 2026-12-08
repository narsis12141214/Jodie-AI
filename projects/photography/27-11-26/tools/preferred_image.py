"""Preferred images for Google per page (Hadi's picks). Idempotent; re-run after schema_fix.py.
Sets og:image + twitter:image to the first pick and, in the page's JSON-LD, the WebPage node's
primaryImageOfPage + image list (adds a WebPage node if the page has none).
Homepage picks 5 Dec 2026; elopement page picks 8 Dec 2026. Run from projects/photography/27-11-26/."""
import re, json, subprocess, os
B = "https://www.hadiphotographylondon.com"
PAGES = {
 "index.html": ("/", [
  ("couple-posing-for-london-wedding-photographer-after-getting-married-at-old-marylebone-town-frhsah-1600.webp", "Couple after getting married at Old Marylebone Town Hall, London"),
  ("couple-posing-for-london-elopement-photographer-during-their-wedding-photography-in-front--bgdalt-1600.webp", "Couple on their London elopement day"),
  ("london-elopement-photographer-hadi-photography-2620-3at3km-1600.webp", "London elopement photographed by Hadi Photography"),
  ("london-elopement-wedding-photographer-bickingham-palace-titi-kusdyz-1440.webp", "Wedding couple near Buckingham Palace, London"),
  ("couple-in-alternative-wedding-dress-dancing-with-iconic-tower-bridge-in-teh-background-wmosxw-1600.webp", "Couple dancing with Tower Bridge in the background"),
 ]),
 "elopement-photography-london.html": ("/elopement-photography-london", [
  ("london-elopement-photographer-hadi-photography-2620-3at3km-1600.webp", "Couple under the colonnade at the Old Royal Naval College, Greenwich, on their London elopement day"),
  ("london-couple-photography-indian-bride-and-groom-wearing-black-attire-posing-in-front-of-s-5o2ktn-1600.webp", "Couple on the Millennium Bridge with St Paul's Cathedral behind them, London"),
  ("candid-photo-of-a-happy-couple-holding-hands-walking-in-the-old-street-of-london-during-th-9hktga-1600.webp", "Couple walking hand in hand through an old London street"),
  ("a-groom-twirling-his-bride-sharing-a-candid-moment-during-thier-lonodn-elopement-photoshoo-t7xaxs-1600.webp", "Groom twirling his bride by Westminster Bridge, Big Ben behind them"),
  ("intimate-moment-of-couple-posing-for-london-elopement-photographer-hadi-photography-1grh8k-1600.webp", "Couple laughing together on their London elopement day"),
 ]),
}
def dims(f):
    out = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", "rebuild/img/" + f], capture_output=True, text=True).stdout
    w = re.search(r"pixelWidth: (\d+)", out); h = re.search(r"pixelHeight: (\d+)", out)
    return (int(w.group(1)), int(h.group(1))) if w and h else (None, None)
for page, (path, picks) in PAGES.items():
    p = "rebuild/" + page
    h = open(p, encoding="utf-8").read()
    imgs = []
    for f, c in picks:
        assert os.path.exists("rebuild/img/" + f), f
        w, ht = dims(f)
        o = {"@type": "ImageObject", "url": f"{B}/img/{f}", "caption": c}
        if w: o["width"] = w; o["height"] = ht
        imgs.append(o)
    first = imgs[0]["url"]
    h = re.sub(r'(<meta property="og:image" content=")[^"]*', r'\g<1>' + first, h)
    h = re.sub(r'<meta name="twitter:image"[^>]*>', '', h)
    h = h.replace('<meta name="twitter:card" content="summary_large_image">',
                  f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{first}">', 1)
    title = re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip()
    desc = re.search(r'<meta name="description" content="([^"]*)"', h).group(1)
    page_id = B + (path if path != "/" else "/") + "#webpage" if path != "/" else B + "/#webpage"
    done = {"n": 0}
    def fix(m):
        d = json.loads(m.group(1))
        g = d.get("@graph")
        if g is None: return m.group(0)
        node = next((n for n in g if n.get("@id") == page_id), None)
        if node is None:
            node = {"@type": "WebPage", "@id": page_id, "url": B + path, "name": title, "description": desc,
                    "isPartOf": {"@id": B + "/#website"}, "about": {"@id": B + "/#business"}}
            svc = next((n for n in g if str(n.get("@id", "")).endswith("#service")), None)
            if svc: node["mainEntity"] = {"@id": svc["@id"]}
            g.insert(1, node)
        node["primaryImageOfPage"] = imgs[0]
        node["image"] = imgs
        done["n"] += 1
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'
    h = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, h, flags=re.S)
    assert done["n"] == 1, (page, done)
    open(p, "w", encoding="utf-8").write(h)
    print(page, "ok:", len(imgs), "images; lead", imgs[0]["url"].split("/")[-1], imgs[0].get("width"), "x", imgs[0].get("height"))
