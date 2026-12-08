# Page brief: engagement page rebuild (`/london-engagement-photographer`)

**GREEN-LIGHT: pending.** Step 1 answers received from Hadi on 8 Dec 2026 (section 9b, verbatim). Recommendation A approved (Q9). Still awaiting his word: the outline and heading table (section 7), the title pick (section 6), and the four small confirmations listed at the end of 9b.

SEO Expert, Workflow B. Written Tuesday 8 Dec 2026 (late), for Hadi's review on Wednesday 9 Dec. Internal brief, not customer-facing copy: no sentence here is meant for the page. Headings are phrase assignments; the Copywriter writes every word under the Customer-Facing Copy Protocol, after Hadi's Step 1 input (section 9) and his green-light on this outline. Nothing in `27-11-26/rebuild/` was changed and nothing was deployed.

**Data notes (read before any number below).**
- Every number from `.venv/bin/python tools/seo_data.py`, country UK (`gbr`), web search. Three windows: **16m** = 3 Aug 2025 to 5 Dec 2026; **90d** = 9 Sep to 7 Dec 2026 (`--fresh`); **28d** = 10 Nov to 7 Dec 2026 (`--fresh`). The last 1 to 2 days of the fresh windows are Google's preliminary rows.
- 16m crosses Google's 13 May 2025 to 27 Apr 2026 mis-logging of impressions, CTR and position (clicks unaffected) and the mid-Sept 2025 `num=100` change: 16m figures are context and demand evidence only, never a ranking. 90d and 28d cross the 9 to 11 Nov 2026 AI-impressions under-logging and the 5 Dec 2026 branded-filter change (Search Console's own filter only; this tool's regex filters are unaffected). Anomalies page checked 8 Dec: the 5 Dec entry is the newest.
- Position = average topmost position per impression; image packs and AI Overview citations count as position 1. A position is printed only at 10 impressions a week or more (129 in 90d, 40 in 28d, never at 16m in practice); below that the row says "low sample".
- Query totals come from `queries` (one count per search). Page splits come from `cannibal`, which sums page rows: when one search showed two of our pages, it counts twice, so page splits add up to more than the query total. Shares in this brief are shares of those page rows.
- All windows end before anything on this page changes. These are the baseline.
- Scale: the whole couples, engagement and pre-wedding cluster (144 queries) produced **9 UK clicks in 90 days and 1 in the last 28**. Direction only.

---

## 1. Decision recap and the page's one intent

- **Decision (5 Dec 2026, decisions.md):** three pages, one intent each. The homepage is the documentary London wedding photographer page (live 6 Dec); `/elopement-photography-london` owns London elopement photographer (live 6 Dec); **`/london-engagement-photographer` owns "London engagement photographer" and the couples and pre-wedding searches.** Each links to the others with the exact phrase. Sequence: elopement, then the homepage (Hadi moved it ahead, 6 Dec), then this page. Hadi approved this rebuild on 8 Dec ("ok, let's do it").
- **The one intent:** a couple choosing a photographer for a couples session in London: newly engaged, about to marry (pre-wedding), visiting London together, or marking an anniversary. One product, one price (section 10).
- **The page must NOT target:**
  - wedding phrases (the homepage owns them; one link to it from the FAQ, see L9);
  - elopement phrases (the elopement page owns them; the current "Elopement Photoshoot Packages / Prices" link and the old "London elopement wedding" wording go);
  - proposal phrases beyond one link out with "surprise proposal photographer" (C3 in the 8 Dec audit; the current "London proposal packages" line goes);
  - portrait or fashion phrases;
  - the informational versions its own blog posts hold: "best engagement photo locations" (locations post), "what to wear / couples photography guide" (couples guide), "why do a pre-wedding shoot" (pre-wedding post). The page links to each instead of repeating them.
- **Old copy:** every text element on the page is replaced. The block of text it shared with the old elopement page is gone from the elopement page since 6 Dec, but it remains here, full of retired words ("Cinematic Moody Style", "Timeless Art", "nervous", "shy", "authentic", "capture"). Nothing old survives except the facts that Hadi confirms (section 10).

---

## 2. Keyword table

UK only. Format: impressions / clicks, then position where the sample allows. "Pages today" is the 90d page split (HOME = `/`, ENG = this page, LOC = engagement-locations post including its old root URL, PRE = pre-wedding post, CG = couples guide, PROP = proposal page).

### Primary (one intent, both word orders)

| Phrase | 16m | 90d | 28d | Pages today (90d) | Role on the page |
|---|---|---|---|---|---|
| london engagement photographer | 1,259 / 3 | 198 / 0, position 43.2 | 61 / 0, position 69.5 | HOME 138 (38.0), LOC 93, ENG 56 | H1, title, first 100 words |
| engagement photographer london | 1,318 / 7 | 358 / 3, position 21.1 | 19 / 0, low sample | HOME 283 (16.5), LOC 115, ENG 29 | same intent; body once |

Caveat on "engagement photographer london": its 90d total is inflated by one month. Monthly UK: 45 in Sept, **304 in Oct**, 22 in Nov. An impression spike with no clicks is a SERP-feature event until shown otherwise (rule 13); the 28d figure (19) is the truer current level. The intended owner holds only **11%** of the pair's page impressions in 90d and **20%** in 28d; the homepage holds 58% and 48%, the locations post 29% and 30%.

### Secondary: couples (jointly larger than the engagement phrases)

| Phrase | 16m | 90d | 28d | Pages today (90d) | Role |
|---|---|---|---|---|---|
| couple photoshoot london | 728 / 16 | 256 / 2, 22.5 | 89 / 0, 37.6 | HOME 190 (10.9), ENG 104, CG 49 | hero H2; title option A |
| london couple photoshoot | 637 / 8 | 217 / 1, 20.4 | 99 / 1, 33.2 | HOME 183 (10.1), ENG 79, CG 29 | same intent (word order) |
| couples photographer london | 585 / 2 | 154 / 0, 26.0 | 72 / 0, 48.8 | HOME 118, ENG 77 | block 4 H2 |
| london couples photographer | 394 / 0 | 138 / 0, 26.1 | 64 / 0, 47.0 | HOME 109, ENG 71 | same intent |
| couple photography london | 641 / 3 | 129 / 0, 24.9 | 54 / 0, 48.4 | HOME 95, ENG 58, CG 33 | body |
| couples photo shoots in london / couples photo shoots london | 329 / 0 and 299 / 0 | 143, 35.1 and 137, 33.7 | 63, 53.2 and 65, 54.9 | HOME and ENG about half each | body |
| photoshoot for couples london | 255 / 0 | 104 / 0, low sample | 57 / 0, 46.5 | 16m page rows: ENG 221, HOME 197, CG 45 | block 8 H2 |
| couple photographer / couples photographer / couples photography (no "London") | 922 / 666 / 1,093, 0 clicks | 160 (45.9) / 138 (47.5) / 159 (60.0) | 62 / 48 / 61 | mostly ENG | not targeted; national or generic. They follow the London phrases |

Across the four couples primaries (the first four rows), page shares: 90d HOME 58%, ENG 32%, CG 8%; 28d HOME 54%, ENG 44%. The share is already drifting toward this page before any change (28d against 90d). The homepage refocus of 6 Dec touches only the last two days of the 28-day window, so this is pre-ship drift; cause unknown.

### Secondary: pre-wedding

| Phrase | 16m | 90d | 28d | Pages today (90d) | Role |
|---|---|---|---|---|---|
| pre wedding photography london | 1,261 / 0 | 200 / 0, 19.0 | 48 / 0, 27.1 | HOME 179 (12.1), PRE 29 | block 5 H2 |
| pre wedding photographer london | 732 / 1 | 74 / 0, low sample | 15 / 0 | HOME 73 | body; anchor from the pre-wedding post (L4) |
| pre wedding photoshoot london | 503 / 4 | 66 / 0, low sample | 22 / 0 | HOME 63, PRE 6 | block 5 H2 variant; the homepage's link anchor (L1) |
| pre wedding photography / pre wedding photoshoot (no "London") | 554 / 0 and 607 / 1 | 150 (60.3) and 122 (low sample) | 42 and 32 | PRE mostly | the pre-wedding post keeps these |

Pre-wedding set (first three rows): HOME 89% in 90d, 83% in 28d; the pre-wedding post the rest; **this page 0%**. Autocomplete (Google UK, 8 Dec): "pre wedding photoshoot london price", "pre wedding photoshoot locations london", "pre wedding photoshoot ideas london".

### Secondary: engagement photoshoot and photography

| Phrase | 16m | 90d | 28d | Pages today (90d) | Role |
|---|---|---|---|---|---|
| london engagement photoshoot | 332 / 0 | 110 / 0, low sample | 52 / 0, 63.5 | HOME 79, LOC 59, ENG 45 | intro H2 |
| engagement photoshoot london | 513 / 4 | 54 / 1, low sample | 26 / 0 | LOC 38, HOME 26, ENG 18 | intro H2 (word order) |
| london engagement shoot | 196 / 0 | 101 / 0, low sample | 61 / 0, 60.3 | LOC 76, HOME 59, ENG 29 | body |
| london engagement photography | 715 / 0 | 138 / 0, 52.9 | 68 / 0, 70.4 | HOME 95, LOC 87, ENG 81 | how-it-works H2 (block 18) |
| engagement photos london / london engagement photos | 346 / 0 and 256 / 0 | 108 and 106, low sample | 67 (60.3) and 62 (66.5) | LOC, HOME and ENG about a third each | locations H2, weak (block 9); link to LOC |

### Style variants (what the data says about the H1 and H2s)

| Phrase family | Evidence (UK) |
|---|---|
| documentary + couple / engagement | 0 rows in any window |
| relaxed | "relaxed engagement shoot" 5, "relaxed engagement photography" 1 (16m, low sample) |
| creative | "creative engagement photographer" 18 (16m, low sample) |
| romantic | "romantic couples photography" 14, "couple romantic photoshoot" 10 (16m); most to ENG; the current page has a "Romantic Photoshoot" H2 |
| candid | 1 impression (16m, an AI-style prompt). Autocomplete UK: "candid couple photoshoot", "candid couple photos" (5 Dec) |
| fun | 0 rows with couple or engagement. Autocomplete: "fun engagement photos" (5 Dec) |
| natural | "natural couples photographer" 2 (16m) |
| awkward | 0 rows. Autocomplete UK: **"awkward couple photoshoot london"** (5 Dec and again 8 Dec, under "couple photoshoot london"); the second research pass on 5 Dec also found "engagement photos for awkward couples", "how to not look awkward in wedding photos" |

No style word has measurable demand for this page. Read in section 6.

### Intent variants

| Intent | Evidence (UK) | Where it belongs |
|---|---|---|
| price, cost, packages | 101 queries, 2,701 page-row impressions in 16m; **11 queries, 40 in 90d** (faded). Largest 16m: "pre wedding photo package in london" 412, "engagement photos cost" 212, "couple photoshoot packages london" 155 / 2 clicks, "how much does an engagement photo shoot cost" 97, "engagement photographer cost" 88, "engagement photo shoot london prices" 60. 16m page rows: HOME 1,112, ENG 721, old `/elopement-wedding-packages` 669, pricing 188. "pre wedding photo package in london" fell from about 50 a month (Aug 2025 to Jan 2026) to under 15 from Feb 2026; cause unknown, and the fall sits inside the mis-logged window | this page: the cost H2 (block 22) and the price line. Autocomplete: "engagement photo shoot london prices", "pre wedding photoshoot london price" |
| ideas | "couple photo ideas" 244, "couples picture ideas" 85 and many more (16m) | not this page (informational; the couples guide) |
| locations | "best engagement locations" 102, "engagement photo places near me" 92 (16m) | the locations post; this page names Hadi's places and links |
| what to wear | autocomplete "couple photoshoot what to wear", "couple photoshoot outfit ideas" (8 Dec); 0 Search Console rows | FAQ, linking to the couples guide's what-to-wear section |
| near me | "couples photoshoot near me" 114, "engagement photographers near me" 63, "engagement photographer near me" 52 (90d, low sample, all to ENG) | local-pack searches; GBP work (gate 6), not copy |
| proposal | "proposal photographer near me" 75 of 76 to ENG (90d); "surprise engagement photographer" 78 to PROP | the proposal page; this page keeps one link out (L8) |
| anniversary | "wedding anniversary photographer" 28 (16m, ENG 24) | block 7, weak |
| invitations, save-the-dates | 0 rows in 16m | label only |

---

## 3. Cannibalisation changes: the link package (R1)

Current state checked in the repo files and on the live site on 8 Dec. C5 and C6 from the 8 Dec audit shipped on 8 Dec (commit 6dc5315), so the engagement page's proposal card already points at the proposal page. Owner key: **Jodie** = links and tags only (no new words); **Copywriter** = anything with new words (titles, new anchors that need a sentence); **SEO Expert** = watch.

| # | Change | Source page | Target | Anchor | Owner | When |
|---|---|---|---|---|---|---|
| L1 | Re-point the existing in-body link (couples block, `so-what-does-it-mean-to-elope_1`) | homepage | from `/blog/pre-wedding-photoshoot-london/` to `/london-engagement-photographer` | "pre-wedding photoshoot in London" (unchanged words) | Jodie | at ship, same deploy |
| L2 | No new engagement link needed: it already has "engagement photographer in London" and "London couples/engagement photography" in the body to this page | locations post | this page | as now | none | n/a |
| L3 | Add one in-body link (it has none today; only the sitewide cards). Natural home: its section "How to Choose the Right Couples Photographer in London" | couples guide | this page | "couples photographer in London" | Copywriter (write 1 to 2 sentences if the phrase is not in the body; 18 May anchor rule) | at ship |
| L4 | Add one in-body link (it has none today). Keep its "couples photography in London" link to the couples guide | pre-wedding post | this page | "pre-wedding photographer in London" | Copywriter | at ship |
| L5 | Retitle: title tag, H1, og:title and schema headline lose "London Couple Photographer" (a real-session title instead; the Copywriter writes it, Hadi approves). URL stays (`/blog/london-couple-photographer/`): changing it resets its history and needs a redirect, same call as the elopement guide's slug (C2). Add one in-body link | Yana & Roger post | this page | "London engagement photographer" | Copywriter (title, link sentence); Jodie (schema/og sync after) | at ship |
| L6 | Optional: one in-body link (thin post, about 40 words of its own) | Anne post | this page | "couple photoshoot in London" | Copywriter | at ship, optional |
| L7 | Category tags (C9): "couple photoshoot" (8 links on 7 posts) to this page; "elopements" (3) to the elopement page; "portraits" (2) to the portrait page; "proposal" (1) to the proposal page. All point at `/blog/` today | blog posts | as listed | tag words unchanged | Jodie | at ship (two-way, ten minutes) |
| L8 | Proposal: one link out only, from FAQ 11; delete "London proposal packages" from `service-4_12`; no proposal wording anywhere else on the page | this page | `/surprise-proposal-photographer-london` | "surprise proposal photographer" | Copywriter (FAQ); Jodie (check) | in the rebuild |
| L9 | Links out from this page: locations post; couples guide (what-to-wear anchor); pre-wedding post; homepage from FAQ 10; contact. Remove the "Elopement Photoshoot Packages / Prices" link (`brand-bio_3`) | this page | as in section 7 | "25 best engagement photo locations in London"; "what to wear for a couples photoshoot"; a pre-wedding-post anchor that does not use the commercial phrase (for example its title, "why every couple should do a pre-wedding photoshoot"); "London wedding photographer" | Copywriter | in the rebuild |
| L10 | Keep: pricing page "engagement and couples photography"; homepage "Couples sessions" (x2), "London engagement photographer", "London Engagement Photographer" card; menu "couples / engagement photoshoots" (26 pages); "More to explore" card (19 pages) | various | this page | as now | none | n/a |
| L11 | **Homepage couples H2 "Engagement and couples photography in London" stays** (6 Dec decision). Condition to retitle it: this page holds the larger share of impressions on "couple photoshoot london" and "engagement photographer london" for **four consecutive weeks** (homepage brief §3). Then the Copywriter retitles it; the couples block stays, shorter, with its links (never removed: decision 5 Dec) | homepage | n/a | n/a | SEO Expert (watch weekly); Copywriter (when met) | after ship |
| L12 | Watch: the locations post's old root URL (`/best-engagement-photo-locations-london/`) still takes most of LOC's impressions on engagement queries (C4). If the root still carries most of them on 6 Jan, Hadi runs URL Inspection on the root | locations post | n/a | n/a | SEO Expert | 6 Jan |
| L13 | Watch: "proposal photographer near me" (75 of 76 impressions to this page, 90d) should move to the proposal page once proposal wording leaves this page | proposal page | n/a | n/a | SEO Expert | day 30 |

**Package size:** 8 changes at ship. Jodie 3 (L1 re-point, L7 tags, the L5 schema and og sync); Copywriter 5 (L3, L4, L5 retitle and link, L6 optional, L8 and L9 inside the rebuild). Plus 3 watch items for the SEO Expert (L11, L12, L13).

---

## 4. Intent read

Maddie's High-Ranking Content questions, answered from the data, the autocomplete and the ranking pages' content. Who is behind each phrase is inference from those three; Hadi's Step 1 answer (section 9, Q1) replaces it.

- **"London engagement photographer" / "engagement photographer London":** newly engaged couples choosing the person. Solution Aware (Schwartz): they know they want a shoot; they are comparing photographers, usually several tabs at once. They want in the first screen: photographs of couples who look like them, a price from, how long, where. Autocomplete adds "reddit" (they look for honest opinions) and "proposal photographer" (some are still planning the proposal: the proposal page's job).
- **"couple photoshoot London" / "couples photographer London":** wider: engaged couples, couples visiting London on a trip, anniversaries, couples who want photographs of the two of them before they marry. Autocomplete attaches **price**, **packages**, **pre-wedding**, and **"awkward couple photoshoot london"**. The awkward worry is the single most specific fear in the autocomplete. The voice rules apply: it is handled as a situation (what happens in the first minutes, a real couple's turn), never as a label ("nervous", "shy" and "camera-shy" are retired customer language, banned-words.md), and never by explaining the method.
- **"pre-wedding photoshoot / photography London":** couples a few months before the wedding: save-the-dates, the wedding website (Selina and Marli asked for exactly this: five web-ready photographs for their launch, session log 23 Aug), getting used to being photographed before the day. Several enquirers in this year's record used "pre-wedding" (Gaurav Kumar, Kanaka and Prashant, Arijit and Raima; the Kishen page names "modern Asian couples"). Inference: "pre-wedding" is the word many South Asian couples use for what others call an engagement shoot. It deserves its own H2 on this page, not its own page (section 9, Q9).
- **Price intent:** strong in 16m, faded in 90d. Ranking pages show prices (4 of 6 below). A couple on a phone deciding between tabs needs the number on the page.
- **What they need to see, in order (the ranking pages plus Maddie's service-page block logic):** who this is for and the style in a word; photographs; price from and length; where (named places); what happens on the day; the awkward worry answered by a real moment; what they receive and when; reviews; how to book; FAQ (time of day, wear, rain, permits, delivery).
- **What happens after booking** (Hadi's locks): date held with a booking proposal and deposit; the planning questionnaire first (decision 25 Aug), then the route and plan built from the answers; 48-hour weather check and exact start time; the session; proofs; selection; finals. No call before booking (decision 21 Sept); the page offers "send your date", not a conversation.

---

## 5. Competitor read

**Limit, stated plainly:** I cannot see Google's UK results page. My search tool is US-located. For both phrases it returned mostly directories and listicles (Giggster, Peerspace, WPJA, Snappr, mywed, Bridebook) and marketplace listings (Airbnb Services, Fiverr), with a few photographer service pages among them. **The ranking order and the page mix that a London searcher sees come from Hadi's screenshots tomorrow (section 9, Q8), not from me.** What I can do is read the photographer service pages that target these phrases. Fetched 8 Dec:

| Page (type) | H1 | Words | Price shown | Length / delivery | Places named | Style words | Audience | FAQ | Reviews on page | Awkward worry | Crowds |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Horaczko, `/london-engagement-photographer/` (solo, service page) | "London Engagement Photographer: Natural, Relaxed Couple Photos" (dash in original replaced) | ~1,800 | from £300, 60 min | proofs, then finals 2 to 7 days after selection | Big Ben, Tower Bridge, Regent's Park, Italian Gardens, Kyoto Garden, St James's Park, St Dunstan-in-the-East | natural, candid, relaxed, romantic, cinematic, timeless | couples, "couples visiting London", tourists | 9 | 0 shown; "200+ 5-Star Reviews" claim | yes: "most couples tell me they were nervous", "no awkward posing" | only via rain |
| A London Photographer, `/engagement-photoshoot-london/` (studio, "we") | "Engagement photoshoot in London"; title "Engagement Photoshoot in London \| 1 Hour, 50+ Photos" | ~1,200 | £150 / 30 min, £300 / 1 h, £600 / 2 h | 50+ photos, gallery within a week | Westminster and Embankment, South Bank, Tower Bridge and Shad Thames, Notting Hill, "somewhere that means something to you" | honest, "never looks posed" | couples, visitors | 8, incl. engagement vs pre-wedding ("the difference is only when you book") | 0 | yes: "We direct, you do not pose"; about ten minutes | **specific**: weekday mornings, "Tower Bridge best before nine", "Portobello on Saturdays" |
| Chris Boland, `/london-couple-photoshoots/` (solo) | "London Couple Photoshoots" | ~850 | none | at least 90 min suggested; colour and black and white | about 19 places, incl. St Dunstan, Royal Opera House, Wilton's Music Hall | relaxed editorial, natural, candid, understated, fun | couples | 7 (length, where, awkward, wear, rain, delivery, permit) | 3 | yes, in the FAQ | not mentioned |
| Helen Abraham, `/engagement-shoot-london` (solo, wedding photographer) | "Engagement Photography, Pre Wedding and Couple Portraits in London" | ~750 | **£950 weekday, £1,200 weekend** | about 1 h; 80+ images within a week | 14, incl. Pergola and Hampstead Heath, St Paul's, Regent's Canal | relaxed, natural, fun, candid, "documentary" (footer) | "bridal couples", couples | 9 (length, cost, time of day, locations, rain, dog, camera shy, images, proposals) | 0 | yes | "London is quieter" at first light (general) |
| Andreea Tufescu, `/london-engagement-photography` (solo) | "Bespoke Engagement Photoshoots & Couple Photography in London" | ~300 | £495, 1.5 h | 50+ files | none | fun, natural, creative, "no awkward poses" | couples, visitors, anniversaries | 0 | 0 | one line | no |
| PhotosbyKishen, `/pre-wedding-shoots` (Asian wedding specialist) | "Unforgettable Pre Wedding shoots" | ~900 | none | n/a; book 2 to 3 months before the wedding | 9, incl. Leadenhall Market, Sky Garden | dreamy, Bollywood, natural, romantic | "modern Asian couples" | 0 | 0; award badge | "break the ice" | no |

Not usable: Jay Rowden's `/london-engagement-photographer` now serves an executive-portrait page; the Diana V engagements URL returned navigation only; Splento's couples page is a 404. From the 5 Dec read (same query family, "engagement photoshoot london"): Fiona Kelly (one couple's shoot as a post), Janis Ratnieks (from £1,500), The Now Time (marketplace, about £300 an hour), Kaushik Bathia (~2,000 words, 10 FAQs, "4.8 from 580+ reviews").

**What the winning pages share (structure and inclusions, not words):**
- A price from, in the first half of the page (4 of 6). Specialist band: £150 to £600 for 30 minutes to 2 hours. Wedding photographers who also do engagements: £950 to £1,500.
- Session length stated (5 of 6), usually 60 to 90 minutes.
- A named list of London places (5 of 6), with Tower Bridge, Westminster, St Dunstan and the parks recurring.
- A "no awkward posing" or "relaxed and natural" promise (5 of 6). Saturated: it does not separate anyone.
- An FAQ of 7 to 9 questions (4 of 6): time of day, what to wear, rain, how many photographs and when, permits, length, cost.
- Delivery count and timing (4 of 6).

**Where they are thin, and where Hadi's differentiators fit:**
1. **Reviews on the page:** never more than 3 shown; one claims "200+". Hadi: over 550 five-star reviews across platforms (decision 5 Dec), and a review bank where 11 of 17 describe the camera turning from a worry into ease and 7 of 17 come from couples abroad (story bank L276 to L289).
2. **Who the photographer is:** no page gives a credential beyond years in business. Hadi: twenty years as a photojournalist (settled 6 Dec), ten years photographing London, and **The Wall Street Journal's feature on a personal photo shoot in London**, 26 Jan 2023, titled "A Hilariously Awkward Way to See London: Pose for a Personal Photo Shoot" (press-assets.md; Hadi named, session log 24 Aug). It is press about exactly this service and exactly the worry in the autocomplete. No competitor has anything like it.
3. **Crowds and timing at named places from experience:** only one page does it, and its Tower Bridge claim ("best before nine" on weekdays) disagrees with Hadi's own words of 4 Sept (the Tower Bridge area at 6:45 is commuter rush hour; afternoon into golden hour is better there; quality log L48). We use Hadi's knowledge only, never a competitor's.
4. **Documentary style, explained by a background rather than a slogan:** "documentary" appears on two pages as a word only. Hadi's reason is twenty years of photojournalism, and his 6 Dec definition ("Documentary doesn't mean you are left alone... I help them throughout") answers the awkward worry at the same time.
5. **What happens after booking:** none describes it. Hadi: the questionnaire first, then the route built from it (decision 25 Aug).
6. **Engagement vs pre-wedding:** one page explains it. Hadi's page can, in one line.
7. **Wedding couples:** none says the shoot is included with a wedding booking. Hadi's full-day and destination collections include a pre-wedding shoot (canonical L81, L111).
8. **Price position:** £680 for 60 to 90 minutes sits above the specialist band and below the wedding photographers. The page has to carry the reasons on the same screen as the price (50 fully edited photographs, the planning, the places, the reviews), or a couple comparing tabs will read £680 against £300.

---

## 6. Meta title, description, and the H1 test

Playbook gate 1: on every primary and secondary this page sits beyond position 10 (its own rows are at 57 to 70 where they print), so snippet wording will not move clicks now. The title is chosen for relevance and for consistency with the two pages already shipped; Google rewrites about 61% of titles anyway [S, Zyppy].

**Title** (keyword first, brand last "| Hadi"):

| | Title | Characters | Why |
|---|---|---|---|
| A (pick) | `London Engagement Photographer, Couples Photoshoots \| Hadi` | 58 | Carries the primary and the couples cluster, which is the larger demand on this page (section 2). The H1 carries the reason |
| B | `London Engagement Photographer, Documentary in Style \| Hadi` | 59 | Same pattern as the homepage and the elopement page; carries the reason, loses "couples" from the title |

**Description direction** (the Copywriter writes the final under Workflow B; both options pass `tools/copy_check.py`):

| | Direction | Characters |
|---|---|---|
| 1 | London engagement photographer for couple photoshoots in a documentary style. From £680 for 60 to 90 minutes, 50 edited photographs. 550+ five-star reviews. | 156 |
| 2 | Engaged, or in London together? Couple photoshoots with a London engagement photographer, documentary in style. From £680, 50 edited photographs, 550+ reviews. | 159 |

Both need Hadi's confirmation of "60 to 90 minutes" and "50 edited photographs" before they go live (section 10).

**H1 test:** keyword: **London engagement photographer** / reason to choose Hadi: **documentary** (the locked style word; CLAUDE.md, decisions 5 Dec). Shape: "Documentary London Engagement Photographer" (42 characters, 4 words; the current H1 box holds 3 words, so the Copywriter checks the wrap on a phone with `fit_text.js`). Same pattern as the two shipped pages, so the three read as one site.

**"Fun" or "relaxed" in the H1? No, in neither the H1 nor an H2.**
- Data: "relaxed" 6 impressions and "fun" 0 in 16 months with couple or engagement (UK); no style word reaches the floor.
- Competition: 5 of 6 ranking pages already promise relaxed, natural or no awkward posing. A sixth saying the same fails the Cross-Out Test (playbook method 12).
- Where they belong: in the couples' own words. "Fun" is in two reviews ("incredibly easy and fun", Klaudia & Ivan, on this page now; "so much fun on our shoot day", already on the homepage). The Copywriter may use "relaxed" once in body where Hadi says it.
- The one style phrase with any evidence for a heading is "candid couple photoshoot" (autocomplete only); it goes on block 16 as a weak phrase.

---

## 7. Outline, mapped to the page's text elements

Element ids from `python3 tools/els.py projects/photography/27-11-26/rebuild/london-engagement-photographer.html` (menu, footer and the sitewide "More to explore" cards excluded; they stay). Old word counts in brackets. The page keeps its section order, boxes and photographs; every block gets new text. Boxes are fixed-position (Copy Playbook §7): new text stays near the old length unless the row says otherwise, and the pre-ship checks (`fit_text.js`, `fit_blocks.js`, `fit_links.js` at 1440 and 412) run before ship.

**Heading key:** CARRIES = the heading carries the phrase given, with its evidence. CARRIES (weak) = a phrase with autocomplete or competitor-FAQ evidence but little or no Search Console demand. LABEL = label only (section marker, step name, stat label, review quote, link-card title, a sentence set in a heading tag). The Copywriter may not write a heading outside this table.

**FAQ:** the page already has an FAQ block with 11 question slots (`faq-1`, `question-1` to `question-13`), so no new block is needed. (On 6 Dec the homepage's new FAQ block was removed because it landed under a pinned block; that problem does not arise here because the slots exist.) FAQ schema: none needed; FAQ rich results were withdrawn on 7 May 2026.

| # | Elements (old words) | Job | Heading phrase and evidence | Facts it needs | Length the box holds |
|---|---|---|---|---|---|
| 1 | `text-for-header-don-t-delete_0` H1 (3w); `_1` eyebrow (4w); `_2` H2 (16w) | Above the fold: keyword + reason; who it is for; CTA (Maddie required block) | H1 CARRIES "london engagement photographer" (198 / 0 at 43.2, 90d; 1,259, 16m) + "documentary". `_1` LABEL (replaces "A Celebration of Love"). `_2` H2 CARRIES "couple photoshoot London" (256 / 2 at 22.5 and 217 / 1 at 20.4, 90d; autocomplete) | audience line from the allowed list (Hadi Q1) | H1 4 to 5w (check wrap); `_2` 10 to 14w |
| 2 | `capturing-your-timeless-love-in-london-s-secret-corners_1` H2 (10w); `_3` H3 (34w, a sentence in a heading tag); `_4` p (166w) | Opening: who books, what the session is, the style shown through one moment. Primary keyword in the first 100 words | `_1` CARRIES "engagement photoshoot London" (110 + 54, 90d, low sample each; 845 combined, 16m; autocomplete). `_3` LABEL (lead sentence) | Hadi Q1, Q2; one story-bank scene (Q3) | `_1` 6 to 10w; `_3` 25 to 35w; `_4` 110 to 150w |
| 3 | `_5` to `_34` (six numbered jump items: H3 2-7w + p 9-10w) | Jump list to the new sections | LABEL (all six) | none | six labels, same lengths |
| 4 | `who-is-this-shoot-for_2` H2 (10w); `_3` p (74w) | The people who book, in Hadi's words | CARRIES "couples photographer London" (154 at 26.0 and 138 at 26.1, 90d; 979 combined, 16m; autocomplete) | Hadi Q1 | H2 6 to 10w; p ~70w |
| 5 | `engaged-couples-looking-for-an-engagement-shoot_0` H2 (10w); `_1` p (91w) | Engaged couples before the wedding; one line that the engagement shoot and the pre-wedding shoot are the same session (if Hadi confirms, Q9); link to the pre-wedding post | CARRIES "pre-wedding photoshoot London" (pre wedding photography london 200 at 19.0, 90d, homepage 89%; pre wedding photographer london 74; pre wedding photoshoot london 66; autocomplete) | Hadi Q1, Q9 | H2 6 to 10w; p ~90w. Link to PRE (L9 anchor) |
| 6 | `couples-looking-for-wedding-invitation-photos_0` H2 (3w); `_1` p (83w) | Photographs for save-the-dates and the wedding website, **only if Hadi says it is a real reason couples book** (Selina and Marli did). Otherwise fold into block 5 and use the slot for a fourth "who" from Q1 | LABEL (0 rows for invitation or save-the-date in 16m) | Hadi Q1 | H2 2 to 4w; p ~80w |
| 7 | `couples-celebrating-anniversary-milestone_2` H2 (3w); `_3` p (73w) | Long-married couples | CARRIES (weak) "anniversary photoshoot" ("wedding anniversary photographer" 28, 16m, ENG 24; low sample) | story bank L168-190 (the 10th-anniversary couple, initials only; Hadi Q7) | H2 2 to 4w; p ~70w |
| 8 | `romantic-and-adventurous-couples-visiting-london_0` H2 (6w); `_1` p (82w) | Couples travelling in: the route is planned for them | CARRIES "photoshoot for couples in London" (104, 90d, low sample; 57 at 46.5, 28d; 255, 16m). Audience line "couples travelling in from abroad" (allowed list). "Adventurous" leaves (banned) | Hadi Q1, Q4 | H2 4 to 7w; p ~80w |
| 9 | `london-top-photo-locations-secret-corners-and-hidden-gems_1` H2 (11w); `_2` p (66w); `_3` H3 link (17w) | The places Hadi takes couples, with his own crowd and light notes; link to the locations post for the full list | `_1` CARRIES (weak) "engagement photos London" (108 and 106, 90d, low sample; split three ways with LOC and HOME; watch LOC's share after ship). `_3` LABEL (link card naming the destination's phrase) | **Hadi only (Q4):** each place, crowds, best time, ones to avoid. On record: Tower Bridge area at 6:45 is rush hour, afternoon into golden hour better there (quality log L48); Westminster and South Bank on a Saturday early evening very busy (priorities L257) | `_1` 6 to 10w; `_2` ~70w; `_3` ~10w → LOC, anchor "25 best engagement photo locations in London" |
| 10 | `you-re-in-the-right-place_4` H2 (8w), `_5` H2 (4w), `_6` to `_9` H3 lines (9, 5, 6, 17w), `_10` sign-off (6w) | "This is for you if": four situations from Hadi's Q1, no abstractions | LABEL (all; every current line has banned words) | Hadi Q1 | four lines of 5 to 12w |
| 11 | `engagement-experience-reviews_0` to `_3` (one review, 9 + 8 + 37 + 4w) | First proof | LABEL (review) | Hadi picks: Darshan & Akshata (here now) or review #8, story bank L278 ("I felt as if we were simply being ourselves in front of his lens"). Verbatim quotes keep their words, including "shy" or "nervous"; banned-words exemption | ~40w |
| 12 | `capturing-your-timeless-love-in-london_0` H2 (10w); `_1` (13w); `_2` button | Mid-page action: send your date | LABEL | no call before booking (21 Sept) | same |
| 13 | `our-strengths-and-specialties_0` (34w); `_1` H2 (4w); `_2` to `_6` five labels | Five-fact strip (replaces "Cinematic Moody Style", "Authentic Emotional", "Storytelling!") | LABEL (all) | twenty years as a photojournalist; over 550 five-star reviews; featured in The Wall Street Journal; ten years photographing London; 50 edited photographs (Hadi confirms) | intro ~30w; labels 2 to 4w |
| 14 | `couple-photoshoot-reviews_2` H2 (5w); three review quotes (32, 31, 28w) + names | Second proof: three couples-session reviews | LABEL (the H2 may name "over 550 five-star reviews") | Carolos & Athena and Tannaz & Chris describe wedding days and now sit on the elopement page (both) and the homepage (Tannaz & Chris): they leave this page. Candidates, story bank: #10 L281, #11 L280, #6 L279 or L287, #13 L300, #16 L294; Klaudia & Ivan if their session was a couples shoot (Hadi Q7) | ~30w each |
| 15 | `what-we-stand-for_0` to `_12` (six label pairs) | What Hadi takes care of for a session (replaces "Authenticity", "Your day, your way!") | LABEL (all) | Hadi Q5: route and places; timing around crowds and light; the style and outfit guide; permits where needed; the 48-hour weather check; the questionnaire | six labels of 1 to 3w with 2 to 4w lines |
| 16 | `our-approach-sticky_0` H2 (2w); `_2` H3 (10w); `_3` p (33w) | The awkward worry, handled as a situation: what the first minutes are like, shown in a scene, not explained | `_0` LABEL. `_2` CARRIES (weak) "candid couple photoshoot" (autocomplete UK, 5 Dec; 1 impression, 16m) | Hadi Q3; story bank L325-349 (the husband who asked for more hours; initials only, Hadi Q7) | `_2` 6 to 10w; `_3` ~35w |
| 17 | `our-approach` items 01 to 04 (H3 6, 10, 10, 6w; p 87, 64, 150, 139w) | The session in order: 01 before (questionnaire after booking, the plan and route); 02 the first minutes and the walk (one scene); 03 the places and the light (Hadi only); 04 after (proofs, choose, finals) | LABEL (four step names) | decisions 25 Aug, 23 Aug; Michael & Carly email (4 Sept) for delivery; Hadi Q4, Q5 | 01 ~70w; 02 ~60w; 03 ~100w (shrink from 150); 04 ~80w (shrink from 139) |
| 18 | `image-divider_4` H2 (5w); `_5` H2 (13w) | Section header for how it works and the reviews | `_4` CARRIES "London engagement photography" (138 at 52.9, 90d; 715, 16m; split HOME 95, LOC 87, ENG 81). `_5` LABEL | none | `_4` 3 to 6w; `_5` 8 to 13w |
| 19 | `the-process-01` to `-04` (H3 4-8w + p 57, 46, 34, 62w) | How to book: send your date; hold it (booking proposal and deposit); the questionnaire; the session | LABEL (four step names) | deposit or full payment for couples sessions (Hadi Q5); no call (21 Sept) | same lengths |
| 20 | `large-quote_0` (25w), `_1` (2w) | One line from Hadi or a couple | LABEL | story bank: "I don't just see people. I see anticipation." (L564 entry) or a verbatim review | ~20w |
| 21 | `what-make-our-work-different_0` H2 (11w); `_1` (32w); six H3 + p pairs (H3 3-8w, p 16-36w) | What is different: documentary because of twenty years of photojournalism; the London places and timing; WSJ; 550+ reviews; the questionnaire; delivery promises. "Expert advice on permits, marriage licences" goes (not this service) | `_0` CARRIES (weak) "professional couple photoshoot London" (14, 90d; 296, 16m; "professional" is also on the allowed audience list). H3s LABEL | Hadi Q5, Q10 | `_0` 6 to 10w; pairs ~25w each |
| 22 | `how-much-does-an-engagement-shoot-cost-in-london_3` H2 (9w); `_4` p (109w) | Cost, in plain numbers, with what it buys beside it | CARRIES "engagement photoshoot London prices" (autocomplete "engagement photo shoot london prices", "pre wedding photoshoot london price"; 16m: "how much does an engagement photo shoot cost" 97, "engagement photos cost" 212; faded in 90d). Keep the question form | from £680; length; what is included (section 10) | H2 same; p ~70w |
| 23 | `service-4_0` H2 (4w); `_12` H3 (12w); `_13` to `_16` (27, 51, 24, 11w, inclusion lines); `_18` button; `_20` "Starting at £680" | What is included, as a list | `_0` LABEL ("packages" leaves the heading: Hadi's "collections" rule wins, and the package queries fell to 40 impressions across 11 queries in 90d). `_12` LABEL, without "London proposal packages" (C3). `_20` LABEL (fact) | every line from section 10; the old claims (album design, retouching list, drone, sneak peek) stay out unless Hadi confirms | four lines of 10 to 30w |
| 24 | `how-many-hours-do-we-need_3` H2 (6w); `_4` p (130w) | Session length (the old text says 2 to 4 hours, which contradicts 60 to 90 minutes) | CARRIES (weak) "how long is an engagement shoot" (0 Search Console rows; asked in 4 of 6 competitor FAQs) | 60 to 90 minutes or a 90-minute minimum (Hadi Q5); extending and its price | H2 same; p ~70w |
| 25 | `brand-bio_0` (49w); `_1` button; `_3` link label (5w) | Bridge to booking | LABEL. Remove the `_3` "Elopement Photoshoot Packages / Prices" link (L9) | none | `_0` ~40w |
| 26 | `how-we-can-help_2` H2 (10w); three H3 + p pairs (4w + 35w, 4w + 34w, 7w + 50w) | Three guides for couples not ready to book (Maddie optional block) | H2 LABEL. H3s LABEL (link cards naming each destination's phrase): locations post; couples guide what-to-wear section; pre-wedding post | none | p ~30w each |
| 27 | `faq-1_0`, `_1` (H3 3w, 6w) + 11 question slots (Q 7-14w; A 65-153w) | FAQ, below | LABEL for the two header lines; questions as listed | as listed | answers 40 to 80w |
| 28 | `simple-cta_0` H2 (6w); `_1` (28w); `_2`, `_4` buttons | Final call to action: send your date (Maddie required block) | LABEL | no call | same |

**FAQ (11 slots, 11 questions).** Chosen from the questions the ranking pages' FAQs answer, the autocomplete, and the gaps above. The Copywriter words them; each carries the phrase shown or is a plain question.

| Slot | Question (topic) | Phrase / evidence | Facts and links |
|---|---|---|---|
| 1 | Best time of day for an engagement shoot in London | ranking FAQs 5 of 6; old FAQ 01 | **Hadi only (Q4)** |
| 2 | What if it feels awkward in front of the camera | "awkward couple photoshoot london" (autocomplete, 5 and 8 Dec); the WSJ headline; ranking FAQs 4 of 6. Never "shy", "nervous", "camera-shy" | Hadi Q3; one real turn (story bank L325-349) |
| 3 | What to wear | autocomplete "couple photoshoot what to wear"; ranking FAQs 4 of 6 | style and outfit guide (canonical L193); link to the couples guide, anchor "what to wear for a couples photoshoot" |
| 4 | What if it rains | all ranking FAQs | 48-hour weather check (decision 25 Aug flow); Hadi Q5 for the reschedule terms |
| 5 | Do we need a permit | Chris Boland, Horaczko FAQs | Hadi Q5 (the old page claims permit help) |
| 6 | Is an engagement shoot the same as a pre-wedding shoot | "pre-wedding photoshoot"; one competitor answers it; the 5 Dec gap | Hadi Q9 |
| 7 | How many photographs, and when | all ranking FAQs | 50; proofs in 2 to 3 days; finals within two weeks of selection (section 10) |
| 8 | Can we have more photographs | the additional-edit rate card | Hadi Q5: whether the 16 Oct tiers apply to couples sessions, and the lower tier the 27 Nov decision requires |
| 9 | We are visiting London: can you plan the route | Horaczko FAQ; 7 of 17 reviews from couples abroad (story bank L283) | Hadi Q4 |
| 10 | Is a pre-wedding shoot included if we book our wedding with you | no competitor answers it | canonical L81, L111; link to the homepage, anchor "London wedding photographer"; collection names Hadi Q6 |
| 11 | Do you photograph surprise proposals | Helen Abraham FAQ; C3 | the one proposal link, anchor "surprise proposal photographer" (L8) |

Dropped from the old FAQ: vendors and timeline (a wedding question); guests (old answer "Nope", Hadi to confirm, Q5); transport and make-up (a collection inclusion, not this session); outside London (a different page's job); the booking process (block 19 carries it).

**Where things sit, in short:** primary keyword in the H1, the first 100 words, the title and the description; couples phrases in the hero H2 and block 4; pre-wedding in block 5; "from £680" in block 22, block 23, the description and (optionally) the hero; Hadi's places in blocks 9 and 17 and FAQ 1; reviews three times (block 11, block 14, the 550+ number in block 13 and the meta); WSJ in block 13 and block 21; one proposal link; one wedding link; three guide links.

---

## 8. Measurement plan

- **Queries:** the primary pair; the four couples primaries; the three pre-wedding London phrases; the engagement photoshoot set. **Page:** `/london-engagement-photographer`. **Day 0:** the deploy of this page and the link package, with IndexNow run and Hadi pressing Request indexing.
- **Weekly commands (anomaly watch only; read monthly; gate 4):**
  - `.venv/bin/python tools/seo_data.py cannibal --match "^(london engagement photographer|engagement photographer london|couple photoshoot london|london couple photoshoot|couples photographer london|london couples photographer|pre wedding photography london|pre wedding photographer london|pre wedding photoshoot london|london engagement photoshoot|engagement photoshoot london|london engagement shoot)$" --days 28 --fresh`
  - `.venv/bin/python tools/seo_data.py page-groups --page /london-engagement-photographer --days 28 --fresh`
  - `.venv/bin/python tools/seo_data.py page-groups --page / --days 28 --fresh` (the couples clicks at risk)
  - `.venv/bin/python tools/seo_data.py cannibal --match "proposal" --days 28 --fresh` (L13)

**Baseline (UK, windows ending 7 Dec 2026, recorded 8 Dec):**

| Measure | 90d | 28d |
|---|---|---|
| This page, all queries | 2,966 impressions, 0 clicks | couples group 1,224, 0 clicks |
| This page, couples/engagement/pre-wedding group | 2,899, 0 clicks | 1,224, 0 clicks |
| Homepage, same group | 3,159, 9 clicks | 842, 1 click |
| Engagement pair, page shares | HOME 58%, LOC 29%, ENG 11% | HOME 48%, LOC 30%, ENG 20% |
| Couples primaries, page shares | HOME 58%, ENG 32%, CG 8% | HOME 54%, ENG 44% |
| Pre-wedding London set, page shares | HOME 89%, PRE 10%, ENG 0% | HOME 83%, PRE 16%, ENG 0% |
| Engagement photoshoot set, page shares | LOC 40%, HOME 38%, ENG 21% | LOC 40%, HOME 34%, ENG 24% |
| Intent clicks (whole cluster, any page) | 9 | 1 |

**What "working" looks like (UK, 28-day windows, impressions not clicks):**
- **Day 30:** this page has impressions on every set, including the pre-wedding set (from 0); it has passed the locations post on the engagement pair; on the couples primaries it holds 50% or more. No position read.
- **Day 60:** 50% or more on the engagement pair and the couples primaries; 25% or more on the pre-wedding set. The homepage couples H2 four-week count (L11) can start.
- **Day 90 (judge):** the most-shown URL on all four sets. A position is reported only where this page has 129 or more UK impressions in the 90-day window, and with the count. Clicks are a guard, not the test: intent clicks across the homepage and this page together should not fall to zero for 8 straight weeks while this page fails to gain impressions; if that happens, strengthen the links and the homepage couples block, do not revert (homepage brief §8).
- **Judge date:** 90 days after ship. If ship is 17 Dec 2026, judge on **17 Mar 2027**; checkpoints 16 Jan and 15 Feb 2027.
- **Confounders to log:** the homepage refocus (6 Dec) inside the same window; the October impression spike on "engagement photographer london"; the locations post's root URL still consolidating (C4); the Old Marylebone post shipping alongside; any core update (no judgement until rollout plus a week); seasonality (engagement searches likely rise after Christmas and New Year proposals: inference; no clean year-on-year read exists because Dec 2025 to Apr 2026 sits in the mis-logged period).
- **Roll-back rule:** technical failures roll back the same day (drops out of the index, canonical changes, noindex, broken mobile layout, broken links). Copy does not roll back on ranking data before day 90. The old page is in git (last commit touching it before the rebuild, recorded at ship).
- **Expectation (not a forecast):** on this domain, positions for these phrases inside 90 days are likely to stay beyond page 1; the handover of impressions from the homepage and the locations post to this page is the realistic win, and reduced volatility comes before clicks (playbook §3).

---

## 9. Step 1 input needed from Hadi

Answerable by voice note, in any order. Q1, Q4 and Q5 block the most blocks. **Answered 8 Dec 2026: see 9b.** Open after his answers: Q7 (sessions to feature, promised later), Q8 (screenshots, folder not yet in the repo), parts of Q5 (extra time price, more-photograph tiers, permits, printing rights, outfit changes as a page rule).

1. **Who books a couples or engagement session with you?** Where they live, why London, and what the photographs are for (save-the-dates, the wedding website, a trip, an anniversary, just for the two of them). Roughly how the bookings split. Is "save-the-dates and wedding website" a real reason (block 6)?
2. **What couples say when they enquire, in their words.** Forward three to five recent enquiry emails if you can. The page is written from their phrases, not ours.
3. **The worry about looking awkward:** how couples say it to you, and what actually happens in the first ten minutes of a session (what you do and what they notice, not the method). Can we use the husband who asked for more hours (story bank L325, initials only) or another session where it turned around?
4. **The places you take couples.** For each: how busy it is and when, the best time of day, and the places you avoid and when. On record from you: the Tower Bridge area at 6:45 is rush hour and afternoon into golden hour is better there, and you know quieter corners nearby; Westminster and the South Bank on a Saturday early evening are very busy. Only your words go on the page.
5. **What £680 includes. Confirm or correct each line:**
   - length: 60 to 90 minutes (4 Sept email), or a 90-minute minimum (what you held with Kanaka on 12 Aug)?
   - two or three locations; 50 edited photographs; proofs in 2 to 3 days; finals within two weeks of selection
   - the style and outfit guide; printing rights to the photographs
   - after booking: the questionnaire, then the plan. The 4 Sept email also says "a planning conversation beforehand": is there a call after booking, or only the questionnaire?
   - to hold the date: deposit, or full payment?
   - outfit changes (with Selina: 90 minutes is one look, a change costs 15 to 20 minutes)
   - weather: the 48-hour check; what happens if it is bad (move the date at no cost?)
   - travel: central London only, or further?
   - extending the session: price for extra time
   - more photographs: do the 100 for £400 / 200 for £650 tiers apply to couples sessions, and what is the smaller tier?
   - guests: allowed or not?
   - old page claims, keep or drop: "complimentary album design"; the retouching list (face, double chin, drone); "sneak peek gallery"; "permit assistance"; "transport and make-up in the ultimate collection"
6. **Wedding couples:** the canonical file says the full-day and destination collections include a pre-wedding shoot. Still true, and what are they called on the site today?
7. **Two or three real sessions to feature, with names you are happy to use.** Candidates: Selina and Marli (Westminster, 12 Sept 2026); Yana and Roger; Anne; the tenth-anniversary couple (story bank L168, initials); Alex and Juliet (L61, already public). And which reviews come from couples sessions: Klaudia and Ivan? Darshan and Akshata?
8. **Screenshots**, private tab, signed out, from London: "london engagement photographer" and "couples photoshoot london", pages 1 and 2 of each. Note any map pack, photo strip, AI Overview or directory at the top. This replaces my US-located read of who ranks.
9. **One page for engagement and pre-wedding?** I recommend yes (recommendation A below). Your yes or no.
10. **The WSJ feature:** was the shoot in it a couples session? Anything you are happy for the page to say about it beyond "featured in The Wall Street Journal"?
11. **Your Airbnb Services listing** ("Photoshoot in London secret corners by Hadi"): still live, and at what price? A couple who finds both will compare the two.

---

## 9b. Hadi's Step 1 answers, 8 Dec 2026 (verbatim)

Typed by Hadi from a voice note, pasted into the session at about 14:00 on Tuesday 8 Dec 2026. Reproduced exactly, including the place names that read like transcription errors (resolved below, not here). This is the Step 1 input the Customer-Facing Copy Protocol requires; the Copywriter's VoC file quotes from it and from the enquiry records listed after it.

> **1- Who books a couples or engagement session with you?**
> Most of my couple photography and engagement photography clients are coming from abroad, and they are people who come to London to celebrate a new chapter in their lives. I've explained it in the London engagement photographer service page: the group of people who basically want to book a couple or engagement session. By the way, I think couples' engagement shoots are literally the same thing. They want the photos for save-the-dates and wedding website. They want the photos just for the two of them. They want the photos as a memory of them travelling to London, as the first place they visited after their engagement. They want the photos to serve as a keepsake for the time they lived in London.
>
> For example, there are couples who lived here for a year or two, and now they want to return to their homeland or to their country. They want something beautiful of them together in London for the memory.
>
> For those who live here, usually the relationship is important and not the location, because they live here and they visit most of those locations a couple of times a year. For them, it's mainly about them and the engagement ceremony itself. Most of my Londoners, or couples from London, book the engagement shoot for their engagement ceremony. For example, Nikah, which is an Islamic ceremony when they get engaged.
>
> To give you an example, Selina, they wanted their engagement photos to be published on their website. If you go back and read her inquiry note, he wanted the photos for their wedding website.
>
> **2- What couples say when they enquire, in their words.**
> You can review the inquiries that I'm sharing with you, but mostly they don't have a clear picture. They know they want beautiful photos. They know they appreciate candid and fun photos. They don't like touristy images. They want the photos to serve as a keepsake of their life in London and to demonstrate their beautiful love story against the London landmarks.
>
> **3- The worry about looking awkward:**
> This is real. Most couples say, "We are awkward in front of the camera. This is our first time we are being pictured, or we are doing a professional photo shoot." In particular, in London, they're worried about the weather as well. What I would always tell them is that even a super professional model feels awkward in front of the camera at the beginning of the shoot, and this is normal. Even I, as a professional photographer, when I'm having my photos taken, I get stressed, and this is absolutely normal.
>
> For me, I explain what I do during my sessions. Earlier, I try to make them feel relaxed and break the ice at the beginning of the shoot, and I usually just start with some fun poses and give them a prompt so they feel relaxed.
>
> **4- The places you take couples.**
> Again, I've talked about this in my blog post. London landmarks and locations such as:
> * Tower Bridge
> * Westminster
> * Sandstone District
> * East Garden
> * Kew Gardens
> * Richmond Park
> * Pergola Gardens
>
> In particular, Tower Bridge and Westminster areas around Westminster Bridge are considered the busiest, and St James's Park is considered the busiest as well.
>
> When I get an inquiry for those places, I will try to talk to my couple. When we get to crafting or building their timeline for the day, I will walk them through what would be the best places to shoot on that particular day (depending on the time of the year and time of the day that they want to book). Sometimes they're not flexible, and they want to do the shoot during a certain time of day, so this has to be discussed with them.
>
> Usually, before or after the shoot, if they have a definitive location, and no matter what, they want to take a picture there. I will try to talk about the time of the shoot in advance because it's very hard and challenging to take photos in the archway that's located right in front of the Big Ben tower, next to Westminster Bridge, during the busy hour or rush hour, or throughout the day. There are usually so many people queuing up there to take a picture. We need to discuss this in advance and make an informed decision to prevent disappointment on the day.
>
> **5- What £680 includes. Confirm or correct each line:**
> Includes up to 90 minutes of photography, and 50 high-quality photos will be delivered (edited photos). Although they get between 300 and 400 photos to choose from, the delivery is going to be 50 images, with the option for them to buy additional photographs. They also get the recommendation, location recommendation, video, consultation calls on what to wear, or any details if they need help with any details regarding their shirt.
>
> Shoot is usually covered by 2, 3, 4 nearby locations in one area. They can choose either the Westminster or Tower Bridge area, and we will shoot at as many locations as possible in that area. It's impossible to do a 90-minute shoot in Westminster and Tower Bridge due to the distance between these two places.
>
> Yes, after booking, we usually send them a questionnaire form to find out what they want, their hope, and their needs for the session. Then I will provide them with my thoughts and recommendation on what to wear, where to shoot for the session, the locations, and things they need, and if they need any help we will happen on a Zoom call to discuss their need in further detail.
>
> To hold the day, they need to pay a 30% margin.
>
> And for a couple session, no guest is allowed to join unless they add them in advance. They pay extra for them, but usually engagement sessions are just designed for both of them. If they want to do an engagement session and an engagement ceremony, that's a different matter.
>
> **6- Wedding couples:** yes
>
> **7-** I've got so many couple sessions to share that I haven't got the chance to prepare their images. I will update you on this later.
>
> **8-** I will share screenshots soon.
>
> **9-** yes, one page for engagement couples and pre-wedding shoots.
>
> **10-** no, it wasn't a couple shoot. It was a portrait shoot, and we can just say "featured in Wall Street Journal."
>
> **11-** is the Airbnb still live? That's a portrait session. It's not a couple session.
>
> Overall, the planning conversation happens after the booking for engagement and couple shoots. This is because if we want to do the conversation before the booking, so many people want to know about the location, the dress, and everything. They may not even be ready to go ahead to secure the date, so that would be an absolute waste of time. I would always avoid doing that.
>
> When the weather is not suitable for photography, we offer an alternative date or a later time on the same day.
>
> I've dropped all the screenshots into 'screenshots' folder in the repo.

### What the answers settle (Jodie's read, 8 Dec)

| Answer | Settles | Blocks it unblocks |
|---|---|---|
| Q1 | Who books: mostly couples from abroad marking a new chapter; the photographs are for save-the-dates and the wedding website, for the two of them, as the record of London as the first place after the engagement, or as the keepsake of a year or two lived here before going home. Londoners book for the engagement ceremony itself (Nikah given as the example): for them it is the relationship, not the places. Block 6 (save-the-dates and website) is a real reason: keep it. "Engagement shoot" and "couples shoot" are the same session. | 1, 2, 4, 5, 6, 8, 10 |
| Q2 | Their words: beautiful photos; candid and fun; not touristy; a keepsake of their life in London; their love story against the London landmarks. Enquiry records to quote from are listed below. | 2, 4, 10, 16 |
| Q3 | The worry, verbatim: "We are awkward in front of the camera. This is our first time being pictured / doing a professional photo shoot." Plus the weather. Hadi's reassurance: a professional model feels the same at the start; he does himself when photographed. First minutes: he breaks the ice and starts with fun poses and a prompt. The Copywriter shows the first minutes as a scene and keeps the word "prompt" off the page (ledger 12 June, 6 Dec). | 16, 17 step 02, FAQ 2 |
| Q4 | Places on record from Hadi: Tower Bridge, Westminster, Kew Gardens, Richmond Park, and two names to confirm (below). Busiest: Tower Bridge, the Westminster Bridge area, St James's Park. The archway opposite Big Ben by Westminster Bridge has people queuing to take a picture through the day, so the time is agreed in advance. Timing is built with the couple when the day's plan is made, by season and hour, and some couples are not flexible on the hour. | 9, 17 step 03, FAQ 1, FAQ 9 |
| Q5 | Up to 90 minutes of photography (supersedes "60 to 90" and the 90-minute minimum). 50 edited photographs, chosen from 300 to 400 proofs; more can be bought. Location recommendations and advice on what to wear. Two to four nearby places in one area (Westminster area or Tower Bridge area; the two cannot be done in one 90-minute session). After booking: the questionnaire, then Hadi's recommendations (what to wear, where, which places, details), then a Zoom call if they want more. 30% deposit holds the date. No guests unless added in advance at an extra charge; an engagement ceremony is a different booking. Bad weather: another date, or a later time the same day. Not answered: extra time price, the more-photograph tiers, permits, printing rights, outfit changes as a rule, travel charge beyond central London. | 13, 15, 17, 19, 22, 23, 24, FAQ 4, 7, 8, 9 |
| Q6 | Yes, wedding couples get a pre-wedding shoot in the top collections (canonical: The Glow and The Odyssey). Which live pricing-page collections carry it is still to confirm (see register). | FAQ 10 |
| Q7 | Sessions to feature: later. The Copywriter uses the public story-bank reviews and marks featured-session names as needed. | 11, 14 (names) |
| Q8 | Screenshots: the 'screenshots' folder is not in the repo as of 14:10 (searched the repo, Desktop, Downloads, Documents). Not blocking the Copywriter; it was for the competitor read. | none |
| Q9 | One page for engagement, couples and pre-wedding. **Recommendation A approved.** | 5, FAQ 6 |
| Q10 | WSJ was a portrait shoot. The page says only "featured in The Wall Street Journal". | 13, 21 |
| Q11 | Airbnb listing is live (checked 8 Dec 14:15: title "Photoshoot in London secret corners by Hadi, 5.0", figures of £100 and £500 per guest on the page). A portrait session, not couples, so no price comparison on this page. | none |
| Closing | Planning conversation only after booking, for the reason given: before booking, people ask about the location and the dress without being ready to secure the date. Confirms the 21 Sept and 25 Aug rules for this page. | 17, 19, FAQ 9 |

### Enquiry records for the VoC file (the couples' own words, on file)

- Selina and Marli, 22 Aug 2026: `22-08-26/email-selina-inquiry-reply.md` header (vision: glamorous black and white for their wedding site, "In the Mood for Love"); questionnaire answers in `08-09-26/email-selina-session-plan.md`; the reschedule note on heat in `02-09-26/email-selina-reschedule.md`.
- Michael and Carly, 4 Sept 2026: `04-09-26/email-michael-carly-inquiry-reply.md` header (Orlando; "soft launch"; first light for crowd-free streets; landmarks, British streets and a park; candids plus polished portraits; new to couples photography; four questions: availability, pricing, image count, turnaround).
- Kanaka and Prashant, 12 Aug 2026: `12-08-26/email-kanaka-inquiry-reply.md` ("Greenwich is where we first met... so want to do the photo shoot there"; "casual, relaxed, natural, easygoing"); the price pushback in `email-kanaka-pushback-reply.md`.
- Arijit and Raima, 21 Sept 2026: `21-09-26/email-arijit-raima-inquiry-reply.md` (Jersey City; pre-wedding shoot while visiting; "the first time you met is still the best memory").
- Samantha and Tony, 18 and 24 July 2026: `24-07-26/email-samantha-followup.md` (Miami; landmarks; "the day we met").
- Hedy and Omid, 2 June 2026: session log (San Francisco; Hedy studied in London where they started dating).
- Reviews from couples sessions: story bank L267-321 catalogue; Klaudia and Ivan ("incredibly easy and fun", on the page now); Darshan and Akshata (on the page now); #8 L278 ("I felt as if we were simply being ourselves in front of his lens").

### Still open before the Copywriter is dispatched

1. **Green-light on the outline** (section 7 heading table and FAQ list): approve as is, or name the rows to change.
2. **Title:** A `London Engagement Photographer, Couples Photoshoots | Hadi` (the brief's pick) or B `London Engagement Photographer, Documentary in Style | Hadi`.
3. **Two place names from Q4 to confirm:** "Sandstone District" and "East Garden" read like "St Dunstan in the East" (one place, number 22 in the locations post); "Pergola Gardens" like "Hill Gardens and Pergola" (number 17). The Copywriter names only the places Hadi confirms.
4. **One word from Q5:** "video, consultation calls on what to wear" is read as "video consultation calls" (the Zoom call after booking). If "video" meant a deliverable, say so.
5. **More photographs:** keep the 16 Oct card for couples sessions too (100 for £400, 200 for £650) with the smaller tier the 27 Nov decision requires (50 for £250 was the original ladder), or give the couples-session figures. Until then FAQ 8 says more can be bought and names no price.

## 10. Facts register

Every price, inclusion and condition the page may state. Anything marked **needed from Hadi** blocks the block that uses it (Copy Playbook gate 8).

| Fact | Status | Source |
|---|---|---|
| Couples, engagement and pre-wedding sessions from £680 | confirmed | canonical `presence-method-packages.md` L191 ("Pre-wedding shoot (60-90 min) £680 standalone"); decisions.md 5 Dec (prices on own service pages); sent email 4 Sept (`04-09-26/email-michael-carly-inquiry-reply.md`) |
| Up to 90 minutes of photography | confirmed | Hadi, 8 Dec 2026 (9b, Q5): "Includes up to 90 minutes of photography". Supersedes "60 to 90" (canonical L191, 4 Sept email) and the 90-minute minimum held with Kanaka (12 Aug) |
| Two to four nearby places in one area; the couple chooses the Westminster area or the Tower Bridge area; the two cannot be done in one 90-minute session | confirmed | Hadi, 8 Dec (9b, Q5) |
| 50 edited photographs, chosen from 300 to 400 proofs; more can be bought | confirmed | Hadi, 8 Dec (9b, Q5); 4 Sept email. Still not in the canonical file (decisions.md 16 Oct) |
| Proof gallery in 2 to 3 days; final gallery within two weeks of selection; one proof gallery and one final gallery, no partial delivery | confirmed | decisions.md 23 Aug (atomic delivery); 4 Sept email |
| Style and outfit guide | confirmed | canonical L193 ("Included all tiers"); 4 Sept email |
| Planning after booking: the questionnaire first, then the plan | confirmed | decisions.md 25 Aug |
| After booking: the questionnaire, then Hadi's recommendations (what to wear, where, which places, details), then a Zoom call if the couple wants more. Never before booking | confirmed | Hadi, 8 Dec (9b, Q5 and closing note); decisions 25 Aug, 21 Sept |
| No call before booking; the next step is the date | confirmed | decisions.md 21 Sept; CLAUDE.md non-negotiables |
| 48-hour weather check and exact start time | confirmed (process) | decisions.md 25 Aug flow |
| Bad weather: an alternative date, or a later time the same day | confirmed | Hadi, 8 Dec (9b, closing note). No charge stated; the Copywriter does not state one |
| 30% deposit holds the date | confirmed | Hadi, 8 Dec (9b, Q5): "To hold the day, they need to pay a 30% margin" |
| One look per 90 minutes; an outfit change costs 15 to 20 minutes | Hadi's counsel to Selina; not answered 8 Dec, so not a page rule (FAQ 3 may say one outfit suits 90 minutes only if Hadi confirms) | session log L100 (23 Aug) |
| Extending the session, price | **needed from Hadi** (not answered 8 Dec); block 24 says extra time can be added and names no price | 4 Sept email: "I will price it for you properly" |
| More photographs can be bought | option confirmed (Hadi, 8 Dec, Q5); the tiers for couples sessions and the smaller tier **needed from Hadi** (9b open item 5); FAQ 8 names no price until then | decisions.md 16 Oct, 27 Nov |
| Printing rights | **needed from Hadi** | old page; canonical lists "personal printing rights" on collections; the Selina "Your Photographs" clause (24 Aug) |
| No guests at a couples session unless added in advance, at an extra charge; an engagement ceremony is a different booking | confirmed | Hadi, 8 Dec (9b, Q5) |
| Session area: one area per session (Westminster area or Tower Bridge area named; Kew Gardens, Richmond Park and the Hampstead pergola also on his list, Q4). Any travel charge beyond central London | area confirmed; charge **needed from Hadi** (not answered) | Hadi, 8 Dec (9b, Q4, Q5) |
| Permits help | **needed from Hadi** (not answered 8 Dec); FAQ 5 blocked until answered | old page and FAQ only |
| Album design, retouching list, drone, sneak peek, make-up and transport | not confirmed on 8 Dec: **OUT** | old page only. Canonical: albums are an add-on (L164); the 48-hour sneak peek is an add-on outside Glow and Odyssey (L182); drone only where the law allows, not central London (elopement brief) |
| Pre-wedding shoot included for wedding couples in the top collections | confirmed (Hadi, 8 Dec, Q6: "yes"); canonical names The Glow and The Odyssey, but the live pricing page lists London £1,400, UK £3,200, destination £4,200 (decisions 5 Dec), so FAQ 10 says "included in my larger wedding collections" and links to the homepage without naming one until Hadi names which live collections carry it | canonical L81, L111; customer-facing word is "collections" (banned-words.md) |
| Over 550 five-star reviews across platforms (GBP shows 98) | confirmed | decisions.md 5 Dec |
| Twenty years as a photojournalist | confirmed | prep-homepage-brief "Settled (Hadi, 6 Dec, later)" |
| Ten years photographing London | confirmed | brand foundation Specialty, locked 1 June (decisions.md) |
| Featured in The Wall Street Journal, 26 Jan 2023 | confirmed; it was a portrait shoot, not a couples session, so the page says only "featured in The Wall Street Journal" | `24-08-26/press-assets.md`; Hadi, 6 Dec and 8 Dec (9b, Q10) |
| Tower Bridge area: rush hour at 6:45; afternoon into golden hour better there | Hadi's words | quality-log.md L48 (4 Sept) |
| Westminster and South Bank, Saturday early evening: very busy | Hadi's words | current-priorities.md L257 (14 Sept block) |
| Places Hadi names: Tower Bridge, Westminster, Kew Gardens, Richmond Park; two more pending confirmation (St Dunstan in the East? Hill Gardens and Pergola?). Busiest: Tower Bridge, the Westminster Bridge area, St James's Park. The archway opposite Big Ben by Westminster Bridge has people queuing through the day, so the time is agreed in advance. Best places chosen with the couple by season and hour | Hadi's words, 8 Dec (9b, Q4); the two unconfirmed names stay off the page | 9b, Q4 |
| Who books and why: mostly from abroad, marking a new chapter; save-the-dates and the wedding website; just for the two of them; London as the first place after the engagement; a keepsake of a year or two lived here; Londoners for the engagement ceremony itself (Nikah as the example) | confirmed | Hadi, 8 Dec (9b, Q1) |
| The awkward worry, in couples' words: "We are awkward in front of the camera. This is our first time being pictured / doing a professional photo shoot"; weather worry too | confirmed (verbatim as reported by Hadi) | Hadi, 8 Dec (9b, Q3) |
| Airbnb Services listing live, a portrait session (not couples), 5.0 | checked 8 Dec | https://www.airbnb.co.uk/services/521391 ; Hadi, 8 Dec (9b, Q11) |
| Video | wording locked; Q5's "video, consultation calls" is read as video (Zoom) consultation calls after booking, not a video deliverable (9b open item 4) | canonical L151-154: "some of my collections include short reels and highlights"; full video via trusted videomakers, details in planning |
| Payment plans | not for this page | canonical L221 |
| £650 | never on the page | a one-off community test (15 June), not a price |
| "Grace collection" | not on the page until defined | used with Selina; not in the canonical file |

---

## Recommendations (the two decisions this brief needs)

**Recommendation A: APPROVED by Hadi, 8 Dec 2026 (9b, Q9: "yes, one page for engagement couples and pre-wedding shoots"). Recommendation B: not yet addressed; stands as the plan.**

```
RECOMMENDATION A: Keep engagement, pre-wedding and couples sessions on this one page, with "pre-wedding photoshoot London" carried by its own H2 (block 5) and FAQ 6, and the pre-wedding blog post kept for the informational "why do one" searches.
EVIDENCE: one product and one price (canonical L191: the pre-wedding shoot is the £680 session; the 4 Sept email sells the same session to an engaged couple). Google clusters pages whose main content is very similar and shows one [G, canonicalization doc]; doorway policy warns against substantially similar pages built for similar queries [G, spam policies]; Mueller: spend the energy on one fantastic page rather than unnecessary duplication [G, 22 Sep 2025]. The commercial pre-wedding phrases have no page of their own today: "pre wedding photography london" 200 impressions, 90d, UK, homepage 89%, this page 0%. One ranking competitor treats the two as the same session.
EXPECTED EFFECT: conservative, this page starts appearing for the pre-wedding London set (from 0); expected, 25% share by day 60; aggressive, the larger share by day 90.
EFFORT: none beyond the rebuild (one H2, one FAQ, one link).
CONFIDENCE: medium (Google docs on duplication; correlational on the rest).
RISK AND REVERSIBILITY: two-way. Risk: "pre-wedding" couples may expect a separate page; a separate page later would need its own distinct content to avoid the duplication problem.
MEASURE: cannibal on the pre-wedding London set, UK, 28 days, weekly.
JUDGE ON: 90 days after ship (17 Mar 2027 if ship is 17 Dec).
```

```
RECOMMENDATION B: Ship the page and the link package (L1 to L9) in one deploy, keep the homepage couples H2 until the four-week condition (L11) is met, then request indexing for this page, the homepage and the three posts.
EVIDENCE: the intended owner holds 11% of the engagement pair and 32% of the couples primaries in 90d, UK, while the homepage holds 58% of each; the couples guide and the pre-wedding post have no in-body link to this page; the homepage's "pre-wedding photoshoot in London" link points at the post. Anchors are a relevance signal and important old links should point at the destination directly [G, links doc; Mueller via canon §4]. One change at a time [G, site move doc]: the link package is part of this one change.
EXPECTED EFFECT: conservative, the share moves to this page without a position change by day 90; expected, this page is the most-shown URL on the engagement pair and couples primaries by day 90; aggressive, a page-2 position on "couple photoshoot london".
EFFORT: Copywriter deck and preview ~1 day; Jodie links, tags, deploy, IndexNow ~2 h; Hadi Request indexing 10 min.
CONFIDENCE: medium (the same play is running on the elopement page, unjudged until 6 Mar 2027).
RISK AND REVERSIBILITY: two-way; same URL. Risk: the homepage's couples clicks (9 in 90d) dip before this page earns them; the couples H2 and block stay to cover it.
MEASURE: the weekly commands in section 8.
JUDGE ON: 90 days after ship.
```

---

## Sources

- [G] Google, Search Console data anomalies (checked 8 Dec 2026): https://support.google.com/webmasters/answer/6211453
- [G] Google, Performance report (impressions, position): https://support.google.com/webmasters/answer/7042828
- [G] Google, Canonicalization: https://developers.google.com/search/docs/crawling-indexing/canonicalization
- [G] Google, Spam policies (doorway abuse): https://developers.google.com/search/docs/essentials/spam-policies
- [G] Google, Links crawlable and anchor text: https://developers.google.com/search/docs/crawling-indexing/links-crawlable
- [G] Mueller on multiple pages and unnecessary duplication, 22 Sep 2025, via SEJ: https://www.searchenginejournal.com/google-answers-seo-question-about-keyword-cannibalization/556472/
- [S] Zyppy title-rewrite study; FirstPageSage CTR; Ahrefs ranking timeline (via `.claude/skills/seo-playbook/SKILL.md` §0 to §3)
- Playbook: `.claude/skills/seo-playbook/SKILL.md` gates 1 to 6; `references/gsc-ga4-data-reading.md` §7 rules 1, 5, 8, 9, 13, 15; `references/expert-seo-canon.md` §2 to §4
- Copy rules this brief writes inside: `.claude/skills/copy-playbook/SKILL.md` gates 2, 7, 8, 10, §7; `banned-words.md`; `voice-refined-dreamer.md`
- Maddie Mae: High-Ranking Content Creation Template (keyword, cannibalisation, intent, competition, meta, outline order); Home Page Copy/Flow Template (required blocks; H1 with one clear reason)
- Competitor pages fetched 8 Dec 2026: https://horaczko.co.uk/london-engagement-photographer/ ; https://alondonphotographer.com/engagement-photoshoot-london/ ; https://www.chrisboland.com/london-couple-photoshoots/ ; https://helen-abraham-ldl2.squarespace.com/engagement-shoot-london ; https://andreeatufescu.squarespace.com/london-engagement-photography ; https://photosbykishen.co.uk/pre-wedding-shoots . Search listings seen (not read as competitors): Giggster, Peerspace (London engagement photographers list: an authority target for R5), WPJA, Snappr, mywed, Bridebook, Airbnb Services, Fiverr.
- Our files: `08-12-26/cannibalisation-audit-8-dec.md` (C1, C3, C4, C9, R1, 7b); `05-12-26/keyword-research-elopement-engagement.md` §1 to §9; `05-12-26/prep-elopement-page-v2.md` (format); `06-12-26/prep-homepage-brief.md` §3, §8 and Hadi's answers; `06-12-26/heading-phrase-pass.md` (heading rule); `story-bank.md` L61-79, L168-190, L267-321, L325-371; `04-09-26/email-michael-carly-inquiry-reply.md`; `24-08-26/press-assets.md`; `context/decisions.md`; `memory/session-log.md`; `memory/quality-log.md`.
- Data: `tools/seo_data.py` (queries, cannibal with `--limit 1000`, page-groups, pages, trend), UK, windows as stated. Autocomplete: Google UK suggest endpoint (`hl=en-GB`, `gl=gb`), 8 Dec 2026.
