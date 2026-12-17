# SEO read, 17 Dec 2026: first post-ship week

SEO Expert. `tools/seo_data.py --fresh`, 17 Dec. Search Console, web, UK (`gbr`), query level (anonymised queries excluded). Window 19 Nov to 16 Dec (28 days); prior 22 Oct to 18 Nov (56-day minus 28-day). **15 and 16 Dec are preliminary.** Breaks: 9 to 11 Nov (AI-feature impressions under-logged, prior window possibly low); 5 Dec (Search Console's branded filter only). Anomalies page checked today: nothing after 5 Dec. Post-ship days in window: homepage and elopement page 10 of 28, engagement page 8. Gate 4: anomaly detection and first direction, no verdict.

## Headline

Nothing is broken; no website action today. All three rebuilt pages log impressions daily. The elopement page went from 14 impressions (5 to 11 Dec) to 26 (10 to 16 Dec), still low sample. The homepage holds 100% of the wedding head terms and about 54% of both elopement primaries, so the elopement handover has barely started. The couples split is unchanged. Engagement-page positions read deeper in its first full week on rows near the floor: watch only. **One action for Hadi: URL Inspection on the couples guide** (6 impressions in 28 days vs 121 prior; the agreed trigger).

## Three rebuilt pages (UK)

| Page (shipped) | 19 Nov to 16 Dec | 22 Oct to 18 Nov | 12 Dec read (14 Nov to 11 Dec) | 10 to 16 Dec |
|---|---|---|---|---|
| `/` (6 Dec) | 3,322 imp, 6 clicks | 4,881 imp, 10 clicks | 3,494 imp, 6 clicks | 761 imp, 2 clicks |
| `/elopement-photography-london` (6 Dec) | 36 imp, 0 clicks | 0 | 14 imp, 0 clicks | 26 imp, 0 clicks |
| `/london-engagement-photographer` (8 Dec) | 1,350 imp, 0 clicks | 979 imp, 0 clicks | 1,256 imp, 0 clicks | 292 imp, 0 clicks |
| Site | 5,788 imp, 6 clicks | 7,213 imp, 11 clicks | 5,868 imp, 6 clicks | |

- **Homepage:** last 7 days (761) against a 28-day weekly rate of 830: flat to slightly down, no cliff; the fall versus prior is the pre-ship November slide noted on 12 Dec. "photographer london" average topmost position 25.9 across 205 impressions; "london wedding photographer" 60.1 across 126 (2 clicks); "wedding photographer london" 56.7 across 133.
- **Elopement page:** all 36 impressions are elopement queries, all low sample. The engagement page's elopement-query impressions fell from 29 to 0: the shared-text overlap has cleared.
- **Engagement page:** impressions up 38%, same daily rate as pre-ship (about 42). Last 7 days: "couples photography" 82.8 across 12 impressions vs 69.2 across 65 over 28 days; "couples photoshoot near me" 77.6 across 10. Every 7-day row sits at the 10-a-week floor and rewritten pages commonly move while Google re-evaluates. Not a finding. Judge 8 Mar 2027.

## Cannibalisation (28 days, UK)

| Cluster | Total | Split now | 12 Dec |
|---|---|---|---|
| "elopement photographer london" | 153 imp, 0 clicks | `/` 53% (49.9 across 81), guide 18%, pricing 16%, elopement page 12% (18, low sample) | `/` 56%, elopement 4% |
| "london elopement photographer" | 132 imp, 0 clicks | `/` 54% (39.5 across 71), pricing 20%, guide 15%, elopement page 5% (7, low sample) | `/` 56%, elopement 0% |
| Wedding head terms | 133 and 126 imp | `/` 100% | 100% |
| Couples, engagement, pre-wedding (101 queries) | 2,492 imp, 2 clicks | engagement 52%, `/` 33% (both clicks), locations post 8%, pre-wedding post 6% | engagement 49%, `/` 32% |

The locations post's old root address logged 0 impressions in the last 7 days, the /blog/ address 19: that handover (C4) is completing. "documentary wedding photographer london": nothing logged.

## Couples guide

`/blog/london-couples-photography-everything-you-need-to-know-before-booking-a-shoot-2026-guide/`: 6 impressions, 19 Nov to 16 Dec, UK (4 in the last 7 days), vs 121 prior. Still near zero. Hadi runs URL Inspection (indexed? Google-selected canonical? last crawl?) and sends a screenshot.

## GA4 organic landing pages (Traffic acquisition, session-scoped)

| Window | Sessions | `/` | Engagement | Other |
|---|---|---|---|---|
| 7 days to 16 Dec | 9 | 6 | 1 | 2 |
| 28 days to 16 Dec | 46 (key events: 2 on `/`, 1 engagement) | 31 | 6 | 9 |
| 12 Dec read, 14 Nov to 11 Dec | 48 | 33 | 5 | 10 |

Flat (46 vs 48, overlapping windows). Elopement page: no organic sessions. One session landed on `/?googsrc=ai-uk` (a Google AI-surface tag), n=1, noted only. Direction only; not reconciled to Search Console clicks.

## Anomalies

None needing action beyond the couples guide. No other page fell to zero except the locations post's root address (expected). No crawl or indexing break in the data. Striking distance: no query and page pair at positions 4 to 20 above the floor.

## Next read: 6 Jan

About four post-ship weeks for all three pages; Christmas will depress impressions, so read direction only. Also 6 Jan: Hadi's GBP Performance screenshot.
```
.venv/bin/python tools/seo_data.py page-groups --page / --days 28 --fresh
.venv/bin/python tools/seo_data.py page-groups --page /elopement-photography-london --days 28 --fresh
.venv/bin/python tools/seo_data.py page-groups --page /london-engagement-photographer --days 28 --fresh
.venv/bin/python tools/seo_data.py pages --days 28 --fresh
.venv/bin/python tools/seo_data.py pages --days 56 --fresh
.venv/bin/python tools/seo_data.py cannibal --match "elopement photographer|elopement photography" --days 28 --fresh
.venv/bin/python tools/seo_data.py cannibal --match "wedding photographer london|london wedding photographer|documentary wedding photographer" --days 28 --fresh
.venv/bin/python tools/seo_data.py cannibal --match "couple|engagement|pre.?wedding" --days 28 --fresh --limit 1000
.venv/bin/python tools/seo_data.py ga-landing --days 28
```
Looking for: the elopement page's share of both primaries rising; the homepage at 90% or more of the wedding head terms; engagement-page positions settling on rows above the floor; the couples guide after URL Inspection.
