# Heading-phrase pass (Workflow B2): homepage and elopement page, live

6 Dec 2026. SEO Expert agent. Pages checked live against the repo files (headings identical): `https://www.hadiphotographylondon.com/` (`27-11-26/rebuild/index.html`) and `https://www.hadiphotographylondon.com/elopement-photography-london` (`27-11-26/rebuild/elopement-photography-london.html`). Headings from `python3 tools/els.py`, tags h1 to h3, menu, footer and nav excluded; a raw scan found no H1 to H3 outside els.py's pattern.

**Data notes.** All numbers from `.venv/bin/python tools/seo_data.py` (queries, cannibal), country UK (`gbr`), web search. "90d" = 5 Sep to 3 Dec 2026; "16m" = 6 Aug 2025 to 3 Dec 2026, which crosses Google's 13 May 2025 to 27 Apr 2026 impression mis-logging and the Sept 2025 num=100 change: 16m figures are context only. Both windows cross 9 to 11 Nov 2026 (Generative AI impressions under-logged; the tool annotates it). Anomalies page checked 6 Dec: nothing newer affecting web Search. Format: impressions / clicks / average topmost position; under 129 impressions (90d) the position prints "low sample". Every window ends before the 6 Dec ship, so this is the baseline, not a result. Autocomplete = `05-12-26/keyword-research-elopement-engagement.md` section 3 (Google UK, 5 Dec). Our impressions are a demand floor (they only count searches where we appeared).

**Status key.** CARRIES = phrase with evidence. CARRIES (weak) = a phrase the brief chose, but with no measured demand, or an FAQ question whose evidence is the ranking pages' FAQs, or an indirect match. LABEL = stat label, step or item name, review quote, button-like or CTA label, section marker, link-card title (names the destination's phrase, which is correct for a link), or a sentence set in a heading tag. NO PHRASE = should carry a phrase and does not.

---

## 1. Homepage (`/`): one intent, London wedding photographer, documentary style

| # | Tag | Heading (live) | Words | Status | Phrase and evidence |
|---|---|---|---|---|---|
| 1 | H1 | Documentary London Wedding Photographer | 4 | CARRIES | "london wedding photographer" 605 / 4 / 51.4 (90d); 3,078 / 10 (16m). "documentary wedding photographer london" 7 / 0 / low sample (90d); 48 (16m); autocomplete ("documentary style wedding photographer london") |
| 2 | H3 | Based in London, Available Worldwide | 5 | LABEL | Above-the-fold location line (brief block 1: keep) |
| 3 | H2 | Documentary wedding photography in London, with help all day | 9 | CARRIES | "wedding photography in london" 203 / 0 / 20.7 (90d, homepage 100%); 1,079 (16m). "documentary wedding photography london" autocomplete; 0 for us |
| 4 | H2 | Your wedding day in London | 5 | CARRIES (weak) | Brief phrase "your wedding day in London"; no exact query. Nearest: "wedding day photography" 4 / 0 low sample (90d), 44 (16m). Emotional-hook block (Maddie), so a weak phrase is acceptable here |
| 5 | H3 | five-star reviews across all platforms | 5 | LABEL | Stat label |
| 6 | H3 | years as a photojournalist | 4 | LABEL | Stat label ("photojournalist" queries: 1 in 90d, 3 in 16m) |
| 7 | H3 | years photographing weddings and elopements | 5 | LABEL | Stat label |
| 8 | H3 | years photographing surprise proposals | 4 | LABEL | Stat label |
| 9 | H2 | How a photojournalist became a London wedding photographer | 8 | CARRIES | "london wedding photographer" (as row 1). Second heading with the head term |
| 10 | H2 | Wedding gallery | 2 | LABEL | Section marker (gallery queries: 0 in 90d) |
| 11 | H3 | About Hadi | 2 | LABEL | Section marker |
| 12 | H2 | I'm Hadi, | 2 | LABEL | Name line |
| 13 | H2 | Your London wedding photographer | 4 | CARRIES | "london wedding photographer" (as row 1). Third heading with the head term; see repetition list |
| 14 | H2 | Just the two of you? | 5 | LABEL | Deliberate: one-intent rule keeps "elopement" out of homepage headings; the block's linking phrase "London elopement photographer" is in the body (why-elope_6) |
| 15 | H3 | 2+ hours | 2 | LABEL | Fact label |
| 16 | H3 | From £1,400 | 2 | LABEL | Fact label |
| 17 | H3 | Planned | 1 | LABEL | Fact label |
| 18 | H3 | Worldwide | 1 | LABEL | Fact label |
| 19 | H2 | Two of you or a small group of family and friends: the day is photographed the same way, with help from start to finish. | 24 | LABEL | A sentence set in an H2 tag (inherited layout) |
| 20 | H2 | Engagement and couples photography in London | 6 | CARRIES | "london engagement photography" 133 / 0 / 51.1 (90d); 689 (16m). "couples photography london" 3 / 0 (90d); 74 / 1 (16m). Conscious, temporary exception to the brief's "no couples phrases in H2s" (homepage audit item 11): retitle when the engagement page ships and leads |
| 21 | H2 | London wedding venues I have photographed | 6 | CARRIES (weak) | Brief phrase "London wedding venues": 0 impressions for us in 90d or 16m, and the query is venue-shopping intent, not photographer intent. See optional upgrade O2 |
| 22 | H3 | Town halls and wedding photoshoot locations in London | 8 | CARRIES | "wedding photoshoot locations london" 94 / 0 / low sample (90d); 182 (16m). Flag: Google shows the locations blog for 80 of its 100 page-level impressions (old root URL 67, /blog/ URL 13), the homepage 19. See repetition and conflict list |
| 23 | H2 | Elopements | 1 | LABEL | Image-tile label linking to the elopement page |
| 24 | H2 | Wedding prices | 2 | LABEL | Image-tile label linking to pricing. Near-carry: "wedding photographer london price" 17 / 0 low sample (90d); autocomplete |
| 25 | H2 | Wedding collections from £1,400 | 4 | CARRIES (weak) | Indirect: serves "wedding photography packages london" 153 / 0 / 12.8 (90d), 1,185 (16m) by intent, but "packages" is deliberately not used in copy and "collections" has 0 searches. See O3 |
| 26 | H3 | Coverage from 2 hours, printing rights to your photographs, and planning help from the day your date is held. See wedding collections from £1,400 . | 25 | LABEL | Sentence set in an H3 tag (inherited) |
| 27 | H2 | How I help before and on your wedding day | 9 | **NO PHRASE** | Brief gave "planning your London wedding" (0 searches, so not usable). Proposed: "wedding day photography" (see brief item H1 below) |
| 28 | H3 | Places and suppliers | 3 | LABEL | Item name |
| 29 | H3 | A questionnaire, then a plan | 5 | LABEL | Item name |
| 30 | H3 | On the day | 3 | LABEL | Item name |
| 31 | H2 | How to book | 3 | LABEL | Section marker. See optional upgrade O4 |
| 32 | H3 | Send your date | 3 | LABEL | Step name (same label on the elopement page; harmless) |
| 33 | H3 | Hold the date | 3 | LABEL | Step name |
| 34 | H3 | Plan, then the day | 4 | LABEL | Step name |
| 35 | H2 | What couples say: over 550 five-star reviews | 7 | LABEL | Review section marker ("review" queries: 0) |
| 36 | H3 | "Our experience with Hadi was exceptional and our photos are ICONIC." | 11 | LABEL | Review quote |
| 37 | H3 | "We felt so well looked after and had so much fun on our shoot day in London!" | 17 | LABEL | Review quote |
| 38 | H3 | "Hadi captured the most beautiful moments of our intimate wedding in London." | 12 | LABEL | Review quote |
| 39 | H3 | "Our friends and family say these are the best photos they've ever seen." | 13 | LABEL | Review quote |
| 40 | H2 | Explore my London wedding photography | 5 | CARRIES | "london wedding photography" 190 / 0 / 31.6 (90d); 1,112 / 1 (16m) |
| 41 | H3 | More weddings and elopements, in London and beyond. None of it staged. | 12 | LABEL | Sentence set in an H3 tag |
| 42 | H2 | resources | 1 | LABEL | Section marker |
| 43 | H3 | How to choose your wedding photographer | 6 | LABEL | Link card; names the wedding guide's phrase ("how to choose a wedding photographer" 1, 16m) |
| 44 | H3 | 25 Top photoshoot locations in London | 6 | LABEL | Link card to the locations blog |
| 45 | H3 | How to plan a perfect surprise proposal in London | 9 | LABEL | Link card to the proposal guide |
| 46 | H2 | MORE TO EXPLORE | 3 | LABEL | Section marker |
| 47 | H3 | London Engagement Photographer | 3 | LABEL | Link card; names the engagement page's phrase ("london engagement photographer" 202 / 0 / 40.3, 90d) |
| 48 | H3 | Surprise Proposal Photographer | 3 | LABEL | Link card; "surprise proposal photographer" 142 / 0 / 74.6 (90d) |
| 49 | H3 | Date and venue | 3 | LABEL | Form-style label |
| 50 | H3 | Write to me with your date and where you would like to marry. If I'm available, I'll tell you which collection fits and how to hold the date. | 24 | LABEL | Sentence set in an H3 tag; it also contains an inline `<style>` block (not rendered, not read as text) |
| 51 | H2 | London wedding photography, from £1,400 | 5 | CARRIES | "london wedding photography" (as row 40). Second heading with this variant |

Also: one empty H3 (`how-we-can-help_0`, inherited from Showit) before row 27. Not a phrase question; it adds nothing to the outline. Removing the empty tag is a layout task for Jodie.

### Homepage: secondary phrases that live in one body paragraph only

| Phrase (brief role) | Only place | Evidence | Risk if that paragraph is edited |
|---|---|---|---|
| "candid" (style cluster) | `brand-bio_4` ("The photographs are candid because nobody had to pretend.") | "candid wedding photographer london" 2 (90d), 18 (16m); autocomplete "candid wedding photography london" | The only candid mention on the page |
| "alternative weddings" (style cluster) | `traditional-wedding-problems-0_5` | "alternative wedding photographer london" 30 / 0 low sample (90d, homepage 100%); 208 (16m) | The only "alternative" on the page |
| "creative" (style cluster) | `highlights-gallery_4` ("creative portraits around the city") | "creative wedding photographer london" 62 / 0 low sample (90d, homepage 100%); 277 (16m). The largest style query, and it sits in a gallery caption | Easy to lose in a caption edit |
| "couples photoshoot in London", "pre-wedding photoshoot in London" (couples block, once each by design) | `so-what-does-it-mean-to-elope_1` | "couple photoshoot london" 252 / 2 / 20.6 (90d); "pre wedding photography london" 1,254 (16m) | Both, plus the body link "London engagement photographer", vanish together. Deliberate single placement; keep this paragraph intact until the engagement page leads |
| "London elopement photographer" (elopement block's single linking phrase) | `why-elope_6` (body link) | "london elopement photographer" 190 / 0 / 34.2 (90d) | The homepage's only link to the elopement page with its phrase |
| Venue names: Chelsea Old Town Hall, Islington Town Hall, Wembley Town Hall, Asylum Chapel (Old Marylebone also in a review label) | `our-mission-sticky_2` | Town-hall queries: 3 impressions in 16m; autocomplete for Old Marylebone and Chelsea Old Town Hall | All venue names drop with one paragraph |
| "natural" / "unposed" (style cluster) | Nowhere on the page | "natural wedding photography london" 29 / 0 low sample (90d) | Already missing; a brief secondary with no placement |

### Homepage: headings that repeat a phrase

1. "london wedding photographer": three headings (rows 1, 9, 13). Each reads naturally; Google sets no repetition threshold, and its spam policy targets unnatural stuffing, not this. Row 13 sits directly under "I'm Hadi," and repeats row 9, so it is the slot to give an unused phrase (optional upgrade O1).
2. "london wedding photography": two headings (rows 40, 51). Fine.
3. "from £1,400": four headings (rows 16, 25, 26, 51); "Wedding collections from £1,400" appears twice (rows 25 and 26). It is a price, not a search phrase (queries with "£": 0 in 90d), so there is no SEO cost; it is a copy-repetition point for the copywriter.
4. Conflict flag (not repetition): row 22's "wedding photoshoot locations london" is a phrase Google gives to the locations blog (80 of 100 page-level impressions, 90d, low sample). Two URLs for one query is a flag, not a finding, and the homepage card (row 44) links to that blog. If the homepage starts drawing this query away from the blog, retitle row 22; check with `cannibal --match "wedding photoshoot locations london"` monthly.

---

## 2. Elopement page (`/elopement-photography-london`): one intent, London elopement photographer

| # | Tag | Heading (live) | Words | Status | Phrase and evidence |
|---|---|---|---|---|---|
| 1 | H1 | Documentary London Elopement Photographer | 4 | CARRIES | "london elopement photographer" 190 / 0 / 34.2 (90d), 758 / 2 (16m); "elopement photographer london" 212 / 0 / 22.4 (90d), 729 / 7 (16m) |
| 2 | H2 | For modern couples travelling in from abroad. Planned with you, photographed as it happens. | 14 | LABEL | Above-the-fold audience line (brief subhead: who it is for). A sentence in an H2 tag |
| 3 | H2 | Elopement photography in London, planned with you | 7 | CARRIES | "elopement photography london" 1 (90d), 80 (16m); autocomplete |
| 4 | H3 | Not touristy | 2 | LABEL | Jump-list item |
| 5 | H3 | A real London elopement | 4 | LABEL | Jump-list item |
| 6 | H3 | How it works | 3 | LABEL | Jump-list item |
| 7 | H3 | What couples say | 3 | LABEL | Jump-list item |
| 8 | H3 | Booking | 1 | LABEL | Jump-list item |
| 9 | H3 | Questions couples ask | 3 | LABEL | Jump-list item |
| 10 | H2 | Documentary style, never staged | 4 | CARRIES | "documentary style": autocomplete "documentary style wedding photographer london"; "documentary style wedding photography london" 1 (16m) |
| 11 | H2 | London in the photographs, the two of you first | 9 | **NO PHRASE** | Brief said "no keyword needed"; B2 no longer allows that for a content H2. Proposed: "elopement photos" (thin evidence; brief item E5) |
| 12 | H3 | The location is part of your story. The main focus is on you. | 13 | LABEL | Pull line (sentence) |
| 13 | H2 | Josh and Catherine came back to London | 7 | LABEL | Real-wedding story title (named proof). No evidenced phrase: "real wedding" and venue queries 0 |
| 14 | H3 | "London had a special place in their heart. It was where they met." | 13 | LABEL | Quote |
| 15 | H2 | Thinking of eloping in London? | 5 | CARRIES | "eloping in london" 2 (90d), 29 (16m); "elope in london" 97 (16m); autocomplete. The brief's one placement of "elope in London" |
| 16 | H2 | It could be right if: | 5 | LABEL | List lead-in |
| 17 | H3 | You live abroad, and London is the city you love | 10 | LABEL | List line (audience) |
| 18 | H3 | You would rather not have a big wedding | 8 | LABEL | List line |
| 19 | H3 | You want something true to both of you | 8 | LABEL | List line |
| 20 | H3 | You are busy, and you want someone who knows London to organise it so you can enjoy the day | 19 | LABEL | List line |
| 21 | H2 | "Guiding and reassuring me every step of the way." | 9 | LABEL | Review quote |
| 22 | H2 | Tell me your date and where you would like to marry | 11 | LABEL | Mid-page CTA |
| 23 | H2 | the short version | 3 | LABEL | Section marker |
| 24 | H3 | Photojournalist, 20 years | 3 | LABEL | Stat label |
| 25 | H3 | Ten years in London | 4 | LABEL | Stat label |
| 26 | H3 | 550+ five-star reviews | 3 | LABEL | Stat label |
| 27 | H3 | In the Wall Street Journal | 5 | LABEL | Stat label |
| 28 | H3 | Planning handled for you | 4 | LABEL | Stat label |
| 29 | H2 | In couples' own words | 4 | LABEL | Review section marker |
| 30 | H3 | "Hadi was great in guiding us and helping us relax..." | 23 | LABEL | Review quote |
| 31 | H3 | "I always felt like I was in expert hands..." | 29 | LABEL | Review quote |
| 32 | H3 | "His energy on our wedding day was instrumental..." | 18 | LABEL | Review quote |
| 33 | H2 | How a London elopement works with me, from the first message to the day itself | 15 | CARRIES | "london elopement" 20 / 1 low sample (90d), 165 / 1 (16m); autocomplete |
| 34 | H2 | Everything is organised before you land | 6 | **NO PHRASE** | Brief gave this block "elopement photography in London" (already in row 3 and two paragraphs). Proposed: "elopement wedding photography london" (brief item E1) |
| 35 | H3 | A whole day, or just your vows | 7 | LABEL | Accordion item name; its paragraph carries "elopement photography in London" |
| 36 | H3 | Where in London you can marry | 6 | **NO PHRASE** | Proposed: "london elopement venue" (brief item E3) |
| 37 | H3 | Marrying in London when you live abroad | 7 | CARRIES | Autocomplete "how to get married in london as an american / as a foreigner"; 0 for us |
| 38 | H3 | Elopements elsewhere in the UK | 5 | CARRIES | Partial "elopement ... UK": "elopement photographer uk" 30 / 0 low sample (90d), 76 (16m); autocomplete "can you elope in the uk". The exact phrase is body-only (see list) |
| 39 | H2 | What I take care of | 5 | **NO PHRASE** | Proposed: "london elopement planner", conditional on Hadi (brief item E4) |
| 40 | H3 | Locations | 1 | LABEL | Item label |
| 41 | H3 | Permits | 1 | LABEL | Item label |
| 42 | H3 | Vendors | 1 | LABEL | Item label |
| 43 | H3 | Timeline | 1 | LABEL | Item label |
| 44 | H3 | Notice | 1 | LABEL | Item label |
| 45 | H3 | Planning | 1 | LABEL | Item label |
| 46 | H3 | Send your date | 3 | LABEL | Step name |
| 47 | H2 | From your first message to the day, in four steps | 10 | LABEL | Section marker for the steps |
| 48 | H3 | Secure the date | 3 | LABEL | Step name |
| 49 | H3 | Plan it together | 3 | LABEL | Step name |
| 50 | H3 | Arrive and enjoy it | 4 | LABEL | Step name |
| 51 | H2 | What you receive, and how it reaches you | 8 | LABEL | Section marker for delivery |
| 52 | H3 | Your photographs | 2 | LABEL | Item name |
| 53 | H3 | Your proofs | 2 | LABEL | Item name |
| 54 | H3 | Your final gallery | 3 | LABEL | Item name |
| 55 | H3 | Make-up and transport | 3 | LABEL | Item name |
| 56 | H3 | Video | 1 | LABEL | Item name |
| 57 | H3 | If it rains | 3 | LABEL | Item name |
| 58 | H2 | How Much Does It Cost to Elope in London? | 9 | CARRIES | Autocomplete "how much does it cost to elope uk" and "how much does an elopement photographer cost"; "how much does elopement photography cost" 10 (16m) |
| 59 | H2 | How Much Does It Cost to Elope Elsewhere in the UK? | 11 | CARRIES | Autocomplete "how much does it cost to elope uk" |
| 60 | H2 | How Many Hours Do We Need? | 6 | CARRIES (weak) | Ranking pages' FAQ topic ("how much time for a registry office wedding", 2 hours as the base unit, research s5); hour queries for us: 2 (90d), 55 across 22 queries (16m), all low sample |
| 61 | H2 | Three guides to read before you book | 7 | LABEL | Section marker for link cards |
| 62 | H3 | How to elope in London | 5 | LABEL | Link card; names the how-to-elope guide's phrase |
| 63 | H3 | Best places to elope in London | 6 | LABEL | Link card; names the best-places guide's phrase |
| 64 | H3 | Micro weddings in London | 4 | LABEL | Link card; "micro wedding photographer london" 25 / 0 low sample (90d) belongs to the micro-wedding post |
| 65 | H2 | Questions about eloping in London | 5 | CARRIES | "eloping in london" (as row 15). Repeat |
| 66 | H3 | 01. How much does a London elopement photographer cost? | 9 | CARRIES | Autocomplete "how much does an elopement photographer cost"; primary phrase inside |
| 67 | H3 | 02. We live abroad. How do we get legally married in London? | 12 | CARRIES | Autocomplete "how to get married legally in london", "... as a foreigner" |
| 68 | H3 | 03. Do we need witnesses? | 5 | CARRIES (weak) | Ranking pages' FAQ ("will you be our witness", research s5); 0 queries for us |
| 69 | H3 | 04. How many guests can we have? | 7 | CARRIES (weak) | Brief FAQ 8; 0 queries for us |
| 70 | H3 | 05. What if it rains? | 5 | CARRIES (weak) | Ranking pages' FAQ; 0 queries for us |
| 71 | H3 | 06. How many photographs do we receive, and when? | 9 | CARRIES (weak) | Ranking pages' FAQ ("how many photos and how soon"); 0 queries for us |
| 72 | H3 | 07. Will it be crowded, and what time of day is best? | 12 | CARRIES (weak) | "Nobody covers" gap (research s5), Hadi's words; 0 queries for us |
| 73 | H3 | 08. Can we have video as well? | 7 | **NO PHRASE** | Carries only the bare word "video". Proposed: "elopement photography and videography" (brief item E2) |
| 74 | H3 | 09. Do you photograph elopements outside London? | 7 | CARRIES | Partial "elopement ... UK" intent as row 38; autocomplete "can you elope in the uk" |
| 75 | H2 | Tell me your plans | 4 | LABEL | Closing CTA |

Also: one empty H3 (`how-we-can-help_0`, inherited) before row 61. Layout task, not a phrase question.

### Elopement page: secondary phrases that live in one body paragraph only

| Phrase (brief role) | Only place | Evidence | Risk |
|---|---|---|---|
| "elopement photographer UK" (brief secondary, exact) | `our-approach` item 04 paragraph ("I also work as an elopement photographer across the UK") | 30 / 0 low sample (90d), 76 (16m); "destination elopement photographer uk" 10 (90d) | Rows 38, 59 and 74 carry "elope ... UK" but never the exact phrase; one paragraph edit removes it. Optional upgrade O5 |
| "Old Marylebone Town Hall", "Chelsea Old Town Hall" (brief block 12) | `our-approach` item 02 paragraph | Autocomplete for both "... wedding photographer / photography"; 0 to 3 impressions for us; named on 5 of 6 ranking pages (research s5) | Both venue names drop with one paragraph |
| "elopement wedding photography london" | Nowhere | 51 / 0 low sample (90d), 132 (16m). Google currently splits it across six of our pages, homepage 50% | Already missing; covered by NO PHRASE item E1 |
| "elopement photography and videography" (brief secondary, "one honest line") | Nowhere as a phrase (only "Video", "videomakers") | 37 / 0 low sample (90d), 169 (16m); "elopement photo & video team" 24 (90d), 113 (16m) | Already missing; covered by NO PHRASE item E2 |

Safe (two or more placements): "elopement photography in London" (row 3 plus two paragraphs); "documentary style" (row 10 plus the opening paragraph); "London elopement photographer" (H1, opening paragraph, FAQ 01).

### Elopement page: headings that repeat a phrase

1. "elope / eloping in London": five headings (rows 15, 58, 62, 63, 65). The brief placed it once on this page because the how-to-elope guide owns the informational "elope in London" searches (research s4). Rows 58 and 65 are natural question headings; rows 62 and 63 are link cards that put the two guides' own phrases into H3 tags on the service page. Low risk at our volume (the guide queries show 0 impressions for us in 90d), but it is the shape the old split started from. Lowest-cost fix, if wanted: the three guide-card titles stop being heading tags (same box, same words; a layout task for Jodie, optional upgrade O6).
2. "London elopement": four headings (rows 1, 5, 33, 66). One intent, natural wording. Fine.
3. "planned with you": rows 2 and 3. Not a search phrase; copy repetition only.
4. Cross-page: "Send your date" step label on both pages; harmless. The audit already noted row 22 is close to the homepage's row 50 sentence.

---

## 3. Summary

| Page | Headings (H1 to H3, non-empty) | CARRIES | CARRIES (weak) | LABEL | NO PHRASE |
|---|---|---|---|---|---|
| Homepage | 51 | 8 | 3 | 39 | **1** |
| Elopement page | 75 | 13 | 6 | 51 | **5** |

Answer to "how much more is there to catch": six headings that should carry a phrase and do not (one homepage, five elopement), nine that carry a phrase too weakly to defend with data (mostly FAQ questions, acceptable), six optional upgrades below, four body-only phrases at risk (two already missing entirely), and one live cannibalisation flag (homepage row 22 against the locations blog). The headline weak spot is the elopement page's middle: the brief's block 11 phrase never reached its H2, and the brief's videography secondary never reached the page at all.

### Brief for the copywriter: NO PHRASE headings

The copywriter writes the heading; these are the phrase and direction only. Boxes are fixed: stay within the current word count plus one, or flag that the box must be re-measured. Customer-Facing Copy Protocol applies.

**E1 (highest value). Elopement page row 34, H2 `our-approach-sticky_2`, now "Everything is organised before you land" (6 words).**
Phrase: "elopement wedding photography london" (word order free). Evidence: 51 / 0 low sample (UK, 90d), 132 (UK, 16m); used nowhere on the page; Google splits it across six of our pages today (homepage 50%), so the elopement page should take it. Direction: the block introduces what an elopement day looks like and that everything is planned before they arrive; the phrase fits as the subject, the planning promise can stay. Fit: the phrase is 4 words; a 6 to 7 word heading is tight. If it needs 8 or more, Jodie re-measures the sticky box.

**E2. Elopement page row 73, FAQ 08, H3 `question-10_open-answer_1`, now "08. Can we have video as well?" (7 words incl. number).**
Phrase: "elopement photography and videography". Evidence: 37 / 0 low sample (90d), 169 (16m); plus "elopement photo & video team" 24 (90d), 113 (16m). Brief secondary ("one honest line"), absent from the page. Direction: keep the question form; the answer stays true to the 21 Sept wording (videomakers he trusts work alongside him; reels and highlights are an add-on). The heading must not claim Hadi films. Fit: 4-word phrase; question within 8 words.

**E3. Elopement page row 36, H3 in `our-approach` item 02, now "Where in London you can marry" (6 words).**
Phrase: "london elopement venue(s)". Evidence: autocomplete "london elopement venue" (UK, 5 Dec); "elopement venues london" 1 (90d), "london elopement venues" 6 (16m), low sample. Direction: the item names the town halls (Old Marylebone, Chelsea Old Town Hall); the heading points at where couples marry, not at "best places" (the best-places guide owns that, and this item links to it). Fit: 3-word phrase; within 7 words.

**E4. Elopement page row 39, H2 `what-we-stand-for_0`, now "What I take care of" (5 words). Conditional.**
Phrase: "london elopement planner". Evidence: autocomplete "london elopement planner" (UK, 5 Dec); 0 impressions for us. Condition: Hadi confirms he is happy to be found as the person who plans the elopement (the page already says he finds places, requests permits, suggests vendors and builds the timeline). If he says no, Jodie marks this heading LABEL by decision. Fit: 3-word phrase; within 6 words.

**E5 (lowest priority). Elopement page row 11, H2 `your-memories-deserve-to-be-more-than-ordinary_1`, now "London in the photographs, the two of you first" (9 words).**
Phrase: "elopement photos" (with London). Evidence thin: "elopement photos" 2 (90d), 16 (16m); "elopement photoshoot" 1 (90d). Direction: the block is couples saying they do not want touristy photographs; the heading can name the photographs without the method. If the copywriter cannot place it without weakening the line, Jodie marks it LABEL by decision and records why. Fit: 2 to 3-word phrase; within 10 words.

**H1. Homepage row 27, H2 `how-we-can-help_3`, now "How I help before and on your wedding day" (9 words).**
Phrase: "wedding day photography" (or "wedding day photographer"). Evidence thin: 4 (90d), 44 (16m); "wedding day photographer" 5 (16m); homepage only, wedding intent, no conflict. The brief's "planning your London wedding" has no searches. Direction: the block is how Hadi helps before and on the day; keep that, let the heading name the wedding day photography it serves. Fit: 3-word phrase; within 10 words.

### Optional upgrades (carry a phrase, or are labels, but a stronger evidenced phrase is available)

- **O1. Homepage row 13**, "Your London wedding photographer" (4 words): third head-term heading. Could carry an unused style phrase: "creative wedding photographer london" 62 / 0 low sample (90d, homepage 100%), 277 (16m), or "alternative wedding photographer london" 30 (90d), 208 (16m). Only if sourced (brief: "creative" only via a review or Hadi's own words). Fit: within 5 words.
- **O2. Homepage row 21**, venues H2: replace the unevidenced "London wedding venues" with a photographer-intent venue phrase, e.g. "town hall wedding photographer london" (autocomplete via "old marylebone town hall wedding photographer"; 3 impressions across town-hall queries, 16m). Fit: within 7 words.
- **O3. Homepage row 25**, "Wedding collections from £1,400": "wedding photographer london price(s)" 17 + 3 + 2 (90d, low sample) and autocomplete, without using "packages". Fit: within 5 words.
- **O4. Homepage row 31**, "How to book": "wedding photography booking" 12 (UK variant) + 4 (90d), low sample. Fit: within 4 words.
- **O5. Elopement row 38**, "Elopements elsewhere in the UK": carry the exact "elopement photographer UK" so the phrase no longer depends on one paragraph. Fit: within 6 words.
- **O6. Elopement rows 62 to 64**: guide-card titles out of heading tags (layout, Jodie), reducing guide-owned phrases in the service page's H3s.

### Measurement

Headings are a relevance input; nothing here is measurable at this volume inside weeks. Judge with the elopement and homepage ship plans already set (homepage judge date 6 March 2027). Watch: `cannibal --match "elopement wedding photography london|elopement photography and videography"` (elopement page share rising from 0 after E1, E2 ship); `cannibal --match "wedding photoshoot locations london"` (homepage share should not grow at the locations blog's expense).
