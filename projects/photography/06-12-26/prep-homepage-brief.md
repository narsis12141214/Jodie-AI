# Page brief: Homepage refocus (`/`) to "documentary London wedding photographer"

SEO Expert, Workflow B (with Workflow D sequencing). 6 Dec 2026. Internal brief, not customer-facing copy. The copywriter drafts from this under the Customer-Facing Copy Protocol and the Copy Playbook gates (decision 6 Dec 2026: "SEO Expert brief before any web copy"). Nothing on the live site or in `27-11-26/rebuild/` was changed. One tool change: the 9 to 11 Nov 2026 Generative AI logging error from Google's anomalies page was added to `tools/seo_data.py` (warning only, gates unchanged).

**Data notes (read before any number below).**
- Every Search Console number was pulled today through `.venv/bin/python tools/seo_data.py`. Default window **4 Sep to 2 Dec 2026 (90 days), UK (`gbr`), web search**. "16 months" = 5 Aug 2025 to 2 Dec 2026 (485 days). Position = average topmost position per impression; image packs and AI Overview citations count as position 1. The tool prints a position only at 10 impressions a week (129 in 90 days, 690 in 16 months); below that it says "low sample".
- **Anomalies page checked today.** New since the elopement brief: **9 to 11 Nov 2026, Generative AI in Search impressions under-logged** (logging error). AI-feature impressions are part of web totals, so impressions for those three days may read low; clicks unaffected. Everything else after 27 Apr 2026 is Discover or FAQ. 16-month figures cross the 13 May 2025 to 27 Apr 2026 impressions/position mis-logging and mid-Sept 2025 `num=100`: **context only, never a ranking.** FAQ rich results stopped showing 7 May 2026: an FAQ block earns nothing as a rich result; it serves readers and AI answers.
- **One query distorts the homepage's "other" group:** "photography", UK 90 days 2,007 impressions, 0 clicks, average topmost position 1.8; monthly 1,878 (Aug) and 1,781 (Sep) after single figures all year. A zero-click spike at "position 1" is a SERP-feature event (image pack or similar), not a ranking. Excluded from every reading below.
- Scale: the homepage had **28 UK clicks in 90 days** (51 all countries). Direction, not magnitude. No statistical test is possible at this volume (playbook section 0).
- Map pack: Search Console mostly does not record it. My search tool is US-only, so I could not see a UK results page. Hadi to check (section 4).
- The elopement page went live 6 Dec. Search Console lags 3 days, so its handover is not readable before about 13 Dec.

**The finding that frames this brief.** The homepage owns every wedding head term with no internal competition (100% of impressions on each, UK, 90 days) but sits at average topmost positions 29 to 51 on them, and **not one internal link on the site points to the homepage with a wedding anchor** (all 281 links to `/` say "Home", "HOME", "Hadi photography", a stray letter, or nothing). Meanwhile the sitewide menu item "ELOPEMENT / wedding photography" on 26 of 28 pages sends the words "wedding photography" to the elopement page. The homepage's only page-1-ish positions are on couples and pre-wedding phrases (8.6 to 16.4), which this refocus hands to the engagement page. That is the trade: the clicks at risk are the couples clicks; the upside is slow and lives in the wedding and documentary long tail, not the head term.

---

## 1. Keyword table

**Published UK volume: none in any public source for these London terms** (research doc section 2: Ahrefs, Semrush, Keyword Planner behind logins). Published figures that exist: "london wedding photographer" 800/mo (Ahrefs, UK case study, Sept 2026, seoforge.ai) and ~2,900/mo (Keyword Planner + Ubersuggest, Mar 2025, thefedwed.com), two tools disagreeing by 3.6x; "documentary wedding photographer" 880/mo **US**, difficulty 0 (azuqe.com, Oct 2026); "wedding photographer" KD 61 on Ahrefs' scale [P, ahrefs.com/seo/for/wedding-photographers]. For London, our impressions are the demand floor: they count only searches where we appeared.

UK, 90 days (4 Sep to 2 Dec 2026). "All" = all countries. 16 months is context only (anomaly window).

| Role | Query | UK 90d: impressions / clicks / position | All 90d: imp / clicks | 16 months UK: imp / clicks (context) | Page Google shows (UK 90d) | Autocomplete (UK, research doc s3) |
|---|---|---|---|---|---|---|
| **Primary (head)** | london wedding photographer | 600 / 4 / 51.2 | 641 / 5 | 3,101 / 10 | homepage 100% | "wedding photographer london price" appears under elopement suggestions |
| Primary (same intent) | wedding photographer london | 604 / 0 / 45.5 | 768 / 2 | 3,858 / 7 | homepage 100% | yes |
| Primary (same intent) | wedding photographers london | 281 / 0 / 42.5 | 297 / 0 | 1,397 / 0 | homepage (281), about (1) | not checked |
| Variant | london wedding photographers | 93 / 0 / low sample | 96 / 0 | 506 / 1 | homepage 100% | not checked |
| Variant | wedding photography london | 718 / 0 / 29.0 | 770 / 2 | 3,986 / 1 | homepage 100% | not checked |
| Variant | wedding photography in london | 205 / 0 / 20.5 | n/a | n/a | homepage 100% | not checked |
| Variant | london wedding photography | 192 / 0 / 31.9 | n/a | 1,127 / 1 | homepage 100% | not checked |
| Variant | wedding photographer london uk | 106 / 0 / low sample | n/a | n/a | homepage 100% | not checked |
| **Primary (winnable, style)** | documentary wedding photographer london | 7 / 0 / low sample | 7 / 0 | 48 / 0 | homepage | yes: suggests "documentary wedding photography london", "**documentary style** wedding photographer london", "film / 35mm film wedding photographer london"; "reportage" is rewritten to "documentary" |
| Style | documentary wedding photography london | 0 for us | 0 | 0 | none | yes (suggested under the above) |
| Style | london documentary wedding photographer | 1 / 0 / low sample | 1 | n/a | homepage | n/a |
| Style cluster | creative wedding photographer london | 63 / 0 / low sample | 63 | 277 / 0 | homepage | not checked |
| Style cluster | creative wedding photographer | 40 / 0 / low sample | 40 | n/a | homepage | n/a |
| Style cluster | alternative wedding photographer london | 30 / 0 / low sample | 30 | 208 / 0 | homepage | not checked. Research doc: positions 1 to 4 monthly on ~20 impressions Dec 2025 to Nov 2026, then 17.8 in the last 28 days (5 imp); low sample throughout |
| Style cluster | natural wedding photography london | 29 / 0 / low sample | 29 | 29 / 0 | homepage | "candid" is the couples' word; "unposed" rare |
| Style cluster | fun wedding photographer london | 10 / 0 / low sample | 10 | 45 / 0 | homepage | "fun" appears as "fun engagement photos", not "fun photographer" |
| Style cluster | candid wedding photographer london | 2 / 0 / low sample | 4 | 18 / 0 | homepage | yes: "candid wedding photography london", "best wedding photographer london" |
| Style cluster | editorial wedding photographer london | 2 / 1 / low sample | 3 / 1 | 25 / 2 | homepage | "editorial style wedding photographer london" |
| Style cluster | photojournalistic wedding photographer | 1 / 0 / low sample | 1 | n/a | homepage | none; under 10 impressions in 16 months for photojournalist/storytelling/authentic |
| Not a target | luxury wedding photographer london | 6 / 0 / low sample | 52 (46 from EU) | n/a | homepage | "luxury" is on the banned list as self-description |
| Not a target, query-shaped | "top luxury destination wedding photographers for a sophisticated london couple" | 32 / 0 / low sample | 34 | n/a | homepage | AI-style long prompt; a sign of AI Mode fan-out queries. Watch, do not chase |
| **Packages** | wedding photography packages london | 157 / 0 / 12.6 (homepage 152 at 10.3) | 167 / 0 | 1,186 / 0 | homepage 93%, pricing 7% | n/a. Monthly UK: positions 3.0 to 5.3 on 86 to 126 impressions Nov 2025 to May 2026 with **0 clicks in 1,180 impressions**: the shape of an image-pack slot, not a blue link (inference) |
| Couples (handover) | couple photoshoot london | 254 / 2 / 20.5 (homepage 195 at 10.0) | 313 / 2 | 720 / 16 | homepage 57%, engagement page 29%, couples blog 14% | yes; suggests "pre wedding photoshoot london price", "awkward couple photoshoot london", "couple photoshoot packages london" |
| Couples (handover) | london couple photoshoot | 213 / 1 / 17.3 (homepage 185 at 8.6) | 239 / 1 | 625 / 8 | homepage 63%, engagement 27%, couples blog 10% | yes |
| Couples (handover) | couples photoshoot london | 21 / 0 / low sample | 22 | 253 / 4 | homepage 65% | yes |
| Pre-wedding (handover) | pre wedding photography london | 199 / 0 / 18.5 (homepage 179 at 12.0) | 206 / 0 | 1,255 / 0 | homepage 86%, pre-wedding blog 14% | n/a |
| Pre-wedding (handover) | pre wedding photographer london | 86 / 0 / low sample | 93 | 726 / 1 | homepage 99% | n/a |
| Pre-wedding (handover) | pre wedding photoshoot london | 66 / 0 / low sample | 79 / 2 | 492 / 4 | homepage 91% | yes |
| Engagement (handover) | engagement photographer london | 362 / 3 / 20.9 (homepage 288 at 16.4) | 372 / 3 | 1,304 / 7 | homepage 67%, old root URL of locations blog 26%, engagement page 7% | yes |
| Engagement (handover) | london engagement photographer | 200 / 0 / 39.9 (homepage 144 at 35.5) | 290 / 1 | 1,231 / 3 | homepage 48%, locations blog 34%, engagement page 18% | n/a |
| Engagement (handover) | engagement photoshoot london | 63 / 1 / low sample | 70 / 1 | 504 / 4 | locations blog 43%, homepage 37%, engagement 20% | yes: "engagement photo shoot london prices", "engagement photoshoot locations london" |

Monthly UK trend, "london wedding photographer": 103 to 473 impressions a month in 2026, positions 35.2 to 55.3, 0 to 2 clicks a month; Nov 2026 183 at 54.7. "wedding photographer london": 188 to 477 a month, 30.5 to 56.1; Nov 196 at 48.2. Last 28 days vs previous 28 (UK): every wedding head variant drifted down 3 to 13 places (e.g. "wedding photography london" 31.8 to 43.5 on 234 and 180 impressions). Direction only; it predates the 3 Dec migration.

**Primary:** "London wedding photographer" (all word orders and the "photography" variants are one intent; Google shows only the homepage for them). **Winnable primary:** "documentary wedding photographer london" / "documentary wedding photography london" (tiny measured demand, but the one style word UK couples and autocomplete use, and the competition is homepages with no prices and no FAQ). **Secondaries:** the style cluster (creative, candid, natural/unposed, fun, alternative, photojournalist as a fact), "wedding photography packages london" (via a price line and a link to pricing). **Kept on the page but owned elsewhere:** couples, pre-wedding and engagement phrases (engagement page), elopement (elopement page).

Winnability (gate 5): the head term is a deferred target. Ahrefs scores "wedding photographer" at KD 61 [P]; we sit at 45 to 51 on the London head variants with no wedding-anchor internal links and modest authority. Expect the gains, if any, on "wedding photography in london" (20.5), "wedding photography packages london" (10.3 on the homepage), the documentary and style long tail, and venue phrases, not on the head term inside 90 days.

---

## 2. What the homepage earns today, and what is at risk

`page-groups --page /`. Groups are the tool's regex buckets; the anonymised-query remainder is not shown.

| Group | UK, 90 days: imp / clicks | All countries, 90 days: imp / clicks | UK, 16 months: imp / clicks (context) | After the refocus |
|---|---|---|---|---|
| wedding | 6,132 / 8 | 6,672 / 14 | 32,648 / 45 | **Target.** Stays and should grow |
| couples / engagement / pre-wedding | 3,299 / 9 | 3,703 / 14 | 17,748 / 67 | **At risk.** Handed to the engagement page over time |
| elopement | 757 / 0 | 815 / 0 | 5,013 / 9 | Handed to the elopement page (live 6 Dec). 0 clicks in 90 days: nothing to lose now |
| brand | 27 / 7 | 72 / 12 | 223 / 44 | Safe (brand searches land on the homepage whatever it says) |
| other | 5,271 / 4 | 5,482 / 11 | 13,017 / 31 | 2,007 UK impressions are the "photography" SERP-feature spike. Rest: "photographer london" (593 / 1 / 21.1), "hire a photographer london" family (positions 59 to 64), fashion and portrait. Mostly unaffected |
| **Total** | **15,486 / 28** | **51 clicks** | **68,649 / 196** | |

**The clicks at risk, stated plainly.**
- **Couples, engagement and pre-wedding: 9 of 28 UK clicks in 90 days (32%); 14 of 51 all countries (27%); 67 of 196 UK in 16 months (34%).** These are the homepage's best positions: "london couple photoshoot" 8.6 on 185 impressions, "couple photoshoot london" 10.0 on 195, "pre wedding photography london" 12.0 on 179, "engagement photographer london" 16.4 on 288 (all UK, 90 days, homepage only). Clicking queries in 90 days: engagement photographer london 3, couple photoshoot london 2, london couple photoshoot 1, london pre wedding photoshoot 1, couple photographer london 1. The engagement page today gets 0 UK clicks on these (2,958 impressions, page-level average 68.8): it cannot yet catch them.
- **Elopement: 0 UK clicks in 90 days** (9 in 16 months). The loss already happened; the elopement page is now the owner.
- **Wedding: 8 UK clicks in 90 days**, 4 of them on "london wedding photographer". Not at risk from the refocus; at risk only from a botched ship (title not served, page not indexed).
- **"couple photoshoot london" was already slipping:** monthly UK position 5.2 to 15.2 Feb to Oct 2026 on 43 to 88 impressions, then 30.0 on 91 in Nov. Direction only; worth knowing so a December dip is not blamed on the refocus.

**Mitigation, in order.**
1. **Sequence (decision 5 Dec, restated in priorities 6 Dec):** elopement page (live 6 Dec), then the engagement page, then the homepage. The engagement page must be live and indexed before the homepage drops its couples emphasis, so Google has a strong page to move those queries to.
2. **Couples block stays on the homepage** carrying the exact phrases once each in real sentences ("couple photoshoot in London", "pre-wedding photoshoot", "engagement photographer") and linking "London engagement photographer" to `/london-engagement-photographer`. Keep it until the engagement page holds the larger share of impressions on "couple photoshoot london" and "engagement photographer london" for four consecutive weeks (section 3).
3. **Elopement block** with one link "London elopement photographer" to `/elopement-photography-london`. Title, H1 and H2s lose "elopement".
4. **Watch weekly** (section 8). Judge at 90 days. No rollback on ranking data.

---

## 3. Cannibalisation

### Wedding intent: no cannibalisation; a link-signal problem instead
`cannibal`, UK, 90 days: the homepage has **100%** of impressions on london wedding photographer (600), wedding photographer london (604), wedding photography london (718), wedding photography in london (205), london wedding photography (192), wedding photographer london uk (106), london wedding photographers (93), documentary wedding photographer london (7); 281 of 282 on wedding photographers london (about page 1). "wedding photography packages london": homepage 152 (93%), pricing page 11.

Owner: **homepage**. What the other pages must do:

| Page | Change (ships with the homepage) | Why |
|---|---|---|
| Sitewide menu, 26 pages | Menu label "ELOPEMENT / wedding photography" (to `/elopement-photography-london`) becomes "London elopement photography", as it already reads on the homepage and one other page | 26 links tell Google the elopement page is the "wedding photography" page |
| Elopement page | One in-body link "London wedding photographer" (or "documentary wedding photography in London") to `/` where the page mentions full wedding days | Zero wedding-anchor links to `/` exist anywhere |
| Wedding guide `/blog/london-wedding-photographer-how-to-choose-...` | Title leads with the question, not the keyword: shape "How to Choose a Wedding Photographer in London (2026 Guide)"; keep URL; add one in-body link "documentary London wedding photographer" to `/` | Its title begins "London Wedding Photographer:", the homepage's new title. It has 0 impressions in 90 days (all countries), so the retitle is low risk now and avoids a future split |
| About page | One link "London wedding photographer" or "documentary wedding photography" to `/` | Same reason as above |
| Pricing page | Link from the wedding section (see Recommendation 4) to `/` only if natural; mainly the homepage links to pricing | Pricing owns "packages" |
| 404 page | Re-point "London Elopement Photographer" from `/` to `/elopement-photography-london` | Last elopement anchor still pointing at `/` |
| Footer | footer_13 already points to the elopement page (6 Dec). No new footer link needed | |

### Elopement intent: handover in progress
Baseline (elopement brief, UK, 4 Sep to 2 Dec): homepage 191 of 395 impressions (48%, 15.4) on "elopement photographer london"; 151 of 314 (48%, 25.1) on "london elopement photographer"; elopement page 0. The homepage's title, H1 ("London Elopement & Wedding Photographer"), first H2 ("LONDON ELOPEMENT PHOTOGRAPHY for COUPLES...") and seven more elopement headings are still live. **Likely (inference): the homepage's own title and headings are the strongest remaining reason Google keeps it on elopement queries.** So the full handover may not complete until the homepage ships; that shapes the ship condition in section 8.

### Couples and engagement: the handover plan
Today (UK, 90 days): homepage 57% to 99% of impressions on every couples and pre-wedding phrase; the engagement page 7% to 37%; the old root URL of the locations blog (`/best-engagement-photo-locations-london/`, now redirected to `/blog/...`) still shows for engagement phrases (114 and 101 impressions); the couples guide 10% to 18% on "couple photoshoot london" variants.

What the homepage must keep **until the engagement page has been rewritten, indexed, and holds the larger share for four straight weeks** on "couple photoshoot london" and "engagement photographer london":
- one short couples block (section 7, block 10) with the exact phrases "couple photoshoot in London", "pre-wedding photoshoot" and "engagement photographer", price "from £680" (canonical), and a link "London engagement photographer" to the engagement page;
- the existing "more to explore" link "London Engagement Photographer" (already exact);
- a link "pre-wedding photoshoot in London" to `/blog/pre-wedding-photoshoot-london/` (that post already takes 14% of "pre wedding photography london").
What it must not keep: couples phrases in the title, H1 or H2s; more than one block on couples.
After four straight weeks of engagement-page ownership: the block can shrink to two sentences and the link. It never disappears (decision 5 Dec: "a short couples/engagement block kept").

---

## 4. Search intent, in plain words

**"london wedding photographer" (and "wedding photographer london", "wedding photography london").** A couple planning a full wedding in London, usually with the venue already booked [P: Fuel Your Photos says ~90% of inquiring couples had booked a venue], comparing many photographers at once. They want, fast: photographs from real London weddings, the style in a word or two, a price range, proof they will not be bossed around all day but the family photos will still happen, reviews, and an easy "check our date". The results mix **directories and listicles** (Bridebook "Wedding Photographers in London": 418 photographers, a price FAQ saying a typical London package is £700 to £3,000+, average about £1,700 to £2,000; Squaremeal "best wedding photographers London", blocked to my fetch) with **photographer homepages** (Lyndsey Goddard, Emis Weddings, Chris Boland: titles all "London Wedding Photographer"). Page type that wins for a single photographer: the homepage. This is a head term with high difficulty; it is the homepage's natural keyword, not its near-term win.

**"documentary wedding photographer london".** A couple who already knows the style word and is filtering by it. They want proof the style is real (unposed photographs from whole days, not portraits), a plain line on what documentary means with this photographer, and reassurance that they will be helped (Hadi's 6 Dec definition: "Documentary doesn't mean you are left alone... I help them throughout... I help them look good in their photos... I don't really pose them, stage them"). Results are photographer homepages and one style page (Gary Williams `/documentary-wedding-photographer/`, H1 "Natural London Wedding Photography For People Who Don't Like To Pose"). My US-located search also surfaced Bridebook and English Wedding directory profiles; the UK order is unverified.

**Map pack (playbook gate 6).** Both are local-intent phrases and Search Console cannot show the pack. **Hadi: one search on your phone, in the UK, in a private tab, for each of "london wedding photographer" and "documentary wedding photographer london". Screenshot the top of the results: is there a map pack, which three businesses, are you in it, and is there an image strip?** If the pack is there, GBP work (primary category "Wedding photographer", reviews with recency, photos) outranks anything this page can do for that query (playbook section 4: pack ~42 to 44% of local clicks, BrightLocal).

---

## 5. Competition read

Fetched today: Lyndsey Goddard (homepage), Emis Weddings (homepage), Carter Hewson (homepage), Gary Williams (`/documentary-wedding-photographer/`, which serves the homepage content), Chris Boland (`/london-wedding-photographer/`, homepage-style overview), Bridebook London search page. **Limit:** I could not reproduce a UK results page; the list comes from the research doc's UK reading plus a US-located search. Ranking order is unverified.

**Corrections to the research doc's list (section 5):** Kristian Leven's domain is parked for sale (redirects to GoDaddy): drop it. `jamiemelville.co.uk` does not resolve and `simondewey.com` refused the connection: both unverified. Will Wareham's site and Squaremeal returned 403. Gary Williams is new to the list and is the closest competitor. The doc's "five of nine results are homepages of 700 to 2,200 words" holds in direction: four of the five photographer pages fetched are homepages, from about 250 to 2,500 words. Word count is not a target (playbook ban list); it is reported only to show the page type.

| Page | Type | H1 | Words (approx) | Prices | Places named | Style words | FAQ | Reviews on page |
|---|---|---|---|---|---|---|---|---|
| Lyndsey Goddard | homepage | "Lyndsey Goddard Photography - London Wedding Photographer" | ~2,500 | none | 13+ London venues: Wilton's Music Hall, Asylum Chapel, Barbican Conservatory, Trinity Buoy Wharf, Hackney Town Hall, Moth Club, Union Club Soho and more; plus UK and abroad | documentary, reportage, photojournalist, candid, natural, unposed, fun, observational, hands-off, 35mm film | 0 | 2 + Cosmopolitan quote; heavy awards (Elle, WPJA, TWIA, MyWed); "500+ weddings, 17 years" |
| Emis Weddings | homepage | "LONDON WEDDING PHOTOGRAPHER" (title adds "Natural & Unposed") | ~650 to 700 | none | Islington, Hackney and Chelsea Old town halls, Asylum Chapel, East London | documentary, reportage, natural, unposed, relaxed, creative | 0 | 0; press logos (Rock My Wedding, WPJA, This Is Reportage) |
| Carter Hewson | homepage | "Hello, I'm Steven and I'm an award winning documentary wedding photographer" | ~250 to 300 | none | none (London, Kent, Essex, Surrey) | documentary, reportage, relaxed | 0 | 0; "over 300 weddings" |
| Gary Williams | homepage content on a style URL | "Natural London Wedding Photography For People Who Don't Like To Pose" | ~1,600 to 1,800 | **yes**: micro wedding 2h from £650 (Mon to Thu), £750 (Fri to Sun), +£200/h; full day 8h £1,850 / from £1,950; plus market ranges | Islington, Hackney, Camden, Chelsea Old, Old Marylebone, Lambeth town halls, York House, Morden Park House | documentary, natural, relaxed, unposed, fun | **5** | 6 testimonials + "over 200 five-star Google reviews"; NYT, BBC, Hitched awards |
| Chris Boland | homepage-style overview | "London Film Wedding Photographer" | ~900 to 1,000 | none | Marylebone, Camden, Chelsea, Islington town halls; Kew Gardens, The Goring, Mandarin Oriental, Royal Albert Hall, Wilton's, The Dorchester | documentary, natural, relaxed, fun, 35mm film | 0 | 6 |
| Bridebook | directory | "Wedding Photographers in London" | listing | from-prices on cards, £150 to £6,500 | area links only | documentary vs traditional (FAQ) | **6** | ratings on 31 of 45 cards, max 72 reviews |

**Everyone covers (photographer pages):** "documentary" plus a second honesty word (reportage, natural, unposed or relaxed) on 5 of 5; "London wedding photographer" in the H1 or title on 4 of 5; named London town halls on 4 of 5 (Islington, Hackney, Chelsea Old, Old Marylebone, Camden recur; East London music halls and Asylum Chapel for the alternative crowd); a hands-off or "I won't pose you" line; "fun" or humour on 3 of 5; 35mm film on 2 of 5; a "check your date / enquire" CTA on 5 of 5.

**Nobody covers well (our gaps to own):**
1. **Prices:** 1 of 5 photographer pages (Gary Williams). Bridebook answers the cost question for them.
2. **FAQ:** 1 of 5 (Gary Williams, 5 questions).
3. **Family group photos under a documentary approach:** 1 of 5 (Gary Williams, inside an FAQ). The single most practical worry with "documentary", and almost nobody answers it.
4. **Reviews in volume:** the most any page shows is 6 testimonials and "200+" (Gary Williams). We can say "over 550 five-star reviews" and show 4 to 6.
5. **Couples marrying in London from abroad:** none of the five (the research doc found the same on the elopement SERP). Our reviews pattern 2 (7 of 17 reviews) is exactly this.
6. **A plain, reassuring definition of documentary:** most pages define it as hands-off; none says "you will be helped all day". Hadi's 6 Dec words fill this gap.
7. **Elopements and couples sessions alongside weddings:** 2 of 6 in the research doc; only Gary Williams has micro-wedding pricing.
8. **A real London wedding told as a short story on the homepage:** Lyndsey Goddard uses two testimonial stories; nobody shows one wedding's day in a paragraph.
9. **Press from a general publication:** Goddard (Cosmopolitan) and Gary Williams (NYT, BBC). Ours: The Wall Street Journal (26 Jan 2023).

**FAQ questions the ranking pages answer** (nearest we have to "People also ask"): How much does a wedding photographer cost in London? (Gary Williams, Bridebook) / What makes your documentary photography different, or documentary vs traditional? (Gary Williams, Bridebook) / We hate having our photo taken, can you help? (Gary Williams) / How much coverage do we need? (Gary Williams) / Most popular London town halls? (Gary Williams) / How far ahead should we book? (Bridebook) / Best places for wedding photos in London? (Bridebook) / Do we need a permit for photos in London parks? (Bridebook) / How many photos, and when? (Bridebook).

**Note on Gary Williams' H1:** it is the Maddie pattern done well (keyword + one plain reason: "for people who don't like to pose"). The copywriter must not echo it (Maddie: no paraphrasing competitors).

---

## 6. Meta title and description

Current title: `London Elopement & Wedding Photographer | Hadi Photography` (58 characters). Current description: "London wedding and elopement photographer with over 550 five-star reviews. Weddings, elopements, engagement and couples photography across London." **"Elopement" leaves the title at this step.** Google still shows the old "100 reviews" description (priorities, 5 Dec), so a Request indexing after ship matters more than usual.

Gate 1: we sit beyond position 10 on every primary, so these are relevance and consistency choices, not CTR plays; nothing about them can be measured at our volume. Google rewrites ~61% of titles and ~63% of descriptions [S, Zyppy / Ahrefs]. Final wording belongs to the copywriter under the protocol (decision 6 Dec); these are the SEO drafts.

| | Option A (pick) | Option B |
|---|---|---|
| Title | `London Wedding Photographer, Documentary in Style \| Hadi` (56) | `Documentary London Wedding Photographer \| Hadi Photography` (58) |
| Description | `Documentary wedding photographer in London. Twenty years as a photojournalist, over 550 five-star reviews, weddings across London, the UK and abroad.` (149) | `London weddings photographed as they happen, with help all day and no staged poses. Wedding collections from £1,400. Over 550 five-star reviews.` (144; price needs Hadi, input 8) |

Why A: keyword first and brand last as asked; it mirrors the elopement page's approved pattern ("London Elopement Photographer, Documentary in Style | Hadi"), so the three pages read as one family with one keyword each; "documentary" is the UK style word (Bridebook 2026; autocomplete). B reads more naturally and matches the H1 exactly, but starts with the style word; keep it if Hadi prefers the H1 and title identical. Description A uses only sourced facts (footer_14, 5 Dec decision); B carries Hadi's 6 Dec definition and a price, stronger if he confirms the wedding price, and must be checked against the banned list ("no staged poses" is a description of the style, not a negative clause in a contract).

---

## 7. Outline, mapped to the live homepage blocks

Block ids from `python3 tools/els.py projects/photography/27-11-26/rebuild/index.html` (current word counts in brackets). The page keeps its section order and photographs unless a block is marked new. Lengths below are **layout fit**, so each block still fits its Showit-coordinate box; they are not ranking targets (word counts are on the playbook ban list). Where a block must change length a lot, it converts to flow layout, one section at a time (27 Nov rule). **Never re-render with render.py** (behind the live files); edit in place, then re-run `schema_fix.py`, `alt_fix.py`, `preferred_image.py`.

Every block today is written for elopements, and most carry banned words (cinematic, intimate, meaningful, intentional, stress-free, timeless, magic, dream, love story, "the next step is a conversation"). The copywriter replaces them; this outline says what each block must do.

Sources the copywriter may draw on, all as **candidates, not locks**: the June homepage locks were written for a redesign that never shipped, and the live page is the exact copy of the Showit site. Hadi decides whether each survives (input 10).
- June Hero (decision 2026-06-05): "Your love has a city. / Let it live in the photographs the way it lives in you." Subhead: "London weddings and elopements, photographed so the city stands as a witness to the relationship, not a backdrop for it."
- June Block 2 draft (12 June, never locked): "Five years from now, you will open the gallery on a phone."
- Father-of-the-bride story (decision 2026-06-12), earmarked for About: Hadi asked the father, "Are you ready to see your beautiful daughter, single for the last time?" Rule: shown, not taught; "prompts" stays off the page.
- Hadi's 6 Dec definition of documentary (elopement brief, binding on every page).
- GBP lead line (5 Dec): "Your love, photographed in a documentary style." Footer_14 (live): "Weddings, elopements and couples in London, across the UK and abroad, photographed in a documentary style. Twenty years as a photojournalist, ten years in London, over 550 five-star reviews."

**No sentence may repeat the elopement page** (now live) or the future engagement page.

| # | Block (ids) | Purpose (Maddie block) | Phrase it carries | Candidate material | Hadi input | Fit | Links out (anchor → target) |
|---|---|---|---|---|---|---|---|
| H1 | `london-elopement-photographer-hadi-photography_7` (h1, 5w) | Main keyword in the H1 | **"Documentary London Wedding Photographer"** (keyword + the style word; matches title option B, close to A) | | none | 4 to 6 words, two lines on a phone | |
| 1 | `_8` (12w tagline), `_9` (33w), `_10` (h3 "Based in London, Available Worldwide") | Above-the-fold: UVP line (the plain reason to choose him) + who it is for + CTA (Maddie required block) | `_8`: the reason line. `_9`: "weddings in London, across the UK and abroad", audience named plainly (allowed list: "modern couples", "professional couples", "couples travelling in from abroad") | June Hero line; GBP line; footer_14 facts | 10 (does the June Hero survive?) | `_8` 8 to 14w; `_9` 25 to 35w; `_10` keep | CTA "check your date" style → `/contact` (no call offered) |
| 2 | `brand-bio_3` (h2, 11w), `brand-bio_4` (34w), `brand-bio_5` (link label) | **Style block**: what documentary means with Hadi, carrying the cluster words once each in real sentences | H2: "documentary wedding photography in London". Body: documentary (stated), candid (as the couples' word), natural or unposed, fun (only if true and sourced: review "so much fun on our shoot day"), creative (only via review "his creativity" or Hadi's words) | Hadi 6 Dec definition, shown through a moment, not explained | 2 (the day) | H2 6 to 10w; body 40 to 70w (block may need flow layout) | `brand-bio_5` label "Wedding collections and prices" → `/london-elopement-packages` (once it has a wedding section, Rec 4) |
| 3 | `traditional-wedding-problems-0_3..7` (h2 5w, 7w, 53w, 11w, 103w) | Emotional hook (Maddie): the couple's vision of their wedding day, personal-letter register | H2 phrase "your wedding day in London" | June Block 2 "Five years from now..." as raw material | 1 (what couples say) | similar to now, ~150 to 180w | |
| 4 | `highlights-gallery_1`, `_4` (4w, 16w) | Gallery intro | "London wedding photographs" | | | same | → `/gallery` "wedding photography gallery" |
| 5 | `4-bold-statement_2/5/8/11` (h3 numbers) | Proof strip | 550+ five-star reviews; twenty years as a photojournalist; ten years in London; weddings photographed (number) | footer_14 | **9: resolve "over 15 years" (about_4) vs "Twenty years" (footer_14); years or number of weddings** | 4 short labels | |
| 6 | `about_2..8` (h2 9w "The original story of becoming an Elopement wedding photographer!", 48w, 56w) | About block (Maddie required): guide with empathy and authority; differentiators | H2 carries "wedding photographer"; body carries **photojournalist as a fact** (not as a style label: Copy Playbook calls "photojournalistic" jargon) | Live about_4 origin story (grief and chaos to "people at the start of something"); father-of-the-bride story (short version) | 7 (story permission and placement), 9 | similar length | → `/about` "about Hadi" |
| 7 | `solution-step-0_view-1_*` (h2 "Elopement Wedding Gallery", h3 "About Hadi", 17w, 114w, "I'm Hadi,", "Your London Elopement wedding photographer!") | **What a wedding day with Hadi looks like**: arrival, getting ready, ceremony, **family group photos**, portraits, the evening. The gap nobody covers | H2 "Your London wedding photographer" (replaces "Your London Elopement wedding photographer!") | Hadi 6 Dec definition; second photographer for 20+ guests (canonical, £350) | **2 (the day, group photos)** | 114w block, ~110 to 150w | |
| 8 | `brands_7` ("as seen in") + logo strip | Press | The Wall Street Journal (26 Jan 2023, Hadi named); photojournalism credits (Guardian, United Press, Getty) only if logos are licensed | `24-08-26/press-assets.md` | 11 (confirm WSJ line) | label only | Never the Airbnb "TIME, WSJ, Forbes" badge |
| 9 | `why-elope_0..7` (h2 14w, four value words: Intimate/meaningful/intentional/stress-free, 56w, h2 23w) | **Elopement block**, short | "London elopement photographer" once, in a sentence | The four value words are all banned; replace with three plain facts (e.g. from 2 hours, from £1,400, couples travelling in from abroad: all sourced on the elopement page) | none | ~50 to 70w; the four h3 labels can become three facts | **"London elopement photographer" → `/elopement-photography-london`** |
| 10 | `so-what-does-it-mean-to-elope_0/1` (h2 7w, 50w) | **Couples / engagement block** (kept; section 3) | "couple photoshoot in London", "pre-wedding photoshoot", "engagement photographer" once each; "from £680" | WSJ article is itself about a couples shoot ("A Hilariously Awkward Way to See London") | none for now; the engagement brief collects the rest | ~60 to 90w | **"London engagement photographer" → `/london-engagement-photographer`**; "pre-wedding photoshoot in London" → `/blog/pre-wedding-photoshoot-london/` |
| 11 | `our-mission-sticky_0/1/2` (h2 "Eloping in London Where Romance Meets History", h3 18w, 133w) | **London venues block**: the weddings he has photographed, named; what he knows about light, crowds, timing at each (his words only) | H2 phrase "London wedding venues"; venue names as plain text | **Sourced:** Old Marylebone Town Hall (wedding guide: "intimate micro-weddings at Old Marylebone Town Hall"; a real wedding there, venue page planned; homepage preferred image set first); Old Royal Naval College, Greenwich (Josh and Catherine, already on the elopement page: mention, do not retell); City of London churches and Shad Thames (wedding guide); a historic house in Bexleyheath (Steva and Percy, Oct 2026; venue name not on file). **Not sourced as photographed:** Chelsea Old Town Hall (Aug note only says it "won't link"), Islington Town Hall (Nicole and Ioannis booked for 17 June 2027, not yet photographed), Hackney Town Hall (no source). Asylum Chapel, Leighton House, Queen's House appear on the micro-wedding blog as recommendations, not as weddings shot | **3, 4** | 133w block, similar | Old Marylebone wedding → its venue page when built ("Old Marylebone Town Hall wedding"); best-places guide "best places to elope in London" only if the block mentions elopements |
| 12 | `review_0/1` (single large review: "The cinematic look in his editing...") | Testimonial batch 1 | A wedding review that shows the documentary experience | Replace: "cinematic" contradicts the positioning even though verbatim quotes are exempt | 6 | one quote + name | |
| 13 | `images-hide-top-image-to-edit_2/5/8` (tiles "Intimate Weddings", "Elopement Packages", "About Hadi") | Three-way service signpost | Tiles: "Weddings", "Elopements", "Couples and engagement" | | none | 1 to 3w each | "Weddings" → `/london-elopement-packages` (wedding section) or stay on page; "Elopements" → `/elopement-photography-london`; "Couples and engagement" → `/london-engagement-photographer`. Today "Intimate Weddings" links to the elopement page: fix |
| 14 | `offerings_0..5` (h2 "Let's turn your love into art!", h3 28w, CTA labels) | **Offer / pricing intro** (Maddie required): what every wedding collection includes, a "from" price, CTA to pricing | "wedding photography packages london" served by "wedding collections" + price; never "packages" in copy | Canonical inclusions only (presence-method-packages.md; pricing page service-1_3: printing rights, online gallery; proofs in 2 to 3 days, final within two weeks of selection, decision 23 Aug) | **8 (wedding price, pricing page)** | h2 4 to 8w; h3 25 to 40w | → `/london-elopement-packages` "wedding collections and prices" |
| 15 | `how-we-can-help_3..11` (h2 10w, three items 34w/31w/55w; "Free Resources" uses a banned word) | How he helps before the day | "planning your London wedding" | 25 Aug flow: questionnaire after booking, session designed from answers; vendor recommendations (pricing page) | 2 | similar | |
| 16 | `the-process-step-1/2/3` (h2 "How it works!", steps 49w/48w/46w) | How it works (Maddie): 3 steps | Step 1 today says "It all begins with a conversation" and offers a call: **breaks the 21 Sept rule.** Steps become: check your date → hold it with the agreement and deposit → questionnaire and planning, then the day | decisions 21 Sept, 25 Aug, 19 Aug | none | similar | CTA → `/contact` |
| 17 | `elopement-wedding-reviews_*` (h2 "What Our Couple Say About Us!", four slides; name labels repeat across slides) | Testimonial batch 2 | H2 can carry "over 550 five-star reviews" | Keep "Our experience with Hadi was exceptional and our photos are ICONIC" (a wedding day review) if Hadi confirms the couple; check the slide-name mapping (each slide shows all four names) | 6 | 3 to 4 reviews | |
| 18 | `portfolio_2/3` (h2 "Explore our ELOPEMENT WEDDINGS work", 29w) | Portfolio CTA | "London wedding photography" | | | same | → `/gallery` |
| 19 | `featured-projects-1_*` (three resource cards) | Resources (Maddie optional) | Card 1 "Eloping in london/intimate wedding experience" (links to the elopement page) becomes the wedding guide | | none | card titles only | "How to choose a wedding photographer in London" → wedding guide; "25 London photoshoot locations" → `/blog/best-engagement-photo-locations-london/` (keep); proposal guide (keep) |
| 20 | `more-to-explore_*` (London Engagement Photographer; Surprise Proposal Photographer) | Other services | keep exact anchors | | none | keep | engagement page; `/surprise-proposal-photographer-london`. Add portrait if a tile slot exists: "portrait photographer in London" → `/portrait-photographer-london` |
| 21 | **New: FAQ block** (flow layout, before the final CTA) | FAQ (Maddie optional; the gap nobody covers) | real questions with the keyword where natural | see list below | 2, 3, 8, 12 | 6 to 9 questions, 2 to 4 sentences each | answers link to pricing, elopement, engagement, guides |
| 22 | `newsletter-opt-in-2_3..6` ("Your LOVE as TIMELESS ART!", "let's make magic", 34w, h2 "Turning YOUR LOVE into TIMELESS ART.") | Final CTA | "London wedding" once | Banned: timeless, magic, art | none | similar | → `/contact` "check your date" (no call before booking) |
| Footer | footer_12, footer_13, footer_14 | | footer_13 already → elopement (6 Dec). No change | | | | |

**FAQ (choose 6 to 9).** From the ranking pages plus what only Hadi can answer:
1. How much does a wedding photographer cost in London? (Gary Williams, Bridebook; answer with his "from" price and what changes it) **input 8**
2. What does documentary wedding photography mean with you? (Gary Williams, Bridebook; Hadi's 6 Dec words) 
3. Will you still take the family group photos? (only Gary Williams answers; the documentary worry) **input 2**
4. How many hours do we need? (Gary Williams; sourced: pricing page "between 2 and 10 hours; half-day 4 to 6 hours...; full-day 10+") 
5. How many photographs do we get, and when? (Bridebook; proofs 2 to 3 days, final within two weeks of your selection; counts per collection) **input 8**
6. We live abroad and are marrying in London. Can you help? (nobody covers; reviews pattern 2)
7. Which London venues have you photographed? (Gary Williams' town-hall question, answered from Hadi's real list) **input 3**
8. Do you also film? (Hadi's 21 Sept and 6 Dec words: trusted videomakers alongside him; reels and highlights as an add-on)
9. How far ahead should we book? (Bridebook) **Hadi**
Optional 10: Can we have a pre-wedding shoot too? (link "London engagement photographer"; Glow and Odyssey include one, canonical)

**Internal links into the homepage (ship with it):** elopement page, wedding guide, about page and pricing page each get one in-body link to `/` with "London wedding photographer", "documentary wedding photographer in London" or "documentary wedding photography" (vary the wording; no ratios prescribed). Menu label fix on 26 pages (section 3).

**Schema:** the homepage's structured data was unified 5 Dec. After the text changes, re-run `27-11-26/tools/schema_fix.py` and check the business description no longer leads with elopement.

---

## 8. Measurement plan and sequencing

**Baseline (UK, 4 Sep to 2 Dec 2026, recorded today):** homepage 15,486 impressions, 28 clicks; wedding group 6,132 / 8; couples group 3,299 / 9; elopement group 757 / 0; style cluster 335 impressions across 39 queries, 1 click; head variants as in section 1.

**Ship condition (all three):**
1. **Engagement page live and indexed for at least 14 days** (decision 5 Dec sequence; priorities 6 Dec). Check: Hadi's URL Inspection shows "Submitted and indexed" with Google canonical = the engagement URL.
2. **Elopement handover has started:** `.venv/bin/python tools/seo_data.py cannibal --match "^elopement photographer london$|^london elopement photographer$" --days 14 --country all` shows the elopement page with **at least 20 impressions** across the two queries in the 14-day window (baseline 0 UK, 0 all countries in 90 days). "Shows" here means started, not completed: I expect the homepage to keep most of those impressions until its own title and H1 stop saying elopement (section 3), so requiring a full takeover first could block the step that completes it.
3. **No earlier than 20 Dec 2026** (14 days after the elopement ship). If condition 2 has not appeared by **3 Jan 2027**, ship anyway once condition 1 is met: the homepage's elopement title is then the most likely blocker (inference), and waiting longer protects nothing (0 elopement clicks to lose).

**After ship (same day):** IndexNow (`tools/indexnow.py`), Hadi presses Request indexing on `/`, curl check that the new title and H1 are served, structured data re-run, every old URL Google has shown still resolves in one hop (quality log 5 Dec rule).

**Leading indicators (move in 2 to 8 weeks):**
- Elopement queries: homepage share on the two primaries falls below 25%, elopement page leads (`cannibal` as above, weekly).
- Couples queries: engagement page share rising on "couple photoshoot london", "london couple photoshoot", "engagement photographer london", "pre wedding photography london" (`cannibal --match "^(couple photoshoot london|london couple photoshoot|engagement photographer london|london engagement photographer|pre wedding photography london|pre wedding photoshoot london)$" --days 28 --country gbr`).
- Wedding queries: impressions on the wedding group flat or up; reduced month-to-month swing on the five head variants (`trend --query "london wedding photographer" --months 6 --country gbr`, and the same for "wedding photography london", "wedding photography in london"). Reduced volatility comes before clicks (playbook section 3).
- Style cluster: impressions and number of style queries (`queries --match "(documentary|candid|creative|alternative|fun |natural|unposed|photojournalis).*(wedding|photograph)" --days 28 --country gbr`); baseline 335 impressions, 39 queries. Positions not read until a row clears 10 a week.

**Clicks-at-risk watch:** couples clicks counted across homepage **and** engagement page together (the intent's clicks, whichever page earns them). Baseline about 3 UK clicks a month (9 in 90 days). At that rate one zero month is ordinary (about a 5% chance even with nothing wrong, Poisson, inference). **Review trigger:** zero couples clicks across both pages for 8 consecutive weeks **and** the engagement page not gaining impressions on those phrases. Response: strengthen the couples block and its links; not a revert.

**Lagging indicators (a quarter or more):** UK clicks on wedding queries; enquiries mentioning weddings (Hadi's Dubsado count, direction only); GA4 organic landings on `/` (34 sessions in the last 28 days; direction only).

**Judge date:** ship date + 90 days (if shipped 11 Jan 2027, judge 11 Apr 2027). Strategy judged at 6 to 12 months. Pre-stated "working" at 90 days: elopement handover complete (homepage below 25% share); couples clicks across both pages not lower than about 9 a quarter UK; wedding-group impressions flat or up on the equal period before ship; at least one of "wedding photography in london", "wedding photography packages london" or "documentary wedding photographer london" clears the sample floor at a better position than baseline. Anything short of that and not worse: "inconclusive", keep going. Two of four worse: review.

**Rollback rule:** roll back immediately only for technical failure (noindex, wrong canonical, page not indexed, title not served, broken links or redirects). Do not roll back copy or structure on ranking data before the judge date; flip-flopping costs more than it saves [G: Mueller via SER 14 Jul 2023]. Keep a copy of the current `index.html` in git before ship.

**Season (inference, labelled):** newly engaged couples search over Christmas and January. Shipping in the 20 Dec to mid-Jan window means the flux lands in a busy period. Last year's months cannot be compared (anomaly window), so I cannot size it. That is a reason to ship early in the window once the conditions are met, not to wait.

---

## 9. Recommendations

```
RECOMMENDATION: Refocus the homepage on "London wedding photographer" in a documentary style: title, H1 and H2s lose "elopement"; one short elopement block and one short couples block remain, each linking to its page with the exact phrase.
EVIDENCE: Homepage holds 100% of UK impressions on the wedding head terms (london wedding photographer 600 imp, 4 clicks, average topmost position 51.2; wedding photographer london 604, 0, 45.5; wedding photography london 718, 0, 29.0; UK, 4 Sep to 2 Dec 2026) while its title, H1 and nine headings are about elopements. Elopement group 757 imp, 0 clicks in the same window. Decision 5 Dec 2026. [G] Mueller: one strong page per intent; "pages aren't duplicates just because they appear in the same results" (SEJ, Sep 2025).
EXPECTED EFFECT: Conservative: no click change in 90 days, elopement handover completes. Expected: wedding-group impressions up and head-term volatility down; one or two wedding long-tail queries clear the sample floor. Aggressive: "wedding photography in london" or "wedding photography packages london" into the top 10 with a handful of clicks. Judged 90 days after ship.
EFFORT: Hadi 1 to 2 hours of Step 1 input (section 10); copywriter deck and preview; Jodie 2 to 3 hours to apply and ship.
CONFIDENCE: Medium for the handover and relevance (Google docs, our own 16-month combined-page result); low for head-term movement (authority, not copy, is the constraint).
RISK AND REVERSIBILITY: Two-way door for copy, but do not flip it back within weeks. Risk: couples clicks (9 of 28 UK in 90 days) dip before the engagement page catches them; mitigated by sequence and the kept block.
MEASURE: page-groups --page / --days 28 --country gbr; cannibal on elopement and couples phrases weekly; trend on the head variants monthly.
JUDGE ON: ship date + 90 days.
```

```
RECOMMENDATION: Ship the homepage only after the engagement page has been live and indexed 14 days and the elopement page shows at least 20 impressions on its two primaries in a 14-day window; not before 20 Dec 2026; if the elopement signal has not appeared by 3 Jan 2027, ship on the engagement condition alone.
EVIDENCE: Couples phrases are the homepage's best positions (london couple photoshoot 8.6 on 185 imp; couple photoshoot london 10.0 on 195; pre wedding photography london 12.0 on 179; engagement photographer london 16.4 on 288; UK 90 days) and the engagement page earns 0 UK clicks on 2,958 impressions today. [G] Site-move doc: "change only one thing at a time"; canon section 4 sequencing.
EXPECTED EFFECT: Conservative: couples clicks hold near 9 a quarter across both pages. Expected: the engagement page takes the larger share within 4 to 8 weeks of its own ship. Aggressive: couples clicks rise as a dedicated page ranks better than the homepage did.
EFFORT: none beyond the weekly tool command (5 minutes, Jodie).
CONFIDENCE: Medium: Google's guidance on sequencing; the size of the couples risk is measured; the handover speed is not.
RISK AND REVERSIBILITY: Two-way. Risk of waiting too long is small (0 elopement clicks to protect); the 3 Jan backstop limits it.
MEASURE: cannibal --match "^elopement photographer london$|^london elopement photographer$" --days 14 --country all; URL Inspection on the engagement page.
JUDGE ON: 3 Jan 2027 (go / no-go for the homepage).
```

```
RECOMMENDATION: Give the homepage its first wedding-anchor internal links and stop the sitewide menu sending "wedding photography" to the elopement page: menu label to "London elopement photography" on 26 pages; one in-body link to / from the elopement page, wedding guide, about page and pricing page; retitle the wedding guide to lead with "How to choose a wedding photographer in London" (URL kept); fix the 404 page's elopement anchor.
EVIDENCE: Site scan today: 281 links to / across 28 pages, all labelled Home, HOME, Hadi photography, a stray letter or blank; 0 with a wedding phrase. "ELOPEMENT / wedding photography" → /elopement-photography-london on 26 pages. Wedding guide title starts "London Wedding Photographer:", 0 impressions in 90 days (all countries). [G] Links doc: anchors "descriptive, reasonably concise, and relevant"; [G] Mueller 2022: update internal links rather than rely on redirects.
EXPECTED EFFECT: Conservative: no measurable change (internal links are a small signal on a small site). Expected: cleaner separation, elopement page stops drawing any "wedding photography" impressions. Aggressive: contributes to head-term stabilisation.
EFFORT: 1 hour, Jodie (menu edit is a sitewide find-and-replace in rebuild files, then deploy).
CONFIDENCE: Medium: Google's own guidance; effect size unknown.
RISK AND REVERSIBILITY: Two-way, low risk. Do not change the wedding guide's URL.
MEASURE: cannibal --match "wedding photograph" --days 28 --country gbr (elopement page and wedding guide should show near zero).
JUDGE ON: with the homepage, ship + 90 days.
```

```
RECOMMENDATION: Decide where wedding prices live: add a wedding collections section to the pricing page (and its title, now "London Elopement Packages") or state a wedding "from" price on the homepage, so "wedding photography packages london" and the FAQ's cost question have a true answer.
EVIDENCE: "wedding photography packages london": homepage 152 UK imp at 10.3, 0 clicks (90 days); 1,180 UK impressions and 0 clicks over 16 months at monthly positions 3.0 to 5.3 (an image-slot shape, inference). The pricing page is elopement-only. Competitors: 1 of 5 photographer pages shows prices (Gary Williams, full day from £1,850); Bridebook's FAQ answers "how much... in London" (£700 to £3,000+). Hadi's 24 Aug rule: "wedding collections begin at £1,400" for budget-signal inquiries.
EXPECTED EFFECT: Conservative: no ranking change; fewer price-shopping enquiries. Expected: the homepage's price line plus a matching pricing section gives the packages query a relevant page. Aggressive: the packages query converts its image-slot impressions to a blue-link result with clicks.
EFFORT: Hadi 15 minutes (decision and figures); copywriter and Jodie 1 to 2 hours if the pricing page gets a section.
CONFIDENCE: Low to medium: relevance logic and a competitor gap, no test.
RISK AND REVERSIBILITY: Price disclosure is a business decision (one-way-ish once couples quote it back). SEO risk low.
MEASURE: cannibal --match "wedding photography packages" --days 28 --country gbr; enquiries mentioning price (Hadi).
JUDGE ON: ship + 90 days.
```

```
RECOMMENDATION: Before drafting, Hadi runs two UK phone searches ("london wedding photographer", "documentary wedding photographer london") and sends screenshots; if a map pack shows, GBP work for weddings (primary category "Wedding photographer", review recency via delivery emails, photos from real weddings) is scheduled alongside the homepage, and the Old Marylebone Town Hall wedding becomes the first venue page, linked from the homepage venues block.
EVIDENCE: Playbook gate 6; map pack ~42 to 44% of local clicks [S, BrightLocal]; Search Console does not record pack impressions (rule 14). Last new Google review May 2026 (priorities). Venue pages are the most-cited photographer play [P, Fuel Your Photos 2025]; "old marylebone town hall wedding photographer" and "chelsea old town hall wedding photographer" exist in UK autocomplete; we have 0 impressions on either.
EXPECTED EFFECT: Conservative: we learn what the results page actually is. Expected: the GBP and venue work produce more local visibility in 90 days than the homepage copy does. Aggressive: pack appearance for wedding searches near the venues.
EFFORT: Hadi 5 minutes (searches), 30 minutes (venue photos and story); venue page through the normal brief and copy route.
CONFIDENCE: High that the check is needed; medium on the effect.
RISK AND REVERSIBILITY: None for the check; two-way for the page.
MEASURE: Hadi's screenshots; GBP performance screenshot monthly; queries --match "marylebone" --days 28 --country gbr.
JUDGE ON: screenshots before the copy deck; venue page at its own ship + 90 days.
```

---

## 10. Hadi's inputs needed before drafting (Step 1)

1. **Your wedding couples, in their words.** Who books you for a full wedding (as against an elopement): London-based or travelling in, guest count, venue type. Paste three to five things they have written or said when enquiring (emails, WhatsApp), exactly as written.
2. **A wedding day with you.** When you arrive, getting ready, the ceremony, **how you do the family group photos** (a list? how long? who organises?), portraits, speeches, first dance, how late you stay, when the assistant or a second photographer comes in. What you tell couples on the day, in your words (the 6 Dec definition of documentary stands; anything to add for full weddings?).
3. **The venues.** Every London wedding venue you have photographed, roughly how many times, and one standout wedding at each (the 10-minute voice note). On file as photographed: Old Marylebone Town Hall, Old Royal Naval College (Greenwich), City of London churches, Shad Thames, a historic house in Bexleyheath (name?). **Please confirm or correct:** Chelsea Old Town Hall (photographed a wedding there?), Islington Town Hall (Nicole and Ioannis are booked for June 2027; any earlier wedding there?), Hackney Town Hall (no source on file).
4. **Crowds and timing, in your words, for any place we name** (light, time of day, how busy). The two guides already cover Southbank, St Dunstan, Hampstead Heath, Greenwich, Shad Thames; anything for the town halls and venues above.
5. **The one real wedding to feature.** My suggestion: the Old Marylebone Town Hall wedding you are uploading for the venue page (homepage gets two sentences and a link; the venue page gets the story). Couple's first names, OK to name them, one thing that happened that day. Alternative: Steva and Percy (Bexleyheath, Oct 2026), with their permission.
6. **Which reviews.** Wedding-day reviews by name (the 17-review catalogue is mostly couples and proposal sessions). Keep "Our experience with Hadi was exceptional and our photos are ICONIC" (who is it?); drop the "cinematic look" review? Review #3 (the editor) and #12 are already on the elopement page: avoid repeating.
7. **Father-of-the-bride story:** OK to use it publicly, with or without naming the couple, and where: a short version on the homepage, or keep it for the About page only?
8. **Wedding prices:** what the homepage says ("wedding collections begin at £1,400"? a full-day figure?), and whether the pricing page gets a wedding section. Photographs included per wedding collection.
9. **Facts:** photojournalism "over 15 years" (about block) or "twenty years" (footer, GBP): which is right? Number of weddings or years photographing weddings for the numbers strip.
10. **June homepage locks:** do the Hero line ("Your love has a city. / Let it live in the photographs the way it lives in you.") and the "Five years from now..." draft still stand for this page, or were they for the redesign only?
11. **WSJ:** confirm we can say "featured in The Wall Street Journal" (press-assets.md lists two details to check).
12. **Film:** for weddings, is it still trusted videomakers alongside you plus reels and highlights as an add-on?
13. **Style words, only if true:** do you photograph alternative (non-traditional) weddings, and would you call your work fun or creative? We use each word once, only where it is accurate.
14. **The two phone searches** (section 4, Recommendation 5).

---

Sources fetched today: Google Search Console data anomalies page (support.google.com/webmasters/answer/6211453); lyndseygoddard.com; emisweddings.com; carterhewson.com; garywilliams.photography/documentary-wedding-photographer/; chrisboland.com/london-wedding-photographer/; app.bridebook.com/uk/search/wedding-photographers/london. Failed: kristianleven.com (parked), jamiemelville.co.uk (no DNS), simondewey.com (refused), willwareham.com and squaremeal.co.uk (403).

## Hadi's answers (6 Dec), binding
- **Sequence (Hadi's decision):** homepage is prepared NOW and shipped when ready; the engagement page follows. Jodie restates the clicks-at-risk figure at ship time; the couples block stays on the homepage with the exact phrases linking to the engagement page.
- **Who books a wedding with Hadi, in his words:** "couples who want to do small weddings... I genuinely prefer to only work with couples who appreciate having calm and smooth days, couples who are willing to experience something different, couples who don't want to have a big wedding. My couples usually prefer to have a wedding on their day, on their own terms, to do things they love doing. They don't follow traditions, most of them. Their family members live abroad. They don't have a big family here, so they just want to have a memorable day for them to celebrate together, or maybe to celebrate their love with a small group of family and friends."
- **Venues photographed, allowed to name:** Old Marylebone Town Hall, Chelsea Old Town Hall, Islington Town Hall, Wembley Town Hall, Asylum Chapel. East London venues are NOT to be mentioned (Hadi no longer travels there); Hackney Town Hall is out.
- **The real wedding to feature:** the Old Marylebone Town Hall wedding Hadi is uploading for the venue page; the bride was from Iran (Hadi: "I guess"); he says he wrote about it in a blog post (copywriter to find it; if not found, the block is BLOCKED pending Hadi's story and names).
- **Reviews:** use the wedding reviews already on the homepage (Tannaz & Chris "Our experience with Hadi was exceptional and our photos are ICONIC"; the other review-carousel entries by name); drop "cinematic look" wording per the banned list unless kept as a verbatim quote (Hadi did not ask to keep it).
- **Credentials:** "20 years as a photojournalist, I think that's also good" AND, to question 9, photojournalism "over 15 years". CONTRADICTION, Hadi to settle: the locked brand foundation (1 June) and the GBP description say "twenty years of photojournalism"; the live About block says "over 15 years". Until settled: use the locked "twenty years" and flag it in facts needed.
- **WSJ:** "featured in The Wall Street Journal", confirmed.
- **Style words:** use alternative, fun and creative wedding photography on the homepage; Hadi photographs alternative weddings and couples. Each used once, in a real sentence.
- **Wedding prices:** "almost the same as the elopement price": wedding collections from £1,400 (pricing page); no full-day figure given; copywriter uses "from £1,400" and links to the pricing page.
- **June homepage locks** (Hero line, "Five years from now"): Hadi is happy to change them if the copywriter has a better alternative; they are candidates, not constraints.
- **Film:** a trusted videographer for the day, available as an add-on.
- **Map pack, from Hadi's UK phone searches (screenshots 6 Dec):** "london wedding photographer": map pack of three (The Snapper, Emma-Jane, Kristian Leven, all 5.0 with 148 to 232 reviews, "15+ years in business"), an AI Overview, and organic results where several photographers show a 5-photo image strip (Charlene Webb, Stephen Walker, Kirsty Mackenzie, Ami Robertson); Nick Ray's snippet: "former Times photojournalist. Natural, unposed photography, 500+ weddings. Full-day coverage from £2250". "documentary wedding photographer london": organic results (Beatrici, Ami Robertson, Modern Vintage Weddings, Helen Abraham) then a map pack whose entries show "Provides: Documentary Wedding Photography" (a GBP services attribute). Hadi does not appear in either pack. Implications: (1) GBP services must include "Documentary wedding photography" by that name (ties to the 5 Dec services list); (2) the image strip rewards pages with many large photographs; (3) competitors' snippets all use documentary / natural / unposed / relaxed / editorial; Hadi's reason to choose must be sharper than the style word alone (small weddings and couples from abroad; twenty years of photojournalism; WSJ; 550+ reviews).
- **Still open:** the wedding day start to finish (group photos, timing, assistant) in Hadi's words; the father-of-the-bride story permission; crowds and timing at the town halls; the photojournalism number (15 or 20).
- **Settled (Hadi, 6 Dec, later):** twenty years of photojournalism (not fifteen). Photo captions: vkzkvm is the Pergola garden (Hampstead Heath); 0lid54 is in front of St Paul's Cathedral; alts corrected sitewide.
- **Wedding couples, Hadi's fuller words (6 Dec):** "My wedding couples can be different. Could be really anyone, but mostly those who really appreciate artistry and quality photography, those who appreciate experience over tradition, and those who want to have a relaxed day for the two of them. They want to have full control of what happens. They want to be able to design their wedding days, a day as they desire. They are mostly modern, professional couples who are busy. It's not about spending money. It's more about having a unique day for them rather than for other people." ("unique" is a crutch word; keep the meaning.)
- **Wedding day on the homepage (Hadi, 6 Dec):** small weddings do not follow the big-wedding pattern (speeches, first dance, late nights); not important to describe on the homepage. The "wedding day with you" block is therefore short or dropped; no group-photo detail needed.
- **FOUND (6 Dec, later): the Old Marylebone wedding is Tannaz & Chris** (the draft spells it "Tannas"). Source: projects/photography/seo-recovery/drafts/best-places-to-elope-in-london-DRAFT.md L14 and L22, the April draft of the best-places post, whose opening was cut before publishing: "The confetti was still in the air when Tannas looked at Chris, then across at her family who had flown from Iran to be there, and laughed... Tannas had found me on Google. She had not known I was Iranian when she first reached out... On the day, it was not just two people getting married. It was two worlds meeting. Iranian and British, two families..." The draft's Marylebone section covered the Old Marylebone Town Hall ceremony and Regent's Park / Queen Mary's Rose Garden portraits. Their review ("His energy on our wedding day was instrumental in ensuring ourselves and our guests had a wonderful day", Tannaz & Chris) is already on the site. Hadi to confirm: names as "Tannaz and Chris", the Iranian/British two-families angle is fine to use, and the venue was Old Marylebone Town Hall.
- **Press strip (Hadi, 6 Dec, later):** keep every logo (TIME, Business Insider, Getty Images and the rest); Hadi: "I've been featured in all of them." The copywriter's preview-only trim is reverted; "as seen in" stays.
- **Layout (Hadi, 6 Dec, later):** text overlapping on the preview from the "Just the two of you?" section onwards on his screen; Jodie diagnosing at other widths before the revision.
- **Confirmed (Hadi, 6 Dec, later):** Tannaz and Chris, their wedding at Old Marylebone Town Hall, the Iranian-and-British two-families line: all confirmed. Surprise proposals: "almost 8 years now" (stats strip shows 7+). Hadi asked for a pre-ship SEO check of the homepage ("keyword density, keyword grouping"): density is not a ranking factor (playbook ban list); the check covers phrase placement, cluster coverage, stuffing, links, meta, schema, alts and cannibalisation against the elopement page.
- **SHIPPED 6 Dec 2026, late evening** (Hadi: "please go ahead"). Cloudflare version 9c98f48e. Shipped together: homepage text, title and description, 7+ stat, structured data cleaned (FAQPage dropped, WebPage aligned, potentialAction dropped), press and empty alts, menu label on 26 pages, the four in-body links to the homepage, the card label, the wedding guide retitled. Baseline (UK, 5 Sep to 3 Dec 2026, from the audit): homepage held 100% of UK impressions on "london wedding photographer" (605) and "wedding photographer london" (608); 28 UK clicks on the homepage in 90 days, 9 of them from couples/engagement/pre-wedding searches. Watch weekly: page-groups --page / (UK, 28 days) for the couples clicks; cannibal on the two wedding primaries and on the couples phrases; the wedding guide and elopement page should draw none of the wedding head terms. Judge 6 March 2027. Roll back only for technical failure.
