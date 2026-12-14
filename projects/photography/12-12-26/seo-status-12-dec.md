# SEO status, 12 Dec 2026 (where we stand, not a plan)

SEO Expert. All numbers from `tools/seo_data.py` on 12 Dec 2026, 19:30. Search Console, search type web, UK (`gbr`) unless stated. Main window 14 Nov to 11 Dec (28 days) vs 17 Oct to 13 Nov. **10 and 11 Dec are Google's preliminary rows and can still change.** Breaks in the window: 9 to 11 Nov (AI-feature impressions under-logged, so possibly low) and 5 Dec (Search Console's own branded filter only; this tool's filters unaffected). Anomalies page checked tonight: no entry after 5 Dec. **Post-ship days in the window: homepage and elopement page 5 of 28 (7 to 11 Dec); engagement page 3 of 28 (9 to 11 Dec). This is mostly the pre-ship baseline.**

## 1. Headline

- **Site, UK, page level:** 5,868 impressions and 6 clicks, vs 7,292 and 9 in the previous 28 days (previous derived as the 56-day page totals minus the 28-day). Query-level rows (anonymised queries excluded): 5,609 vs 6,242 impressions, 6 vs 9 clicks. All countries, query level: 5,963 vs 6,724 impressions, 10 vs 12 clicks.
- **Year on year, UK, query level:** clicks 11 (14 Nov to 11 Dec 2025) to 6. Impressions 3,856 to 5,609, but last year's window sits inside Google's 13 May 2025 to 27 Apr 2026 mis-logging break, so the impression comparison is unreliable; clicks are unaffected.
- Brand is a small share: 15 brand impressions and 2 clicks on the homepage in 28 days. Clicks this small (6) carry direction only.

## 2. The three rebuilt pages

| Page (shipped) | 28 days, UK | Top queries, 28 days, UK | Post-ship signal |
|---|---|---|---|
| `/` (6 Dec late) | 3,494 impressions, 6 clicks (prev 4,908, 8). Groups: wedding 1,366 (2 clicks), other 1,037, couples 824 (2), elopement 252, brand 15 (2) | "photographer london" average topmost position 20.2 across 305 impressions; "wedding photographer london" 56.1 across 136; "london wedding photographer" 59.6 across 130 (2 clicks); "wedding photography london" 49.1 across 129 | Still shown daily: 720 impressions 5 to 11 Dec, 365 on 9 to 11 Dec (about the same daily rate as its 28-day average). "documentary wedding photographer london" 2 impressions, low sample. Which version ranks for what is not readable yet |
| `/elopement-photography-london` (6 Dec) | 14 impressions, 0 clicks | "elopement photographer london" 7, "elopement fotograf" 3, "elopement photographer" 2, two others 1 each; all low sample | **Yes, first impressions.** All 14 fall in 5 to 11 Dec (the week of the ship and the 7 Dec crawl); 0 in 17 Oct to 4 Dec; baseline was 5 in 90 days. Early indexing signal only |
| `/london-engagement-photographer` (8 Dec) | 1,256 impressions, 0 clicks (prev 1,031). Couples group 1,242 | "couples photography" 62.5 across 65; "couples photoshoot near me" 71.7 across 55; "couple photoshoot london" 67.4 across 41; "london couples photographer" 68.7 across 40; "couples photographer london" 71.5 across 40 | 136 impressions on 9 to 11 Dec, the same daily rate as before (about 45 a day). Whether Google is showing the 8 Dec version is unknown until URL Inspection |

## 3. Cannibalisation against the 8 Dec baseline (28 days, UK)

- **Elopement primaries: no handover yet.** "elopement photographer london", 160 impressions: homepage 56% (90, position 36.1), elopement guide 22%, pricing 12%, elopement page 4% (7, low sample). "london elopement photographer", 126: homepage 56% (71, position 32.9), pricing 20%, guide 16%, /blog/ 7%, elopement page 0. Baseline (28 days to 6 Dec): homepage 57%, elopement page 1%. Too early.
- **Wedding head terms: homepage holds.** "wedding photographer london" (136) and "london wedding photographer" (130) go 100% to `/`; baseline 96%.
- **Couples, engagement, pre-wedding (106 queries, 2,437 impressions, 2 clicks):** engagement page 49% (1,201), homepage 32% (791, both clicks), engagement-locations post 10% (root 174 + /blog/ 65), pre-wedding post 6%, proposal 1%, couples guide 1%. Same shape as the 8 Dec baseline (engagement page 45 to 50%, homepage 24 to 37% across the two clusters); 23 of the 28 days overlap that baseline. Too early. One item moving as planned: the locations post's /blog/ address now carries impressions (87 in 28 days, none before) while the old root address falls (C4).

## 4. GA4 organic landing pages (Traffic acquisition, session-scoped, 14 Nov to 11 Dec)

48 organic sessions: `/` 33 (2 key events), engagement page 5 (1), /about 3, (not set) 2, wedding guide 2, best-places post 1, couples guide 1, /contact 1. Elopement page: none. Under 100 sessions a week, so landing-page identification and direction only; no rate comparisons. GA4 counts all search engines and can lag up to 48 hours; it is not reconciled to Search Console clicks.

## 5. Anomalies

**No indexation or crawl break.** All three pages answer 200 live (checked tonight) and all three log impressions every day. Two watch items, not breaks:
- **Homepage impressions down 29% (4,908 to 3,494).** The fall is spread across November (pre-ship): "engagement photographer london" had an October spike (304 impressions in October vs 45 to 79 a month June to September, 22 in November), and the wedding head terms dropped ("wedding photographer london" 248 to 136). The last three days run at the 28-day daily rate. No cliff.
- **Couples guide 135 to 19 impressions.** Live 200, self canonical, no robots tag; its queries are commercial couples phrases also shown for `/` and the engagement page, so likely a reshuffle. If still near zero on 16 Dec, Hadi runs URL Inspection on it.

## 6. What not to read into tonight, and the next read

- Do not read a verdict on any rebuilt page: 3 to 5 post-ship days, two of them preliminary. Gate 4: weekly data is anomaly detection; judge 6 Mar 2027 (homepage, elopement) and 8 Mar 2027 (engagement).
- Do not read the homepage's slide on elopement terms as the ship working: "elopement photographer london" moved from position 5.8 across 56 impressions (October) to 32.5 across 100 (November), before the ship.
- Do not compare impressions year on year (break), and do not reconcile GA4 sessions to clicks.

**Next read, Wed 16 Dec** (window ends 15 Dec; 9 to 15 Dec is the first full post-ship week for all three pages):
```
.venv/bin/python tools/seo_data.py page-groups --page / --days 28 --fresh
.venv/bin/python tools/seo_data.py page-groups --page /elopement-photography-london --days 28 --fresh
.venv/bin/python tools/seo_data.py page-groups --page /london-engagement-photographer --days 28 --fresh
.venv/bin/python tools/seo_data.py pages --days 7 --country gbr --fresh
.venv/bin/python tools/seo_data.py cannibal --match "elopement photographer|elopement photography" --days 28 --fresh
.venv/bin/python tools/seo_data.py cannibal --match "wedding photographer london|london wedding photographer|documentary wedding photographer" --days 28 --fresh
.venv/bin/python tools/seo_data.py cannibal --match "couple|engagement|pre.?wedding" --days 28 --fresh --limit 1000
```
What we look for: the elopement page with impressions on both primaries; the homepage still at 90% or more of the wedding head terms; the engagement page's share of the couples cluster; the couples guide back above zero.

## 7. What this means for tonight's Google Business Profile work

Nothing in tonight's website data changes the GBP plan, and nothing in it can measure GBP. Search Console barely records the map pack and does not see Business Profile cards inside AI Overviews. The 8 Dec results pages are the evidence that matters: on "documentary wedding photographer london" the only local unit is a Business Profile card inside the AI Overview (Kristian Leven, 148 reviews; ours 98, newest May), and on the singular couples query our profile sat first in the pack. Website clicks are 6 in 28 days, so the profile is the most visible thing we own on local searches right now, and review count and recency are the gap the card exposes. Proceed as planned: Product or Update linking to the elopement page, review requests (Selina first), photos, the documentary service when Edit services unlocks. Measure it with Hadi's GBP Performance screenshot on 6 Jan, not with Search Console.
