# Page brief: Old Marylebone Town Hall venue guide, with Tannaz and Chris's wedding inside it

**STATUS: brief delivered Thursday 17 Dec 2026, for Hadi's review. NOT green-lit. The Copywriter is not dispatched until Hadi (1) green-lights the outline in section G, (2) takes the open decisions in section J, and (3) supplies his Step 1 material (section J).** Nothing under `27-11-26/rebuild/` was changed and nothing was deployed.

SEO Expert, Workflow B, built in the High-Ranking Content template's order (keyword table, cannibalisation check, intent, competition, meta, outline) and in the format of the green-lit engagement brief (`09-12-26/prep-engagement-page.md`). Internal brief, not customer-facing copy: no sentence here is meant for the page. Headings in section G are phrase assignments; the Copywriter writes every word under the Customer-Facing Copy Protocol.

**Decision this brief serves.** decisions.md, 14 Dec 2026 (Hadi: "Yes, I agree with your proposed plan"): the Old Marylebone Town Hall page is a VENUE GUIDE with Tannaz and Chris's wedding inside it, superseding the 8 Dec "real-wedding post, not a venue page" framing. Title and H1 carry the venue plus "wedding", never a primary phrase. Venue facts come from Hadi first-hand or from the council's published pages, nothing else.

**Data notes (read before any number below).**
- **Search Console** through `.venv/bin/python tools/seo_data.py` only, UK (`gbr`), web. Window: 22 Aug 2025 to 14 Dec 2026 (480 days, the tool's longest), which crosses Google's 13 May 2025 to 27 Apr 2026 mis-logging, the Sept 2025 `num=100` change, the 9 to 11 Nov 2026 AI-impressions under-logging and the 5 Dec 2026 branded-filter change (tool warnings). Used here only to show that no Marylebone wedding query has ever reached us. Anonymised queries are not returned, so "none" means "none above Google's privacy threshold".
- **Volumes**: Google Ads monthly average via DataForSEO, UK, latest 12 months. Google Ads groups close variants and rounds to bands, so "marylebone town hall wedding", "marylebone town hall weddings" and "wedding marylebone town hall" all show 2,400: **one demand, never summed.**
- **KD**: DataForSEO keyword difficulty (not Ahrefs' or Semrush's scale). Read with the average referring domains of the current top 10 beside it where we have it (13 Dec research, section 1.4).
- **Competitor positions** ("Labs, UK, stored") are DataForSEO Labs estimates from stored UK results, pulled 13 Dec and cached; they name the same photographers Hadi saw on his phone on 8 Dec. **Live SERPs** are a data centre's London desktop view (13 Dec and 17 Dec), not a London couple's phone; the 17 Dec one returned Instagram and Facebook posts in the top 8, the same distortion the 13 Dec research recorded (section 0 there). Used for SERP features, People also ask and related searches only.
- Sources tagged [G] Google, [S] study, [P] practitioner, [C] council or government page (with URL and date fetched), [H] Hadi.

**Spend this dispatch:** $0.02092 on DataForSEO (one live SERP $0.004; one keyword overview of 59 phrases $0.01692; one call to a wrong endpoint path returned "Invalid Path" at $0). Cost log `projects/photography/17-12-26/dataforseo-cost-log.jsonl`; raw responses in the git-ignored `17-12-26/dataforseo-raw/`. Everything else came free from the 13 Dec cache.

---

## A. Lead source and reader; intent read

**Lead source and temperature.** Cold web visitors, almost all on a phone, almost none of whom know Hadi. Two readers search the cluster:
1. **The planner (the bulk of the 2,400).** A couple who has booked, or is about to book, a ceremony at Old Marylebone Town Hall, or is choosing between London register offices. They want facts: which room, how many guests, what it costs, how long it lasts, what happens on the day, the confetti, where to go after. Most have not booked a photographer yet. Some have and are researching the day.
2. **The photographer-shopper (the 90 + 40).** A couple who has booked the venue and searches "[old] marylebone town hall wedding photographer". They want proof that a photographer knows this building, and a way to ask.

The guide serves reader 1 with the council's facts and serves both with a real wedding photographed there. Reader 1 becomes reader 2 at the end of the page.

**Intent, from the live results (London, desktop, 17 Dec, data-centre view) and Labs.**
- Google labels the whole cluster **navigational** (DataForSEO's classifier): people are looking for the place. The results page for "marylebone town hall wedding" carries a **knowledge panel** for the building, an **AI Overview**, an **image pack**, Google reviews of the venue, **People also ask** and **related searches**. No local pack (gate 6 does not push this to the Business Profile).
- **People also ask (17 Dec):** "How much is it to get married in Marylebone Town Hall?"; "What celebs have got married at Marylebone Town Hall?"; "Can I get married in Marylebone Town Hall?"; "Why do people get married at Marylebone Town Hall?".
- **Related searches (17 Dec):** "Marylebone Town Hall wedding rooms"; "Old marylebone town hall wedding"; "Marylebone town hall wedding photos"; "Marylebone town hall wedding guests"; "Marylebone Town Hall wedding cost". People also search for: Islington Town Hall, Chelsea Old Town Hall, Hackney Town Hall, Lambeth Town Hall.
- **Who ranks (Labs, UK, stored, for "marylebone town hall wedding"):** Ellie Gillard's complete guide 2nd, Lex Fleming's rooms guide 6th, Diana V's venue post 15th to 17th on the variants, Alina Pullen's ceremony post 41st to 44th. Ellie is 3rd to 4th on the bare building name ("old marylebone town hall", 8,100; "marylebone town hall", 9,900), Lex 3rd. In the live view the council's own site (adaytoremember.london) sits 3rd, and the rest are photographers' real-wedding posts, a Facebook answer and an Instagram post.
- **For the photographer form** ("old marylebone town hall wedding photographer", live London, 13 Dec): 9 of 10 results are photographers' own pages titled "[Old] Marylebone Town Hall Wedding Photographer" (Lucie Watson, Hannah Mia, Graham Nixon, Joasis, Kirsty Mackenzie, Will Fuller, David Stubbs, Savarese, Guy Milnes). No pack, no directories.

**What that means for the page type.** A **venue guide written by a photographer**, carrying the planning facts the knowledge panel and the council do not lay out in one place (rooms side by side, fees, the day in order, the steps), and proving the photographer's side with a real wedding there. That is exactly the shape of the three biggest pages in the set (section D). A service page ("Old Marylebone Town Hall wedding photographer, book now") would serve only the 90 + 40 and would be thin with one wedding (the 8 Dec concern); a pure real-wedding post would miss the 2,400.

---

## B. Keyword table (UK)

Volume and KD: DataForSEO, UK, pulled 13 Dec (research section 1.4 and cached Labs data) and 17 Dec (keyword overview). Our Search Console: UK, 22 Aug 2025 to 14 Dec 2026 (480 days). "n/a" = no data returned (usually under 10 a month or untracked).

**Primary phrase (stated once): "marylebone town hall wedding".** 2,400 a month, KD 0, top 10 averaging 14 referring domains; DataForSEO trend up 83% over 12 months (read as direction only). The H1 form "Old Marylebone Town Hall wedding" contains it word for word and also carries "old marylebone town hall wedding" (720).

| Phrase | UK vol/mo | KD | Top-10 avg ref. domains | SERP features | Our GSC, UK, 480 days | Who ranks now (Labs, UK) | Where it sits on the page |
|---|---|---|---|---|---|---|---|
| **marylebone town hall wedding** (= "marylebone town hall weddings", "wedding marylebone town hall"; one Google Ads group) | 2,400 | 0 | 14 | AIO, PAA, video, image, KG, reviews | none | Ellie 2, Lex 6 | title, H1, first 100 words, description |
| old marylebone town hall wedding | 720 | 0 | 14 | AIO, image, PAA, video, reviews, KG | none | Diana V 7, Lex 10 | H1 (full form), body |
| old marylebone town hall wedding photographer | 90 | 0 | not recorded | AIO (13 Dec stored); live: 9 of 10 photographer pages | none | none of the Labs set; live page one as listed in A | H2 over the "photographing a wedding here" section (G7) |
| marylebone town hall wedding photographer | 40 | 0 | 0 | image | none | none | body, same section (variant) |
| wedding photographer old marylebone town hall | 10 | 0 | | | none | | not targeted (variant) |
| marylebone town hall wedding cost | 390 | 8 | | | none | Diana V 27, Alina 44 | H2 over fees (G4); FAQ 1 |
| old marylebone town hall wedding cost | 110 | 8 | | | none | Alina 59 | same section (variant) |
| marylebone town hall rooms | 140 | 0 | | | none | Diana V 12 | H2 over the rooms (G3) |
| marylebone town hall wedding rooms | 70 | 0 | | | none | | same H2 (related search, 17 Dec) |
| old marylebone town hall ceremony rooms | n/a | n/a | | | none | | body variant only |
| pimlico room marylebone town hall | 140 | 0 | | | none | | H3, Pimlico Room |
| westminster room marylebone town hall | 170 | 0 | | | none | Diana V 15 | H3, Westminster Room |
| knightsbridge room marylebone town hall | 90 | 0 | | | none | Alina 68 | H3, Knightsbridge Room |
| soho room marylebone town hall | 50 | 0 | | | none | | H3, Soho Room |
| mayfair room marylebone town hall | 50 | 0 | | | none | | H3, Mayfair Room |
| marylebone room marylebone town hall | 50 | 0 | | | none | Alina 54 | H3, Marylebone Room |
| paddington room marylebone town hall | 40 | n/a | | | none | | H3, Paddington Room |
| marylebone registry office wedding | 390 | 0 | | | none | Diana V 14, Alina 32 | body, once, in the "what it is" section (G2); the word couples use |
| marylebone registry office / registry office marylebone / marylebone register office london | 2,400 (one group) | 0 to 2 | | | none | Ellie 3 to 10 | body, same section; NOT a heading (the building's own name wins; "registry office" is the couples' word, "register office" the council's) |
| the old marylebone town hall photos | 880 | 0 | | | none | Lex 7, Diana V 16 | image alt text and the photographs section (G6); "Marylebone town hall wedding photos" is a related search (17 Dec) but only 10 a month as typed |
| old marylebone town hall wedding photography | 20 | 0 | | | none | | body variant in G7 |
| old marylebone town hall confetti | 20 | n/a | | | none | | H3 over the steps (G5) |
| marylebone town hall book / booking | 50 / 50 | 0 | | | none | Alina 30 to 40 | H2 over booking and notice (G4b) |
| a day to remember marylebone | 90 | 3 | | | none | Alina 15 | body, once, naming the council's booking site with a link out |
| marylebone town hall wedding guests | n/a (related search, 17 Dec) | | | | none | | answered inside the rooms section; FAQ 3 |
| old marylebone town hall / marylebone town hall / the old marylebone town hall | 8,100 / 9,900 / 27,100 | 0 to 2 | 18 | AIO, PAA, KG, reviews | none | Ellie 3 to 4, Lex 3 to 6 | **not targeted.** Navigational searches for the building (opening times, events, the LBS campus). The guide will collect impressions on them without trying; no heading is written for them |
| old marylebone town hall stop v / address / "dining in marylebone" | 2,900 / 50 / 22,200 | | | | none | | **not targeted** (bus stop, map, restaurants) |
| fashion photoshoot experience marylebone | n/a | | | | 20 impressions, 0 clicks, low sample | | not this page's job (portrait page) |

**Search Console summary:** in 480 days the only UK query containing "marylebone" that reached us is "fashion photoshoot experience marylebone" (20 impressions, 0 clicks, low sample). **No Marylebone wedding query has ever shown our site.** The baseline is zero, which makes the measurement in section I clean.

**Read against the gates.** Gate 5 (winnability): every targeted row is KD 0 to 8 with a top 10 averaging 14 referring domains on the two wedding phrases; Alina Pullen (2022 domain, 2 real links, like ours) has the post that brings her most visits (est. 184 a month, Labs) on this venue. Gate 6 (local intent): no local pack on any Marylebone query in either live pull. Gate 1 (snippets): not applicable; the page is new.

---

## C. Cannibalisation guard and the changes to other pages

**The rule (8 Dec, restated 14 Dec).** The guide's title and H1 carry the venue plus "wedding". They never carry "london wedding photographer" or "wedding photographer london" (homepage), "london elopement photographer" / "elopement photographer london" (elopement page), or "london engagement photographer" / couples phrases (engagement page). The venue-qualified "Old Marylebone Town Hall wedding photographer" may sit in one H2 (it is a different query with its own page-one set of venue pages), never in the title or H1.

**What the guide must NOT try to rank for:** the London head terms above; "micro wedding photographer london" (the micro-wedding post); "how to elope in london" and "best places to elope in london" (the two guides); "pre-wedding" or "couple photoshoot" phrases; the bare building name searches (8,100 to 27,100, navigational); "registry office london" in general; any other venue (each gets its own page later, section J and the venue list).

**Every existing page that mentions Old Marylebone, and the change to each** (found with `grep -ril marylebone` across the rebuild; 27 files match, but 21 match only on image file names and alt text, which stay). Changes are made by the Copywriter and Jodie in the same ship as the guide, through the protocol, and listed here so nothing is missed:

| # | Page | What it says now about Old Marylebone | Change |
|---|---|---|---|
| L1 | Homepage `/`, element `our-mission-sticky_2` (131 words) under the H3 "Town halls and wedding photoshoot locations in London" | Tannaz and Chris's story in short (Google, Iranian, family from Iran, confetti, the laugh, portraits in Queen Mary's Rose Garden, Regent's Park); names Chelsea Old Town Hall, Islington Town Hall, Wembley Town Hall and Asylum Chapel as other weddings | **Keep the block as it is.** Add one link to the guide on the venue words, anchor containing "Old Marylebone Town Hall wedding" (for example on "married Chris at Old Marylebone Town Hall" or a short added "read the full Old Marylebone Town Hall wedding guide"). The Copywriter fits it to the box; fit_text at 1440 and 412 after. The review attribution `review_1` ("Tannaz & Chris, wedding at Old Marylebone Town Hall") stays unlinked |
| L2 | Best places to elope post, H2 "Old Marylebone Town Hall and Regent's Park" (about 330 words) | Room count, Westminster and Soho rooms, confetti on the steps, portraits in the streets, then Queen Mary's Rose Garden. Also claims "considered the most iconic wedding venue in the United Kingdom", "thousands of ceremonies every year", and a Westminster Room window "that floods the space with natural light" | **Keep the H2** (it is the post's own location list). Cut the room and building detail to two or three sentences that point to the guide, link anchor "Old Marylebone Town Hall wedding guide"; keep the Regent's Park part (the post's job is locations). The three unsourced claims leave with the cut: none is on the council's pages (section E). This also removes the overlap that would otherwise split the venue queries between the post and the guide |
| L3 | Micro-wedding post, venue list entry "Old Marylebone Town Hall" (about 80 words) | "The most iconic register office in the United Kingdom", "hosted thousands of ceremonies", recommends the Soho Room for micro weddings, the steps as a confetti moment | Keep the entry (the post's list of micro-wedding venues). Add the link, anchor "Old Marylebone Town Hall" or "weddings at Old Marylebone Town Hall"; replace the unsourced superlative and "thousands" with a council fact or nothing. The Soho Room recommendation stays only if Hadi confirms it is his own advice (J, Q11) |
| L4 | How to choose a wedding photographer guide, intro and one timeline paragraph | "intimate micro-weddings at Old Marylebone Town Hall"; "If your ceremony is at Old Marylebone Town Hall and your reception is in east London, that is a 45-minute travel risk" | Link the intro mention, anchor "micro-weddings at Old Marylebone Town Hall" or "Old Marylebone Town Hall weddings". Leave the timeline paragraph unlinked (one link per page to the guide) |
| L5 | How to elope in London guide, H3 "Old Marylebone Town Hall [dash] The Most Iconic Wedding Venue in the UK" (about 200 words; that heading carries a dash and a superlative) | Same claims as L2, plus confetti "most venues won't allow" | Keep the H3 as a location entry; shorten to a summary and link, anchor "Old Marylebone Town Hall wedding guide". Retitle the H3 to the venue name only, no superlative (label only). Same unsourced claims leave |
| L6 | Elopement service page, element `our-approach` (88 words) | "Two that couples know by name are Old Marylebone Town Hall and Chelsea Old Town Hall" | Link "Old Marylebone Town Hall", anchor the venue name. One link only; no new text |
| L7 | Blog index `/blog/` | (card text for the elopement guide mentions the steps) | New card for the guide, title as the page's H1; blog page 2 shifts as usual |

**Not changed:** image file names and alt texts across the site that mention Old Marylebone (they describe real photographs; renaming image files breaks image-search history for no gain); the About page alt text.

**Unrelated rule breach found while reading (for Jodie's queue, not this ship):** the best-places-to-elope post ends "the next step is a conversation about your specific locations", which the 21 Sept rule bans. Its author line also says "cinematic". Both belong to that post's own copy pass.

---

## D. Competitor read

Five pages: the three Old Marylebone guides that are the largest pages on their sites (13 Dec research, section 3), and the top two live results for the photographer form (13 Dec live London SERP). Sources: DataForSEO OnPage `instant_pages` (cached 13 Dec; words are all visible text including menus, so compare depth, not targets) for Ellie, Lex and Alina; WebFetch 17 Dec for Ellie's facts and for Lucie Watson and Hannah Mia (word and photo counts are estimates from the fetch).

| | Ellie Gillard | Lex Fleming | Alina Pullen | Lucie Watson | Hannah Mia |
|---|---|---|---|---|---|
| URL | elliegillard.co.uk/blog/old-marylebone-town-hall-wedding-photography/ | flemingphoto.co.uk/old-marylebone-town-hall-wedding-rooms/ | alinapullenphoto.com/blog/wedding-at-the-old-marylebone-town-hall-what-happens-during-the-civil-ceremony/ | luciewatsonphotography.com/old-marylebone-town-hall-wedding-photographer/ | hannahmia.com/old-marylebone-town-hall-wedding-photographer/ |
| Folder | /blog/ | top level | /blog/ | top level | top level |
| Title | The complete guide to weddings at Old Marylebone Town Hall | Old Marylebone Town Hall \| A wedding rooms guide | Wedding at the Old Marylebone Town Hall: What Happens During the Ceremony | Old Marylebone Town Hall Wedding Photographer | Old Marylebone Town Hall Wedding Photographer |
| H1 | Old Marylebone Town Hall wedding photography | 19 H1 tags (every room heading is an H1) | the title | Old Marylebone Town Hall Wedding Photographer | Wedding Photography at Old Marylebone Town Hall |
| Words | 2,115 | 1,483 | 808 | about 900 to 1,000 | about 900 to 1,000 |
| Photographs | 110 | 7 | 9 | about 90 to 110 slots | about 23 |
| Headings | 21 H2, 9 H3: booking; what to expect; the rooms (one H2 each, 7); couple photo locations; confetti; micro-wedding coverage; one full wedding; reception | room-by-room with capacity in the heading; then links to weddings | 7 H3: before; arriving and the registrars; timing and flow; after; confetti; group photos; portraits | staircase; portraits; ceremonies with 6 rooms as H2s; reviews; first toasts; dogs; reception ideas; rain | favourites; micro package; contact |
| Rooms and capacities | 7 rooms, capacities for 6 (says "8 rooms") | all 7 with capacities in the headings | none | 6 named, capacity for Westminster only | 2 named |
| Fees | "from around £800" off-peak, booking fee, payment timing (now out of date: the council's lowest 2026-27 fee is £953) | none | none | none | none (shows her own £675 micro package) |
| Notice and booking | yes: 29 days, 3 to 6 months advised, council calendar, open days | no | no | no | no |
| Ceremony length, arrival | no | no | yes (timing and flow) | no | no |
| Confetti | yes, the steps, staff timing | no | yes | photos, no rules | the exit stairs |
| Named portrait spots | the mews behind, niches by the steps, Park Crescent, St Marylebone Church, Warren Mews | no | "iconic couple portraits" | Landmark hotel | Thornton Place mews, Baker Street, Regent's Park (with walking minutes) |
| Reception venues named | Balfour St Barts | other venues' weddings linked | no | Mandarin Oriental, The Libertine, The Savoy | The Depot, Holmes Hotel |
| Parking, transport | traffic noise from the A501; Warren Mews near Great Portland Street | no | no | no | no |
| Weddings shown | 1 told in full (Emily & Peter) plus galleries | links to 1 Marylebone wedding | none named | 10 to 12, few named | 3 named (cards) |
| Reviews | no | no | no | yes, couples married there | no |
| FAQ block | none | none | none | none | none |
| Internal links | 30 | 24 | 12 | not counted | not counted |
| Published / modified | 22 Feb 2023 / 29 May 2026 | 19 Jan 2022 / 8 Dec 2026 | not shown | not shown (2026 uploads) | not shown (2019 to 2025 uploads) |
| Schema | not captured (13 Dec research, section 7) | | | | |
| Labs est. visits a month | 1,192 | 700 | 184 | not measured | not measured |

**Five lines.**
1. **What we can match:** all seven rooms with council capacities and fees, the day in order (arrival, the 15 to 20 minutes, the steps, time after), notice and booking with the council link, and a small FAQ. No competitor has all of these on one page; Ellie comes closest and her fee figure is now wrong.
2. **What we can match only with Hadi:** where the portraits go and when, crowds and light, what the couple did and said. Ellie and Hannah Mia name portrait spots with walking times; we name only what Hadi has stated (Queen Mary's Rose Garden, on the homepage) and whatever he adds in Step 1.
3. **What we cannot match:** volume of weddings. Lucie Watson shows 10 to 12, Ellie 110 photographs across several. We have one wedding there (as far as the record shows). The page wins on the depth of that one day, not on a gallery of many.
4. **What none of them do:** a current fee table by room (all omit it or carry an old figure); a plain "which room for how many" comparison in one table; the planning reader's questions (cost, can we marry here if we live abroad, how long) answered in one FAQ; the couple's own words about the day beside the photographs.
5. **Structure to copy, not words:** one heading per room (Ellie, Lex, Lucie all do it; the room-name searches are 40 to 170 a month each), confetti as its own heading (Ellie, Alina), one wedding told in full (Ellie). Lex's 19 H1s are a fault, not a model.

---

## E. Facts register

### E1. Council and government published facts (the Copywriter may use these, with the source; nothing else about the venue)

All fetched 17 Dec 2026. Westminster City Council's ceremony service publishes as "WCC A Day to Remember" (adaytoremember.london, City of Westminster branding, links to westminster.gov.uk) [C].

| Fact | Source |
|---|---|
| Name and address: The Old Marylebone Town Hall, Westminster Council House, 97-113 Marylebone Road, Marylebone, London NW1 5PT | https://www.adaytoremember.london/venues/old-marylebone-town-hall |
| Grade II listed building; "ceremony only" (no reception on site) | same |
| Seven ceremony rooms and their stated capacities (the page says "Guests" and does not say seated or standing): The Westminster Room 100; The Mayfair Room 30; The Knightsbridge Room 30; The Pimlico Room 20; The Soho Room 13; The Marylebone Room 12; The Paddington Room 8 | same, and each room page |
| Step-free access throughout; a front-of-house ushers team | same |
| Westminster Room: "our grandest and largest ceremony room", walnut-panelled walls, elaborate plasterwork ceiling, a new grand piano | https://www.adaytoremember.london/venues/old-marylebone-town-hall/westminster-room-100-guests |
| Soho Room: "plush velvet sofa", muted sage interiors, original floorboards | .../soho-room-13-guests |
| Paddington Room: "our most intimate and informal space" | .../paddington-room-8-guests |
| Pimlico Room: gold accents, muted sage tones | .../pimlico-room-20-guests |
| Marylebone Room: "the classic meets the contemporary", walnut panelling, velvet | .../marylebone-room-12-guests |
| Mayfair Room: neutral décor | .../mayfair-room-30-guests |
| Knightsbridge Room: "Chambray Blue palette" | .../knightsbridge-room-30-guests |
| **Fees, April 2026 to March 2027** (peak = 1 Apr to 31 Oct and all December; off-peak = 1 Jan to 31 Mar and all November). Two price bands. **Mayfair, Knightsbridge, Pimlico, Soho:** Mon to Thu before 5pm £953 (peak and off-peak); Saturday £1,388 peak / £1,088 off-peak; Sunday £1,553 / £1,253; bank holiday £1,783. **Westminster, Marylebone, Paddington:** Mon to Thu before 5pm £1,023; Saturday £1,588 / £1,188; Sunday £1,753 / £1,353; bank holiday £1,983. Mon to Thu from 5pm and Friday rows also published. 2027-28 and 2028-29 tables published too (Westminster Mon to Thu before 5pm £1,158 and £1,198) | the seven room pages (Soho and Westminster full tables read; the others read for the rows shown) |
| What the fee includes, deposits, payment terms: **not stated on the room pages** | room pages |
| Arrival: couple 30 minutes before the ceremony time (if not seeing each other, one 30 and one 15 minutes before, for separate interviews); guests no later than 15 minutes before; room access typically 30 minutes before | https://www.adaytoremember.london/frequently-asked-questions |
| The ceremony normally lasts about 15 to 20 minutes; remaining time can be used for photographs | same |
| A photographer and/or videographer may attend without counting as seated guests and follow the staff's direction. The council names the corridor, landing and marble staircase as good photo spots | same |
| Musicians count as seated guests, except in the Westminster Room (up to four additional musicians) | same |
| Witnesses: you bring your own, over 16, speak and understand English; they must not take on roles such as photography | same |
| Confetti: front steps only; biodegradable only (no rice, metallic or plastic); each party gets a short allotted time on the steps; ushers guide guests down | same |
| "First Toast" drinks service for 30 guests or fewer, Monday to Thursday unless agreed; £180 corkage plus drinks | same |
| Parking: drop-off point at the front, no waiting; restricted street parking; a paid multi-storey car park diagonally opposite | same |
| Living abroad: you can still marry here but must give notice in England or Wales | same |
| Booking: online through MyWestminster at booking.adaytoremember.london; pay to secure the date; amend up to one month before; an "Extended Bookings" option gives extra time in the room; registrars contact you about a week before and you meet them on the day; open evenings to see the rooms | https://www.adaytoremember.london/process and the venue page |
| Giving notice (England and Wales): at least 29 days before the ceremony (notice on 1 May allows a ceremony from 30 May); ceremony within 12 months of notice; at your local register office, after 7 days living in that district; if one partner is not British or Irish (or lacks settled or pre-settled status), notice is given together | https://www.gov.uk/marriages-civil-partnerships/give-notice |
| The notice fee | **not stated by gov.uk; check the local register office.** Not to be written |

**Facts NOT to be written (not on the council's pages, or contradicted):**
- "The most iconic wedding venue in the United Kingdom", "thousands of ceremonies every year", "eight rooms" (Ellie), a Westminster Room window "that floods the space with natural light" (our L2 post): none is on the council's pages.
- History (built 1920 to Sir Edwin Cooper's design; Paul McCartney's 1969 wedding; closure for refurbishment and reopening, usually given as January 2018): available only from Wikipedia and press summaries. Two council history pages listed by search (adaytoremember.london/node/436, /node/389) returned 404 on 17 Dec. **The brief's "2017 reopening" could not be confirmed from a council page.** PAA asks "What celebs have got married at Marylebone Town Hall?", so one sourced history line would serve readers; the Copywriter writes it only if Jodie finds a council or Historic England page that states it, otherwise leaves it out.
- Light, crowds, noise, traffic, which room photographs best, where to stand: Hadi only (E2).

### E2. Facts Hadi must supply first-hand (his Step 1), before the Copywriter is dispatched

Already on file from the shipped homepage (Hadi signed off the rendered page, 6 Dec; the 6 Dec deck marked names and details "pending Hadi's confirmation"): Tannaz found him on Google; she did not know he was Iranian when she first wrote; she married Chris at Old Marylebone Town Hall; her family flew in from Iran; the confetti, her look at Chris then at her family, the real laugh; two families meeting, Iranian and British; portraits in Queen Mary's Rose Garden, Regent's Park; the review line "His energy on our wedding day was instrumental in ensuring ourselves and our guests had a wonderful day." The homepage also states he has photographed weddings at Chelsea Old Town Hall, Islington Town Hall, Wembley Town Hall and Asylum Chapel.

Still owed (blocks the sections named):

| # | Fact | Blocks |
|---|---|---|
| F1 | **Consent:** Tannaz and Chris agree to be named and shown on a full page (first names, which photographs, any no-go images such as family members) | the whole wedding section (G6) and the hero image |
| F2 | The wedding date (month and year at minimum) and the season | G6, schema dates, the light description |
| F3 | Which room; roughly how many guests | G3 (the room he can speak about), G6 |
| F4 | How long the ceremony ran in practice and how long they had in the building | G5, G6 |
| F5 | Where he photographed before (getting ready? arrival on the steps?), during (where he stood, anything the registrars asked) and after (the corridor, landing, marble staircase, the steps, the streets, the mews, the park) and at what times, and the light at each | G5, G6, FAQ 5 |
| F6 | The confetti moment: how long they had on the steps, how he handled other parties and passers-by, crowds on Marylebone Road | G5 |
| F7 | How they got to Regent's Park (walk, car, how long) and what the rose garden was like that day (season, people) | G6 |
| F8 | The reception (where, if he covered it) and whether to name it | G6 |
| F9 | What the couple said, beyond the review: anything Tannaz or Chris said or wrote before or after (enquiry email, thank-you message, the review in full) | VoC file, G6 |
| F10 | How many photographs he will release for the page (the three competitors show 7 to 110; a page of 25 to 40 well-chosen images, with alt text, is the likely range, his call) and which ones | G6, image plan |
| F11 | Whether he has photographed any other wedding at Old Marylebone Town Hall (each one adds proof; even one line) | G7 |
| F12 | Whether the Soho Room recommendation in our two posts is his own advice, and any other room he has worked in | G3, L3 |
| F13 | Anything about the building only he knows: rules the staff gave the photographer, where light is good or bad, what surprised him, what he would tell a couple marrying there | G5, G8 FAQ |
| F14 | The suppliers that day (celebrant none at a register office; florist, hair and makeup, cake, reception venue) and whether each may be credited and linked | supplier credits (the 13 Dec link plan, Recommendation 3) |

---

## F. Meta title, description, URL, schema, navigation

Gate 1 does not apply (new page). Titles: primary phrase first, brand last, 50 to 60 characters [S, Zyppy 2026; G, title-link doc].

**Title** (separator " | Hadi", same as the shipped pages):

| | Title | Characters | Why |
|---|---|---|---|
| A (pick) | `Old Marylebone Town Hall Wedding: Rooms, Fees, Photos \| Hadi` | 60 | Carries the primary in its full form and the three things the searches ask for (the related searches are rooms, cost, photos, guests). Speaks to the planner, who is most of the demand |
| B | `Old Marylebone Town Hall Wedding Photographer Guide \| Hadi` | 58 | Matches the 9 photographer pages on page one for the 90-a-month form; loses the planning words. Use only if Hadi wants the photographer form first |

**Description direction** (the Copywriter writes the final; both pass `copy_check.py` in spirit: no em dashes, no exclamation marks):

| | Direction | Characters |
|---|---|---|
| 1 | Getting married at Old Marylebone Town Hall? The seven rooms, 2026 fees, how the day runs, and one real wedding, photographed in a documentary style. | 149 |
| 2 | An Old Marylebone Town Hall wedding, room by room: fees, the 15 to 20 minute ceremony, the confetti steps, and Tannaz and Chris's day in photographs. | 149 |

Description 2 names the couple; use it only after F1 (consent).

**URL: `/blog/old-marylebone-town-hall-wedding/` (recommended).**
- The rebuild's blog template is a flowing article layout with a table of contents, BlogPosting schema, breadcrumbs, related posts and phone-sized headings (blog.css, 8 Dec). The service pages are fixed-position Showit copies where every new paragraph needs box measuring (Copy Playbook section 7); a 1,500-word guide with seven room sections and 30 photographs belongs in the flowing template.
- Two of the three biggest competitor guides sit under /blog/ (Ellie, Alina); Lex, Lucie and Hannah use top-level URLs. Google does not rank posts and pages differently by folder [G, Mueller 2021]; the template matters more than the path.
- The slug is the primary phrase in full form, 33 characters, no year (venue facts get updated, the URL should not date). The venue series follows the same pattern (`/blog/chelsea-old-town-hall-wedding/`).
- Add to the sitemap, the blog index (L7), and run IndexNow plus Request indexing at ship.

**Schema:** the template's existing BlogPosting (headline = H1, author = Person Hadi, image = the hero, datePublished and dateModified, publisher), plus `about` pointing to a `Place` named "The Old Marylebone Town Hall" with the council's postal address (E1). No FAQPage markup (FAQ rich results withdrawn 7 May 2026). No Event or Review markup for the couple's quote (self-serving review markup is ignored [G]). `primaryImageOfPage` = the hero photograph Hadi picks.

**Navigation:** **not in the menu or footer.** Linked from the homepage venue block (L1), the four posts and the elopement page (L2 to L6) and the blog index. A menu slot is earned when there are three or more venue guides (a "Venues" item, decided then). Evidence: no competitor puts a single venue guide in its main menu; Kristian Leven's venue menu covers dozens of pages.

---

## G. H1 test and the outline

**H1 test:** keyword: **Old Marylebone Town Hall wedding** / reason to choose Hadi: **documentary** (the locked style word) plus the real wedding. Shape for the Copywriter to word: the venue and "wedding" first, the documentary photographer's angle second, for example "[Old Marylebone Town Hall wedding] : [a documentary photographer's guide]". Not more than about 10 words (post H1s at phone width run long, 8 Dec note). The H1 may differ from the title tag; keep them close.

**Heading key:** CARRIES = heading carries the phrase, with evidence from section B. CARRIES (weak) = evidence from related searches, PAA or competitors only. LABEL = label only. The Copywriter may not write a heading outside this table.

**Lengths** are planning estimates so Hadi can see the page's shape (total about 1,500 to 2,000 words, between Lex's 1,483 and Ellie's 2,115), not targets; the playbook bans word-count prescriptions as a ranking lever. Depth follows what the reader needs and what Hadi gives in Step 1.

| # | Heading (level) | Phrase and evidence | What the section holds | Facts | Rough length |
|---|---|---|---|---|---|
| G0 | H1 | CARRIES "old marylebone town hall wedding" (720) containing "marylebone town hall wedding" (2,400) + "documentary" | | | |
| G1 | Intro, no heading (template: about 100 words) | primary phrase in the first 100 words | Who this is for (couples marrying at Old Marylebone Town Hall), what they will find (rooms, fees, the day, one real wedding), and the one-line hook from Tannaz and Chris's day. Hero photograph above or beside | E1, E2 F1 | 100 |
| G1b | Table of contents (template feature) | LABEL | jump links to G2 to G9 | | |
| G2 | H2 | CARRIES (weak) "getting married at Old Marylebone Town Hall" (PAA "Can I get married in Marylebone Town Hall?", "Why do people get married at Marylebone Town Hall?"; Ellie's H2; "marylebone registry office wedding" 390 in body) | What it is: Westminster's register office in a Grade II listed building on Marylebone Road; ceremony only; anyone can marry here if they give notice in England or Wales; "registry office" named once as the word couples use. History line only if a council source is found (E1) | E1 | 120 |
| G3 | H2 | CARRIES "marylebone town hall rooms" (140) / "marylebone town hall wedding rooms" (70, related search) | One comparison table: the seven rooms, capacity, price band. Then one H3 per room | E1 | table + intro 60 |
| G3a to G3g | H3 x 7: The Westminster Room; The Mayfair Room; The Knightsbridge Room; The Pimlico Room; The Soho Room; The Marylebone Room; The Paddington Room | CARRIES each room phrase: westminster 170, pimlico 140, knightsbridge 90, soho 50, mayfair 50, marylebone room 50, paddington 40 | Two or three sentences each: capacity and the council's description; which group size it suits; where Hadi has worked in it, only from F3 and F12. One photograph under any room Hadi has photographed | E1, F3, F12 | 7 x 40 to 70 |
| G4 | H2 | CARRIES "marylebone town hall wedding cost" (390, KD 8; PAA "How much is it to get married in Marylebone Town Hall?"; related search) | The 2026-27 fees in plain words: from £953 Monday to Thursday before 5pm in four rooms, from £1,023 in the other three, Saturdays and Sundays higher, peak and off-peak dates; that later years are published; link to the council's room pages to check. No photography prices here | E1 fees | 120 + small table |
| G4b | H2 | CARRIES (weak) "marylebone town hall booking" (50) and "giving notice" (gov.uk) | How to book (MyWestminster online, open evenings to see the rooms, amend up to a month before) and the notice rule (29 days, within 12 months, local register office, couples living abroad) | E1 | 150 |
| G5 | H2 | CARRIES (weak) "what happens at an Old Marylebone Town Hall wedding" (Alina's title; PAA family; "marylebone town hall wedding guests" related search) | The day in order: arrival times, the interviews, guests, the 15 to 20 minute ceremony, witnesses, the photographer's place, time after. Hadi's own account of what it was like (F4, F5, F13) carries this section; the council timings frame it | E1, F4, F5, F13 | 250 |
| G5a | H3 | CARRIES "old marylebone town hall confetti" (20; Ellie's "EPIC CONFETTI?", Alina's H3) | The steps: the council's rules (front steps only, biodegradable, a short allotted time) and Hadi's account of the moment with Tannaz and Chris | E1, F6 | 120 |
| G6 | H2 | CARRIES (weak) "Old Marylebone Town Hall wedding photos" ("the old marylebone town hall photos" 880; related search "Marylebone town hall wedding photos") with the couple's names; label part may name Tannaz and Chris | **Tannaz and Chris's wedding, told in full.** This section carries the page. Their story from the homepage expanded with Step 1 (how they found Hadi, the families, the room, the ceremony, the confetti, the walk to Regent's Park, Queen Mary's Rose Garden, the reception if covered), photographs in the order of the day with alt text describing what is in each, the review quote verbatim, and any other words of theirs | E2 F1 to F10 | 400 to 600 + 25 to 40 photographs (Hadi's call) |
| G6a | H3 (optional, only if Hadi supplies it) | CARRIES (weak) "after the ceremony" portrait places: the Regent's Park and Queen Mary's Rose Garden part | Where they went after and why, in Hadi's words only | F5, F7 | 100 |
| G7 | H2 | CARRIES "old marylebone town hall wedding photographer" (90; live page one is 9 photographer venue pages) | Photographing a wedding here: what Hadi does at this venue (where he stands, how he handles the short time, the steps, the walk after), in his words; any other weddings he has shot there (F11); one line on the documentary style shown through the day above, not explained; collections from £1,400 with a link to pricing (canonical, the elopement pricing page) only if Hadi wants a price on the page (J, D3) | F5, F11, F13; canonical prices | 150 |
| G8 | H2 "FAQ" or a question-led label | LABEL for the heading; questions below | Six questions (below) | | 6 x 50 to 80 |
| G9 | H2 conclusion and call to action (template: about 60 words) | LABEL | One call to action: send your date and the room. No call offered before booking (21 Sept rule). Links to the homepage and the elopement page sit here or in G7 | no call | 60 |
| | Supplier credits (end of G6, plain list) | LABEL | named suppliers with links, only with F14 | F14 | list |

**FAQ (G8), six questions, chosen from People also ask (17 Dec), related searches (17 Dec) and what the competitors leave open:**

| # | Question (topic) | Evidence | Answer source |
|---|---|---|---|
| 1 | How much does it cost to get married at Old Marylebone Town Hall? | PAA 17 Dec; "marylebone town hall wedding cost" 390 | E1 fees; points to G4 |
| 2 | Can we get married there if we live abroad? | PAA "Can I get married in Marylebone Town Hall?"; our audience line "modern couples travelling in from abroad" (decisions 6 Dec) | E1 (council FAQ, gov.uk) |
| 3 | How many guests can we bring? | related search "Marylebone town hall wedding guests" | E1 capacities; musicians rule |
| 4 | How long is the ceremony, and how long do we have? | Alina's section; council FAQ | E1 (15 to 20 minutes), F4 |
| 5 | Can we have photographs inside, and where? | council FAQ names corridor, landing, marble staircase; none of the five competitors answers it plainly | E1, F5, F13 |
| 6 | Where can we go for photographs afterwards? | Ellie, Hannah Mia name spots; PASF other venues | **Hadi only** (F5, F7); if he names only Queen Mary's Rose Garden, the answer says that and nothing else |

Dropped: "What celebs have got married at Marylebone Town Hall?" (PAA) unless a council-sourced history line exists (E1); parking (one sentence inside G5 instead, from E1).

**Mapping to the High-Ranking Content template:** G1 = intro (problem and what they will learn); G2 to G7 = body H2s with H3s; G9 = conclusion with CTA; the template's final checks (search the phrase without "wedding", keyword in URL, linked text with keywords, descriptive alt text) are run by the Copywriter and Jodie before ship.

---

## H. Internal links

**In (seven; anchors carry the venue):**
- Homepage `our-mission-sticky_2`: anchor containing "Old Marylebone Town Hall wedding" (L1).
- Best places to elope post: "Old Marylebone Town Hall wedding guide" (L2).
- How to elope in London guide: "Old Marylebone Town Hall wedding guide" (L5).
- Micro-wedding post: "weddings at Old Marylebone Town Hall" (L3).
- How to choose a wedding photographer guide: "micro-weddings at Old Marylebone Town Hall" (L4).
- Elopement page `our-approach`: "Old Marylebone Town Hall" (L6).
- Blog index card (L7).

**Out (four, one each):**
- Homepage, anchor "documentary London wedding photographer" or "London wedding photographer" (in G7 or G9). This is the only place the guide uses that phrase, and only as an anchor to its owner.
- Elopement page, anchor "London elopement photographer" (in G7: couples marrying with two witnesses).
- Pricing page `/london-elopement-packages`, anchor naming collections or prices (only if D3 puts a price on the page).
- Best places to elope post, anchor "best places to elope in London" (G6a or G9; Regent's Park is one of its seven).
- The engagement page only if Hadi's account includes a pre-wedding shoot with Tannaz and Chris (anchor "pre-wedding photoshoot in London"); otherwise not linked.
- External: the council's venue page and booking site (G2, G4, G4b) and gov.uk notice page (G4b). Plain links; no nofollow needed.

---

## I. Measurement

- **Queries:** every UK query matching "marylebone" (the cluster) and the room-name queries. **Page:** `/blog/old-marylebone-town-hall-wedding/`. **Day 0:** the deploy, with IndexNow run and Hadi pressing Request indexing; Day 0 for judging is the date URL Inspection first shows the page indexed.
- **Baseline:** 0 Marylebone wedding queries in 480 days, UK (section B). Labs: no ranked keyword for our domain on the cluster (13 Dec).
- **Commands (weekly anomaly watch only, read monthly, gate 4):**
  - `.venv/bin/python tools/seo_data.py queries --match marylebone --days 28 --fresh`
  - `.venv/bin/python tools/seo_data.py page-groups --page /blog/old-marylebone-town-hall-wedding/ --days 28 --fresh`
  - `.venv/bin/python tools/seo_data.py cannibal --match marylebone --days 90` (watch that the best-places post, the how-to-elope guide and the homepage do not hold the venue impressions after the L2 and L5 trims)
  - At 90 days: Labs `ranked_keywords` on our domain filtered to Marylebone (about $0.02).
- **What working looks like (UK, impressions not clicks; positions only at 10 impressions a week or more, with the count):**
  - **Day 30:** indexed; impressions on at least the primary and one room-name query; the guide is the page Google shows for Marylebone queries (cannibal), not the posts.
  - **Day 60:** impressions across the primary, the cost query and three or more room names; a first readable position on any one query only if it reaches 86 impressions in the 60 days.
  - **Day 90 (judge):** the research's kill condition, quoted: **"fewer than 130 UK impressions on Marylebone queries in the 90 days after indexing (the tool's floor) means stop the venue series and find out why (indexing, shape, or authority) before the second venue page."** Expectation from the research (estimates, not forecasts): conservative, impressions on Marylebone queries within 4 to 8 weeks and no clicks by 90 days; expected, a page-2 to page-3 position for the photographer form and impressions across the venue's name searches by 90 days; aggressive, page one for "old marylebone town hall wedding photographer" by 6 months.
- **Judge date:** 90 days after indexing. If the page ships 5 Jan 2027 and is indexed within a week, judge about **14 Apr 2027**; checkpoints about 13 Feb and 15 Mar 2027.
- **Confounders to log:** the engagement page and homepage handovers still in progress; any Love My Dress or other feature of the same wedding (links in, and possible first-publication rules, J D2); the council's fee table changing on 1 April 2027 (update the page that week, and set dateModified); any core update (no judgement until rollout plus a week); seasonality (venue planning searches likely rise in January after proposals: inference, no clean year-on-year read exists because Dec 2025 to Apr 2026 is mis-logged).
- **Roll-back rule:** technical failures roll back the same day (not indexed after 4 weeks with Request indexing done, wrong canonical, broken phone layout, broken links). Copy is not judged on ranking before day 90.

---

## J. Step 1 for Hadi, and the open decisions

### Voice-note prompts (any order; 10 to 15 minutes; the first five unblock the most)

1. **Consent and date.** Have Tannaz and Chris agreed to a full page with their first names and photographs? Any photographs or people to leave out? What was the date (month and year is enough)?
2. **The room and the guests.** Which room were they in, and about how many guests?
3. **The day, in order.** Tell it from when you arrived to when you left: before the ceremony, during it (where you stood, anything the registrars asked of you), the minutes after, the steps.
4. **The confetti.** How long did you have on the steps? Other couples, passers-by, Marylebone Road: what was it like and what did you do about it?
5. **After.** How did you get to Regent's Park and how long did it take? What was Queen Mary's Rose Garden like that day (season, light, people)? Anywhere else (the streets, the mews, the staircase inside)?
6. **Their words.** Anything Tannaz or Chris said or wrote, before or after, besides the review: the first email, a thank-you, something said on the day.
7. **The reception.** Where was it, did you photograph it, and may we name it?
8. **Photographs.** Pick 25 to 40 for the page, in the order of the day, and a hero image. Say which are not to be used.
9. **Other weddings there.** Have you photographed any other wedding at Old Marylebone Town Hall? One line each is enough.
10. **Your advice.** What would you tell a couple marrying there that only you would know: the room you would choose for a small group and why, the time of day, what surprised you, any staff rules for photographers.
11. **The Soho Room.** Two of our posts say you usually recommend the Soho Room for small weddings. Is that your advice? Have you worked in other rooms?
12. **Suppliers.** Who else worked that day (flowers, hair and makeup, cake, reception venue), and may we credit and link them?

### Open decisions (Hadi, before the Copywriter starts)

- **D1. Outline green-light** (section G), including the H1 shape and title A or B.
- **D2. Publication order for this wedding.** The 8 Dec authority list plans Love My Dress first, then Magpie or English Wedding, and asked Love My Dress whether a short story on our own site breaks its first-feature rule. A full gallery on the guide may rule out a feature that wants first publication. Options: (a) submit to Love My Dress first and publish the guide with 8 to 12 photographs, adding the rest after their decision; (b) publish the guide in full now and pitch a different wedding to Love My Dress. My read: the guide is the page that earns search traffic and does not depend on anyone's yes, so (b) protects the plan's first item; but a Love My Dress feature is also a real link (the 13 Dec research's Recommendation 3), so ask their rule first if Hadi can do it this week. Hadi's call.
- **D3. A price on the page?** The competitors split (Hannah Mia shows £675; Ellie and Lucie link to pricing). Our canonical figure is collections from £1,400 (London). Recommend one line in G7 with a link to the pricing page, since AI Overviews on these queries quote published prices (13 Dec research, section 2.2); Hadi decides.
- **D4. The L2 and L5 trims** (shortening the Old Marylebone sections in the two elopement posts to a summary and a link). Recommended, to keep the venue queries on one page; Hadi confirms.
- **D5. Ship window.** Earliest realistic: Step 1 by about 21 Dec, Copywriter deck and preview the week after, ship and index by 5 Jan 2027.

---

## Sources

- Search Console: `tools/seo_data.py queries --match marylebone --days 480 --country gbr` (and `all`), plus venue-name regexes, run 17 Dec 2026.
- DataForSEO: 13 Dec cache (`13-12-26/dataforseo-raw/`: keyword overview, bulk KD, ranked_keywords for Ellie Gillard, Lex Fleming, Alina Pullen and Diana V, live SERP for "old marylebone town hall wedding photographer", instant_pages for the three guides); 17 Dec calls (`17-12-26/`): live London desktop SERP for "marylebone town hall wedding", keyword overview for 59 phrases.
- Council and government pages [C], fetched 17 Dec 2026: adaytoremember.london venue page, seven room pages, FAQ and process pages; gov.uk give-notice page.
- Competitor pages fetched 17 Dec 2026: Ellie Gillard, Lucie Watson, Hannah Mia.
- In-repo: `13-12-26/competitor-research-13-dec.md` (sections 1.4, 2, 3, 5, 6, 7); `08-12-26/cannibalisation-audit-8-dec.md` (sections 2, 7b); `08-12-26/authority-list.md` (Love My Dress order); `06-12-26/copy-deck-homepage.md` (Tannaz and Chris facts and their status); `09-12-26/prep-engagement-page.md` (format); the High-Ranking Content template; decisions.md 8 Dec, 14 Dec.
