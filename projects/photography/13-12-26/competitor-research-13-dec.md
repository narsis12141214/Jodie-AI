# Competitor and keyword research, 13 Dec 2026

SEO Expert, for Hadi and Jodie. Internal document, not customer-facing copy. First pass with paid data (DataForSEO). Nothing under `27-11-26/rebuild/` was changed and nothing was deployed.

**The short version.**
1. **Our link profile is close to empty once the spam is removed.** DataForSEO counts 101 referring domains for us; of the 50 with the highest domain rank, 2 are not spam (privatelink.de, iranilink.co.uk), and a full list adds only Yell (nofollow), Mimoji and Distrilist. Every competitor carries the same automated spam ("Premium PBN Network Service", casino pages): it is noise across the whole sector and separates nobody. What separates them is the real layer: the photographers who rank for "london wedding photographer" show 30 to 50 or more real referring domains (award and documentary directories, venues, suppliers, councils, wedding blogs).
2. **The competitors' traffic comes from venue content, not from service pages.** Old Marylebone Town Hall guides are the largest single page for Ellie Gillard (Labs estimate 1,192 visits a month) and Lex Fleming (700), and the largest for Alina Pullen (184), whose domain is the same age as ours (registered 2022) and whose real-link count is the same as ours (2 of the top 50). "marylebone town hall wedding" has 2,400 UK searches a month; "islington town hall wedding" 1,600; "hackney town hall wedding" 1,000. We have one venue-led page in 26. **This gap is not authority; it is a page type we do not have.**
3. **Our three primaries are small searches.** "london elopement photographer" and "elopement photographer london" are 50 a month each (UK, falling 25% year on year), "london engagement photographer" 110. The large demand is the deferred head term ("london wedding photographer", 2,400) and the venue and planning searches.
4. **The local pack is the one place we already compete.** In DataForSEO's live London desktop results tonight our Business Profile sits 3rd in the pack for "elopement photographer london" and 2nd for "couples photographer london". The AI Overview on "islington town hall wedding photographer" builds its list from Business Profiles and says why: "Reviewers highlight his extensive experience at Islington Town Hall". Our profile has 34 photos; the profiles beside it have 66 to 897.

What this changes is in section 6: the Old Marylebone post moves to first place in the content queue and is shaped as a venue guide with the real wedding inside it; real links come from the specific sources the ranking sites already use; head terms stay deferred.

---

## 0. Spend and data notes

**Spend.** Cost log total $3.32 across 147 logged calls (`dataforseo-cost-log.jsonl`). The account balance fell from $50.87 to $47.00, a draw of $3.88. The $0.55 gap is not in any response's `cost` field; the likely cause is the four OnPage crawls billing per crawled page after the task was set (not confirmed with DataForSEO). Cap $15; well under it either way. Raw responses cached in `dataforseo-raw/` (git-ignored); nothing was bought twice.

**Credentials.** Read from `.env` at run time; never printed or written. One cached `appendix/user_data` response contained the account login; it was deleted tonight and the tool now never writes `appendix` responses to disk.

**Locations.** Volumes, difficulty and Labs data: United Kingdom (2826), English. Live SERPs: London, England, United Kingdom (1006886), English, google.com, 13 Dec 2026 between 23:40 and 23:50 UTC.

**How to read the numbers.**
- **Volume** = Google Ads monthly average via DataForSEO, UK, latest 12 months (last updated 21 Nov 2026). Google Ads groups close variants and rounds to bands (10, 20, 30, 40, 50, 70, 90, 110, 140, 170, 210, 260, 320, 390, 480, 590, 720, 880, 1,000, 1,300, 1,600, 1,900, 2,400 ...). Variants often share one figure ("london wedding photographer" and "wedding photographer london" both show 2,400): **never add variants together.**
- **KD** = DataForSEO keyword difficulty, 0 to 100. Its scale is not Ahrefs' or Semrush's; the playbook's under-20 gate was set on those. So beside every KD I give the average referring domains of the current top 10 (DataForSEO), which is the plainer test. "WINNABLE" below means KD under 20 and a top-10 average under 40 referring domains; "DEFER" otherwise.
- **Labs estimates** (keywords ranked, positions, "ETV" estimated monthly visits) come from DataForSEO's stored UK results, not London and not live. They are estimates for comparison between sites, not traffic.
- **Our own positions** come from Search Console through `tools/seo_data.py` only: UK, web, 12 Sep to 10 Dec 2026 (90 days), position shown only at 129 or more impressions. The window crosses the 9 to 11 Nov AI-impressions logging error and the 5 Dec branded-filter change (tool warning).

**Finding about the live SERPs (important).** DataForSEO's live London results for the head terms were directory-heavy (Bridestory, Locufy, Shutterturf, Wedmegood, Yell, Wezoree) and, for "london elopement photographer", led by Instagram posts and listicles. They did not reproduce Hadi's own London phone results of 8 Dec (Lex Fleming, Siobhan Amy, Alina Pullen, Olly Knight, Matilda Delves for the elopement query; Beatrici, Nathalie Delente, Abigail Steed, Lyndsey Goddard for the documentary query). A repeat on google.co.uk gave a third, different page. Organic links came back wrapped in Google redirect addresses (the real site is in the breadcrumb), which suggests Google serves automated requests a different page. Where the data agreed with Hadi's screens: "london engagement photographer" and "engagement photoshoot london" (Beatrici, Kari Bellamy, Liam + Bee), and the venue queries, which are clean photographer pages. **Treatment:** the live SERPs are used for SERP features, local packs, People also ask and AI Overviews, and as one view of page one; Labs' stored results (which name the same photographers Hadi saw) are used to choose competitors; Search Console stays the record of our own positions. Hadi's phone remains the check on what a London couple sees.

**Other limits.** Backlinks access works on this account (the test call succeeded). Business Profile lookups found nine of eleven profiles by name (not found: The Snapper, Chris Boland; The Snapper's 232 reviews come from the pack). Kristian Leven's sitemap did not answer and Alina Pullen's site let the crawler reach 6 pages; for both, Labs and the live crawl stand in. AI Overview content is loaded on request; I fetched it for six queries.

---

## 1. Keyword table (UK)

143 keywords in four clusters: seeds from the 5 Dec research doc and the venue list, plus the strongest finds from DataForSEO's `related_keywords` (three primaries), `keyword_suggestions` (eight seeds) and `keyword_ideas` (four primaries), which returned 756 candidates; off-topic and non-London ones (other cities, US elopement locations, jobs, photo booths) were dropped. Columns: volume (Google Ads via DataForSEO, UK, monthly average); KD (DataForSEO); average referring domains of the current top 10 (DataForSEO); intent (DataForSEO's classifier); CPC (UK, £, top-of-page estimate); SERP features recorded in DataForSEO's stored UK result (pack = local pack, AIO = AI Overview, img = image pack, vid = video, PAA = People also ask, FRO = "find results on", FS = featured snippet, KG = knowledge panel); trend = last 12 months against the 12 before; our Search Console row (UK, 12 Sep to 10 Dec 2026). "n/a" = DataForSEO returned no data (usually under 10 searches a month).

**Read first:**
- **Winnable and worth it:** the venue searches (Old Marylebone, Islington, Hackney, Chelsea, Camden, Wandsworth, Lambeth, Shoreditch, Mayfair Library: KD 0 to 7, 110 to 2,400 a month, top 10 averaging 2 to 48 referring domains; the "[venue] wedding photographer" forms are 40 to 90 a month), "proposal photographer london" (210, KD 0, up 25%), "pre wedding photography london" and "pre wedding photoshoot london" (170 each, KD 0, up 16%), "micro wedding photographer london" (90, KD 0), and our three primaries (50 to 110, KD 0).
- **Deferred:** "london wedding photographer" / "wedding photographer london" (2,400, KD 13 but the top 10 average 65 and 104 referring domains), "wedding photography london" (390, KD 31), "documentary wedding photographer london" (110, KD 26, top 10 average 68), "best wedding photographer london" (70, KD 25).
- **Where we already have a real row in Search Console:** "pre wedding photography london" average topmost position 18.3 across 192 impressions; "engagement photographer london" 22.0 across 357; "london couple photoshoot" 21.9 across 218; "couple photoshoot london" 23.5 across 253 (all UK, 12 Sep to 10 Dec 2026). All beyond position 10, so no snippet work (gate 1).
- **Elopement demand is small and falling:** both word orders 50 a month, down 25%; "elope in london" / "eloping in london" / "london elopement" 140 each (informational, AI Overview on all three, down 34%). The informational half is the elopement guide's job, not the service page's.
- **Trend caution:** many rows show 30% to 60% falls. Google Ads volume bands move in steps at these sizes, and Google's own volume reporting changed in 2025 and 2026; read "down" as direction, not size.

### 1.1 Elopement, town hall, micro wedding

| Keyword | UK vol/mo | KD | Top-10 avg ref. domains | Intent | CPC £ | SERP features (DataForSEO, UK) | 12-mo trend | Our GSC, UK, 90 days | Call |
|---|---|---|---|---|---|---|---|---|---|
| london elopement photographer | 50 | 0 | 2 | commercial | 3.20 | AIO,PAA,img | down -25% | 202 imp, 0 clk, pos 36.4 | WINNABLE |
| elopement photographer london | 50 | 0 | 17 | commercial | 3.20 | FRO,pack,img | down -25% | 231 imp, 0 clk, pos 30.8 | WINNABLE |
| elopement photography london | n/a | n/a |  | commercial |  | n/a | flat 0 | none | no volume (under 10 or untracked) |
| elopement photographer | 110 | 0 | 34 | commercial | 3.02 | AIO,pack | down -47% | 130 imp, 0 clk, pos 66.3 | WINNABLE |
| elopement photography | 70 | 9 | 49 | informational | 1.22 | PAA,pack,img | flat +10% | 5 imp, 0 clk, low sample | DEFER |
| elopement photographer uk | 10 | 37 |  | commercial |  | PAA | down -45% | 31 imp, 0 clk, low sample | DEFER |
| uk elopement photographer | 10 | 37 |  | commercial |  | n/a | down -23% | 3 imp, 0 clk, low sample | DEFER |
| elopement packages london | 10 | 0 | 2 | commercial | 2.41 | n/a | down -45% | none | WINNABLE |
| elopement packages in london | n/a | n/a |  | n/a |  | n/a | n/a | none | no volume (under 10 or untracked) |
| london elopement packages | 10 | 0 |  | commercial | 0.27 | img | down -40% | none | WINNABLE |
| elopement packages uk | 260 | 18 | 24 | commercial | 1.51 | AIO | flat -14% | none | WINNABLE |
| elopement photography packages | 10 | n/a |  | navigational | 2.22 | n/a | down -76% | 17 imp, 0 clk, low sample | no KD |
| elopement photography packages london | n/a | n/a |  | n/a |  | n/a | n/a | none | no volume (under 10 or untracked) |
| elope in london | 140 | 0 | 0 | informational | 2.38 | AIO,PAA,forums | down -34% | none | WINNABLE |
| eloping in london | 140 | 0 |  | informational | 2.38 | AIO,PAA,img | down -34% | 2 imp, 0 clk, low sample | WINNABLE |
| london elopement | 140 | 0 |  | informational | 1.71 | AIO,forums,img | down -35% | 18 imp, 1 clk, low sample | WINNABLE |
| elopement london | 140 | 0 | 6 | commercial | 1.71 | AIO,PAA,img | down -35% | 4 imp, 0 clk, low sample | WINNABLE |
| how to elope in london | 10 | n/a |  | informational |  | n/a | flat -8% | none | no KD |
| elopement wedding photography london | 10 | n/a |  | navigational |  | n/a | flat +12% | 47 imp, 0 clk, low sample | no KD |
| elopement wedding photographer | 30 | 34 |  | commercial | 1.55 | pack,PAA,vid | down -36% | 6 imp, 0 clk, low sample | DEFER |
| photographer for elopement | 110 | 0 | 29 | commercial | 3.02 | pack,forums,img | down -47% | none | WINNABLE |
| elopement photography pricing | 10 | n/a |  | commercial |  | n/a | down -68% | 11 imp, 0 clk, low sample | no KD |
| london elopement planner | n/a | n/a |  | navigational |  | n/a | n/a | none | no volume (under 10 or untracked) |
| elopement planner london | n/a | n/a |  | n/a |  | n/a | n/a | none | no volume (under 10 or untracked) |
| registry office wedding photographer london | 10 | n/a |  | navigational | 2.89 | n/a | down -73% | none | no KD |
| register office wedding photographer london | n/a | n/a |  | transactional |  | n/a | n/a | none | no volume (under 10 or untracked) |
| town hall wedding photographer london | n/a | n/a |  | navigational |  | n/a | flat 0 | none | no volume (under 10 or untracked) |
| london town hall wedding photographer | n/a | n/a |  | n/a |  | n/a | n/a | none | no volume (under 10 or untracked) |
| registry office wedding photographer | n/a | n/a |  | navigational |  | n/a | flat 0 | none | no volume (under 10 or untracked) |
| town hall wedding photographer | n/a | n/a |  | commercial |  | n/a | n/a | none | no volume (under 10 or untracked) |
| micro wedding photographer london | 90 | 0 |  | commercial | 5.04 | AIO,FRO,pack,img | down -21% | 28 imp, 0 clk, low sample | WINNABLE |
| london micro wedding photographer | 40 | 0 | 0 | commercial | 5.23 | n/a | down -18% | 1 imp, 0 clk, low sample | WINNABLE |
| small wedding photographer london | n/a | n/a |  | commercial |  | n/a | flat 0 | 2 imp, 0 clk, low sample | no volume (under 10 or untracked) |
| intimate wedding photographer london | n/a | n/a |  | navigational |  | n/a | flat 0 | 12 imp, 0 clk, low sample | no volume (under 10 or untracked) |
| micro wedding london | 40 | 0 | 1 | commercial | 1.60 | forums,img | down -35% | none | WINNABLE |
| registry office wedding london | 590 | 5 | 95 | navigational | 1.14 | AIO,FRO,pack,PAA,img | up +20% | none | DEFER |
| small wedding london | 40 | 0 | 0 | commercial | 1.67 | PAA,img | down -41% | none | WINNABLE |
| elopement photographer near me | 10 | n/a |  | commercial | 1.99 | n/a | down -30% | 3 imp, 0 clk, low sample | no KD |

### 1.2 Wedding, with the style words

| Keyword | UK vol/mo | KD | Top-10 avg ref. domains | Intent | CPC £ | SERP features (DataForSEO, UK) | 12-mo trend | Our GSC, UK, 90 days | Call |
|---|---|---|---|---|---|---|---|---|---|
| london wedding photographer | 2400 | 13 | 65 | commercial | 6.57 | FRO,pack,img | down -15% | 564 imp, 4 clk, pos 51.7 | DEFER |
| wedding photographer london | 2400 | 13 | 104 | commercial | 6.42 | FRO,pack,img | down -19% | 579 imp, 0 clk, pos 45.9 | DEFER |
| wedding photography london | 390 | 31 | 88 | commercial | 6.02 | AIO,FRO,pack,PAA,img | down -25% | 654 imp, 0 clk, pos 30.3 | DEFER |
| documentary wedding photographer london | 110 | 26 | 68 | commercial | 6.65 | forums | down -46% | 7 imp, 0 clk, low sample | DEFER |
| london documentary wedding photographer | 110 | 26 | 73 | commercial | 6.65 | AIO,FRO,pack | down -46% | 1 imp, 0 clk, low sample | DEFER |
| documentary wedding photographer | 590 | 0 | 54 | commercial | 3.02 | AIO,pack | down -21% | none | DEFER |
| documentary wedding photography | 140 | 2 | 56 | informational | 5.84 | AIO,img,pack,vid | down -51% | none | DEFER |
| documentary style wedding photography | 260 | 0 | 24 | informational | 4.24 | AIO,PAA | down -37% | none | WINNABLE |
| documentary wedding photography london | 10 | n/a |  | navigational | 2.03 | n/a | down -25% | none | no KD |
| photojournalistic wedding photographer london | n/a | n/a |  | commercial |  | n/a | n/a | none | no volume (under 10 or untracked) |
| photojournalistic wedding photography | 50 | 9 | 61 | informational | 5.80 | AIO,PAA,img | down -80% | none | DEFER |
| reportage wedding photographer london | 10 | n/a |  | navigational |  | n/a | down -52% | none | no KD |
| reportage wedding photography | 50 | 0 | 50 | informational | 6.72 | AIO,vid,pack | down -66% | none | DEFER |
| candid wedding photographer london | n/a | n/a |  | navigational |  | n/a | flat 0 | 2 imp, 0 clk, low sample | no volume (under 10 or untracked) |
| candid wedding photography | 260 | 0 | 1 | informational | 4.17 | AIO,FRO,pack,img | down -46% | none | WINNABLE |
| natural wedding photographer london | 10 | n/a |  | commercial |  | n/a | flat +0% | none | no KD |
| natural wedding photography london | 10 | n/a |  | commercial |  | n/a | down -17% | 36 imp, 0 clk, low sample | no KD |
| alternative wedding photographer london | 10 | 39 | 28 | navigational | 2.69 | PAA,img,pack | down -55% | 27 imp, 0 clk, low sample | DEFER |
| alternative wedding photography london | 10 | n/a |  | navigational |  | n/a | down -40% | 14 imp, 0 clk, low sample | no KD |
| creative wedding photographer london | 10 | n/a |  | navigational |  | n/a | n/a | 58 imp, 0 clk, low sample | no KD |
| relaxed wedding photographer london | 20 | n/a |  | navigational |  | n/a | up +262% | none | no KD |
| fun wedding photographer london | n/a | n/a |  | commercial |  | n/a | flat 0 | 9 imp, 0 clk, low sample | no volume (under 10 or untracked) |
| modern wedding photographer london | 10 | n/a |  | commercial |  | n/a | up +114% | none | no KD |
| editorial wedding photographer london | 40 | 28 | 76 | navigational | 4.04 | AIO,pack,img | down -56% | 2 imp, 1 clk, low sample | DEFER |
| luxury wedding photographer london | 10 | 33 | 51 | commercial | 1.25 | FRO,pack,img | down -76% | 3 imp, 0 clk, low sample | DEFER |
| best wedding photographer london | 70 | 25 | 86 | commercial | 5.04 | FRO,pack,forums,img | down -70% | 2 imp, 0 clk, low sample | DEFER |
| best wedding photographers in london | 70 | 25 | 88 | commercial | 5.04 | FRO,pack,ads | down -70% | 10 imp, 0 clk, low sample | DEFER |
| affordable wedding photographer london | 140 | 0 | 12 | commercial | 5.76 | AIO,FRO,pack | down -25% | 21 imp, 0 clk, low sample | WINNABLE |
| wedding photographer london prices | 140 | 0 | 7 | commercial | 3.96 | AIO,PAA,img | down -44% | 2 imp, 0 clk, low sample | WINNABLE |
| wedding photographer cost london | 140 | 4 | 6 | commercial | 3.96 | AIO,forums,PAA | down -44% | none | WINNABLE |
| asian wedding photographer london | 480 | 0 | 27 | commercial | 5.15 | AIO,pack,img | up +31% | 1 imp, 0 clk, low sample | WINNABLE |
| persian wedding photographer london | n/a | n/a |  | navigational |  | n/a | flat 0 | none | no volume (under 10 or untracked) |
| iranian wedding photographer london | 10 | n/a |  | commercial |  | n/a | down -50% | none | no KD |
| film wedding photographer london | 10 | n/a |  | commercial | 3.54 | n/a | new | none | no KD |
| wedding photographer london uk | 2400 | 13 | 79 | commercial | 6.42 | FRO,pack,forums | down -19% | 97 imp, 0 clk, low sample | DEFER |

### 1.3 Couples, engagement, pre-wedding, proposal

| Keyword | UK vol/mo | KD | Top-10 avg ref. domains | Intent | CPC £ | SERP features (DataForSEO, UK) | 12-mo trend | Our GSC, UK, 90 days | Call |
|---|---|---|---|---|---|---|---|---|---|
| london engagement photographer | 110 | 0 | 0 | commercial | 4.86 | AIO,pack | down -48% | 195 imp, 0 clk, pos 45.4 | WINNABLE |
| engagement photographer london | 110 | 0 |  | commercial | 5.72 | pack,img | down -49% | 357 imp, 3 clk, pos 22.0 | WINNABLE |
| engagement photoshoot london | 50 | 0 | 1 | commercial | 2.72 | PAA,img,pack | down -44% | 56 imp, 1 clk, low sample | WINNABLE |
| london engagement photoshoot | 110 | 0 | 0 | commercial | 4.86 | img,pack | down -48% | 116 imp, 0 clk, low sample | WINNABLE |
| engagement photos london | 50 | 0 | 1 | commercial | 3.26 | FS | down -48% | 112 imp, 0 clk, low sample | WINNABLE |
| engagement photography london | 110 | 0 | 0 | commercial | 5.72 | pack,img | down -49% | 38 imp, 0 clk, low sample | WINNABLE |
| engagement shoot london | 20 | 37 |  | commercial | 1.01 | PAA,img | down -24% | none | DEFER |
| london engagement shoot | 20 | 37 |  | commercial | 2.88 | PAA,img | down -26% | 104 imp, 0 clk, low sample | DEFER |
| couple photoshoot london | 110 | 3 |  | navigational | 1.59 | FRO,pack | down -33% | 253 imp, 2 clk, pos 23.5 | WINNABLE |
| london couple photoshoot | 110 | 0 | 0 | navigational | 1.59 | FRO,pack,img | down -33% | 218 imp, 1 clk, pos 21.9 | WINNABLE |
| couples photoshoot london | 140 | 3 |  | navigational | 1.54 | PAA,img,FRO,pack | n/a | 10 imp, 0 clk, low sample | WINNABLE |
| couples photographer london | 10 | n/a |  | commercial |  | n/a | down -78% | 156 imp, 1 clk, pos 28.1 | no KD |
| london couples photographer | 10 | n/a |  | navigational | 2.57 | n/a | flat -6% | 141 imp, 0 clk, pos 29.2 | no KD |
| couple photographer london | n/a | n/a |  | navigational |  | n/a | flat 0 | 6 imp, 1 clk, low sample | no volume (under 10 or untracked) |
| couples photography london | 20 | 0 |  | commercial | 1.47 | FRO,pack,img | down -53% | 2 imp, 0 clk, low sample | WINNABLE |
| couples photography | 1900 | 0 |  | informational | 1.01 | FRO,pack,img | up +461% | 154 imp, 0 clk, pos 59.9 | WINNABLE |
| couple photoshoot | 880 | 0 | 0 | informational | 1.11 | FRO,pack,PAA | down -61% | 7 imp, 0 clk, low sample | WINNABLE |
| professional couple photoshoot london | 10 | 37 |  | navigational |  | PAA | down -84% | 12 imp, 0 clk, low sample | DEFER |
| couple photoshoot packages london | n/a | n/a |  | transactional |  | n/a | n/a | none | no volume (under 10 or untracked) |
| couples photoshoot price london | n/a | n/a |  | n/a |  | n/a | n/a | none | no volume (under 10 or untracked) |
| pre wedding photoshoot london | 170 | 0 | 0 | commercial | 3.75 | img,google_reviews,KG | up +16% | 63 imp, 0 clk, low sample | WINNABLE |
| pre wedding photographer london | 50 | 0 |  | commercial |  | FRO,pack | flat +6% | 72 imp, 0 clk, low sample | WINNABLE |
| pre wedding shoot london | 30 | 0 | 0 | commercial | 2.91 | pack,PAA,forums,img | down -45% | 16 imp, 0 clk, low sample | WINNABLE |
| london pre wedding photoshoot | 20 | 0 |  | navigational | 2.06 | n/a | down -25% | 13 imp, 1 clk, low sample | WINNABLE |
| pre wedding photography london | 170 | 0 | 0 | commercial | 3.75 | FRO,pack,img | up +16% | 192 imp, 0 clk, pos 18.3 | WINNABLE |
| anniversary photoshoot london | n/a | n/a |  | commercial |  | n/a | flat 0 | none | no volume (under 10 or untracked) |
| proposal photographer london | 210 | 0 | 1 | commercial | 5.82 | FRO,pack | up +25% | 116 imp, 0 clk, low sample | WINNABLE |
| london proposal photographer | 210 | 0 | 1 | commercial | 5.82 | AIO,FRO,pack | up +25% | 90 imp, 0 clk, low sample | WINNABLE |
| surprise proposal photographer london | n/a | n/a |  | n/a |  | n/a | n/a | none | no volume (under 10 or untracked) |
| proposal photography london | n/a | n/a |  | commercial |  | n/a | flat 0 | none | no volume (under 10 or untracked) |
| engagement photoshoot | 1300 | 0 | 2 | informational | 0.99 | AIO,FRO,pack,PAA,img | down -18% | 86 imp, 0 clk, low sample | WINNABLE |
| pre wedding photoshoot | 480 | 0 | 6 | commercial | 2.82 | AIO,PAA | down -47% | 120 imp, 0 clk, low sample | WINNABLE |
| engagement photoshoot locations london | n/a | n/a |  | commercial |  | n/a | n/a | none | no volume (under 10 or untracked) |
| best places for engagement photos london | n/a | n/a |  | commercial |  | n/a | flat 0 | none | no volume (under 10 or untracked) |
| couple photoshoot locations london | n/a | n/a |  | n/a |  | n/a | n/a | none | no volume (under 10 or untracked) |
| awkward couple photoshoot london | n/a | n/a |  | transactional |  | n/a | n/a | none | no volume (under 10 or untracked) |
| photoshoot in london for couple | 140 | 0 | 0 | commercial | 1.54 | AIO,FRO,pack | down -30% | none | WINNABLE |
| holiday photographer london | n/a | n/a |  | commercial |  | n/a | flat 0 | none | no volume (under 10 or untracked) |
| vacation photographer london | 40 | 0 | 4 | navigational |  | img | up +47% | none | WINNABLE |
| london photoshoot | 720 | 0 | 58 | informational | 1.76 | FRO,pack,img,PAA | down -52% | 3 imp, 0 clk, low sample | DEFER |

### 1.4 Venues

| Keyword | UK vol/mo | KD | Top-10 avg ref. domains | Intent | CPC £ | SERP features (DataForSEO, UK) | 12-mo trend | Our GSC, UK, 90 days | Call |
|---|---|---|---|---|---|---|---|---|---|
| old marylebone town hall wedding photographer | 90 | 0 |  | navigational | 7.99 | AIO | flat +14% | none | WINNABLE |
| marylebone town hall wedding photographer | 40 | 0 | 0 | navigational | 11.57 | img | flat -6% | none | WINNABLE |
| old marylebone town hall wedding | 720 | 0 | 14 | navigational | 2.27 | AIO,img,PAA,vid,google_reviews,KG | up +135% | none | WINNABLE |
| marylebone town hall wedding | 2400 | 0 | 14 | navigational | 2.63 | AIO,PAA,vid,img,KG,google_reviews | up +83% | none | WINNABLE |
| old marylebone town hall | 8100 | 2 | 18 | navigational | 3.03 | AIO,PAA,KG,google_reviews | up +46% | none | WINNABLE |
| chelsea old town hall wedding photographer | 50 | 0 | 1 | navigational | 11.91 | AIO,img | down -16% | none | WINNABLE |
| chelsea town hall wedding photographer | 40 | n/a |  | navigational | 8.33 | n/a | up +96% | none | no KD |
| chelsea old town hall wedding | 480 | 7 | 29 | navigational | 1.01 | pack,PAA,img | up +45% | none | WINNABLE |
| chelsea old town hall | 33100 | 8 | 32 | navigational | 1.14 | AIO,PAA,img,google_reviews,KG | flat +11% | none | WINNABLE |
| islington town hall wedding photographer | 90 | 0 |  | navigational | 4.98 | AIO,img | down -26% | none | WINNABLE |
| islington town hall wedding | 1600 | 0 | 14 | navigational | 3.89 | AIO,vid,img,google_reviews,KG | up +38% | none | WINNABLE |
| hackney town hall wedding photographer | 50 | 0 |  | navigational | 9.37 | AIO | up +94% | none | WINNABLE |
| hackney town hall wedding | 1000 | 0 | 16 | navigational | 2.21 | img,AIO,KG,google_reviews | flat -5% | none | WINNABLE |
| asylum chapel wedding | 90 | 0 | 1 | navigational |  | AIO,img,vid,KG,google_reviews | flat -6% | none | WINNABLE |
| asylum chapel wedding photographer | 30 | n/a |  | navigational |  | n/a | up +215% | none | no KD |
| asylum chapel | 5400 | 0 | 50 | informational | 1.09 | AIO,PAA,shortvid,img,vid,KG,google_reviews | flat +8% | none | DEFER |
| fitzrovia chapel wedding | 260 | 3 | 37 | navigational | 0.80 | AIO,img,PAA,vid,google_reviews,KG | flat -10% | none | WINNABLE |
| fitzrovia chapel wedding photographer | n/a | n/a |  | navigational |  | n/a | flat 0 | none | no volume (under 10 or untracked) |
| st dunstan in the east wedding photos | n/a | n/a |  | informational |  | n/a | flat 0 | none | no volume (under 10 or untracked) |
| st dunstan in the east photoshoot | 30 | 0 | 44 | informational |  | img | flat +6% | none | DEFER |
| westminster register office wedding | 110 | 0 | 15 | navigational | 0.51 | AIO,PAA,img,KG,google_reviews | up +48% | none | WINNABLE |
| mayfair library wedding | 390 | 0 | 2 | navigational | 3.17 | img,AIO,KG,google_reviews | up +69% | none | WINNABLE |
| camden town hall wedding | 590 | 0 | 5 | navigational | 0.84 | FRO,pack,img,PAA,shortvid | n/a | none | WINNABLE |
| lambeth town hall wedding | 210 | 0 | 4 | navigational | 3.07 | AIO,img | flat +13% | none | WINNABLE |
| wandsworth town hall wedding | 320 | 0 | 4 | navigational | 3.03 | FRO,pack,PAA,img | up +28% | none | WINNABLE |
| shoreditch town hall wedding | 110 | 0 | 48 | navigational | 2.53 | AIO,img,third_party_reviews,google_reviews,KG | up +60% | none | DEFER |
| the ned wedding photographer | n/a | n/a |  | n/a |  | n/a | n/a | none | no volume (under 10 or untracked) |
| sky garden wedding photographer | n/a | n/a |  | n/a |  | n/a | n/a | none | no volume (under 10 or untracked) |
| the shard wedding photographer | n/a | n/a |  | n/a |  | n/a | n/a | none | no volume (under 10 or untracked) |
| wembley town hall wedding | 20 | n/a |  | informational | 6.51 | n/a | flat -14% | none | no KD |

---

## 2. Page one, live (London, 13 Dec 2026)

`serp/google/organic/live/advanced`, London, English, google.com, depth 100 (so we see where we sit beyond page one); three primaries on desktop and mobile, fourteen secondaries on desktop. **Read section 0 first: these are a data centre's results, not a London couple's phone, and for the head terms they did not match Hadi's 8 Dec screens.** Page type is a rule-based label from domain, path and title, checked by eye for the rows discussed below.

### 2.1 Summary

| Query | Device | Page-one mix (top 10 organic) | Local pack | AI Overview | Us |
|---|---|---|---|---|---|
| london wedding photographer | desktop | 9 directories or listicles | Snapper 232, Kristian Leven 148, Emma-Jane 149 | no | not in first 74 organic |
| london wedding photographer | mobile | 10 directories or listicles | same three | no | not in first 82 |
| london elopement photographer | desktop | 4 Instagram, 4 listicles, 1 venue/service, 1 post | Snapper, Kristian Leven, Emma-Jane | no | 32 (page 4), the elopement guide |
| london elopement photographer | mobile | 6 listicles, 3 Instagram, 1 homepage | same three | yes (top) | 28 (page 3), the elopement guide |
| london engagement photographer | desktop | 5 session posts, 2 service pages, WPJA list | The Photo Team 383, Emma-Jane 149, Event Photographer London 280 | yes (top) | not in first 73 |
| london engagement photographer | mobile | 5 homepages, 3 lists, 2 Instagram | Snapper 232, Emma-Jane 149, Adams Wedding Photography 136 | yes | not in first 92 |
| elopement photographer london | desktop | 6 listicles, 2 Instagram, 1 photographer | Kristian Leven, Snapper, **Hadi Photography London 98 (3rd)** | no | 47 (page 5), the elopement guide |
| wedding photographer london | desktop | 10 directories or listicles | Snapper, Emma-Jane, Kristian Leven | no | not in first 76 |
| wedding photography london | desktop | 9 directories or listicles | Emma-Jane 149, Amanda Akokhia 63, The Kensington Photographer 158 | no | not in first 76 |
| documentary wedding photographer london | desktop | 3 photographer pages, 3 social, 2 posts, 2 lists | Kristian Leven, Snapper, Tell The Story Films 110 | no | not in first 95 |
| alternative wedding photographer london | desktop | 8 listicles | Kristian Leven, Emma-Jane, Snapper | yes (top) | not in first 84 |
| micro wedding photographer london | desktop | 4 photographer pages, 2 posts | Emma-Jane, Kristian Leven, Snapper | yes | 30 (page 4), micro-wedding post |
| engagement photoshoot london | desktop | 7 session posts or guides, 1 service page (Beatrici 1st) | none | yes | not in first 95 |
| couple photoshoot london | desktop | 3 photographer pages, 3 posts | Moments with Nadine 322, The Photo Team 383, Karolina Heller 136 | no | not in first 66 |
| couples photographer london | desktop | mixed: 3 lists, 2 homepages | Snapper, **Hadi Photography London 98 (2nd)**, The Photo Team | no | not in first 93 |
| pre wedding photoshoot london | desktop | 4 location guides or lists, 2 photographers | Snapper, Kristian Leven, Emma-Jane | no | not in first 96 |
| proposal photographer london | desktop | 5 lists or agencies, 2 Instagram | none | yes | not in first 95 |
| old marylebone town hall wedding photographer | desktop | **9 photographer venue pages** | none | no | not in first 97 |
| islington town hall wedding photographer | desktop | **6 venue pages, 2 real-wedding posts** | none | yes, built from Business Profiles | not in first 93 |
| chelsea old town hall wedding photographer | desktop | 5 real-wedding posts, the council page, Hitched | none | yes (top) | not in first 95 |

**What the twenty pages say.**
- **The head terms are directory pages plus a pack.** On "london wedding photographer" and "wedding photographer london" no photographer's own page reached the top 10 in this view; the pack holds three profiles with 148 to 232 reviews. Even allowing for the data-centre distortion, gate 6 applies: the pack is the reachable unit.
- **The venue queries are the cleanest pages on the list:** no pack, no directories, nine of ten results on "old marylebone town hall wedding photographer" are photographers' own pages titled "[Venue] Wedding Photographer" (Lucie Watson, Hannah Mia, Graham Nixon, Joasis, Kirsty Mackenzie, Will Fuller, David Stubbs, Savarese, Guy Milnes). Islington is the same shape. These are pages a small photographer can win.
- **Our Business Profile already appears** in two packs (elopement, couples). Our site appears only through the two blog guides, beyond page 3.
- **People also ask** was returned on five queries and is price- and logistics-led: "How much for a wedding photographer for 2 hours?", "How much does it cost to get married in Islington Town Hall?", "How much should a couple's photoshoot cost?", "Can you hire a photographer for 2 hours?", "Is $500 a lot for engagement photos?", and "What is the 30 minute rule for weddings?" (four times; still unverified what Google means by it, as on 8 Dec).
- **Image packs** appear on every query (the first at absolute result positions 4 to 32, on the documentary query not until 99). No video packs were returned on any of the twenty.

### 2.2 The AI Overviews (loaded on request, London, desktop unless stated)

- **"islington town hall wedding photographer":** heading "Photographers with Islington Town Hall Experience", built from Business Profile cards: Gary Williams Photography (5.0, 209 reviews), "Why he fits: Reviewers highlight his extensive experience at Islington Town Hall, calm presence, and familiarity with ceremony procedures and photo spots", and John Sanders Weddings (5.0, 116). Then "Quick Comparison" and "Quick Venue Tips for Photos". **The overview is reading review text for the venue name.** That is an observation from one overview, not a documented mechanism.
- **"micro wedding photographer london":** opens with a price band ("£750 to £850 for 2 hours ... budget options from about £250 to £450 an hour"), then "Dedicated Micro Wedding Packages & Rates" built from profiles with published prices and counts: Lucy Darby Photography (5.0, 75; £850 for 2 hours, 25-photo preview in 2 days, 200+ finals in 6 weeks, "covers London town halls like Chelsea and The Old Marylebone"), Will Fuller Photography (5.0, 36; £750 for 2 hours, about 150 photos; £1,250 for 4 hours). Same pattern as Hadi's 8 Dec engagement screen: **published price plus photo count plus named venues is what the overview quotes.**
- **"alternative wedding photographer london":** names Emma-Jane, The Snapper and Kristian Leven as "top-rated choices", plus We Heart Pictures and Photos by Jess Rose. The three named are the three pack profiles.
- "london engagement photographer", "london elopement photographer" (mobile) and "engagement photoshoot london": an overview was flagged but none loaded on the repeat request. Not read.

### 2.3 Page one, query by query

**"london wedding photographer"**, desktop, London, 2026-12-13 23:40 UTC. Features: find_results_on, local_pack, images. Local pack: The Snapper - London Wedding Photographer (232); Kristian Leven Photography (148); Emma-Jane Photography (149). People also ask: none returned. Us: not in the first 74 organic results.

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | bridestory.com | /london/videography | Professional Videographers / Wedding vendors in London | directory / listicle / marketplace |
| 2 | locufy.com | /.../All towns | Wedding Photographer London - Compare & Book / Locufy | directory / listicle / marketplace |
| 3 | shutterturf.com | /blog/wedding-photogra... | 36 Outstanding Wedding Photographers in London (2024) | directory / listicle / marketplace |
| 4 | wedmegood.com | /vendors/wedding-ph... | 20 Best Wedding Photographers in London with Prices | directory / listicle / marketplace |
| 5 | pixtonmedia.com | /Areas we cover | Wedding Photographer in London | directory / listicle / marketplace |
| 6 | elegancemedia.co.uk | /post/best-wedding... | Best Wedding Photographers in London - 2025 Guide | directory / listicle / marketplace |
| 7 | yell.com | /.../South West London | Wedding Photographers Near Me in South West London | directory / listicle / marketplace |
| 8 | guidesforbrides.co.uk | /wedding-photographers | Wedding photographers in South London | directory / listicle / marketplace |
| 9 | wezoree.com | /Inspiration/Venues & Vendors | Best 12 London Wedding Photographers ... | directory / listicle / marketplace |

**"london wedding photographer"**, mobile, London, 2026-12-13 23:41 UTC. Features: find_results_on, local_pack, people_also_search, images. Local pack: The Snapper - London Wedding Photographer (232); Kristian Leven Photography (148); Emma-Jane Photography (149). People also ask: none returned. Us: not in the first 82 organic results.

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | captureus.co.uk | / | https://www.captureus.co.uk/wedding-pricing | directory / listicle / marketplace |
| 2 | businessrank.co.uk | / | Wedding Photography in London - Business Rank | directory / listicle / marketplace |
| 3 | weddingwire.com | / | The 10 Best Wedding Photographers in United Kingdom | directory / listicle / marketplace |
| 4 | smailads.com | / | Best Wedding Photographers in London: Find Your Perfect Match | directory / listicle / marketplace |
| 5 | pixtonmedia.com | / | Wedding Photographer in London | directory / listicle / marketplace |
| 6 | bridestory.com | / | Showing results for Videography vendors in London, United Kingdom. | directory / listicle / marketplace |
| 7 | wedmegood.com | / | 20 Best Wedding Photographers in London with Prices | directory / listicle / marketplace |
| 8 | elegancemedia.co.uk | / | Best Wedding Photographers in London - 2025 Guide | directory / listicle / marketplace |
| 9 | locufy.com | / | Wedding Photographer London - Compare & Book / Locufy | directory / listicle / marketplace |
| 10 | mywed.com | / | Couple photographers in London - 9 best photographers | directory / listicle / marketplace |

**"london elopement photographer"**, desktop, London, 2026-12-13 23:41 UTC. Features: find_results_on, local_pack, images. Local pack: The Snapper - London Wedding Photographer (232); Kristian Leven Photography (148); Emma-Jane Photography (149). People also ask: none returned. Us: organic 32 (results page 4): How to Elope in London: The Complete Guide (2026).

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | instagram.com | /... | Fancy a walk down the park? Wishing a lifelong happiness ... | social / forum |
| 2 | motiejus.com | /blog/engagement-photogr... | London Engagement Photographer | blog / real wedding or session |
| 3 | instagram.com | /london.elopements | london.elopements | social / forum |
| 4 | weddingplanner.co.uk | /wedding-inspiration/w... | 18 Amazing Wedding Photographers In London | directory / listicle / marketplace |
| 5 | instagram.com | /... | Flashback to this goergous day in London. My favourite city ... | social / forum |
| 6 | yelp.co.uk | /search/find_loc=London | https://www.yelp.co.uk/search?find_desc=Wedding+Ph... | directory / listicle / marketplace |
| 7 | hitched.co.uk | /.../North London | Elene Photography - North London | directory / listicle / marketplace |
| 8 | cavendishbanqueting.co.uk | /best-wedding-phot... | 15 Best Wedding Photographers in London | directory / listicle / marketplace |
| 9 | instagram.com | /CLrlyCHB-iX | #couplesinlove #elopement #londonromance # ... | social / forum |
| 10 | robertafacchin.wpengine.com | /wedding-photogra... | London wedding photographer | photographer service or venue page |

**"london elopement photographer"**, mobile, London, 2026-12-13 23:42 UTC. Features: ai_overview, find_results_on, local_pack, people_also_search, images. Local pack: The Snapper - London Wedding Photographer (232); Kristian Leven Photography (148); Emma-Jane Photography (149). People also ask: none returned. Us: organic 28 (results page 3): How to Elope in London: The Complete Guide (2026).

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | instagram.com | / | Fancy a walk down the park? Wishing a lifelong happiness to this amazi | social / forum |
| 2 | instagram.com | / | Flashback to this goergous day in London. My favourite city.  | social / forum |
| 3 | eventsense.co.uk | / | The 19 Best Wedding Photographers in London, Greater London | directory / listicle / marketplace |
| 4 | motiejus.com | / | London Engagement Photographer | photographer homepage |
| 5 | weddingplanner.co.uk | / | 18 Amazing Wedding Photographers In London | directory / listicle / marketplace |
| 6 | yelp.co.uk | / | https://www.yelp.co.uk/search?find_desc=Wedding+Ph... | directory / listicle / marketplace |
| 7 | instagram.com | / | The most beautiful couple in the warmth of the sunset, perfection   | social / forum |
| 8 | hitched.co.uk | / | Elene Photography - North London | directory / listicle / marketplace |
| 9 | weddingplanner.co.uk | / | London Based Wedding Photographers You Need To Know ... | directory / listicle / marketplace |
| 10 | cavendishbanqueting.co.uk | / | 15 Best Wedding Photographers in London | directory / listicle / marketplace |

**"london engagement photographer"**, desktop, London, 2026-12-13 23:42 UTC. Features: ai_overview, local_pack, images. Local pack: The Photo Team (383); Emma-Jane Photography (149); Event Photographer London (280). People also ask: none returned. Us: not in the first 73 organic results.

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | annamariestepney.co.uk | /london-engagement-p... | London Engagement Photography ~ Lucy & Andy ~ i heart u | blog / real wedding or session |
| 2 | beckywoodweddings.co.uk | /weddingblog | Borough Market, London, Engagement Photoshoot with ... | blog / real wedding or session |
| 3 | hannahlarkinphotography.com | /south-bank-enga... | London Engagement Photography - South Bank ... | photographer service or venue page |
| 4 | wpja.com | /london | 2026 Top 10 Engagement Photographers Near London | directory / listicle / marketplace |
| 5 | annelimarinovich.com | /Blog | London Engagement Photography Advice by Anneli Marinovich | photographer service or venue page |
| 6 | owenbweddings.com | /engagement-photo... | Engagement shoots in London - Owen Billcliffe | blog / real wedding or session |
| 7 | fayewildephotography.com | /blog/josh-a... | Josh and Josie's stylish engagement session in Mayfair ... | blog / real wedding or session |
| 8 | google.com | / | Engagement photoshoot in a London park area with ... | Google-hosted (unresolved) |
| 9 | victorguidini.com | /london-engagement-ph... | London pre-wedding photos - Jessie & Josh | blog / real wedding or session |

**"london engagement photographer"**, mobile, London, 2026-12-13 23:43 UTC. Features: ai_overview, find_results_on, local_pack, people_also_search, images. Local pack: The Snapper - London Wedding Photographer (232); Emma-Jane Photography (149); Adams Wedding Photography (136). People also ask: none returned. Us: not in the first 92 organic results.

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | yelp.co.uk | / | https://www.yelp.co.uk/search?cflt=sessionphotogra... | directory / listicle / marketplace |
| 2 | uk.pinterest.com | / | Engagement London  / Photographer in London | social / forum |
| 3 | raccoonlondon.com | / | Raccoon London / Videography & Photography Agency London | directory / listicle / marketplace |
| 4 | photographers.com.tr | / | 11 London Proposal and Engagement Photographers | directory / listicle / marketplace |
| 5 | itakeyou.co.uk | / | Engagement photo shoot,London engagement photograher - Itakeyou. | photographer homepage |
| 6 | themissjonesagency.com | / | Miss Jones Agency: Photographers + Directors Agent London | photographer homepage |
| 7 | itakeyou.co.uk | / | London Engagement Photography, London Engagement - Itakeyou. | photographer homepage |
| 8 | mrshutterbugphotography.com | / | Engagement Photography London, Pre Wedding Photography London | photographer homepage |
| 9 | wren.agency | / | Wren | photographer homepage |
| 10 | instagram.com | / | Engagement photoshoot in London  in Westminster, London | social / forum |

**"elopement photographer london"**, desktop, London, 2026-12-13 23:43 UTC. Features: find_results_on, local_pack, images. Local pack: Kristian Leven Photography (148); The Snapper - London Wedding Photographer (232); Hadi Photography London (98) (ours at 3). People also ask: none returned. Us: organic 47 (results page 5): How to Elope in London: The Complete Guide (2026).

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | egphotography.uk | /london | https://www.egphotography.uk/london | photographer service or venue page |
| 2 | weddingrelated.co.uk | /service-types/great... | Greater-london Portrait Wedding Listings Services - Page 11 | directory / listicle / marketplace |
| 3 | instagram.com | /itwasalwayslondon | London Photographer  (@itwasalwayslondon) | social / forum |
| 4 | dillonandfriends.co.uk | / | Dillon & Friends: London Photographic Agency | directory / listicle / marketplace |
| 5 | yelp.co.uk | /search/find_loc=Pimlico,+Lo... | https://www.yelp.co.uk/search?cflt=photographers&f... | directory / listicle / marketplace |
| 6 | wezoree.com | /Inspiration/Venues & Vendors | Best 12 London Wedding Photographers ... | directory / listicle / marketplace |
| 7 | facebook.com | /fb-answers/london-prop... | London Proposal Photographer Recommendations | social / forum |
| 8 | raccoonlondon.com | / | Raccoon London / Videography & Photography Agency London | directory / listicle / marketplace |
| 9 | yell.com | /.../South West London | Wedding Photographers Near Me in South West London | directory / listicle / marketplace |

**"wedding photographer london"**, desktop, London, 2026-12-13 23:43 UTC. Features: find_results_on, local_pack, people_also_ask, images. Local pack: The Snapper - London Wedding Photographer (232); Emma-Jane Photography (149); Kristian Leven Photography (148). People also ask: Who are some reputable wedding photographer in the UK?; What is the 30 minute rule for weddings?; How much should a photographer charge for 1 hour?; Where is the best place to take wedding photos?. Us: not in the first 76 organic results.

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | bridestory.com | /london/videography | Professional Videographers / Wedding vendors in London | directory / listicle / marketplace |
| 2 | elegancemedia.co.uk | /post/best-wedding... | Best Wedding Photographers in London - 2025 Guide | directory / listicle / marketplace |
| 3 | shutterturf.com | /blog/wedding-photogra... | 36 Outstanding Wedding Photographers in London (2024) | directory / listicle / marketplace |
| 4 | londonvows.co.uk | /wedding-photographer... | London Vows / Elegant Wedding Photography in London | directory / listicle / marketplace |
| 5 | yelp.co.uk | /search/find_loc=London | https://www.yelp.co.uk/search?find_desc=Wedding+Ph... | directory / listicle / marketplace |
| 6 | wezoree.com | /Inspiration/Venues & Vendors | Best 12 London Wedding Photographers ... | directory / listicle / marketplace |
| 7 | leads.postorbit.io | /Leads | Wedding Photographers in London / LocalLeads | directory / listicle / marketplace |
| 8 | pixtonmedia.com | /Areas we cover | Wedding Photographer in London | directory / listicle / marketplace |
| 9 | guidesforbrides.co.uk | /wedding-photographers | Wedding photographers in South London | directory / listicle / marketplace |
| 10 | bark.com | /.../Central London | Professional Wedding Photographers in City of London | directory / listicle / marketplace |

**"wedding photography london"**, desktop, London, 2026-12-13 23:49 UTC. Features: find_results_on, local_pack, people_also_ask, images. Local pack: Emma-Jane Photography (149); Amanda Akokhia Photography (63); The Kensington Photographer (158). People also ask: How much does a UK wedding photographer cost?; What is the 30 minute rule for weddings?; What is the "20/60/20 rule" in photography?; How much should a 30 minute photoshoot cost?. Us: not in the first 76 organic results.

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | mywed.com | /All countries/United Kingdom | Cheap Wedding Photographers in London | directory / listicle / marketplace |
| 2 | yelp.co.uk | /search/find_loc=London | https://www.yelp.co.uk/search?find_desc=Wedding+Ph... | directory / listicle / marketplace |
| 3 | shutterturf.com | /blog/wedding-photogra... | 36 Outstanding Wedding Photographers in London (2024) | directory / listicle / marketplace |
| 4 | captureus.co.uk | /wedding-pricing | https://www.captureus.co.uk/wedding-pricing | directory / listicle / marketplace |
| 5 | elegancemedia.co.uk | /post/best-wedding... | Best Wedding Photographers in London - 2025 Guide | directory / listicle / marketplace |
| 6 | bigdayweddings.co.uk | /best-london-wedding-ph... | Best London Wedding Photographers | directory / listicle / marketplace |
| 7 | locufy.com | /.../All towns | Wedding Photographer London - Compare & Book / Locufy | directory / listicle / marketplace |
| 8 | yell.com | /.../South West London | Wedding Photographers Near Me in South West London | directory / listicle / marketplace |
| 9 | guidesforbrides.co.uk | /wedding-photographers | Wedding photographers in South London | directory / listicle / marketplace |

**"documentary wedding photographer london"**, desktop, London, 2026-12-13 23:45 UTC. Features: find_results_on, local_pack, images. Local pack: Kristian Leven Photography (148); The Snapper - London Wedding Photographer (232); Tell The Story Films (110). People also ask: none returned. Us: not in the first 95 organic results.

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | youtube.com | / | Best Friends, in love - 100 Barrington Wedding Film - Sony FX3 | social / forum |
| 2 | en.danielnotcake.com | /photographer_in_london | Wedding Photographer in London Elopement - Daniel Notcake | blog / real wedding or session |
| 3 | adamsweddingphotography.com | /london-... | London Wedding Videographer / Natural Style Cinematic Films | photographer service or venue page |
| 4 | allisterfreeman.co.uk | /east-london-weddin... | East London Wedding Photography | photographer service or venue page |
| 5 | instagram.com | /DLXye_PiKJF | Making it official in a place that's really close to your heart. ... | social / forum |
| 6 | hitched.co.uk | /Wedding Videographers | The 10 Best Wedding Videographers in London | directory / listicle / marketplace |
| 7 | confettiandsilk.co.uk | /discreet-documentary-we... | / Confetti & Silk - London Wedding Videographer | blog / real wedding or session |
| 8 | youtube.com | / | County Arms Wedding Photography / Jen & Nick | social / forum |
| 9 | gaetanodigiacomo.co.uk | /london-weddin... | London Wedding Photographer | photographer service or venue page |
| 10 | london.cylex-uk.co.uk | /wedding-photography-vi... | Wedding Photography & Videography in London - Cylex UK | directory / listicle / marketplace |

**"alternative wedding photographer london"**, desktop, London, 2026-12-13 23:49 UTC. Features: ai_overview, find_results_on, local_pack, images. Local pack: Kristian Leven Photography (148); Emma-Jane Photography (149); The Snapper - London Wedding Photographer (232). People also ask: none returned. Us: not in the first 84 organic results.

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | elegancemedia.co.uk | /post/micro-weddi... | Best Micro Wedding Photographer London - Elegance Media | directory / listicle / marketplace |
| 2 | wezoree.com | /Inspiration/Venues & Vendors | Best 12 London Wedding Photographers ... | directory / listicle / marketplace |
| 3 | partyplace365.com | /best-wedding-photographe... | Best Wedding Photographers in London: 10 Exceptional ... | directory / listicle / marketplace |
| 4 | yell.com | /.../South West London | Wedding Photographers Near Me in South West London | directory / listicle / marketplace |
| 5 | shutterturf.com | /blog/wedding-photogra... | 36 Outstanding Wedding Photographers in London (2024) | directory / listicle / marketplace |
| 6 | directory.countypress.co.uk | /search/wedding-... | Top 10 Best wedding-photographers in london | directory / listicle / marketplace |
| 7 | instagram.com | /darephotographyuk | Affordable Wedding Photographer / London | social / forum |
| 8 | bridestory.com | /london/photography | Photographer for Wedding / Wedding vendors in London | directory / listicle / marketplace |
| 9 | yelp.co.uk | /search/find_loc=London | https://www.yelp.co.uk/search?find_desc=Wedding+Ph... | directory / listicle / marketplace |

**"micro wedding photographer london"**, desktop, London, 2026-12-13 23:47 UTC. Features: ai_overview, images, local_pack. Local pack: Emma-Jane Photography (149); Kristian Leven Photography (148); The Snapper - London Wedding Photographer (232). People also ask: none returned. Us: organic 30 (results page 4): Micro Wedding Photographer London: Why Smaller Guest ....

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | sarahannweddings.com | /small-wedding-photogr... | Small Wedding Photography | photographer service or venue page |
| 2 | minamilanovic-photography.com | /blog/tag | South London Micro Wedding Photographer | blog / real wedding or session |
| 3 | modernvintageweddings.com | /london-mi... | London Micro Wedding and the Film Photography Approach | photographer service or venue page |
| 4 | google.com | / | Marylebone Town Hall Micro Wedding There's ... - Instagram | Google-hosted (unresolved) |
| 5 | toastofleeds.co.uk | /micro-wedding-and-elopem... | MICRO WEDDING AND ELOPEMENT PHOTOGRAPHER | photographer service or venue page |
| 6 | luciewatsonphotography.com | /Blog | Micro wedding at Old Marylebone Town Hall | blog / real wedding or session |
| 7 | thecurries.co | /micro-wedding-london | A Garden Micro Wedding, London | photographer service or venue page |
| 8 | lauramayphotography.co.uk | /intimate-london-... | Best Intimate London Wedding Venues / Small & Micro ... | directory / listicle / marketplace |

**"engagement photoshoot london"**, desktop, London, 2026-12-13 23:45 UTC. Features: ai_overview, images, people_also_ask. Local pack: none. People also ask: How much should an engagement photo shoot cost?; How much does a photoshoot cost in London?; Can you hire a photographer for 2 hours?; Is $500 a lot for engagement photos?. Us: not in the first 95 organic results.

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | beatriciphotography.co.uk | /london-engagement... | London Engagement Shoot Photographer | photographer service or venue page |
| 2 | karibellamy.com | /london-engagement-photo-se... | London Engagement Sessions / Artistic and Natural ... | blog / real wedding or session |
| 3 | liamandbee.com | /london-engagement-photogra... | London Engagement Photography - Liam + Bee | blog / real wedding or session |
| 4 | rebeccacarpenterphotography.com | /Blog | London engagement photography photo spots - Blog | blog / real wedding or session |
| 5 | elliegillard.co.uk | /london-engagement-ph... | Engagement session photography in London | blog / real wedding or session |
| 6 | bluelilyweddings.com | /engagement-photograph... | Engagement Photographer London - Couple Shoot London | blog / real wedding or session |
| 7 | fionakellyphotography.com | /london-enga... | Relaxed London Couples Photoshoot - Celebration of an ... | blog / real wedding or session |
| 8 | emilydiasgeoffroy.com | /london-engagement-se... | Engagement Session in London / Primrose Hill and Angel | blog / real wedding or session |

**"couple photoshoot london"**, desktop, London, 2026-12-13 23:46 UTC. Features: find_results_on, local_pack, images. Local pack: Moments with Nadine (322); The Photo Team (383); Karolina Heller Photography (136). People also ask: none returned. Us: not in the first 66 organic results.

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | mykolatsap.com | /darryllane-and-christop... | Couple Photographer in London | photographer service or venue page |
| 2 | chrisbarberphotography.co.uk | /Blog | Awesome Couples Photoshoots in London by ... | photographer service or venue page |
| 3 | pearceweddingphotography.com | /.../Home | Relaxed Couple Shoot in London | blog / real wedding or session |
| 4 | pinterest.com | /ideas/london-couple-shoot | London Couple Shoot | social / forum |
| 5 | tripadvisor.co.uk | /ShowUserReviews-g18... | Lovely couple photoshoot - London | directory / listicle / marketplace |
| 6 | helenbartlett.co.uk | /Blog | Portrait photography in the City of London | photographer service or venue page |
| 7 | sprazzi.com | /blog-posts/couples-photos... | Couples Photoshoot in London - Sprazzi | blog / real wedding or session |
| 8 | google.com | / | Couple photoshoot in London  If you're coming to ... | Google-hosted (unresolved) |
| 9 | thewardettestudio.com | /blog/london-cou... | London Couple Photography - The Wardette Studio | blog / real wedding or session |

**"couples photographer london"**, desktop, London, 2026-12-13 23:46 UTC. Features: find_results_on, local_pack, images, people_also_ask. Local pack: The Snapper - London Wedding Photographer (232); Hadi Photography London (98); The Photo Team (383) (ours at 2). People also ask: How much should a couple's photoshoot cost?; What is the "20/60/20 rule" in photography?; How much does a photographer cost in London?; Can you hire a photographer for 2 hours?. Us: not in the first 93 organic results.

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | pixelly.uk | /Photographers | Photographers in London / Pixelly | directory / listicle / marketplace |
| 2 | google.com | / | London, England Couples Shoot at the London Eye | Google-hosted (unresolved) |
| 3 | richardsena.co.uk | /portrait-photography | Portrait photographers London | photographer service or venue page |
| 4 | anajablonskaphotography.com | /blog/go... | Golden hour couples photoshoot in London | blog / real wedding or session |
| 5 | threebestrated.co.uk | /London | 3 Best Photographers in London, UK | directory / listicle / marketplace |
| 6 | thesouthwestlondonfamilyphotographer.co.uk | / | https://thesouthwestlondonfamilyphotographer.co.uk/ | photographer homepage |
| 7 | weddingplanner.co.uk | /wedding-inspiration/w... | 18 Amazing Wedding Photographers In London | directory / listicle / marketplace |
| 8 | instagram.com | /priso... | Pris / London & Destination Wedding/Couple/Travel ... | social / forum |
| 9 | cbphotography.org.uk | / | Chloe Brewer Photography - Budget-friendly photographer | photographer homepage |

**"pre wedding photoshoot london"**, desktop, London, 2026-12-13 23:46 UTC. Features: images, local_pack. Local pack: The Snapper - London Wedding Photographer (232); Kristian Leven Photography (148); Emma-Jane Photography (149). People also ask: none returned. Us: not in the first 96 organic results.

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | google.com | / | Bilder ideen / London eye | Google-hosted (unresolved) |
| 2 | bellanaijaweddings.com | /four-london-pre... | Four Really Cool Pre-wedding Shoot Spots in London By ... | directory / listicle / marketplace |
| 3 | wedifys.com | /blog/Best-Pre-Wedding-Photosh... | Best Pre Wedding Photoshoot Locations in London | directory / listicle / marketplace |
| 4 | sceneloc8.com | /londons-hidden-gems-unique-l... | Unique Locations for Pre-Wedding Photos - SceneLoc8 | directory / listicle / marketplace |
| 5 | joystudio.co.uk | /lon... | London prewedding photography,wedding photography,film, | photographer service or venue page |
| 6 | pinterest.com | /pin | London Pre-Wedding / OneThreeOneFour - Pinterest | social / forum |
| 7 | liamsmithphotography.com | /london-locations-f... | Iconic locations for engagement photography in London | photographer service or venue page |
| 8 | scouty.com | /Locations/London | Pre-Wedding Photo Shoot Location Hire in London | directory / listicle / marketplace |
| 9 | facebook.com | /fb-answers/pre-wedding... | Pre Wedding Photography London: Costs, Locations & ... | social / forum |

**"proposal photographer london"**, desktop, London, 2026-12-13 23:47 UTC. Features: ai_overview, images. Local pack: none. People also ask: none returned. Us: not in the first 95 organic results.

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | wezoree.com | /photographers/filter/apply | Wedding Portraits | directory / listicle / marketplace |
| 2 | raccoonlondon.com | / | Raccoon London / Videography & Photography Agency London | directory / listicle / marketplace |
| 3 | instagram.com | / | London proposals never get old From hidden gardens to ... | social / forum |
| 4 | wpja.com | /london | 2026 Top 10 Engagement Photographers Near London | directory / listicle / marketplace |
| 5 | photographers.com.tr | /11-london-photographer... | 11 London Proposal and Engagement Photographers | directory / listicle / marketplace |
| 6 | motiejus.com | /blog/engagement-photogr... | London Engagement Photographer | blog / real wedding or session |
| 7 | bridestory.com | /london/photography | Photographer for Wedding / Wedding vendors in London | directory / listicle / marketplace |
| 8 | instagram.com | /reel/DTIRBaLCEAu | Come behind the lens as I capture a surprise proposal in ... | social / forum |
| 9 | majatsolo.com | /london-engagement-photo... | Engagement Photography London, Notting Hill | photographer service or venue page |

**"old marylebone town hall wedding photographer"**, desktop, London, 2026-12-13 23:47 UTC. Features: images. Local pack: none. People also ask: none returned. Us: not in the first 97 organic results.

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | luciewatsonphotography.com | /old-marylebone-t... | Old Marylebone Town Hall Wedding Photographer | photographer service or venue page |
| 2 | hannahmia.com | /old-marylebone-town-hall-we... | Old Marylebone Town Hall Wedding Photographer | photographer service or venue page |
| 3 | grahamnixon.com | /old-marylebone-town-... | Old Marylebone Town Hall Wedding Photographer | photographer service or venue page |
| 4 | joasisweddingphotography.co.uk | /Blog | The Old Marylebone Town Hall film wedding photography | photographer service or venue page |
| 5 | kirstymackenziephotography.co.uk | /old-maryleb... | Old Marylebone Town Hall Wedding Photography | photographer service or venue page |
| 6 | willfullerphotography.com | /old-marylebon... | Old Marylebone Town Hall Wedding Photography | photographer service or venue page |
| 7 | davidstubbsphotography.co.uk | /Blog | Old Marylebone Town Hall Wedding Photographer | photographer service or venue page |
| 8 | savarese.co.uk | /the-old-marylebone-town-hall-... | The Old Marylebone Town Hall Wedding Photographer | photographer service or venue page |
| 9 | guymilnes.com | /old-marylebone-town-hal... | Old Marylebone Town Hall Wedding Photographer | photographer service or venue page |

**"islington town hall wedding photographer"**, desktop, London, 2026-12-13 23:48 UTC. Features: people_also_ask, ai_overview, images. Local pack: none. People also ask: How much does it cost to get married in Islington Town Hall?; What is the 30 minute rule for weddings?; How much for a wedding photographer for 2 hours?; How much is normal for a wedding photographer?. Us: not in the first 93 organic results.

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | angelswithdirtyfacesphotography.com | /islington-... | Islington Town Hall Wedding Photographer | photographer service or venue page |
| 2 | amirobertson.com | /islington-town-hall-wedding-... | Islington Town Hall Wedding Photographer - Ami Robertson | blog / real wedding or session |
| 3 | chrisboland.com | /islington-town-hall-wed... | Islington Town Hall Wedding Photographer | photographer service or venue page |
| 4 | stevebridgwoodphotography.co.uk | /blog | Islington Town Hall Wedding Photographer / London ... | blog / real wedding or session |
| 5 | johnsandersweddings.com | /islington-town-hall-... | Islington Town Hall Wedding Photographer | photographer service or venue page |
| 6 | grahamnixon.com | /islington-town-hall-we... | Islington Town Hall Wedding Photographer | photographer service or venue page |
| 7 | bluelilyweddings.com | /islington-town-hall-wed... | Islington Town Hall Wedding Photographer | photographer service or venue page |
| 8 | mariannechua.com | /islington-town-hall-we... | Islington Town Hall wedding photographer | photographer service or venue page |

**"chelsea old town hall wedding photographer"**, desktop, London, 2026-12-13 23:48 UTC. Features: ai_overview, images. Local pack: none. People also ask: none returned. Us: not in the first 95 organic results.

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | philipwhite.io | /a-wedding-at-il-trillo-chelsea | A Wedding at Il Trillo Restaurant, chelsea, London | blog / real wedding or session |
| 2 | laurashaw.co.uk | /Blog | Chelsea Town Hall Wedding - Laura Shaw Photography | blog / real wedding or session |
| 3 | facebook.com | /.../Photographer | Wedding photographer London | social / forum |
| 4 | philipwhite.io | /chelsea-old-town-hall-weddi... | Chelsea Old Town Hall Wedding / Sam + David | blog / real wedding or session |
| 5 | shawbakerphoto.com | /post/kensington-t... | Kensington Town Hall Wedding Photography / First Time ... | blog / real wedding or session |
| 6 | annamccarthy.com | /blog/chelsea-town-ha... | Chelsea Town Hall Wedding for Raj & Anna | blog / real wedding or session |
| 7 | rbkc.gov.uk | /node | / Wedding | directory / listicle / marketplace |
| 8 | hitched.co.uk | /.../London/West London | Wedding Photographers in Kensington & Chelsea | directory / listicle / marketplace |
| 9 | google.com | / | The Kensington Photographer Wedding Photography & ... | Google-hosted (unresolved) |

**"london elopement photographer"**, desktop google.co.uk, London, 2026-12-13 23:43 UTC (google.co.uk test, depth 10). Features: ai_overview, find_results_on, local_pack. Local pack: The Snapper - London Wedding Photographer (232); Kristian Leven Photography (148); Emma-Jane Photography (149). People also ask: none returned. Us: not in the first 9 organic results.

| # | Domain | Path | Title | Type (heuristic) |
|---|---|---|---|---|
| 1 | egphotography.uk | /london | https://www.egphotography.uk/london | photographer service or venue page |
| 2 | instagram.com | /itwasalwayslondon | London Photographer  (@itwasalwayslondon) | social / forum |
| 3 | facebook.com | /fb-answers/london-prop... | London Proposal Photographer Recommendations | social / forum |
| 4 | pixelly.uk | /Photographers | Photographers in London / Pixelly | directory / listicle / marketplace |
| 5 | wezoree.com | /Inspiration/Venues & Vendors | Best 12 London Wedding Photographers ... | directory / listicle / marketplace |
| 6 | anajablonskaphotography.com | /blog/m... | My Top Venues for Your Elopement in London | blog / real wedding or session |
| 7 | kew.org | /venue-hire/elopement-ceremo... | Elopement ceremonies / Kew | directory / listicle / marketplace |
| 8 | yelp.co.uk | /search/find_loc=Pimlico,+Lo... | https://www.yelp.co.uk/search?cflt=photographers&f... | directory / listicle / marketplace |
| 9 | facebook.com | /fb-answers/uk-elopemen... | UK Elopement Photographer Recommendations | social / forum |

---


## 3. Competitor profiles

**Who.** Chosen from DataForSEO Labs `serp_competitors` on twenty of our target keywords (UK, stored results), which named the photographers Hadi saw on 8 Dec, rather than from tonight's directory-heavy live pages. Nine photographers plus us, measured the same way. Directories and marketplaces are listed separately at the end.

**Sources per column.** Registered: whois (`domain_analytics/whois`). Labs: `domain_rank_overview` and `ranked_keywords` (UK, stored, estimates). Links: `backlinks/summary` and `backlinks/referring_domains` (live index); "real" = how many of the 50 referring domains with the highest DataForSEO rank have rank 10 or more (the spam sites sit at 0; 50 is the ceiling of this measure). Business Profile: `business_data/google/my_business_info` (London). Site size: each site's XML sitemap read tonight (URLs; "venue" = URLs naming a venue, town hall, chapel, hall, register office or "venue"). Page: `on_page/instant_pages` on the page that ranks (words = all visible text including menus; shown to compare depth, not as a target).

### 3.1 The table

| Site | Registered | Labs UK keywords (top 10 / 11 to 20) | Labs est. visits a month | Referring domains (real, of top 50) | Spam anchors present | Business Profile reviews / photos | Sitemap URLs (venue) | Biggest page by est. visits |
|---|---|---|---|---|---|---|---|---|
| **hadiphotographylondon.com** | 27 Nov 2022 | 77 (0 / 0) | 2 | 101 (2) | yes | 98 / 34 | 26 (1) | homepage, 2 |
| chrisboland.com | 12 Sep 2010 | 822 (451 / 113) | 1,789 | 1,563 (50+) | yes | not found | 125 (19) | london-wedding-videographer, 772; portrait-photography-ideas, 702 |
| elliegillard.co.uk | 29 Jul 2013 | 1,347 (410 / 238) | 2,249 | 471 (9) | yes | 39 / 38 | 192 (41) | Old Marylebone Town Hall guide, 1,192 |
| kristianlevenphotography.co.uk | 26 Feb 2011 | 1,013 (462 / 171) | 822 | 418 (34) | yes | 148 / 66 | sitemap did not answer; crawl found 100+ | "17 Unique Small London Wedding Venues", 290 |
| flemingphoto.co.uk (Lex Fleming) | 12 Feb 2014 | 1,936 (54 / 35) | 909 | 226 (12) | yes | 81 / 88 | 60 (11) | Old Marylebone wedding rooms guide, 700 |
| emma-janephotography.co.uk | 14 Nov 2010 | 756 (268 / 177) | 560 | 409 (50+) | yes | 149 / 404 | 289 (71) | homepage, 116 |
| ollyknightphotography.co.uk | 30 Aug 2011 | 719 (91 / 162) | 425 | 241 (13) | yes | 143 / 234 | 636 (185) | homepage, 111 |
| beatriciphotography.co.uk | 18 Aug 2014 | 96 (35 / 14) | 376 | 235 (9) | yes | 20 / 20 | 36 (3) | london-engagement-shoots, 341 |
| alinapullenphoto.com | 9 Jan 2022 | 72 (30 / 3) | 253 | 119 (2) | yes | 56 / 85 | 20 (3) | Old Marylebone ceremony post, 184 |
| dianavphotography.co.uk | 28 Feb 2016 | 240 (69 / 52) | 120 | 134 (2) | yes | 73 / 87 | 162 (51) | homepage, 37 |

Our registration date is the whois creation date; the business and its earlier site may be older, and links were first seen in July 2023.

### 3.2 What each one is

- **Chris Boland.** The authority leader: 1,563 referring domains, all 50 of the top 50 real (Fearless Photographers, photographer directories, Cambridge University, sortiraparis, wedding sites). Labs places him 7th for "london wedding photographer" (UK, stored). His traffic is mostly not London weddings: a portrait-ideas article and a wedding videographer page. 19 venue pages (Islington Town Hall is one; he is 3rd on that query tonight). His London couples page is 886 words with an FAQ.
- **Ellie Gillard.** Labs places her 1st for "london wedding photographer" and 2nd for "marylebone town hall wedding". Her largest page is "The complete guide to weddings at Old Marylebone Town Hall" (2,115 words, 21 H2s, 110 images, 30 internal links), plus "Top 10 London wedding venues under 30 guests" (est. 117) and a pub-venues list (106). Only 9 real referring domains in the top 50 (Love My Dress, Wedissimo, hair and makeup suppliers), 39 reviews. **The clearest case of venue content outranking links.**
- **Kristian Leven.** The documentary-query and pack incumbent (148 reviews, in the local pack on 10 of the 20 live pages tonight; The Snapper 12, Emma-Jane 11, us 2). Traffic from venue roundups: "17 Unique Small London Wedding Venues" (est. 290, 264 keywords), outdoor venues, registry offices, a Southwark register office post. Links from the documentary and award directories: This Is Reportage, Fearless, MyWed, Masters of Wedding Photography, Best of Wedding Photography, plus wedding suppliers. Homepage 769 words with 186 internal links (a large venue menu).
- **Lex Fleming.** 1,936 keywords but only 54 in the top 10: wide and shallow. The money page is the Old Marylebone wedding rooms guide (est. 700; 3rd for "old marylebone town hall", 8,100 a month; 6th for "marylebone town hall wedding"); an Islington Town Hall tips post and rooms guide follow. Links: MyWed, Lambeth council, unconventionalwedding.co.uk, a celebrant, bridalwear, florists, makeup artists. Elopement page 753 words, no H1.
- **Emma-Jane.** Homepage-led ("LONDON WEDDING PHOTOGRAPHER", 2,073 words); a "wedding-prices" page ranks for 172 keywords; venue galleries (Kew, Oxfordshire, Italy). 404 Business Profile photos and four extra categories. Links mostly listings and directories.
- **Olly Knight.** Kent and destination, not London-first; ranks on London proposal content ("My top 5 places to propose in London", proposal page). 636 sitemap URLs, 185 venue URLs (Kent barns and halls). This Is Reportage, Fearless and MyWed again.
- **Beatrici.** One strong service page: "London Engagement Shoots" (est. 341; 1st for "engagement photos", 4th for "engagement photoshoot"; 1st on tonight's "engagement photoshoot london"). 1,199 words, 22 question-led H2s, price box. Links include HuffPost and Love My Dress. 20 reviews: **organic and pack are separate contests.**
- **Alina Pullen. The like-for-like case.** Registered January 2022 (we: November 2022). 119 referring domains, 2 real (rbkc.gov.uk, which is the RBKC "Marry Me" directory, and matthewberrill.ie), plus a listing on Westminster's adaytoremember.london (rank 0 in this data). Same spam as ours. Yet 72 ranked keywords, 30 in the top 10 and est. 253 visits a month against our 0 and 2. Where from: a "Pre-Wedding Photoshoot" page (985 words; 2nd to 6th for the "pre wedding photoshoot" family, 480 a month) and an Old Marylebone ceremony post (808 words; 27th to 52nd on the venue's name searches, but it brings her most visits). Her Squarespace site let the crawler reach 6 pages.
- **Diana V.** 2 real referring domains (a makeup artist, her own .com) plus adaytoremember.london. 162 sitemap URLs, 51 venue-led. Ranks 5th to 7th for "elopements", "elopement and wedding", and 7th for "old marylebone town hall wedding" via an Old Marylebone post. Elopement page H1 "Relaxed Elopement and Town Hall Wedding Photographer London", 1,568 words.

### 3.3 Us, measured the same way

- **Links:** 101 referring domains, 202 backlinks, spam score 28. Highest-ranked real sources: Yell (nofollow, Richmond listing, 2023), Mimoji listing (2025), Distrilist listing (Nov 2026), privatelink.de and iranilink.co.uk. Everything else in the top 50 is the automated spam (casino and "backlinks" pages, "report" pages), most first seen between July and December 2026. No venue, supplier, publication, council or award link was found. The Wall Street Journal piece links to the Airbnb listing, not to us (8 Dec authority list), and does not appear.
- **Labs:** 77 UK keywords, none in the top 20 (stored UK results); best the couples guide at 21 for "photoshoot for couples london". Search Console agrees on direction: our best real rows sit at positions 18 to 24 (section 1).
- **Pages:** homepage 1,515 words, 20 H2s, 68 images, 14 internal links out; elopement page 2,472 words, 22 H2s; engagement page 2,752 words, 23 H2s. All three carry more text than any competitor page measured, and are canonical and HTTPS. Page speed was not measured comparably tonight (the OnPage check ran without JavaScript); our 5 Dec measurement put the main photo at 2.4 to 3.3 s on mobile. **Content depth is not where we lose.**
- **Site:** 26 sitemap URLs, crawl found 27 pages and 390 internal links; one venue-led URL. Kristian Leven's first 100 pages alone hold 16,364 internal links.
- **Business Profile:** "Hadi Photography London", Wedding photographer, no additional categories, 5.0 from 98 reviews, 34 photos, claimed; Google's data still shows the address 9 Hammersmith Rd, W14 8XJ (the 5 Dec decision hid it; Hadi's question from the 9 Dec brief stands).

### 3.4 Directories and marketplaces on page one (not beatable the same way)

Live London pages tonight: Bridestory, Locufy, Shutterturf ("36 Outstanding Wedding Photographers in London"), Wedmegood, Yell, Wezoree, Guides for Brides, Hitched, Yelp, MyWed, Bark, WPJA ("2026 Top 10 Engagement Photographers Near London", page one for the engagement and proposal queries), weddingplanner.co.uk, Cylex, Elegance Media, Pixelly, threebestrated. Labs (stored UK): Peerspace, Snappr, Airtasker, The Now Time, Hitched, Wedissimo. **Link or listing targets, not competitors:** MyWed and Fearless (both appear in the link profiles of three ranking photographers), WPJA (fits a photojournalist; terms unverified since 8 Dec), Hitched, Shutterturf's list (Kristian Leven links from it), Peerspace (ask 1). Paid listings are valued on couples sent, not rankings (Google's link spam policy on paid links).

---

## 4. Why they rank, in order of weight

The evidence is correlational: DataForSEO estimates, one night's live results, ten sites. Ranked by how much of the difference between them and us each factor explains.

1. **Real referring domains, for the head terms.** The three sites with page-one stored positions for "london wedding photographer" (Ellie Gillard 1st, Chris Boland 7th, Emma-Jane 13th; Labs, UK) have 409 to 1,563 referring domains with 9 to 50+ real ones in the top 50; the pack and AI Overview cards go to profiles with 148 to 383 reviews. We have 2 real domains and 98 reviews. Sources that recur across the ranking sites: **documentary and award directories** (This Is Reportage, Fearless, MyWed, Masters of Wedding Photography: Kristian Leven, Olly Knight, Lex Fleming, Chris Boland), **wedding suppliers** (celebrants, florists, hair and makeup: Lex Fleming, Ellie Gillard, Kristian Leven, Diana V), **council wedding directories** (adaytoremember.london: Alina Pullen, Diana V; rbkc.gov.uk: Alina Pullen; lambeth.gov.uk: Lex Fleming), **wedding publications** (Love My Dress: Ellie Gillard, Beatrici; HuffPost: Beatrici). [S] Ahrefs and Backlinko find referring domains the strongest correlating factor (playbook §0).
2. **Page type and relevance, for everything below the head terms.** The largest single pages across the set are venue guides (Old Marylebone: Ellie Gillard est. 1,192, Lex Fleming 700, Alina Pullen 184) and venue roundups (Kristian Leven: small venues 290, outdoor venues 61, registry offices 37), and one clean service page per service (Beatrici's engagement page, 341). Alina Pullen and Diana V rank with the same real-link count as us, through exactly these pages. The live venue queries are 9 of 10 photographers' own venue pages, no pack, no directories.
3. **Venue coverage and site size.** Sites with venue content have 11 to 185 venue URLs (Lex Fleming 11, Ellie Gillard 41, Diana V 51, Emma-Jane 71, Olly Knight 185). We have 1.
4. **Business Profile reviews and photos, for the pack and the AI Overview cards.** Pack profiles tonight: 98 (us) to 383 reviews. The AI Overview explained a pick by review text about the venue. Photos: 34 (us) against 66 to 897 in the pack set. Organic photographers with few reviews (Beatrici 20, Ellie Gillard 39) still rank organically: reviews decide the local units, not the blue links.
5. **Domain age.** All the head-term winners registered 2010 to 2014 and have links first seen in 2019 (the start of DataForSEO's index). Alina Pullen (2022) shows a young domain can rank on venue and service long tail; none of the young domains ranks for a head term. Age cannot be changed; it is why the head terms stay deferred.
6. **Not the explanation:** content depth (our pages are the longest measured), HTTPS and canonicals (all clean), title and H1 wording (all of ours carry the primary; Lex Fleming's elopement page has no H1 and ranks), the spam links (present on every site).

---


## 5. Gap table: us against each

Same sources as section 3.1. "Gap" is their figure minus ours where a gap exists; "none" where we match or lead.

| Measure | Us | Chris Boland | Ellie Gillard | Kristian Leven | Lex Fleming | Emma-Jane | Olly Knight | Beatrici | Alina Pullen | Diana V |
|---|---|---|---|---|---|---|---|---|---|---|
| Real referring domains (of top 50) | 2 | 50+ (+48) | 9 (+7) | 34 (+32) | 12 (+10) | 50+ (+48) | 13 (+11) | 9 (+7) | 2 (none) | 2 (none) |
| Venue or council directory link | none | none found | none found | barnet.org.uk (page not checked) | lambeth.gov.uk | none found | venues (3) | none found | rbkc.gov.uk, adaytoremember.london | adaytoremember.london |
| Award or documentary directory link | none | Fearless | none found | This Is Reportage, Fearless, MyWed, Masters | MyWed | none found | This Is Reportage, Fearless, MyWed | none found | none | none |
| Wedding publication link | none | none found | Love My Dress | none found | none found | none found | none found | Love My Dress, HuffPost | none | none |
| Supplier links (celebrant, florist, HMUA, venue) | none | yes | yes | yes | yes (many) | yes | yes | yes | no | yes (1) |
| Venue URLs in sitemap | 1 | 19 (+18) | 41 (+40) | many (crawl) | 11 (+10) | 71 (+70) | 185 (+184) | 3 (+2) | 3 (+2) | 51 (+50) |
| Old Marylebone page | none (planned) | none found | yes, est. 1,192/mo | none found | yes, est. 700/mo | none found | none found | none found | yes, est. 184/mo | yes, est. 23/mo |
| Labs UK keywords in top 10 | 0 | 451 | 410 | 462 | 54 | 268 | 91 | 35 | 30 | 69 |
| Labs est. visits a month | 2 | 1,789 | 2,249 | 822 | 909 | 560 | 425 | 376 | 253 | 120 |
| Business Profile reviews | 98 | not found | 39 (we lead) | 148 (+50) | 81 (we lead) | 149 (+51) | 143 (+45) | 20 (we lead) | 56 (we lead) | 73 (we lead) |
| Business Profile photos | 34 | not found | 38 (+4) | 66 (+32) | 88 (+54) | 404 (+370) | 234 (+200) | 20 (we lead) | 85 (+51) | 87 (+53) |
| Business Profile extra categories | none | n/a | 2 | 1 | 1 | 4 | 1 | 1 | 2 | 2 |
| Domain registered | 2022 | 2010 | 2013 | 2011 | 2014 | 2010 | 2011 | 2014 | 2022 (same) | 2016 |
| Service-page depth (words, ranking page) | 1,515 to 2,752 | 886 | 2,115 (guide) | 769 | 753 | 2,073 | 1,365 | 1,199 | 985 to 1,179 | 1,568 |

**Reading it.** Against the head-term winners (Chris Boland, Kristian Leven, Emma-Jane) the gap is real links, reviews and photos, and a decade of age: months to years, not weeks. Against the venue-led winners (Ellie Gillard, Lex Fleming, Alina Pullen, Diana V) the gap is mostly **venue pages**, with a handful of supplier and council links: that is the gap we can close first, and Alina Pullen shows it closing on a domain our age with our link count. We lead on page depth and on reviews against five of the nine; reviews do not explain organic positions here.

---

## 6. The plan, ranked

Every item passed the six gates: none is a snippet rewrite (gate 1); every claim about our position carries its Search Console count or says "no row" (gate 2); query and page level only (gate 3); judged at 90 days, not weekly (gate 4); targets are KD under 20 with low top-10 link counts, head terms deferred (gate 5); pack and AI Overview units are handled through the Business Profile (gate 6). Timelines from the playbook: winners in the Ahrefs study took 61 to 182 days to reach the top 10 [S]; site-wide re-evaluation takes months [G, Mueller]. **No item promises page one by a date.**

```
RECOMMENDATION 1: Build the Old Marylebone Town Hall page now, as a venue guide with Tannaz and Chris's wedding inside it, and make it the first content item (ahead of any further service page).
EVIDENCE: "marylebone town hall wedding" 2,400 a month, "old marylebone town hall wedding" 720, "old marylebone town hall wedding photographer" 90 (Google Ads via DataForSEO, UK; KD 0; the current top 10 average 14 referring domains on the two wedding phrases, none recorded for the photographer phrase). Live London page for the photographer form: 9 of 10 results are photographers' own venue pages, no pack, no directories (13 Dec). The venue page is the largest page by estimated visits for Ellie Gillard (1,192), Lex Fleming (700) and Alina Pullen (184) (Labs, UK); Alina's domain is our age with our real-link count. Our Search Console: no Marylebone query in 16 months (8 Dec audit). The ranking venue pages' titles promise: which room (Lex Fleming), what happens during the ceremony (Alina Pullen), the complete guide (Ellie Gillard); People also ask on the Islington query asks what the ceremony costs.
EXPECTED EFFECT: conservative: indexed with impressions on Marylebone queries within 4 to 8 weeks of publishing, no clicks by 90 days. Expected: a page-2 to page-3 position for the photographer form and impressions across the venue's name searches by 90 days. Aggressive: page one for "old marylebone town hall wedding photographer" by 6 months. Estimates, not forecasts.
EFFORT: Hadi 2 hours (photos, his account of the day, venue facts he knows first-hand: rooms used, how long the ceremony ran, where he took portraits and when, crowds); SEO Expert brief 2 hours (keyword table, H1/H2 map, which venue facts are Hadi's and which are the council's published facts); Copywriter under the protocol.
CONFIDENCE: medium. Live SERP shape and competitor estimates agree; Labs visit figures are estimates; Google does not rank posts and pages differently [G, Mueller 2021].
RISK AND REVERSIBILITY: two-way. Cannibalisation guard as 8 Dec: title and H1 carry the venue plus "wedding", never a primary phrase; links out to the homepage (documentary wedding phrase) and the elopement page (elopement phrase). Venue facts not from Hadi or the council are not written.
MEASURE: .venv/bin/python tools/seo_data.py queries --match "marylebone" --days 28 (UK) and page-groups on the new URL, monthly; Labs ranked_keywords on our domain at 90 days ($0.02).
JUDGE ON: 90 days after Google indexes it. KILL CONDITION: fewer than 130 UK impressions on Marylebone queries in the 90 days after indexing (the tool's floor) means stop the venue series and find out why (indexing, shape, or authority) before the second venue page.
```

```
RECOMMENDATION 2: Continue as a venue series, one venue page every 2 to 4 weeks, only where Hadi has photographed a real wedding: Islington Town Hall, Chelsea Old Town Hall, Hackney Town Hall, then the others he names.
EVIDENCE: "islington town hall wedding" 1,600 a month, "hackney town hall wedding" 1,000, "chelsea old town hall wedding" 480, "[venue] wedding photographer" forms 50 to 90 (Google Ads via DataForSEO, UK; KD 0 to 7). Live London pages: Islington 6 venue pages and 2 real-wedding posts on page one, AI Overview built from Business Profiles "with Islington Town Hall experience"; Chelsea 5 real-wedding posts and the council page (13 Dec). Venue URLs: us 1; venue-led winners 11 to 185.
EXPECTED EFFECT: as Recommendation 1, per page; the series compounds through internal links between venue pages, the homepage venues block and the elopement page.
EFFORT: Hadi 1 to 2 hours a venue (photos, the day, his facts); brief 1 hour; Copywriter.
CONFIDENCE: medium, same basis.
RISK AND REVERSIBILITY: two-way. Thin pages built on no real wedding are the risk (Google's helpful-content guidance); hence the real-wedding rule.
MEASURE: as Recommendation 1, per venue regex.
JUDGE ON: the first venue page's 90-day read decides the pace. KILL CONDITION: Recommendation 1's kill condition.
```

```
RECOMMENDATION 3: Win real referring domains from the exact sources the ranking photographers have, in this order: council directories, documentary and award directories, the venue post's suppliers, wedding publications.
EVIDENCE: our real referring domains 2 (of top 50) against 9 to 50+ for the head-term and venue winners (DataForSEO Backlinks, 13 Dec). Recurring sources: adaytoremember.london (Alina Pullen, Diana V) and rbkc.gov.uk (Alina Pullen), lambeth.gov.uk (Lex Fleming); This Is Reportage (Kristian Leven, Olly Knight), Fearless (Chris Boland, Kristian Leven, Olly Knight), MyWed (Kristian Leven, Lex Fleming, Olly Knight); celebrants, florists, hair and makeup artists, venues (Lex Fleming, Ellie Gillard, Kristian Leven); Love My Dress (Ellie Gillard, Beatrici). Referring domains are the strongest correlating factor in large studies [S, Ahrefs, Backlinko]. Matches the 8 Dec authority list asks 2, 3, 4 and This Is Reportage; adds MyWed and Fearless (check terms in a browser) and supplier credits.
EXPECTED EFFECT: conservative 2 real domains by 6 Mar 2027 (the council listings); expected 4 to 6 including This Is Reportage and one supplier credit; aggressive a Love My Dress feature. Head terms are not expected to move inside 6 months on this alone.
EFFORT: Hadi 2 to 3 hours across December and January (the asks; a supplier list for the Old Marylebone post); Jodie logs; costs where paid (This Is Reportage £120 a year; council listings unknown).
CONFIDENCE: medium on direction, low on timing.
RISK AND REVERSIBILITY: two-way. No link as a condition of anything (Google's link spam policy covers link exchanges and paid links that pass credit); credit suppliers because the post is about their work and tell them it is live, nothing more. Do not disavow the spam: every competitor carries the same links, Google says its systems ignore spammy links, and its disavow help reserves the tool for a manual action or unnatural links a site built itself [G].
MEASURE: backlinks/summary and referring_domains for our domain on the 1st of each month ($0.05), count of real domains (rank 10 or more); Search Console "Top linking sites" export (Hadi, baseline by 14 Dec).
JUDGE ON: 6 Mar 2027 (interim), 23 Mar 2027 (90 days after the first asks). KILL CONDITION: zero new real domains by 23 Mar 2027 means the asks are wrong, not the strategy: re-rank the list.
```

```
RECOMMENDATION 4: Run the Business Profile as the local and AI Overview lever: the review flow on every delivery (Selina first), photos to 100 or more a few a week, couples invited to say in their own words where they married, and the address question settled.
EVIDENCE: our profile is already in the live London pack for "elopement photographer london" (3rd) and "couples photographer london" (2nd) (DataForSEO, desktop, 13 Dec); the pack and AI Overview profiles beside it have 136 to 383 reviews and 66 to 897 photos, ours 98 and 34. The Islington AI Overview chose a profile because "reviewers highlight his extensive experience at Islington Town Hall" (observation from one overview). Whitespark 2026: review count, recency and velocity among the top pack factors [S, via playbook §4]. Google's data still shows our address.
EXPECTED EFFECT: conservative 10 new reviews and 30 more photos by 6 Mar 2027; expected profile in the pack on more of our queries on Hadi's 6 Jan and 6 Mar screenshots; aggressive a card in the AI Overview on a venue query once two venue weddings have reviews naming the venue.
EFFORT: Hadi 10 minutes per delivery, 10 minutes a week for photos.
CONFIDENCE: medium for the pack (survey evidence), low for the AI Overview (one observation, undocumented).
RISK AND REVERSIBILITY: two-way. Reviews are asked for, never scripted, gated or rewarded (Google's review policy); "say where you married" is an invitation, not wording.
MEASURE: review count and newest date on Hadi's GBP screenshot (6 Jan, 6 Mar); a repeat DataForSEO London pack read of the twenty queries on 6 Mar (about $0.40 at depth 10).
JUDGE ON: 6 Mar 2027. KILL CONDITION: fewer than 5 new reviews by 6 Mar 2027 means the ask is not reaching couples: change the mechanism (a separate message after the gallery, with the direct review link), not the goal.
```

```
RECOMMENDATION 5: Make the proposal page the next service-page rebuild, after the Old Marylebone page, through the full brief.
EVIDENCE: "proposal photographer london" and "london proposal photographer" 210 a month each, KD 0, up 25% over the year (Google Ads via DataForSEO, UK); the only service phrase in our set that is growing. Live London page: lists, agencies and Instagram, no pack, AI Overview (13 Dec): the photographer slots are thin. Our proposal page: Search Console 116 and 90 UK impressions in 90 days on the two phrases (low sample); Labs 57th and 58th. Olly Knight ranks with a proposal page plus "top 5 places to propose in London".
EXPECTED EFFECT: conservative impressions handed to the rebuilt page within 4 weeks; expected page 2 by 90 days; aggressive page one by 6 months.
EFFORT: SEO Expert brief 3 hours; Hadi's Step 1 input; Copywriter.
CONFIDENCE: low to medium: small volumes, and the live page may differ on a phone.
RISK AND REVERSIBILITY: two-way.
MEASURE: cannibal --match "proposal" (UK, 28 days) monthly.
JUDGE ON: 90 days after ship. KILL CONDITION: if Hadi's phone shows no photographer's own page in the top 10 for either phrase, the brief stops at the SERP read and the effort goes to venue pages instead.
```

**Not now, and why.**
- **The head terms** ("london wedding photographer" 2,400; "documentary wedding photographer london" 110 at KD 26): top-10 averages of 65 to 104 referring domains and 148 to 232 reviews in the pack. Deferred by gate 5. The homepage keeps its job; nothing to change on it.
- **Any title or description rewrite:** every query where we have a Search Console row sits beyond position 10 (gate 1).
- **A separate elopement push:** 50 searches a month per word order and falling; the elopement page is live, indexed and on its 6 Mar judge date. The informational elopement demand (140 a month per phrase) already lands on the elopement guide.
- **A separate pre-wedding page:** Alina Pullen ranks 2nd to 6th for the pre-wedding family with a dedicated page, and "pre wedding photography london" is our best Search Console row (18.3 across 192 impressions, UK, 90 days). The 9 Dec decision keeps pre-wedding on the engagement page; revisit at the engagement page's 8 Mar judge date if the pre-wedding rows have not moved.
- **Disavow, mass directories, word counts:** playbook ban list and Google's guidance.

---

## 7. What we could not get, and why

| Item | Endpoint or source | What happened | Consequence |
|---|---|---|---|
| A live SERP matching a London phone | `serp/google/organic/live/advanced`, London | Head-term pages were directory and Instagram heavy; links wrapped in Google redirect addresses; google.co.uk gave a third version | Live pages used for features, packs and AI Overviews only; competitors chosen from Labs; Hadi's phone stays the check |
| AI Overview text for the engagement, elopement (mobile) and engagement-photoshoot queries | same, `load_async_ai_overview` | flagged as present, not loaded on the repeat call | Not read; 8 Dec screenshots stand |
| AI Overview source links | same | references returned empty; citations point to Google's own viewer pages | Named businesses only |
| The Snapper's and Chris Boland's Business Profiles | `business_data/google/my_business_info/live` | "No Search Results" (40102) for the names tried | The Snapper's 232 reviews taken from the pack; Chris Boland's profile unknown |
| Kristian Leven's sitemap | his `/sitemap.xml` and `/sitemap_index.xml` | no URLs returned | Site size from the crawl (100 pages reached, 175 queued) |
| Alina Pullen's site crawl | `on_page/task_post`, 100 pages | 6 pages reached | Her site size from her sitemap (20 URLs) and Labs |
| Schema types on competitor pages | `on_page/instant_pages` | not captured in the fields kept | Not compared; ours was rebuilt and validated 5 to 8 Dec |
| Comparable page speed | `on_page/instant_pages` without JavaScript | timings not comparable to a phone | Not compared |
| UK volumes for long-tail London phrases ("elopement photography london", town hall and registry office photographer phrases, "persian wedding photographer london") | `keyword_overview`, `bulk_keyword_difficulty` | no data (under 10 or untracked) | Marked n/a; our Search Console impressions are the floor where we have them |
| Exact billing of OnPage crawls | cost log vs balance | logged $3.32, balance draw $3.88 | Gap noted in the tool; check balance around crawls |

**Files.** This report and its HTML twin: `projects/photography/13-12-26/competitor-research-13-dec.md` and `.html`. Cost log: `projects/photography/13-12-26/dataforseo-cost-log.jsonl`. Raw responses (git-ignored): `projects/photography/13-12-26/dataforseo-raw/`. Tool: `tools/dataforseo.py`. Playbook note: `.claude/skills/seo-playbook/SKILL.md` section 10, "DataForSEO".
