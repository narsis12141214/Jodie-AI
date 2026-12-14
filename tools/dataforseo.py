#!/usr/bin/env python3
"""DataForSEO client with a hard spend cap, a cost log and a response cache.

Built 13 Dec 2026 for the competitor research. Credentials come from the repo-root .env
(DATAFORSEO_LOGIN, DATAFORSEO_PASSWORD; basic auth on https://api.dataforseo.com/v3/).
They are never printed, logged or written anywhere by this tool.

Cost control (binding):
- SEO_API_BUDGET_USD in .env is the cap for the cost log in use.
- Every paid response's `cost` is appended to the cost log (JSONL: ts, endpoint, label, cost, running_total).
- Before every call the running total is checked; a call is refused when the total plus the
  estimated price of that call would pass the cap (estimates in PRICE_EST, conservative;
  unknown endpoints assume $0.10). Free endpoints (appendix, locations, languages) are not capped.
- Every raw response is cached under the raw folder, keyed by endpoint + request hash. A repeated
  request is served from cache and costs nothing.

Defaults: log and cache in projects/photography/13-12-26/ (override with --day DD-MM-YY).

Commands (run with .venv/bin/python tools/dataforseo.py ...):
  balance                                        # appendix/user_data (free, never cached): the account balance
  spent                                          # running total from the cost log
  locations --match "London"                     # serp/google/organic/locations (free, cached)
  labs-locations --match "United Kingdom"        # dataforseo_labs/locations_and_languages (free)
  call ENDPOINT --json '[{...}]' --label TEXT    # any POST endpoint, through the cap and the cache
  get ENDPOINT --label TEXT                      # any GET endpoint, through the cap and the cache

Python use: import dataforseo as d; d.post('dataforseo_labs/google/keyword_overview/live', [{...}], 'label')
Endpoint helpers: serp(), kw_overview(), bulk_volume(), kw_suggestions(), related(), kw_ideas(),
ranked_keywords(), domain_rank(), relevant_pages(), backlinks_summary(), instant_pages(), whois(), gbp_info().
poll(ep) is a GET that skips the cache (task status, OnPage summaries, balance).

Caveat found 13 Dec 2026: the summed `cost` fields ($3.32) came in $0.55 under the actual balance
drop ($50.87 to $47.00). OnPage crawl tasks appear to bill per crawled page after task_post. Check
`balance` before and after any OnPage crawl, and keep a margin under the cap for it.
"""
import os, sys, json, hashlib, time, argparse, base64, datetime as dt
import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://api.dataforseo.com/v3/"
DAY = os.environ.get("DFS_DAY", "13-12-26")
FREE_PREFIXES = ("appendix/", "serp/google/organic/locations", "serp/google/locations",
                 "dataforseo_labs/locations_and_languages", "business_data/google/locations",
                 "on_page/id_list", "on_page/summary", "on_page/pages", "on_page/links")
PRICE_EST = {  # USD per call, deliberately high; the real cost from the response is what is logged
    "serp/google/organic/live/advanced": 0.01,
    "dataforseo_labs/google/keyword_overview/live": 0.05,
    "dataforseo_labs/google/bulk_search_volume/live": 0.05,
    "dataforseo_labs/google/bulk_keyword_difficulty/live": 0.05,
    "dataforseo_labs/google/keyword_suggestions/live": 0.05,
    "dataforseo_labs/google/related_keywords/live": 0.05,
    "dataforseo_labs/google/keyword_ideas/live": 0.05,
    "dataforseo_labs/google/ranked_keywords/live": 0.12,
    "dataforseo_labs/google/domain_rank_overview/live": 0.03,
    "dataforseo_labs/google/relevant_pages/live": 0.05,
    "dataforseo_labs/google/historical_rank_overview/live": 0.03,
    "dataforseo_labs/google/bulk_traffic_estimation/live": 0.05,
    "backlinks/summary/live": 0.03,
    "backlinks/referring_domains/live": 0.05,
    "on_page/instant_pages": 0.01,
    "on_page/content_parsing/live": 0.01,
    "domain_analytics/whois/overview/live": 0.12,
    "business_data/google/my_business_info/live": 0.01,
    "keywords_data/google_ads/search_volume/live": 0.08,
}

def _env():
    vals = {}
    with open(os.path.join(ROOT, ".env")) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                vals[k.strip()] = v.strip().strip('"').strip("'")
    return vals

_E = _env()
BUDGET = float(_E.get("SEO_API_BUDGET_USD", "0") or 0)
def _auth():
    tok = base64.b64encode(f"{_E['DATAFORSEO_LOGIN']}:{_E['DATAFORSEO_PASSWORD']}".encode()).decode()
    return {"Authorization": "Basic " + tok, "Content-Type": "application/json"}

def _dir():
    return os.path.join(ROOT, "projects", "photography", DAY)
def _log_path(): return os.path.join(_dir(), "dataforseo-cost-log.jsonl")
def _cache_dir():
    p = os.path.join(_dir(), "dataforseo-raw"); os.makedirs(p, exist_ok=True); return p

def spent():
    tot = 0.0
    if os.path.exists(_log_path()):
        for line in open(_log_path()):
            try: tot += float(json.loads(line).get("cost") or 0)
            except Exception: pass
    return round(tot, 6)

def _is_free(ep): return ep.startswith(FREE_PREFIXES)

def _est(ep, n_tasks):
    for k, v in PRICE_EST.items():
        if ep.startswith(k): return v * n_tasks
    return 0.10 * n_tasks

class BudgetExceeded(Exception): pass

def _request(method, ep, payload, label, nocache=False):
    ep = ep.strip("/")
    key = hashlib.sha256((method + ep + json.dumps(payload, sort_keys=True)).encode()).hexdigest()[:20]
    cfile = os.path.join(_cache_dir(), ep.replace("/", "__") + "__" + key + ".json")
    if os.path.exists(cfile) and not nocache:
        return json.load(open(cfile))
    free = _is_free(ep)
    if not free:
        n = len(payload) if isinstance(payload, list) else 1
        cur = spent()
        if cur + _est(ep, n) > BUDGET:
            raise BudgetExceeded(f"refused: spent ${cur:.4f}, call est ${_est(ep, n):.3f}, cap ${BUDGET:.2f} ({ep})")
    for attempt in range(3):
        try:
            if method == "GET":
                r = requests.get(API + ep, headers=_auth(), timeout=180)
            else:
                r = requests.post(API + ep, headers=_auth(), data=json.dumps(payload), timeout=180)
            data = r.json()
            break
        except Exception as e:
            if attempt == 2: raise
            time.sleep(3)
    cost = float(data.get("cost") or 0)
    if cost or not free:
        with open(_log_path(), "a") as f:
            f.write(json.dumps({"ts": dt.datetime.now().isoformat(timespec="seconds"), "endpoint": ep,
                                "label": label, "cost": cost, "running_total": round(spent() + cost, 6),
                                "status": data.get("status_code")}) + "\n")
    if data.get("status_code") == 20000 and not ep.startswith("appendix/"):  # appendix responses carry the login: never written
        json.dump(data, open(cfile, "w"))
    return data

def post(ep, tasks, label=""): return _request("POST", ep, tasks, label)
def get(ep, label="", nocache=False): return _request("GET", ep, None, label, nocache)
def poll(ep, label=""):
    """GET without reading the cache (for task status/results that change); still writes the cache."""
    return _request("GET", ep, None, label, nocache=True)

def results(data):
    """Flatten task results; returns (results, errors)."""
    out, errs = [], []
    for t in data.get("tasks") or []:
        if t.get("status_code") != 20000:
            errs.append((t.get("status_code"), t.get("status_message"))); continue
        out.extend(t.get("result") or [])
    if data.get("status_code") != 20000:
        errs.append((data.get("status_code"), data.get("status_message")))
    return out, errs

UK = {"location_code": 2826, "language_code": "en"}

def serp(keyword, location_code, device="desktop", depth=10, label=""):
    return post("serp/google/organic/live/advanced", [{"keyword": keyword, "location_code": location_code,
                "language_code": "en", "device": device, "depth": depth}], label or f"serp {device} {keyword}")
def kw_overview(kws, label=""): return post("dataforseo_labs/google/keyword_overview/live", [dict(UK, keywords=kws, include_serp_info=True)], label)
def bulk_volume(kws, label=""): return post("dataforseo_labs/google/bulk_search_volume/live", [dict(UK, keywords=kws)], label)
def bulk_kd(kws, label=""): return post("dataforseo_labs/google/bulk_keyword_difficulty/live", [dict(UK, keywords=kws)], label)
def kw_suggestions(kw, limit=100, label=""): return post("dataforseo_labs/google/keyword_suggestions/live", [dict(UK, keyword=kw, limit=limit, include_serp_info=True)], label)
def related(kw, limit=100, depth=2, label=""): return post("dataforseo_labs/google/related_keywords/live", [dict(UK, keyword=kw, limit=limit, depth=depth, include_serp_info=True)], label)
def kw_ideas(kws, limit=100, label=""): return post("dataforseo_labs/google/keyword_ideas/live", [dict(UK, keywords=kws, limit=limit, include_serp_info=True)], label)
def ranked_keywords(domain, limit=100, label=""): return post("dataforseo_labs/google/ranked_keywords/live", [dict(UK, target=domain, limit=limit, order_by=["keyword_data.keyword_info.search_volume,desc"])], label)
def domain_rank(domain, label=""): return post("dataforseo_labs/google/domain_rank_overview/live", [dict(UK, target=domain)], label)
def relevant_pages(domain, limit=20, label=""): return post("dataforseo_labs/google/relevant_pages/live", [dict(UK, target=domain, limit=limit)], label)
def backlinks_summary(target, label=""): return post("backlinks/summary/live", [{"target": target, "include_subdomains": True}], label)
def instant_pages(url, label=""): return post("on_page/instant_pages", [{"url": url, "enable_javascript": False, "load_resources": False}], label)
def content_parsing(url, label=""): return post("on_page/content_parsing/live", [{"url": url}], label)
def whois(domain, label=""): return post("domain_analytics/whois/overview/live", [{"limit": 1, "filters": [["domain", "=", domain]]}], label)
def gbp_info(name, location_code, label=""): return post("business_data/google/my_business_info/live", [{"keyword": name, "location_code": location_code, "language_code": "en"}], label)

def _main():
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("endpoint", nargs="?")
    ap.add_argument("--match", default=""); ap.add_argument("--json", default="[]"); ap.add_argument("--label", default="cli")
    a = ap.parse_args()
    if a.cmd == "balance":
        d = poll("appendix/user_data", "balance"); r, e = results(d)
        if r: print("balance USD:", r[0].get("money", {}).get("balance"))
        else: print("error:", e)
    elif a.cmd == "spent":
        print(f"spent ${spent():.4f} of cap ${BUDGET:.2f}")
    elif a.cmd in ("locations", "labs-locations"):
        ep = "serp/google/locations" if a.cmd == "locations" else "dataforseo_labs/locations_and_languages"
        r, e = results(get(ep, a.cmd))
        for x in r:
            if a.match.lower() in json.dumps(x).lower(): print(json.dumps(x)[:300])
        if e: print("error:", e)
    elif a.cmd == "call":
        print(json.dumps(post(a.endpoint, json.loads(a.json), a.label))[:4000])
    elif a.cmd == "get":
        print(json.dumps(get(a.endpoint, a.label))[:4000])
    else:
        print(__doc__)

if __name__ == "__main__":
    _main()
