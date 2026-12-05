# Page brief: Elopement page v2 (`/elopement-photography-london`)

SEO Expert, Workflow B. 5 Dec 2026. Internal brief, not customer-facing copy. The copywriter drafts from this under the Customer-Facing Copy Protocol (prep doc `prep-elopement-engagement-pages.md` is Step 2; this brief is its SEO half). Nothing on the live site or in `27-11-26/rebuild/` was changed.

**Data notes (read before any number below).**
- All Search Console numbers pulled today through `.venv/bin/python tools/seo_data.py`. Default window: 4 Sep to 2 Dec 2026 (90 days), UK (`gbr`), web search. Position = average topmost position per impression; image packs and AI Overview citations count as position 1. Positions print only at 129+ impressions in 90 days (10 a week); below that the row says "low sample".
- 16-month figures (5 Aug 2025 to 2 Dec 2026) cross Google's logging error of 13 May 2025 to 27 Apr 2026 (impressions, CTR, position mis-logged; clicks fine) and the mid-Sept 2025 `num=100` change. They are context only, never a ranking.
- Google's anomalies page checked today: nothing new after 27 Apr 2026 affects Web search (entries since then are Discover and the Generative AI report). FAQ rich results stopped showing on 7 May 2026, so an FAQ block earns nothing as a rich result; it is there for readers and for AI answers.
- Scale: the whole site had about 30 UK organic clicks in 90 days. The elopement queries below produced 1 UK click in 90 days. Everything here is direction, not magnitude.
- Map pack: Search Console mostly does not record it. I could not observe a live UK results page (my search tool is US-only). Hadi to check (Recommendation 4).

**The one finding that frames everything:** the elopement page has had **0 UK impressions in 90 days** and 51 impressions worldwide in 16 months, mostly brand searches. It is indexed and canonical to itself (URL Inspection API today: "Submitted and indexed", last crawled 5 Dec 2026 12:06 UTC, Google canonical = this URL). So this is not a technical block. Google simply never treats this page as the answer for elopement searches; the homepage, the how-to-elope guide and the pricing page take them instead. The old elopement URLs that once got impressions (`/london-elopement-photography`, 550 worldwide in 16 months; `/london-elopement-photographer`, 254) now 301 here, so whatever they earned should consolidate, but the page starts close to zero.

---

## 1. Keyword table

Published UK volume: **none exists in any public source for a London elopement term** (Ahrefs, Semrush, Keyword Planner are behind logins; research doc section 2). The only published figures are US/global for the parent term ("elopement photographer" 18,000/mo US, difficulty 11, azuqe.com Oct 2026; geo-unstated 2,400 to 3,600). For London, our own impressions are the demand floor: they count only searches where we appeared at all.

| Role | Query | UK, 90 days: impressions / clicks / position | All countries, 90 days | 16 months, all countries (anomaly caveat) | Autocomplete (UK, 5 Dec) |
|---|---|---|---|---|---|
| **Primary** | elopement photographer london | 214 / 0 / 21.6 (homepage share 191 of 395 across pages, see section 2) | 219 / 0 / 21.6 | 764 / 7 / context only | yes; suggests "london elopement packages", "wedding photographer london price" |
| Primary (same intent) | london elopement photographer | 189 / 0 / 33.9 | 253 / 0 / 35.8 (US 56, low sample) | 966 / 3 / context only | yes |
| Secondary | elopement wedding photography london | 51 / 0 / low sample | 51 | 133 | not checked |
| Secondary | elopement photographer uk | 30 / 0 / low sample | 30 | 82 | "can you elope in the uk" |
| Secondary | destination elopement photographer uk | 10 / 0 / low sample | 10 | n/a | no |
| Secondary (video) | elopement photography and videography; elopement photo & video team | 37 and 24 / 0 / low sample | 38 and 24 | n/a | no |
| Head term, not a target | elopement photographer | 135 / 0 / 66.2 | 137 / 0 / 65.8 | 1,214 / 0 | n/a |
| Style word | documentary wedding photographer london | 7 / 0 / low sample | 7 | 48 | Google rewrites "reportage" to "documentary"; "documentary style wedding photographer london" suggested |
| Style word | natural wedding photography london | 29 / 0 / low sample | 29 | 30 | "candid" is the couples' word, "unposed" is rare |
| Style word, not usable | intimate wedding photographer | 57 / 0 / low sample (homepage) | 57 | 101 | Hadi banned "intimate" on these pages (prep line 75). Do not chase. |
| Owned elsewhere | elopement packages in london | 0 UK | 56, all US (best-places blog 55, pricing 2) | 379 | "london elopement packages", "london elopement all inclusive" |
| Owned elsewhere | london elopement / elope in london / elope to london / eloping in london | 20 / 5 / 1 / 2 (1 click on "london elopement", best-places blog) | 39 / 18 / 28 / 17 | 232 / 152 / 61 / 62 | "can you elope in london", "how much does it cost to elope uk", "how to get married in london as an american / as a foreigner" |
| Owned elsewhere | micro wedding photographer london | 23 / 0 / low sample | 26 (homepage 15, micro blog 11) | 77 | "intimate wedding photographer london" |
| Venue names | Old Marylebone Town Hall, Chelsea Old Town Hall + "wedding photographer" | 0 impressions for us in 90 days | 0 | 0 | both exist as autocomplete ("old marylebone town hall wedding photography", "chelsea old town hall wedding photography") |
| Question phrases | how much does an elopement photographer cost; how to get married in london as a foreigner; can you elope in london; what is elopement photography | 0 for us | 0 | 0 | all present in UK autocomplete (research doc section 3) |

Monthly trend, UK, "elopement photographer london" (threshold ~43 impressions a month): Sep 2026 52 imp at 6.1, Oct 56 at 5.8, Nov 100 at 32.5. "london elopement photographer": Jul 63 at 20.4, Aug 48 at 20.3, Nov 113 at 39.8. Last 28 days vs previous 28 (UK): "elopement photographer london" 46 to 105 impressions, position 5.7 to 37.9, 0 clicks both periods. Reading, labelled as inference: the Sep/Oct "position 6" on about 50 impressions a month with zero clicks fits an image-pack appearance (every URL inside an image pack reports position 1 or the pack's slot), not a blue-link ranking. The November doubling of impressions at a worse average is consistent with the site appearing deeper for more searches (and possibly our own checking), not a loss. Neither is a ranking event; both are low volume.

Market note: the US is the second audience. US searches in 90 days: "london elopement photographer" 56, "elopement packages in london" 56, "elope to london" 25, "elope in london" 17 (all low sample). Matches Hadi's reader: "mostly from overseas" (prep line 8). The page should be written for couples abroad first; we measure in the UK because UK is where positions are readable.

**Primary:** "London elopement photographer" (both word orders are one intent; Google shows the same pages for both). **Secondaries:** elopement photography London (URL and H2), elopement photographer UK, elopement photography and videography (one honest line), documentary style. **Not on this page:** "packages" (pricing page), "how to elope / elope in London" (guide), "best places to elope" (best-places guide), "micro wedding" (micro blog), "intimate" (banned).

---

## 2. Cannibalisation check

Tool: `cannibal --match "elop|elope" --days 90 --country gbr`.

| Query (UK, 90 days) | Pages Google shows today | Owner after this round |
|---|---|---|
| elopement photographer london (395 imp across pages) | homepage 191 (48%, position 15.4); how-to-elope guide 93; pricing 42; blog index 29; engagement page 19; gallery 10; presets 9; shop 2. **Elopement page: 0** | elopement page |
| london elopement photographer (314) | homepage 151 (48%, 25.1); guide 64; pricing 47; blog index 30; gallery 11; engagement 7. **Elopement page: 0** | elopement page |
| elopement wedding photography london (56) | homepage 28, pricing 13, guide 6, blog index 4, best-places 3, engagement 2 | elopement page |
| elopement photography packages (20) | pricing 16, homepage 4 | pricing page (keep) |
| london elopement / elope in london / elope to london / eloping in london | best-places guide and how-to-elope guide only | guides (keep) |
| micro wedding photographer london (26, all countries) | homepage 15, micro blog 11 | micro blog (keep) |

By the playbook's test this is real cannibalisation, not just two URLs: same intent, six or seven pages splitting impressions on the two primaries, and the intended page absent. Why the others win (from the files):
- **Homepage**: title "London Elopement & Wedding Photographer | Hadi Photography", H1 "London Elopement & Wedding Photographer", H2s "LONDON ELOPEMENT PHOTOGRAPHY for COUPLES WHO WANT more THAN A PHOTOGRAPHER", "Your London Elopement wedding photographer!". Plus the most links and age.
- **Sitewide footer**: the tagline "Elopement Wedding photographer" (footer_13) links to `/` on all 27 pages. That is 27 internal links telling Google the homepage is the elopement page.
- **How-to-elope guide**: its URL slug is `london-elopement-photographer-the-complete-guide-...` (title already changed to "How to Elope in London"). Its only in-body link to the elopement page is broken: "See the full elopement photography experience →" points at `_wp_link_placeholder`.
- **In-body anchors pointing at the homepage instead of the elopement page**: best-places guide "London elopement and wedding photographer" → `/`; micro-wedding post "elopement" → `/`; wedding-photographer guide "elopement photographer" → `/`; pricing page "London Elopement Photographer Cost - Transparent Pricing" (image link) → `/`.
- **Gallery** title "London Elopement Photography Gallery | Hadi Photography" (H1 just "Gallery").
- **Elopement page itself**: H1 "Elopement Photography in London", H2 under it "Everything about elopement photography in London, how it works, resources & guides" (reads like a guide), and ~1,290 words shared with the engagement page (research doc section 4).

**Exact changes to the other pages (links and titles only, nothing more):**

| Page | Change now (ships with the elopement page) | Later |
|---|---|---|
| Footer, all 27 pages (footer_13) | Re-point "Elopement Wedding photographer" from `/` to `/elopement-photography-london`. Text can stay. | Revisit wording at the homepage step. |
| How-to-elope guide | Replace the `_wp_link_placeholder` href with `/elopement-photography-london`; anchor "London elopement photographer" (copywriter fits it into the existing sentence). Keep URL, title, H1. Note for copywriter: the same paragraph says "the next step is a conversation", which breaks the 21 Sept no-pre-booking-call rule. | None. Do not change the slug: a redirect on a URL three days after a migration is a needless risk. |
| Best-places guide | Re-point "London elopement and wedding photographer" from `/` to `/elopement-photography-london`; anchor becomes "London elopement photographer". | None. |
| Micro-wedding post | Re-point the "elopement" link (currently to `/`) to `/elopement-photography-london`, anchor "London elopement photography". Josh and Catherine section links to the elopement page once. | None. |
| Wedding-photographer guide | Re-point "elopement photographer" from `/` to `/elopement-photography-london`. | None. |
| Pricing page | Re-point the "London Elopement Photographer Cost" image link from `/` to `/elopement-photography-london`. Title and H1 stay ("London Elopement Packages"): pricing owns "packages". | None. |
| Gallery | Title to "Wedding and Elopement Photography Gallery \| Hadi Photography" (drops "London Elopement Photography" from the lead). | None. |
| Blog index | No change. Its impressions come from listing the guides. | None. |
| Homepage | No title or H1 change now (decision of 5 Dec: elopement first, homepage last). Its body already links "London elopement photography" to the page; leave. | At the homepage step (2 to 4 weeks after engagement): title and H1 lose "Elopement", one link "London elopement photographer" → elopement page from a short elopement block. See decision for Hadi below. |
| Engagement page | Remove any elopement wording when its own rewrite ships (it currently draws 19 and 7 impressions on the primaries). | Engagement step. |

Sitewide boilerplate to fix in the same release (copy, not SEO, but it sits on this page): the menu tagline "Intentional, artful wedding & elopement photography in London, Dubai and beyond..." (Dubai is out; "intentional", "artful" style) and footer_14 ("Artful, cinematic... moody... timeless") both contain retired or banned words. Copywriter supplies one replacement line each; they change on every page.

---

## 3. Search intent, in plain words

- **"london elopement photographer" / "elopement photographer london"**: a couple who has decided to marry small in London and is now choosing the person. Mostly abroad (US is our second market; Hadi: "mostly from overseas", prep line 8), researching weeks or months ahead, busy, often without knowing how a London elopement works legally. They want, in this order: photographs of real couples in London that are about the couple, the style in a word, a price, proof he knows the town halls and the places, and someone who will organise it. The ranking pages are all single photographers' service pages or one real elopement (research doc section 5; Diana V page fetched today). No directories in the top results the research doc recorded.
- **"elopement photographer uk" / "destination elopement photographer uk"**: same couple, wider map (Durdle Door, Lake District, Isle of Skye). Small volume; served by one section and an FAQ, not a separate page.
- **"elopement photography and videography"**: wants both from one booking. Honest answer: Hadi photographs; trusted videomakers work alongside him (decision 21 Sept). One line plus one FAQ.
- **"how to get married in london as an american / as a foreigner"** (autocomplete, no impressions for us): informational, the how-to-elope guide's job. The elopement page answers it in short (an FAQ and the "from abroad" section) and links to the guide. This is the clearest gap competitors leave.

---

## 4. Competition read

Fetched today: Diana V (`/london-elopement-photographer`, service page), Photos by Kishen (`/elopement-photographer`, service page), Ami Robertson (`/micro-wedding-photographer-in-london`, service page), Olly Knight (homepage, to check for an elopement page), Peerspace UK "Top 5 Elopement Photographers in London" (listicle, dated 27 Jul 2026). Limit: I could not reproduce the UK results page; these come from US web search plus the research doc's UK list. Treat ranking order as unverified.

| Page | Type | H1 | Words | Prices | Places named | Style words | FAQ | Reviews on page |
|---|---|---|---|---|---|---|---|---|
| Diana V | service | "Relaxed Elopement and Town Hall Wedding Photographer London" | ~1,000 to 1,100 | £750 weekday / £850 weekend for 2h, +£200/h, film £70 | Old Marylebone, Chelsea Old, Islington, Camden town halls; rain spots (pubs, stations) | relaxed, candid, natural, non-posy | 9 (time needed at a registry office; how do you work; film; witness; booking and a chat; how many photos; how soon; black and white; rain) | 2 |
| Photos by Kishen | service | "Elopement Photographer in London" | ~650 to 700 | none | none in copy (alt text only) | intimate, spontaneous, timeless | 0 | 1 + a Google stars graphic |
| Ami Robertson | service (micro + elopement) | micro weddings and elopements in London | not counted | £850 1.5h (weekday), £1,350 3h, £1,700 5h; "30 guests or fewer" | Marylebone, Islington, Hackney town halls, Southwark register office, Asylum Chapel, Bloomsbury Hotel and more | (not reported) | 0 | (not reported) |
| Olly Knight | homepage | n/a | n/a | full day from ~£2,500 (per Peerspace) | Trinity Buoy Wharf | documentary, no posing | n/a | n/a |
| Peerspace listicle | curated list | Top 5 Elopement Photographers in London | long | Pullen from £1,500; The Snapper £350 2h weekday; notice £46.50pp; registrar £62; City of London permit £245 for 2h | many | n/a | n/a | n/a |

**Corrections to the research doc's table:**
- Olly Knight's site has no elopement page and no short package (homepage fetched; Peerspace says full day only). His result for the query is the one real-wedding story the doc describes, so the doc's "real elopement as a story" stands; a short-coverage comparison should not cite him.
- "Lloyd Richards" could not be found as a London elopement photographer (two searches). The nearest matches are Harry Richards (WPJA, North London, small weddings and elopements) and a Lloyd Richard in Hampshire. Treat that row of the doc as unverified.
- Diana V confirmed as recorded, with more detail: 9 FAQs (not "9 questions" of the same set), ~150 images for 2 hours plus ~50 per extra hour, 48-hour sneak peek, full delivery within 6 weeks.
- Price band confirmed and widened: short London elopement coverage runs £350 (The Snapper, weekday) to £1,500 (Pullen, minimum) for about 2 hours; Ami Robertson £850 to £1,700. Hadi's "from £1,400" sits at the upper end; the page has to earn it with planning and proof, not hide it.
- A curated list exists and is current (Peerspace, July 2026). Whitespark 2026 ranks presence on curated "best of" lists as the top AI-search visibility factor [S, survey]. Hadi is not on it.

**Everyone covers:** named London town halls (Old Marylebone and Chelsea Old most often); a relaxed / candid / no-posing line; 2 hours as the base unit with extra hours; witness question; booking steps.
**Nobody covers well (our gaps to own):**
1. Couples marrying from abroad: none of the fetched service pages covers it (Diana V and Kishen: "not covered"; Ami Robertson: not covered). Only the Peerspace listicle states notice and residence rules.
2. Legal steps beyond "two witnesses".
3. Crowds and time of day at named places (Diana V only "off the beaten track").
4. Delivery count and timing (Diana V only).
5. Reviews: no page shows more than 2. We can show 550+ as a number and 5 or 6 on the page.
6. Planning handled for you (permits, vendors, timeline, make-up and transport): only Pullen, and only via the listicle.

**FAQ questions the ranking pages answer:** how much time for a registry office wedding; will you be our witness; how many photos and how soon; what if it rains; do you help with posing; can we book short coverage; how far ahead to book; how do we book. Cost ("how much does an elopement photographer cost in London") is answered by Peerspace and directories, not by photographers.

---

## 5. Meta title and description

Draft wording for the copywriter to confirm under the protocol; Google rewrites ~61% of titles and ~63% of descriptions [S, Zyppy / Ahrefs], so these are suggestions to Google, not settings. No snippet A/B reading is possible at our volume (playbook gate 1: we sit beyond position 10 on both primaries).

| | Option A (pick) | Option B |
|---|---|---|
| Title | `London Elopement Photographer \| Documentary Style \| Hadi` (56 characters) | `London Elopement Photographer, 550+ Five-Star Reviews \| Hadi` (60) |
| Description | `London elopement photographer for couples who want photographs of the two of them, not the postcards. Documentary style, from £1,400. 550+ five-star reviews.` (157) | `Eloping in London from abroad? I plan the day with you, from permits to places, and photograph it in a documentary style. From £1,400. 550+ five-star reviews.` (158) |

Why A: the keyword leads both lines; "documentary" is the style word UK couples use (Bridebook 2026; autocomplete rewrites "reportage" to it) and matches the GBP lead line locked 5 Dec; "not the postcards" carries Hadi's couples' own objection ("hate those touristy images", prep line 37); the reviews number sits in the description where it has room. B's description is the stronger promise for overseas couples but does not open with the keyword; keep it as the fallback if Hadi prefers the planning angle. Brand: "Hadi" not "Hadi Photography" to stay under 65; the full name is in the schema and on the page.

---

## 6. Outline, mapped to the existing blocks

Block ids from `els.py` on `27-11-26/rebuild/elopement-photography-london.html` (current word counts in brackets). The page keeps its section order and photographs; each block gets its own new text. Where the length must change a lot, it says so (that block then converts to flowing layout, one section at a time, per the 27 Nov rule). No sentence may repeat the homepage, engagement page or blog (prep line 76). Banned words: prep line 75. Every fact below that is marked **HADI** must come from Hadi before drafting.

**H1** (hero_2 [4w] → about 6 to 9 words; check it wraps to two lines on a phone): the primary keyword plus one plain reason. Two shapes for the copywriter: (a) "London Elopement Photographer" + a documentary-style clause; (b) "London Elopement Photographer" + a "photographs of the two of you, not the landmarks" clause. Source for (b): prep line 37. My pick: (b) for the H1 because the title already carries "documentary".
**Subhead** (hero_4 [12w] → 10 to 14w): who it is for (couples coming to London, often from abroad) and that he plans it with them. Source: prep lines 30 to 32. Replaces the guide-like "Everything about elopement photography...".

| # | Block (ids) | Purpose | Phrase it carries | Hadi input / quote to draw on | Length to fit | Links |
|---|---|---|---|---|---|---|
| 1 | the-most-important-moments_1, _3, _4 (H2 8w, 50w, 142w) | Opening: who elopes with Hadi and what he does for them. Primary keyword in the first 100 words. | "London elopement photographer"; "elopement photography in London" | Prep lines 30 to 33 (overseas, London connection, busy professionals, family elsewhere); twenty years of photojournalism as fact | Keep ~190w total; the 142w block can shrink to ~110w | none |
| 2 | moments_5 to _34 (six numbered jump items, H3 2-9w + 8-10w) | Jump list to the new sections | section names | none | Keep: six items, same lengths | in-page anchors |
| 3 | why-we-do-it_0, _1 (H2 10w, 102w) | The style, in one plain section: documentary, and what that means for the couple on the day (shown, not taught) | "documentary style" (once in H2) | Story bank line 600 ("Most people notice the kiss... I notice the half-second before that"); prompt-direction decision 12 Jun (show, never teach) | Same (~100w) | none |
| 4 | your-memories_1, _2, _3 (H2 8w, 91w, H3 23w) | What couples tell Hadi they do not want: touristy images; what they do want: photographs about them, London as part of their story | (no keyword needed) | Prep line 37, verbatim source | Same | none |
| 5 | you-re-in-the-right-place_4 to _10 (two H2s, four H3 5-17w, sign-off) | "This is for you if": four short lines matching the ICA | "elope in London" once | Prep lines 30 to 33 | Same; four lines of 6 to 15w | none |
| 6 | elopement-experience-reviews_0 to _3 (one large review, 37w) | First proof, aimed at couples abroad | none | Review #12, story-bank line 285 ("Being from the USA, it took faith and trust to hire a random person from another country...") **HADI: #12 is currently on the proposal page; move it here or pick another** | ~35w | none |
| 7 | capturing-your-timeless-love_0 to _2 (H2 10w, 14w, button) | Mid-page action: check your date | none | No call offered (21 Sept rule) | Same | → /contact |
| 8 | our-strengths_0 to _6 (33w + H2 + five 1-3w labels) | Five facts strip, replacing "Cinematic Moody Style" etc. | none | Twenty years a photojournalist; 550+ five-star reviews; featured in The Wall Street Journal (26 Jan 2023, `24-08-26/press-assets.md`); ten years photographing London; planning handled | Same: five labels of 2 to 4 words, intro ~30w | none |
| 9 | elopement-photography-reviews (three reviews ~30w each) | Second proof block | none | Keep Carolos & Athena and Tannaz & Chris (both describe a wedding day); third: review #3, story-bank line 308 ("I always felt like I was in expert hands, and I'm an editor at a major U.S. publication"). **HADI: Klaudia & Ivan, elopement or engagement? These three currently also sit on the engagement page; each review lives on one page only.** | Same | none |
| 10 | hadi-elopement-experience_4, _5 (label 4w, H2 15w) | Section header for "how a London elopement works with Hadi" | "London elopement" | none | Same | none |
| 11 | our-approach-sticky_2, _3 + our-approach 01 (H2 13w, 65w; H3 6w + 76w) | What the day looks like: the two shapes (full day with getting ready, ceremony and the city; or a vow exchange in front of a place they love, sometimes after marrying at home) | "elopement photography in London" | Prep line 35, verbatim source | Sticky 65w; item ~80w | none |
| 12 | our-approach 02 (H3 7w + 91w) | Where in London: the town halls by name, then the places for portraits after | "Old Marylebone Town Hall", "Chelsea Old Town Hall" | Places Hadi named (prep line 39 list, plus the best-places guide). **HADI: crowds and best time of day for each named place, his words only (quality log 4 Sept: never invent conditions on the ground)** | ~90w | → best-places guide, anchor "best places to elope in London" |
| 13 | our-approach 03 (H3 10w + 147w) | Marrying in London from abroad: two routes (give notice and marry here, or marry at home and exchange vows in London); notice of marriage is given by the couple, Hadi guides them through it | "elope in London" once | Hadi's 5 Dec facts (couple gives notice, with his guidance); legal facts to be copied from gov.uk, not memory, and linked | ~110 to 140w | → how-to-elope guide, anchor "how to elope in London"; out → gov.uk notice of marriage page |
| 14 | our-approach 04 (H3 6w + 140w) | Elopements beyond London: South Coast of England, Durdle Door, Lake District, Isle of Skye | "elopement photographer UK" | Hadi's 5 Dec list; never say he has stopped doing any | Shrink to ~80w | → pricing, anchor "UK and destination elopement prices" |
| 15 | your-love-story-authentically_0 to _2 (H2 6w, H3 14w, 101w) | The real wedding: Josh and Catherine. They met in London, moved to the US, came back because "it was where they met"; their photographer cancelled the day before; Hadi stepped in. Fresh wording; the blog has the long version | none | Story-bank lines 422 to 445; quote "London had a special place in their heart. It was where they met." (line 445). **HADI: venue and year (story bank marks both "to confirm")** | ~100w | → micro-wedding post, anchor "Josh and Catherine's London wedding" |
| 16 | what-we-stand-for_0 to _12 (H2 + six 1-3w labels with 2-4w lines) | What Hadi handles: permits, notice-of-marriage guidance, vendors, timeline, locations, make-up and transport | none | Hadi's 5 Dec facts. Make-up and transport "in the most complete collection" (**HADI: its name, which may change**); drone only where the law allows, not central London | Same: six short labels. Replaces "Authenticity" and "Your day, your way!" (banned) | none |
| 17 | elopement-booking-process 01 to 04 (H2 8w; 57w, 49w, 34w, 62w) | Four steps: message with your date; secure it (proposal and deposit); plan together after booking; the day | none | No pre-booking call (21 Sept); post-booking planning questionnaire (25 Aug decision) | Same lengths | step 1 → /contact |
| 18 | large-quote_0, _1 (25w) | A line from Hadi | none | Story-bank line 600 if not used in block 3; otherwise line 37 of the prep doc | ~20w | none |
| 19 | what-make-our-work-different_0 to _13 (H2 10w, intro 32w, six H3+p pairs 16-36w) | Delivery and what you receive: how many photographs, how soon, preview, gallery; rain plan; video by trusted videomakers | none | **HADI: delivery count and turnaround for elopements** (not in any canonical file; competitors state ~150 for 2h and 4 to 6 weeks); rain: current FAQ 07 facts; video wording from the 21 Sept decision | Same structure, six pairs | none |
| 20 | how-much-does-it-cost-to-elope-in-london_1, _2 (H2 9w, 119w) | Cost in London: from £1,400, what that covers, link to pricing | "how much does it cost to elope in London" (existing H2, keep the question form) | Canonical price. **HADI: hours included at £1,400** | Shrink to ~70w | → pricing, anchor "London elopement packages and prices" |
| 21 | how-much-does-it-cost-to-elope-in-uk_1, _2 (H2 11w, 83w) | UK from £3,200, destination from £4,200 | none | Canonical prices. **HADI: is travel still included at both? (current copy says yes)** | ~60w | → pricing |
| 22 | how-much-does-it-cost-to-elope-in-uk_4, _5 (H2 6w, 110w) | How many hours do we need | none | **HADI: the current "6 to 10 hours average" claim: true?** | ~80w | none |
| 23 | brand-bio-1_0 to _3 (39w) | Bridge line to pricing and the guides | none | none | Same | → pricing; → how-to-elope guide |
| 24 | how-we-can-help_3 to _11 (H2 10w; three H3+p 34-54w) | Three planning guides, one line each | guide titles | none | Same | → "how to elope in London" (guide); → "best places to elope in London"; → "micro wedding photographer in London" (micro post) |
| 25 | faq-1 + nine questions (answers 60-162w) | FAQ, below | question phrases | below | Answers 40 to 80w each; nine slots exist, a tenth needs one added block | as listed |
| 26 | simple-cta_0 to _6, get-in-touch_7 to _13 | Close: send your date | none | No call; "Forever Begins Here", "dream day" go (banned register) | Same | → /contact, → /london-elopement-packages ("photography packages" button: anchor "London elopement packages"), → /gallery |

**FAQ (ten; nine slots exist, add one):**
1. How much does a London elopement photographer cost? (from £1,400; UK £3,200; destination £4,200; link pricing) [ranking pages + autocomplete]
2. We live abroad. How do we get legally married in London? (notice, residence, or marry at home and exchange vows here; Hadi guides; link guide and gov.uk) [Hadi uniquely; autocomplete "as an american / as a foreigner"]
3. Do we need witnesses, and can you help? (two witnesses required; **HADI: can he or his assistant act as one?**) [ranking pages]
4. Where can we elope in London? (town halls named; places; link best-places guide) [ranking pages]
5. Will it be crowded, and what time of day is best? (**HADI's words only**) [nobody covers]
6. How many photographs do we receive, and how soon? (**HADI**) [ranking pages answer; we answer precisely]
7. What if it rains? (two backup plans, sheltered spots) [ranking pages]
8. How many guests can we have? (around 30 is typical; more is fine; a guide, not a rule) [replaces the contradictory FAQ 04 and 08]
9. Do you photograph elopements outside London? (South Coast, Durdle Door, Lake District, Isle of Skye; from £3,200) [secondary keyword]
10. Can we have video as well? (trusted videomakers alongside Hadi; details in planning) [61 UK impressions on the video queries]
Spare if one is cut: How far ahead should we book? [ranking pages]
No FAQPage schema needed for rich results (withdrawn 7 May 2026); the existing Service schema stays.

**Where things sit, in short:** real wedding (Josh and Catherine) at block 15, after "how it works"; reviews three times (block 6 single, block 9 three, the 550+ number in block 8 and the meta); "from £1,400" in the meta description, block 20 and FAQ 1; UK and destination prices in block 21 and FAQ 9; full price detail stays on the pricing page.

**Links in, summary:** footer (27 pages), how-to-elope guide, best-places guide, micro-wedding post, wedding guide, pricing page, homepage (existing, plus one more at the homepage step), GBP service listing (Recommendation 4). **Links out:** pricing (x3 anchors), how-to-elope guide, best-places guide, micro-wedding post, gov.uk, contact, gallery.

---

## 7. Measurement plan

- **Queries:** "elopement photographer london", "london elopement photographer" (primary pair); secondary set: any query matching `elop` that is not a planning/places query.
- **Page:** `/elopement-photography-london`.
- **Day 0:** the day the new page and the link changes deploy, with IndexNow run and indexing requested in Search Console. Baseline (UK, 4 Sep to 2 Dec 2026): elopement page 0 impressions on the primaries; homepage 48% of impressions on both.
- **Commands (weekly, anomaly watch only; read monthly):**
  - `.venv/bin/python tools/seo_data.py cannibal --match "^(elopement photographer london|london elopement photographer)$" --days 28 --country gbr`
  - `.venv/bin/python tools/seo_data.py page-groups --page /elopement-photography-london --days 28 --country gbr` (and `--country all` for the overseas read)
  - `.venv/bin/python tools/seo_data.py cannibal --match "elop" --days 90 --country gbr` at day 90
- **Leading indicator:** query-to-page handover. The elopement page's share of impressions on the primary pair, against the homepage's. Expected to move in 2 to 4 weeks, before any click.
- **What "working" looks like (UK, 28-day windows):**
  - Day 30: the page appears for both primaries (any impressions) and for at least 3 other `elop` queries. No position read (sample too small).
  - Day 60: the page holds 25% or more of impressions on the primary pair; the homepage's share is falling.
  - Day 90: the page is the most-shown URL on both primaries (50%+ share). A position is read only if it has 129+ UK impressions in the 90-day window; then it is reported with the count. Clicks: 0 to 3 expected; clicks are not the day-90 test.
- **Judge on:** day 90 (if day 0 is 8 Dec 2026, judge on 8 Mar 2027). Checkpoints 7 Jan and 6 Feb 2027.
- **Confounders to log:** the engagement page rewrite (2 to 4 weeks after day 0) and the homepage step (2 to 4 weeks after that) both fall inside this window and both should help the handover; the read then measures the package, not this page alone. Any Google core update during the window (no judgement until rollout plus a week). Seasonality: no clean year-on-year comparison exists, because Dec 2025 to Mar 2026 sits inside Google's mis-logged period.
- **Roll-back rule:** technical failures roll back the same day (page drops out of the index, canonical changes, noindex, broken mobile layout, broken links in or out; check with URL Inspection and the failed-request scan). Content does not roll back on ranking data before day 90. At day 90, if the page holds under 10% of impressions on the primaries while the homepage still holds over 60%, do not revert the copy; check first whether the homepage step has shipped and whether the links landed, then decide. The old page is in git (`54bcdfe` is the last commit touching it), so a revert is a two-way door.

---

## 8. Recommendations

```
RECOMMENDATION: Rewrite /elopement-photography-london in place (same URL) to the outline in section 6, with title/description option A and an H1 that carries "London elopement photographer" plus the not-the-landmarks reason.
EVIDENCE: Page has 0 UK impressions, 4 Sep to 2 Dec 2026 (90 days), on any elopement query; indexed and self-canonical (URL Inspection API, 5 Dec). On the two primaries the homepage takes 191 of 395 and 151 of 314 UK impressions (48% each). Fetched competitor service pages show at most 2 reviews, no legal or from-abroad section, and only one states delivery. Google: rewrite in place when intent stays the same; one page per intent is fine (Mueller, Sept 2025) [G]. Venue and service pages per service are standard photographer practice [P].
EXPECTED EFFECT: on the leading indicator (page's share of UK impressions on the primary pair, 28-day window) by day 90: conservative 5 to 15%, expected 25 to 50%, aggressive above 50%. Clicks 0 to 3 in 90 days in every case.
EFFORT: copywriter 4 to 6 hours after Hadi's inputs; Jodie 3 to 4 hours to fit the blocks and test on phone and desktop; Hadi 20 minutes of inputs plus review.
CONFIDENCE: medium. Google's guidance supports the structure; the size of the effect is uncertain because the domain's authority is low and the homepage keeps its elopement title until the homepage step.
RISK AND REVERSIBILITY: two-way door (same URL, old version in git). Risk: copy that does not fit the fixed blocks; layout check per block before deploy.
MEASURE: cannibal on the primary pair and page-groups for the page, UK, 28 days, weekly watch, monthly read.
JUDGE ON: day 90 (8 Mar 2027 if shipped 8 Dec 2026).
```

```
RECOMMENDATION: Ship the internal-link changes in section 2 with the page: re-point the sitewide footer tagline and four in-body links from / to the elopement page, fix the broken placeholder link in the how-to-elope guide, and retitle the gallery.
EVIDENCE: 27 pages link "Elopement Wedding photographer" to /; in-body elopement anchors in the best-places guide, micro-wedding post, wedding guide and pricing page all point to /; the guide's only link to the elopement page is a broken _wp_link_placeholder. The guide (93 and 64 UK impressions on the primaries), pricing (42 and 47) and gallery (10 and 11) all compete. Google: update internal links rather than rely on redirects; anchors descriptive and relevant (links doc; Mueller 2022) [G].
EXPECTED EFFECT: supports Recommendation 1; not separable at our volume. Conservative: no measurable change; expected: guide, gallery and blog index shares on the primary pair fall below 10% each by day 90; aggressive: they drop out of the primary pair.
EFFORT: Jodie 1 hour, then IndexNow and the failed-link scan.
CONFIDENCE: medium (Google documentation on links; effect size unknown).
RISK AND REVERSIBILITY: two-way door; no URLs change, no redirects.
MEASURE: cannibal on the primary pair, UK, 28 days: shares of /blog/, the guide, pricing and gallery.
JUDGE ON: day 90, with Recommendation 1.
```

```
RECOMMENDATION: Keep the homepage title and H1 unchanged until the planned homepage step, then remove "Elopement" from both and add one "London elopement photographer" link to the elopement page.
EVIDENCE: Homepage carries most UK clicks (28 of the site's clicks in the 90-day page table) and ranks for wedding, couples and pre-wedding searches; it takes 48% of impressions on both elopement primaries with 0 clicks. Google: change one thing at a time [G]. Decision of 5 Dec 2026 already sets this sequence.
EXPECTED EFFECT: protects the homepage's clicks during the elopement and engagement steps; slows the elopement handover until the homepage step lands. Expected: the clearer handover appears 2 to 4 weeks after the homepage step.
EFFORT: none now; homepage step is its own brief.
CONFIDENCE: medium.
RISK AND REVERSIBILITY: the cost is time. The alternative (change only the homepage title now) speeds the handover but touches the page carrying the clicks inside the same window, so the two effects cannot be separated. This is Hadi's call.
MEASURE: homepage share on the primary pair before and after the homepage step.
JUDGE ON: 90 days after the homepage step.
```

```
RECOMMENDATION: Hadi checks the live UK results for "london elopement photographer" on his phone (logged out or private window) and reports: map pack yes/no, image pack yes/no, which photographers; and adds "Elopement photography" as a GBP service linking to /elopement-photography-london when Edit services unlocks.
EVIDENCE: Playbook gate 6 requires the local-intent check before treating the query as an organic target; Search Console barely records the map pack (Sterling Sky 2025) and I cannot observe a UK results page from here. Sep and Oct 2026 show position ~6 on ~50 UK impressions a month with 0 clicks, which fits an image-pack appearance (inference). GBP services as pages is a local factor (Whitespark 2026) [S].
EXPECTED EFFECT: decides whether GBP or the page is the bigger lever for this query. If a map pack shows: GBP work outranks page work here. If an image pack shows: image file names and alt text on this page matter more than any heading.
EFFORT: Hadi 10 minutes; GBP service 5 minutes once the edit is possible.
CONFIDENCE: high that the check is needed; outcome unknown.
RISK AND REVERSIBILITY: none.
MEASURE: screenshots in projects/photography/05-12-26/; GBP performance screenshot monthly.
JUDGE ON: before the copy is drafted (check); GBP effect at day 90.
```

```
RECOMMENDATION: Get onto the curated lists couples and AI answers read: ask Peerspace UK to consider Hadi for its "Top 5 Elopement Photographers in London" (July 2026) and submit Josh and Catherine's wedding as a real-wedding feature to a UK wedding publication (for example Rock My Wedding, which has a London elopement page).
EVIDENCE: Peerspace's list (dated 27 Jul 2026) names five photographers and ranks in web search for these terms; Hadi is absent. Whitespark 2026 ranks curated best-of list presence as the number one AI-search visibility factor [S, expert survey, correlational]. Links are the binding constraint for a low-authority domain (playbook section 5) [S].
EXPECTED EFFECT: conservative: no listing in 90 days; expected: one listing or feature with a link in 90 days; aggressive: two. Ranking effect not measurable at this scale within 90 days; direction only.
EFFORT: Hadi 1 to 2 hours (photos, permission from Josh and Catherine, two emails); Jodie drafts the pitches.
CONFIDENCE: low to medium (survey evidence, editorial decisions outside our control).
RISK AND REVERSIBILITY: two-way door. Josh and Catherine's permission needed (story bank: "check with Hadi").
MEASURE: referring domains (Bing Webmaster / Search Console links report) and any enquiry that names the source.
JUDGE ON: day 90.
```

---

## Hadi's inputs and decisions needed before drafting

1. Delivery for elopements: how many photographs, preview timing, final gallery timing.
2. Hours included at £1,400 (London); is travel still included at £3,200 and £4,200; is "6 to 10 hours average" true.
3. Witness: can you or your assistant be one.
4. Crowds and best time of day at the named places, in your words.
5. Name of the most complete collection (make-up and transport).
6. Josh and Catherine: venue, year, and OK to feature them again (and to pitch them to a publication).
7. Reviews: move #12 ("Being from the USA...") from the proposal page to this page? Is Klaudia & Ivan an elopement or an engagement?
8. Decision: homepage title stays as it is until the homepage step (my recommendation), or change only the title now.
9. Replacement lines for the sitewide menu tagline (Dubai out) and footer description (banned words), via the copywriter.

## Hadi's answers (6 Dec)
- **Audience wording for the elopement page, LOCKED: "modern couples travelling in from abroad."** Follows Maddie's specialty-statement pattern ([adjective] couples + concrete situation). Rejected: "couples who think differently", "photographs of the two of them", "magazine-style photographs". Style stated plainly as documentary.
- Meta description options in section 5 are withdrawn. The copywriter agent (being built 6 Dec) writes the description and all copy from this brief once it exists.

- **Green light (6 Dec, on the v2 preview):** Hadi: "yes, this is so much better, honestly. I need a few things adjusted." Revisions below; nothing ships until he signs off the revised preview.
- **"Your family lives elsewhere" (block "It could be right if"):** replace. Hadi's words: "You prefer to experience something unique, something that's true to both of you." ("unique" is on the crutch list; keep "true to both of you".)
- **Travel at £3,200 and £4,200: INCLUDED.** Source: pricing page service-2_16 "Our travel fees to anywhere in the UK are included"; service-3_17 "Our travel fees to anywhere in the world are included"; packages file L114 "All international travel and accommodation included" (Odyssey).
- **Hours at £1,400: 2 hours.** Source: `.claude/agents/shared/presence-method-packages.md` L29 and L34 (The Vow, 2 hours of continuous coverage); pricing page service-1_3 "Coverage from 2 hours". Hadi, 6 Dec: "2 or 3 hours, check the packages": canonical is 2; say "from 2 hours".
- **Hours per shape of day:** source pricing page brand-bio_0: "between 2 and 10 hours; half-day 4 to 6 hours for a short ceremony and portraits; full-day 10+ for sunrise and sunset". Drop the live page's "most average 6 to 10 hours" (unsourced).
- **Photographs and delivery (entry collection):** 100 edited full-resolution photographs with printing rights, online gallery (pricing page service-1_3; £3,200 also 100; £4,200 "all"). Proof gallery 2 to 3 days after the day; final gallery within two weeks of the couple's selection (decisions.md 2026-08-23). No partial delivery; expedited delivery is a paid add-on and is not offered proactively.
- **Witness:** "yes, with pleasure, we can be their witness" (Hadi, 6 Dec).
- **Crowds and best time at named places: Hadi's own words in the two guides.** Best-places guide (`rebuild/blog/best-places-to-elope-in-london-2026-guide/`): Southbank, "a Tuesday morning in November when the light comes across the river from the north and the foot traffic has not yet arrived"; "The stretch I come back to most runs from Blackfriars Bridge west toward Waterloo... this section stays quieter"; "The summer Southbank is a different place entirely, and not one I would choose for an elopement"; St Dunstan in the East, "By midday on a weekday in summer, it can be genuinely crowded... come at opening, I suggest 7:30am"; not a licensed ceremony venue; Hampstead Heath, "At 6am in autumn, with mist sitting on the water"; "a morning location, a golden-hour location, an overcast-November location. It is not a July-lunchtime location"; Greenwich, "Summer weekends bring school groups and tourist coaches to the hilltop viewpoint... come earlier than you think you need to"; Shad Thames, "early morning". How-to guide: "We start early, before the city wakes up... Westminster Bridge, Big Ben, the London Eye, the Houses of Parliament. At this hour, these iconic locations are quiet, the light is extraordinary". Leadenhall Market: no source; leave out.
- **Reels and highlights:** an add-on at additional cost, priced after coverage hours are known (Hadi, 6 Dec). Not included by default in any collection.
- **Still open:** Josh and Catherine venue and year; which reviews (review #12 is Josh Braditch, a proposal client; two Joshes on one page); homepage title decision; the voice file's PROPOSED rows.
- **Josh and Catherine (Hadi, 6 Dec):** no venue; they exchanged vows at the Old Royal Naval College in Greenwich Park. Year not given: write the sentence without a year.
- **Reviews (Hadi, 6 Dec):** the US client's review (#12, Josh Braditch) stays on the page; two Joshes is fine. Review #3 reviewer name still not given: attribute as the review itself does ("an editor at a major U.S. publication"), no invented name.
- **Confirmed (Hadi, 6 Dec):** "in Greenwich" (not "in Greenwich Park"); the two sitewide lines (menu tagline, footer) approved; the values label beside LOCATIONS becomes "With you".
- **Correction (Hadi, 6 Dec), binding for this page and every future page:** the line "Documentary means I photograph what happens rather than arranging it" is not right. His words: "Documentary doesn't mean you are left alone or you are left helpless and not knowing what to do throughout the shoot/the day. Documentary means not staged, not fake poses, not awkward poses. Documentary, in this case, means I provide the space for you to bring out the true selves in you, for you to be able to express your life in the way that means something to you. This is what I tell my couples, and I help them throughout the shoot. I help them look good in their photos. I give them prompts, but I don't really pose them, stage them." The block "Documentary style, as it happens" is rewritten from these words: what it is not (staged, fake or awkward poses), what he does (helps throughout, helps them look good), shown through a scene, without explaining the method ("prompts" stays off the page per the 12 June rule).
- **SHIPPED 6 Dec 2026** (Hadi: "Go ahead, please"). Deployed version 07756a56. Baseline for the measurement plan, UK, 4 Sep to 2 Dec 2026: elopement page 0 impressions; "elopement photographer london" homepage 191 of 395 impressions (48%, position 15.4); "london elopement photographer" homepage 151 of 314 (48%, position 25.1). Leading indicator: the elopement page taking impressions on those two queries (`tools/seo_data.py cannibal --match "^elopement photographer london$|^london elopement photographer$"`, weekly). Judge date: 6 March 2027. Roll back only for technical failure, not on ranking data.
