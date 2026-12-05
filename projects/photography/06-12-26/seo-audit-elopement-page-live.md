# SEO audit, live: `/elopement-photography-london`

SEO Expert, tick-list audit of the live page and site after the elopement rewrite shipped (Cloudflare version 07756a56, ship commit `025c6fb` at 23:24 UTC on 5 Dec 2026). Internal document. Nothing in `rebuild/` or on the live site was changed.

**Data notes.**
- Every check below was run against the live site with curl, Lighthouse and the Search Console / Bing APIs, between 23:37 and 23:50 UTC on 5 Dec 2026 (machine and Cloudflare clocks both read 5 Dec; the ship happened late on 5 Dec UK time, so "today's lastmod" is 2026-12-05).
- Search Console numbers come from `.venv/bin/python tools/seo_data.py`, UK (`gbr`), web search, 4 Sep to 2 Dec 2026 (90 days, ending 3 days ago because of Search Console lag). The window crosses the 9 to 11 Nov 2026 Generative AI impressions logging error (Google's anomalies page, checked tonight; nothing else new since 27 Apr 2026 affects Web search). Positions print only at 129+ UK impressions in 90 days.
- Because the window ends 2 Dec, it shows the page BEFORE the rewrite. It is the baseline, not a result.
- Lighthouse is a lab test (simulated slow 4G, Moto-class phone, 412 px). Google's Core Web Vitals thresholds apply to field data; this page has no field (CrUX) data at its traffic level.
- Repo files were read only to explain findings: the brief (`05-12-26/prep-elopement-page-v2.md`), the copy deck (`06-12-26/copy-deck-elopement-page.md`), `06-12-26/ship_elopement.py`, Maddie Mae's Website Audit Checklist, the SEO playbook incl. section 10.

**Result: 26 TICKED, 5 NOT TICKED, 2 HADI TO DO (33 items).**

---

## On-page

| # | Item | Status | Evidence |
|---|---|---|---|
| 1 | Title tag | TICKED | `London Elopement Photographer, Documentary in Style \| Hadi`, 58 characters. Primary phrase first. Unique: 26 live titles fetched, no duplicates. Gallery now `Wedding and Elopement Photography Gallery \| Hadi Photography` (shipped). |
| 2 | Meta description | TICKED | `London elopement photographer for modern couples travelling in from abroad. Planned with you, photographed in a documentary style. From £1,400.` 143 characters, primary phrase first, unique on the site. (Site issue outside this page: 5 blog pages have an empty description and the 2 Lightroom posts share one; not urgent, none target elopement.) |
| 3 | Exactly one H1 | TICKED | One H1: "Documentary London Elopement Photographer". Primary phrase intact inside it. |
| 4 | H2s and the phrase each carries | TICKED | 23 H2s. Phrase-bearing: "Elopement photography in London, planned with you" (secondary 1); "Documentary style, never staged" (style word); "Thinking of eloping in London?" (secondary 2 variant); "How a London elopement works with me, from the first message to the day itself" ("London elopement"); "How Much Does It Cost to Elope in London?" (secondary 2); "How Much Does It Cost to Elope Elsewhere in the UK?" (UK); "Questions about eloping in London" (secondary 2 variant). The rest carry no target phrase (audience subhead, "London in the photographs, the two of you first", "Josh and Catherine came back to London", "It could be right if:", a review quote, "Tell me your date and where you would like to marry", "the short version", "In couples' own words", "Everything is organised before you land", "What I take care of", "From your first message to the day, in four steps", "What you receive, and how it reaches you", "How Many Hours Do We Need?", "Three guides to read before you book", "Tell me your plans"). Advisory: one empty H3 and 12 menu-label H3s (Home/About/portfolio x2) are inherited Showit markup; harmless. Skim test (Maddie's checklist): the headings alone tell the story. |
| 5 | First paragraph as snippet stand-in | TICKED | "I'm Hadi, a London elopement photographer. Most couples who elope with me live abroad, work demanding jobs, and want a small wedding in a city that matters to them. I plan the day with you, then photograph it in a documentary style. From £1,400." Primary phrase in the first sentence, reader, offer and price in 47 words. |
| 6 | Primary phrase in title, H1, first paragraph, at least one H2 | NOT TICKED | Title yes, H1 yes, first paragraph yes. No H2 carries "London elopement photographer"; the nearest are "How a London elopement works..." (H2) and FAQ 01 "How much does a London elopement photographer cost?" (H3). Low impact: Google gives no special weight to exact phrases in H2s; headings help it understand the page, and the H1 and title already state it. Optional fix, see below. |
| 7 | Secondary phrases placed naturally | TICKED | "elopement photography in London" 3 (one in an H2); "elope in London" 6, "eloping in London" 2 (two H2s); "elopement photographer UK": exact phrase 0, natural variant "elopement photographer across the UK" 1 in body plus 2 alt texts "UK elopement photographer" (the copy deck chose the variant on purpose; reads naturally, accepted); "Old Marylebone Town Hall" 1 in body (plus alt texts); "Chelsea Old Town Hall" 1 in body. |
| 8 | No keyword stuffing | TICKED | 2,786 visible words. "London elopement photographer" 4, "elopement" 38, "London" 64. Spread across 23 sections; nothing reads repeated. (No density target is applied; playbook ban list.) |
| 9 | Canonical tag | TICKED | `<link rel="canonical" href="https://www.hadiphotographylondon.com/elopement-photography-london">`. URL Inspection API: Google-selected canonical = user-declared canonical. og:url matches. |
| 10 | Robots not blocking | TICKED | No robots or googlebot meta tag, no X-Robots-Tag header, robots.txt `Allow: /`. URL Inspection: robots ALLOWED, INDEXING_ALLOWED. |
| 11 | In /sitemap.xml with today's lastmod | TICKED | `<loc>.../elopement-photography-london</loc><lastmod>2026-12-05`. Also 2026-12-05 for /gallery, /london-elopement-packages and the 4 re-linked blog posts. Sitemap lists 26 URLs, all return 200. |
| 12 | Structured data valid and consistent | TICKED | One JSON-LD `@graph`, parses cleanly. Nodes: `LocalBusiness` + `PhotographyBusiness` (`#business`; name, URL, logo, +447444946465, email, `PostalAddress` 9 Hammersmith Road W14 8XJ GB, priceRange £680–£4200, sameAs, hasMap); `Service` (`#service`, name "London Elopement Photography", serviceType "Elopement photography", description "Elopement photography in London, from the ceremony to portraits across the city, in a documentary style.", provider `#business`, areaServed `City` London, `Offer` 1400.00 GBP "Starting price"). No review rating (the self-awarded one was removed 5 Dec; correct). Consistent with the new title and description (London, elopement, documentary, £1,400). Optional, not a defect: areaServed says London only while the page also sells UK (£3,200) and destination (£4,200); a second areaServed (Country GB) could be added at the next schema run. Pinterest mismatch: see item 33. |
| 13 | Image alt text on the photographs | NOT TICKED (minor) | 67 `<img>` tags. 13 decorative with empty alt, correctly (logo x5, frame SVGs x4, favicon x2, a paper texture `2-ezzhvv` x2, checked by eye). 54 photographs: 0 filename-style alts; **1 empty** (`a-romantic-couple-posing-for-london-elopement-photographer-at-iconic-tower-bridge-7880-oakj5f`, Tower Bridge); **2 likely describe the wrong photo**: alt "Candid moment couple kissing and giggling after getting married at Old Marylebone town hall" on `...photoshoot-at-st-paul-s-cathedral-in-london-secret-corners-0lid54` and on `...candid-wedding-photo-captured-by-hadi-photography-vkzkvm` (the same file carries a different alt elsewhere on the page). Inference from file names; Hadi confirms what is in each photo. |
| 14 | Internal links out: every href, 200, anchors | NOT TICKED | 143 `<a>` tags. Destinations and anchors: `/london-elopement-packages` ("London elopement prices" x2, "UK and destination elopement prices", "Elopement prices", "pricing page" x3, "Pricing" x3, "pricing" x2, 2 imageless) 200; `/blog/london-elopement-photographer-the-complete-guide-to-eloping-in-london-2026` ("how to elope in London" x2, "Read the guide") **307**; `/blog/best-places-to-elope-in-london-2026-guide` ("best places to elope in London", "See the places") **307**; `/blog/micro-wedding-photographer-london` ("Read it") **307**; `/contact` ("Send your date", "Send a date", "Inquire", "CONTACT US" x2, "Contact" x2, 2 imageless) 200; `/gallery` ("See the gallery", "Gallery", **"Check dates"**, 1 imageless) 200; `/london-engagement-photographer` ("couples / engagement photoshoots" x2) 200; `/portrait-photographer-london` (x2) 200; `/about` x5, `/blog/` x5 200; `/elopement-photography-london` (self: footer and menu, 4) 200; gov.uk marriages page x2 200; Instagram, Facebook 200, Pinterest 308 to uk.pinterest.com, YouTube 302 to consent page (normal for an EU/UK fetch). Three problems: (a) the three blog links (6 hrefs) have no trailing slash and go through a **307 temporary redirect** to the slash URL that the sitemap and canonicals use; every other page on the site links the slash form; (b) the CTA "Check dates" points at **/gallery**, not /contact (text was rewritten, href inherited from Showit); (c) the only link to the micro-wedding post is "Read it", which carries no destination keyword. Also 23 `#` links with no text and 25 links without an accessible name (Lighthouse), inherited Showit overlays; advisory. |
| 15 | No link to the homepage that should point elsewhere | TICKED | Links to `/` from this page: logo (alt empty) x4, "HOME"/"Home" x5, "Hadi photography" x1. None carries an elopement anchor. |
| 16 | FAQ | TICKED | 9 questions (cost, legal marriage from abroad, witnesses, guests, rain, photographs and timing, crowds and time of day, video, outside London). No FAQPage schema, and none needed: Google withdrew FAQ rich results on 7 May 2026 (anomalies page entry). The FAQ serves readers and AI answers as plain HTML. |
| 17 | Mobile fit of the hero | TICKED | Live CSS `/css/elopement-photography-london.css?v=11` has `.sie-hero_2-text` at `calc(33*var(--u))` and `calc(76*var(--u))` (cache 300 s, so no stale copies). Lighthouse's emulated 412 px phone screenshot: H1 on four lines, subhead clear below, no overlap. CLS 0.003 to 0.005. Desktop 1440 px: three lines, clean. |
| 18 | Page speed | TICKED (at the line) | Lighthouse 13 mobile, live URL, 3 runs: Performance 96/96/96, LCP 2.7 / 2.6 / 2.5 s, FCP 1.8 to 1.9 s, TBT 20 to 40 ms, CLS ≤0.005. Same as the 5 Dec figure (2.5 s); no regression from the rewrite. Lab only; Google's 2.5 s "good" line is for field data at the 75th percentile, which does not exist for this page. Lighthouse SEO category 100. |
| 19 | No banned words in title/description | TICKED | `tools/copy_check.py` on title + description: PASS, no warnings ("documentary" is always allowed). |
| 20 | Share tags and language | TICKED | og:title, og:description match the new title and description; og:image is an elopement photograph; og:url canonical; twitter:card summary_large_image; `<html lang="en-GB">`. |

## Off-page and indexing

| # | Item | Status | Evidence |
|---|---|---|---|
| 21 | Internal links IN | TICKED | All 26 live sitemap URLs fetched. 121 links to the page from all 25 other pages. Sitewide: "London elopement photography" (26, menu), "Elopement Wedding photographer" (25, footer_13), "Elopement" (25, menu), "ELOPEMENT / wedding photography" (24, footer). Contextual: homepage 12 (incl. "Eloping in london/intimate wedding experience", "Intimate Weddings", 2 image links with elopement alts, "London Experience"), blog index 8, best-places guide 9 ("London elopement photographer", "London elopement", "elopement photography experience →", "Intimate wedding photography in London", "get in touch and tell me about your elopement"), how-to guide 5, wedding-photographer guide 5, micro-wedding post 5, pricing 5. Weak anchors still in place: "Learn More" (homepage, blog index), "London Experience". URL Inspection lists two referring URLs Google already knows. |
| 22 | footer_13 tagline link live on homepage and blog index | TICKED | Homepage, blog index and About: `class="sie-footer_13"` `href="/elopement-photography-london"`, anchor "Elopement Wedding photographer". |
| 23 | The five in-body links from brief section 2 | TICKED | Best-places guide: "London elopement photographer" → page. Micro-wedding post: "London elopement photography" → page. Wedding-photographer guide: "London elopement photographer" → page. How-to guide: placeholder replaced, "elopement photography experience" → page. Pricing page: image link alt "London Elopement Photographer Cost - Transparent Pricing" → page. All five live, all 200. |
| 24 | Elopement anchors still sending to the homepage (leaks) | NOT TICKED | To `/`: (a) **engagement page**, "More to explore" card with anchor "London Elopement Photographer" (`sie-more-to-explore_coded-zoom-animation_2`); (b) **pre-wedding post**, "wedding and elopement photography package"; (c) homepage logo, alt "Hadi Photography London elopement wedding photographer" x3 (self-link, homepage step). Elopement anchors to other wrong pages, on the homepage: image "London elopement photography at Shad Thames Street, Tower Bridge" → /london-engagement-photographer; image "Outdoor urban elopement photography..." → /about (homepage step). Left as is on purpose: "Elopement/Wedding Gallery" → /gallery in the blog sidebar (gallery covers both). Contact page title "Contact Hadi Photography \| Book Your London Elopement" also leans on the phrase (homepage step). No site link points at the old redirecting URLs. |
| 25 | Homepage title | TICKED (unchanged by decision) | `London Elopement & Wedding Photographer \| Hadi Photography`. Kept until the homepage step (decision 5 Dec: elopement, then engagement, then homepage 2 to 4 weeks later). It is the largest remaining pull of the primary pair to the homepage. |
| 26 | Search Console baseline, query-to-page split | TICKED | `cannibal`, UK, 4 Sep to 2 Dec 2026, web. **"elopement photographer london"**: 395 impressions, 0 clicks, 8 pages. Homepage 191 (48%), average topmost position 15.4 across 191 impressions; how-to guide 93 (24%), pricing 42 (11%), blog index 29, engagement 19, gallery 10, /lightroom-presets/ 9, a shop URL 2; all low sample except the homepage. **"london elopement photographer"**: 314 impressions, 0 clicks, 7 pages. Homepage 151 (48%), average topmost position 25.1 across 151 impressions; guide 64 (20%), pricing 47 (15%), blog index 30, gallery 11, engagement 7, presets 4; low sample. **Elopement page: 0 impressions on both, and 0 on any query** (`page-groups`). Identical to the brief's baseline. |
| 27 | Indexing requested and picked up | TICKED | Hadi requested indexing (6 Dec per Jodie's note; machine clock read late 5 Dec). URL Inspection API: "Submitted and indexed", verdict PASS, **last crawl 2026-12-05 23:33:25 UTC, about 9 minutes after the ship commit**, crawled as mobile, page fetch successful, canonical agreed. Google has the new version. |
| 28 | Bing: page in the submitted sitemap | TICKED | Bing Webmaster API GetFeeds: `sitemap.xml` status Success, 26 URLs, last fetched 5 Dec 01:50 UTC (before the ship, so Bing has the old lastmod until its next fetch). GetUrlInfo for the page: known since 2 Sep 2026, last crawled 15 Nov 2026 (old Showit version). Recrawl pending; IndexNow below covers it. |
| 29 | IndexNow pinged | TICKED | Key file `/cfb2247741f1b4e26b905b89b1320808.txt` returns 200. Jodie's run: 8 URLs, HTTP 200 (accepted). Not re-run here. Bing's crawl date for the page is the check (next weekly read). |
| 30 | Google Business Profile | HADI TO DO | Leave the profile's **website link on the homepage**: the primary category is wedding photographer, and the homepage is the wedding page. Then: (1) when Edit services unlocks, paste the eight services from `05-12-26/draft-gbp-services-and-description.html`, which include "Elopement photography, starting price £1,400" (services take no link); (2) add a **Product**: name "Elopement photography in London", price from £1,400, one elopement photograph, the same 210-character text as the service, button "Learn more" with link `https://www.hadiphotographylondon.com/elopement-photography-london`; (3) one **Update** post with 3 to 5 elopement photographs and the "Learn more" button to the same URL. Do not add or change categories for this. |
| 31 | External links to the page | NOT TICKED (expected) | None known. No backlink API here; Bing's anchor count for the URL is 1 from the 15 Nov crawl, source unstated. Hadi can confirm in Search Console > Links > Top linked pages. How to earn the first ones (canon section 2, playbook section 5): (a) **venue pages**, Old Marylebone Town Hall first (already diarised), then Chelsea Old Town Hall, each built on real weddings and linking to this page; then ask each venue for its recommended-suppliers page; (b) **real-wedding submission**: Josh and Catherine (Old Royal Naval College, Greenwich) to a UK wedding publication, with their consent, crediting and linking the page; (c) **the WSJ feature** (26 Jan 2023) links to Airbnb and will not change, so use it as the credential in press pitches and on the page (already there as "In the Wall Street Journal"), not as a link source. |
| 32 | Old URLs redirect 301 to the page in one hop | TICKED | `/london-elopement-photography` and `/london-elopement-photography/`: 301 → page, one hop. `/london-elopement-photographer` and `/london-elopement-photographer/`: 301 → page, one hop. (From `http://` bare domain it is two hops, host then path; acceptable.) Note: the page's own variants `/elopement-photography-london/` and `.html` answer 307 (temporary), not 301; nothing links to them, so advisory only. |
| 33 | Profile URLs consistent (sameAs vs footer) | HADI TO DO | Schema sameAs has `pinterest.com/hadiyazdaniphotography`; the footer links `pinterest.co.uk/hadiyazdaniproductions`. One of them is not Hadi's live profile, or they are two profiles. Hadi says which is current; Jodie aligns the schema (re-run `27-11-26/tools/schema_fix.py`). |

---

## NOT TICKED and HADI TO DO: fixes and owners

Hygiene fixes, recommendation format. Items 1 to 3 are technical corrections allowed inside the measurement window (the brief's roll-back rule names broken links in or out as a same-day fix); they are not copy changes.

```
RECOMMENDATION: Add the trailing slash to the 6 blog hrefs on the page and point "Check dates" at /contact.
EVIDENCE: live fetch 5 Dec 23:40 UTC: 3 blog targets answer 307 to the slash URL; the sitemap, canonicals and every other page use the slash form. "Check dates" (sie-capturing-your-timeless-love-in-london_2) → /gallery.
EXPECTED EFFECT: conservative none measurable; expected cleaner link signal to the three guides and one fewer hop per click; aggressive n/a. Enquiry path fixed for anyone pressing "Check dates".
EFFORT: 15 min, Jodie (edit rebuild/elopement-photography-london.html AND copy-elopement-v2.py so a re-run does not revert; deploy; indexnow.py for the page).
CONFIDENCE: high for the link hygiene (Google: link to the canonical URL) [G]; high that a "Check dates" button should reach the contact form.
RISK AND REVERSIBILITY: two-way door; href-only change.
MEASURE: curl every href on the page, all 200 with no redirect.
JUDGE ON: same day.
```

```
RECOMMENDATION: Re-point the two elopement-anchor leaks to the right pages: the engagement page "London Elopement Photographer" card to /elopement-photography-london; the pre-wedding post "wedding and elopement photography package" to /london-elopement-packages.
EVIDENCE: live crawl 5 Dec: both point at /. The homepage holds 48% of UK impressions on both primary queries (191 of 395 and 151 of 314, 4 Sep to 2 Dec 2026) while the elopement page holds 0.
EXPECTED EFFECT: conservative none measurable alone; expected a small addition to the handover the footer and five in-body links started; aggressive n/a. Read as part of the package.
EFFORT: 10 min, Jodie (two hrefs; the engagement page rewrite is coming anyway, so if it ships within days, fold it in there).
CONFIDENCE: medium; internal links help Google pick the page for a query (Mueller on service pages vs posts) [G], size of effect unknown [inference].
RISK AND REVERSIBILITY: two-way door.
MEASURE: cannibal --match "^(elopement photographer london|london elopement photographer)$" --days 28 --country gbr, weekly.
JUDGE ON: 6 Mar 2027, with the page.
```

```
RECOMMENDATION: Fix 3 alt texts: write one for the Tower Bridge photograph (oakj5f) and correct the two "Old Marylebone town hall" alts on the St Paul's (0lid54) and backlit (vkzkvm) photographs.
EVIDENCE: 54 photographs on the page, 1 empty alt, 2 alts that match other photographs' file names; Google's image SEO guide asks for alt text that describes the image [G].
EXPECTED EFFECT: conservative none; expected accuracy for image search and screen readers; aggressive n/a.
EFFORT: 10 min Hadi (say what is in the three photos), 10 min Jodie.
CONFIDENCE: high that accurate alt is correct practice [G]; low that it moves rankings.
RISK AND REVERSIBILITY: two-way door.
MEASURE: re-run the alt count on the live page.
JUDGE ON: same day.
```

```
RECOMMENDATION: Start the first external links to the page: Old Marylebone Town Hall venue page, then the Josh and Catherine real-wedding submission.
EVIDENCE: no known external links to the page; links are the binding constraint on a low-authority site (playbook sections 3 and 5) [S Ahrefs, Backlinko]; venue content is the most-cited photographer play (canon section 2) [P Fuel Your Photos, Maddie Mae].
EXPECTED EFFECT: conservative 0 links in 90 days; expected 1 to 2 referring domains (venue supplier page, one publication); aggressive 3+. Ranking effect not forecastable at this volume.
EFFORT: venue page brief 2 h Jodie, then the copy protocol; venue and publication asks 1 h Hadi; couple consent, Hadi.
CONFIDENCE: medium (practitioner consensus; no controlled test).
RISK AND REVERSIBILITY: two-way door.
MEASURE: Search Console Links report (Hadi) monthly; Bing GetUrlInfo anchor count.
JUDGE ON: 6 Mar 2027.
```

```
RECOMMENDATION: Optional: let one H2 carry "London elopement photographer" (e.g. the FAQ H2), through the copywriter under the copy protocol, no earlier than the day-30 checkpoint.
EVIDENCE: title, H1 and first paragraph already carry it; no H2 does.
EXPECTED EFFECT: conservative and expected none measurable; aggressive marginal.
EFFORT: 15 min copywriter + Hadi sign-off.
CONFIDENCE: low; headings help understanding, exact-match H2 has no tested effect.
RISK AND REVERSIBILITY: two-way door, but it is a second change inside the measurement window, which muddies the read. Recommend skipping unless another edit is happening anyway.
MEASURE: none separate.
JUDGE ON: n/a.
```

HADI TO DO: item 30 (GBP: services paste, one Product and one Update linking to the page; website link stays on the homepage) and item 33 (which Pinterest profile is live).

---

## Measurement plan (from the brief, section 7 and the SHIPPED line)

- **Day 0:** 5 to 6 Dec 2026 (shipped late 5 Dec UTC; Google recrawled at 23:33 UTC). **Judge date: 6 March 2027.** Checkpoints: 5 Jan 2027 (day 30), 4 Feb 2027 (day 60).
- **Weekly, anomaly watch only (no decisions):**
  - `.venv/bin/python tools/seo_data.py cannibal --match "^(elopement photographer london|london elopement photographer)$" --days 28 --country gbr`
  - `.venv/bin/python tools/seo_data.py page-groups --page /elopement-photography-london --days 28 --country gbr` (and `--country all` for the overseas read)
  - Bing GetUrlInfo for the page until its crawl date passes 5 Dec.
- **Day 90:** `.venv/bin/python tools/seo_data.py cannibal --match "elop" --days 90 --country gbr`.
- **Leading indicator:** the elopement page's share of UK impressions on the primary pair, against the homepage's 48%. Day 30: the page appears for both primaries and 3+ other `elop` queries. Day 60: 25%+ of the pair's impressions. Day 90: the most-shown URL on both (50%+). Position read only at 129+ UK impressions in the window. Clicks are not the day-90 test.
- **Confounders to log:** engagement page rewrite and the homepage step (both inside the window), any core update (no judgement until rollout plus a week), the Search Console reporting breaks the tool prints.
- **Roll back** only for technical failure (deindexing, canonical change, noindex, broken layout, broken links), never on ranking data before day 90.

## Fixes applied by Jodie, 6 Dec (after the audit)
- Item 14: six blog hrefs now carry the trailing slash (no 307); "Check dates" CTA now points at /contact.
- Item 13: the empty alt on the Tower Bridge photograph filled from its file name. The two "likely wrong" alts are left for Hadi to confirm what each photo shows.
- Item 24: engagement page "More to explore" card now links to /elopement-photography-london; pre-wedding post anchor now "wedding and elopement photography packages" linking to /london-elopement-packages.
- Item 6 (no H2 carries the exact phrase) left as is: low impact per the audit; revisit at the 30-day read.
- Item 31 (external links): venue page Monday 7 Dec; real-wedding submission to follow.
