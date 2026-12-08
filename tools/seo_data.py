#!/usr/bin/env python3
"""Gated Search Console / GA4 reader for Hadi Photography London.

Every position this tool prints carries its impression count, the date range and the
country filter. Rows under the sample threshold print "low sample" instead of a position.
No sitewide average position is ever printed. Built 5 Dec 2026 after a reporting error.

Usage (run with .venv/bin/python):
  tools/seo_data.py queries     [--days 90] [--country gbr|all] [--match REGEX] [--min-imp N] [--limit N]
  tools/seo_data.py pages       [--days 90] [--country gbr|all] [--match REGEX]
  tools/seo_data.py cannibal    --match REGEX [--days 90] [--country gbr|all]      # query -> pages split
  tools/seo_data.py page-groups --page /path [--days 90] [--country gbr|all]        # one page, queries grouped
  tools/seo_data.py compare     [--days 28] [--country gbr|all] [--match REGEX] [--yoy]   # period vs previous
  tools/seo_data.py striking    [--days 90] [--country gbr|all] [--lo 8] [--hi 20] [--min-imp N]
  tools/seo_data.py trend       --query "exact query" [--months 16] [--country gbr|all]
  tools/seo_data.py ga-landing  [--days 28]                                         # GA4 organic landing pages
Defaults: 90 days ending 3 days ago (GSC lag), country gbr. Threshold = 10 impressions/week * weeks.
"""
import sys, os, re, argparse, datetime as dt, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import google_data as g

SITE = g.GSC_SITE.rstrip('/')
MIN_IMP_PER_WEEK = 10  # playbook gate 2: under ~10 impressions/week a position is noise
FRESH = False  # --fresh: window ends yesterday and includes Google's preliminary (dataState=all) rows; added 8 Dec 2026

def window(days, end_offset=3):
    if FRESH: end_offset = 1
    end = dt.date.today() - dt.timedelta(days=end_offset)
    return end - dt.timedelta(days=days - 1), end

def fetch(s, start, end, dims, country=None, extra_filters=None, limit=25000):
    filters = list(extra_filters or [])
    if country and country != 'all':
        filters.append({"dimension": "country", "operator": "equals", "expression": country})
    body = {"startDate": str(start), "endDate": str(end), "dimensions": dims, "rowLimit": limit}
    if FRESH: body["dataState"] = "all"
    if filters:
        body["dimensionFilterGroups"] = [{"filters": filters}]
    return g.gsc(s, body).get('rows', [])

def short(page):
    return page.replace(SITE, '') or '/'

ANOMALIES = [  # Google Search Console data anomalies page (support.google.com/webmasters/answer/6211453) and num=100 removal
    (dt.date(2025, 5, 13), dt.date(2026, 4, 27), "impressions, CTR and position mis-logged by Google (clicks unaffected)"),
    (dt.date(2025, 9, 10), dt.date(2025, 9, 20), "num=100 removal: deep-page bot impressions vanished, positions 'improved' with no ranking change"),
    (dt.date(2026, 5, 7), dt.date(2026, 5, 7), "FAQ rich results withdrawn, FAQ impressions drop from here"),
    (dt.date(2026, 11, 9), dt.date(2026, 11, 11), "Generative AI in Search impressions under-logged (Google logging error, listed 6 Dec 2026 check); AI-feature impressions count in web totals, so treat these three days' impressions as possibly low"),
    (dt.date(2026, 12, 5), dt.date(2026, 12, 5), "Search Console reclassified branded queries; affects its own branded-query FILTER only (this tool's regex filters are unaffected), Search itself unaffected (anomalies page, checked 8 Dec 2026)"),
]

def anomaly_note(start, end):
    hits = [f"{a} to {b}: {why}" for a, b, why in ANOMALIES if a <= end and b >= start]
    return ("\nWARNING, window crosses known Search Console reporting breaks: " + "; ".join(hits) + ". Read impressions, CTR and position across these dates as unreliable") if hits else ""

def label(start, end, country):
    return (f"{start} to {end} ({(end - start).days + 1} days), country={country.upper() if country != 'all' else 'ALL'}, search type=web. "
            f"'Position' = average topmost position per impression; image packs and AI Overview citations count as position 1" + anomaly_note(start, end)
            + (". FRESH DATA: includes Google's preliminary rows for the last 1 to 2 days, which can still change" if FRESH else "") + ".")

def pos_str(imp, pos, threshold):
    if imp < threshold:
        return f"low sample ({imp} imp)"
    return f"{pos:.1f}"

def grp(q):
    q = q.lower()
    if 'hadi' in q: return 'brand'
    if 'elop' in q: return 'elopement'
    if re.search(r'couple|engagement|pre.?wedding|photoshoot|photo shoot|proposal', q): return 'couples/engagement/pre-wedding'
    if 'wedding' in q: return 'wedding'
    return 'other'

def md(rows, header):
    out = ['| ' + ' | '.join(header) + ' |', '|' + '---|' * len(header)]
    out += ['| ' + ' | '.join(str(c) for c in r) + ' |' for r in rows]
    return '\n'.join(out)

def cmd_queries(a, s):
    start, end = window(a.days); thr = MIN_IMP_PER_WEEK * a.days / 7
    rows = fetch(s, start, end, ["query"], a.country)
    if a.match: rows = [r for r in rows if re.search(a.match, r['keys'][0], re.I)]
    rows = [r for r in rows if r['impressions'] >= a.min_imp]
    rows.sort(key=lambda r: -r['impressions'])
    print(f"### Queries, {label(start, end, a.country)} Position shown only at >= {thr:.0f} impressions (10 a week, playbook gate 2; SE Ranking uses 50 a month).\n")
    print(md([[r['keys'][0], r['impressions'], r['clicks'], f"{r['ctr']*100:.1f}%", pos_str(r['impressions'], r['position'], thr)]
              for r in rows[:a.limit]], ["query", "impressions", "clicks", "CTR", "position"]))
    print(f"\nTotal queries {len(rows)}, impressions {sum(r['impressions'] for r in rows)}, clicks {sum(r['clicks'] for r in rows)}. (Totals only; no average position.)")

def cmd_pages(a, s):
    start, end = window(a.days); thr = MIN_IMP_PER_WEEK * a.days / 7
    rows = fetch(s, start, end, ["page"], a.country)
    if a.match: rows = [r for r in rows if re.search(a.match, r['keys'][0], re.I)]
    rows.sort(key=lambda r: -r['impressions'])
    print(f"### Pages, {label(start, end, a.country)} Page-level position is an average over many queries; read query-level before acting.\n")
    print(md([[short(r['keys'][0]), r['impressions'], r['clicks'], f"{r['ctr']*100:.1f}%", pos_str(r['impressions'], r['position'], thr)]
              for r in rows[:a.limit]], ["page", "impressions", "clicks", "CTR", "position (all queries)"]))

def cmd_cannibal(a, s):
    start, end = window(a.days); thr = MIN_IMP_PER_WEEK * a.days / 7
    rows = fetch(s, start, end, ["query", "page"], a.country)
    byq = collections.defaultdict(list)
    for r in rows:
        if re.search(a.match, r['keys'][0], re.I): byq[r['keys'][0]].append(r)
    print(f"### Query to page split for /{a.match}/, {label(start, end, a.country)} More than one page per query = pages competing.\n")
    for q, rs in sorted(byq.items(), key=lambda x: -sum(r['impressions'] for r in x[1]))[:a.limit]:
        tot = sum(r['impressions'] for r in rs)
        if tot < a.min_imp: continue
        print(f"**{q}** ({tot} impressions, {sum(r['clicks'] for r in rs)} clicks, {len(rs)} page{'s' if len(rs)>1 else ''})")
        print(md([[short(r['keys'][1]), r['impressions'], f"{100*r['impressions']/tot:.0f}%", r['clicks'], pos_str(r['impressions'], r['position'], thr)]
                  for r in sorted(rs, key=lambda r: -r['impressions'])], ["page", "impressions", "share", "clicks", "position"]))
        print()

def cmd_page_groups(a, s):
    start, end = window(a.days); thr = MIN_IMP_PER_WEEK * a.days / 7
    page = SITE + a.page
    rows = fetch(s, start, end, ["query"], a.country, [{"dimension": "page", "operator": "equals", "expression": page}])
    agg = collections.defaultdict(lambda: [0, 0, 0.0, 0])
    for r in rows:
        x = agg[grp(r['keys'][0])]; x[0] += r['impressions']; x[1] += r['clicks']; x[2] += r['position'] * r['impressions']; x[3] += 1
    print(f"### {a.page}: queries by group, {label(start, end, a.country)}\n")
    print(md([[k, v[0], v[1], v[3], pos_str(v[0], v[2] / v[0], thr) + " (group avg, many queries)"] for k, v in sorted(agg.items(), key=lambda x: -x[1][0])],
             ["group", "impressions", "clicks", "queries", "position"]))
    print(f"\nTop queries for this page:\n")
    rows.sort(key=lambda r: -r['impressions'])
    print(md([[r['keys'][0], r['impressions'], r['clicks'], pos_str(r['impressions'], r['position'], thr)] for r in rows[:a.limit]],
             ["query", "impressions", "clicks", "position"]))

def cmd_compare(a, s):
    start, end = window(a.days); thr = MIN_IMP_PER_WEEK * a.days / 7
    if a.yoy:
        pstart, pend = start - dt.timedelta(days=365), end - dt.timedelta(days=365)
    else:
        pend = start - dt.timedelta(days=1); pstart = pend - dt.timedelta(days=a.days - 1)
    cur = {r['keys'][0]: r for r in fetch(s, start, end, ["query"], a.country)}
    prev = {r['keys'][0]: r for r in fetch(s, pstart, pend, ["query"], a.country)}
    keys = set(cur) | set(prev)
    if a.match: keys = {k for k in keys if re.search(a.match, k, re.I)}
    def v(d, k, f): return d[k][f] if k in d else 0
    rows = sorted(keys, key=lambda k: -(v(cur, k, 'impressions') + v(prev, k, 'impressions')))
    print(f"### Compare: {label(start, end, a.country)} vs {pstart} to {pend}.{anomaly_note(pstart, pend)}\nPosition change only shown when both periods clear {thr:.0f} impressions. Equal-length periods; for seasonality use --yoy with --days 90.\n")
    out = []
    for k in rows[:a.limit]:
        ci, pi = v(cur, k, 'impressions'), v(prev, k, 'impressions')
        if ci + pi < a.min_imp: continue
        if ci >= thr and pi >= thr:
            delta = f"{prev[k]['position']:.1f} -> {cur[k]['position']:.1f}"
        else:
            delta = f"low sample ({pi} / {ci} imp)"
        out.append([k, f"{pi} -> {ci}", f"{v(prev, k, 'clicks')} -> {v(cur, k, 'clicks')}", delta])
    print(md(out, ["query", "impressions prev -> now", "clicks prev -> now", "position prev -> now"]))
    print(f"\nTotals: impressions {sum(r['impressions'] for r in prev.values())} -> {sum(r['impressions'] for r in cur.values())}, clicks {sum(r['clicks'] for r in prev.values())} -> {sum(r['clicks'] for r in cur.values())}.")

def cmd_striking(a, s):
    start, end = window(a.days); thr = max(MIN_IMP_PER_WEEK * a.days / 7, a.min_imp)
    rows = fetch(s, start, end, ["query", "page"], a.country)
    rows = [r for r in rows if r['impressions'] >= thr and a.lo <= r['position'] <= a.hi and 'hadi' not in r['keys'][0].lower()]
    rows.sort(key=lambda r: -r['impressions'])
    print(f"### Striking distance: positions {a.lo} to {a.hi}, >= {thr:.0f} impressions, {label(start, end, a.country)} Query+page level.\n")
    print(md([[r['keys'][0], short(r['keys'][1]), r['impressions'], r['clicks'], f"{r['position']:.1f}"] for r in rows[:a.limit]],
             ["query", "page", "impressions", "clicks", "position"]))

def cmd_trend(a, s):
    end = dt.date.today() - dt.timedelta(days=3); start = end - dt.timedelta(days=30 * a.months)
    rows = fetch(s, start, end, ["date"], a.country, [{"dimension": "query", "operator": "equals", "expression": a.query}])
    bym = collections.defaultdict(lambda: [0, 0, 0.0])
    for r in rows:
        m = r['keys'][0][:7]; bym[m][0] += r['impressions']; bym[m][1] += r['clicks']; bym[m][2] += r['position'] * r['impressions']
    thr = MIN_IMP_PER_WEEK * 4.3
    print(f"### Monthly trend for \"{a.query}\", {start} to {end}, country={a.country.upper()}. Note: Google drops rare queries when sliced by date, so months can read zero even when the 16-month total is not.{anomaly_note(start, end)}\n")
    print(md([[m, v[0], v[1], pos_str(v[0], v[2] / v[0] if v[0] else 0, thr)] for m, v in sorted(bym.items())], ["month", "impressions", "clicks", "position"]))
    print(f"\nTotal in window: {sum(v[0] for v in bym.values())} impressions, {sum(v[1] for v in bym.values())} clicks.")

def cmd_ga_landing(a, s):
    body = {"dateRanges": [{"startDate": f"{a.days}daysAgo", "endDate": "yesterday"}],
            "dimensions": [{"name": "landingPagePlusQueryString"}],
            "metrics": [{"name": "sessions"}, {"name": "engagementRate"}, {"name": "keyEvents"}, {"name": "averageSessionDuration"}],
            "dimensionFilter": {"filter": {"fieldName": "sessionDefaultChannelGroup", "stringFilter": {"value": "Organic Search"}}},
            "orderBys": [{"metric": {"metricName": "sessions"}, "desc": True}], "limit": a.limit}
    r = g.ga(s, body)
    print(f"### GA4 organic landing pages, last {a.days} days (ending yesterday). Under ~100 organic sessions a week, engagement and conversion rates are indicative only.\n")
    out = []
    for row in r.get('rows', []):
        d = row['dimensionValues'][0]['value']; m = [x['value'] for x in row['metricValues']]
        out.append([d, m[0], f"{float(m[1])*100:.0f}%", m[2], f"{float(m[3]):.0f}s"])
    print(md(out, ["landing page", "sessions", "engagement rate", "key events", "avg session"]))

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('cmd', choices=['queries', 'pages', 'cannibal', 'page-groups', 'compare', 'striking', 'trend', 'ga-landing'])
    p.add_argument('--days', type=int); p.add_argument('--country', default='gbr'); p.add_argument('--match')
    p.add_argument('--min-imp', type=int, default=0); p.add_argument('--limit', type=int, default=40)
    p.add_argument('--page'); p.add_argument('--query'); p.add_argument('--months', type=int, default=16)
    p.add_argument('--lo', type=float, default=8); p.add_argument('--hi', type=float, default=20); p.add_argument('--yoy', action='store_true')
    p.add_argument('--fresh', action='store_true', help='end yesterday, include preliminary data (labelled)')
    a = p.parse_args()
    if a.fresh: globals()["FRESH"] = True
    if a.days is None: a.days = 28 if a.cmd in ('compare', 'ga-landing') else 90
    if a.cmd == 'cannibal' and not a.match: p.error('cannibal needs --match')
    if a.cmd == 'page-groups' and not a.page: p.error('page-groups needs --page')
    if a.cmd == 'trend' and not a.query: p.error('trend needs --query')
    s = g.session()
    globals()['cmd_' + a.cmd.replace('-', '_')](a, s)

if __name__ == '__main__':
    main()
