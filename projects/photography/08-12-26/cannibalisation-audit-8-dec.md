# Cannibalisation audit and next 30 days, 8 Dec 2026

SEO Expert. Live pages fetched with curl on 8 Dec 2026 (all 26 sitemap URLs, plus 24 old addresses). Search Console through `tools/seo_data.py`, UK, search type web, with `--fresh` so windows end 6 Dec (the newest day; the last 1 to 2 days are Google's preliminary rows). Two windows: 90 days (8 Sep to 6 Dec) and 28 days (9 Nov to 6 Dec). Both windows cross Google's 9 to 11 Nov AI-impressions logging error (impressions possibly low) and its 5 Dec branded-filter change (affects only Search Console's own branded filter, not this tool's regex filters). Anomalies page checked tonight; no other entry since October. **Every window is almost entirely before the 6 Dec ships: these numbers are the baseline, not a verdict on the rewrites.** No file in the rebuild folder was changed.

## 1. Summary

1. **Nine flags, four of them real conflicts** (same intent, impressions split between pages). The rest are signals pointing the wrong way (anchors, labels) or a watch item.
2. **Worst: couples, engagement and pre-wedding searches split between the homepage, the engagement page and three blog posts.** Couples cluster, 90 days: homepage 46% (1,821 impressions), engagement page 38% (1,520), pre-wedding post 12%. Engagement cluster: engagement page 37%, homepage 32%, engagement-locations post 28%. Fixed only by the engagement page rebuild and its link package.
3. **"Documentary wedding photographer london" is not a cannibalisation problem.** Every impression it ever logged went to the homepage alone: 48 in 16 months, 7 in 90 days, 5 in 28 days, UK. Too few to show any position. It is a ranking-strength problem on a page Google re-read two days ago, and it will not show up in 48 hours.
4. **First actions (order revised 8 Dec after the results pages, see 7b):** Hadi's GBP items (R4) and the engagement page SEO brief (R1, SEO Expert, starting 9 Dec) run first and in parallel; the Old Marylebone real-wedding post (R3) runs alongside R1, not after it. Same day, Jodie can make the safe link and label fixes in section 3 (C5, C6).
5. **Judge date: 6 Mar 2027** for both the homepage and the elopement page. First readable week after the ship: 7 to 13 Dec, read on about 16 Dec. Day-30 handover check 6 Jan 2027.

---

## 2. Intent map (live, 8 Dec)

"Owner per 5 Dec decision" is the intent the page should own. "Also carries" is from H2/H3s and repeated phrases, ignoring menu, footer and the related-posts block, which are the same on every page.

| URL | Title tag | H1 | Primary phrase today | Also carries | Owner per 5 Dec decision | Overlap |
|---|---|---|---|---|---|---|
| / | London Wedding Photographer, Documentary in Style \| Hadi | Documentary London Wedding Photographer | london wedding photographer (documentary) | photojournalist; "Engagement and couples photography in London" (H2, couples block, kept on purpose); elopement block "Just the two of you?"; "Town halls and wedding photoshoot locations in London" | wedding + style cluster | Couples H2 overlaps the engagement page (decided, temporary). Venues heading overlaps the locations post (C7) |
| /elopement-photography-london | London Elopement Photographer, Documentary in Style \| Hadi | Documentary London Elopement Photographer | london elopement photographer | elopement photography in London; planner; videography | elopement | None on title/H1. Its old ~1,250-word overlap with the engagement page is gone: about 37 words shared now |
| /london-elopement-packages | London Elopement Wedding Packages \| Hadi Photography | London Elopement Packages | elopement packages | "intimate wedding photographer in London"; FAQ "How much does an elopement photographer london cost?" | elopement packages / pricing | Gets 11 to 15% of the elopement primaries (C2). Also the only price page for weddings (C8) |
| /london-engagement-photographer (old copy) | London Engagement Photographer \| Couples & Pre-Wedding Photography | London engagement photographer | london engagement photographer | couples photoshoot, anniversary, invitation shoot, locations; proposal links | engagement + couples + pre-wedding | Takes proposal impressions (C3); its proposal card points at the blog guide (C6) |
| /surprise-proposal-photographer-london | Surprise Proposal Photographer London \| Hadi Photography | Surprise Proposal Photographer in London | surprise proposal photographer london | proposal tips, FAQ | proposal | Two in-body anchors misrouted (C6) |
| /portrait-photographer-london | Portrait Photographer London - Hadi Photography | Portrait Photographer London | portrait photographer london | street fashion, editorial | portrait | None (98% of portrait impressions) |
| /about | About Hadi Photography London | About HADI PHOTOGRAPHY | brand | "London elopement and wedding photographer" in its description | brand / E-E-A-T | None in data (28 impressions in 90 days) |
| /gallery | Wedding and Elopement Photography Gallery \| Hadi Photography | Gallery | gallery | weddings, elopements | portfolio | 10 to 11 impressions on each elopement primary (C2), low sample |
| /contact | Contact Hadi Photography \| Book Your London Elopement | Contact Hadi Photography London | brand | elopement | contact | None in data |
| /blog/ | Blog \| Hadi Photography London (no meta description) | Hadi Photography London Blog | none | card titles; the wedding-guide card still shows its OLD title (C5) | index | 5% of elopement impressions (C2) |
| /blog/london-elopement-photographer-the-complete-guide-... | How to Elope in London: The Complete Guide (2026) | same | how to elope in london | legal side, locations, day timeline | informational elopement | Slug still contains "london-elopement-photographer"; 14% of elopement impressions (C2) |
| /blog/best-places-to-elope-in-london-2026-guide/ | Best Places To Elope In London (2026 Guide) | same | best places to elope in london | seven locations | informational | None (owns "london elopement", "places to elope") |
| /blog/london-wedding-photographer-how-to-choose-...-2026-guide/ | How to Choose a Wedding Photographer in London (2026 Guide) | same | how to choose a wedding photographer | questions to ask | informational wedding | Schema headline, breadcrumb, blog-index cards and description still say "London Wedding Photographer: ..." (C5) |
| /blog/micro-wedding-photographer-london/ | Micro Wedding Photographer London: Why Smaller Guest Lists... | same | micro wedding photographer london | venues, Josh and Catherine | micro wedding (no separate service page) | Anchors "London wedding photographer 2026 guide" and "London elopement photographer complete guide" point at the guides (C5) |
| /blog/pre-wedding-photoshoot-london/ | Pre-Wedding Photoshoot London: Why Every Couple Should Do One | same | pre-wedding photoshoot london | locations, three phases | informational pre-wedding | Splits "pre wedding photography london" with the homepage (C1) |
| /blog/best-engagement-photo-locations-london/ | 25 Best Engagement Photo Locations In London (2026) \| Hadi Photography | same | engagement photo locations london | 25 places | informational locations | Its old root URL takes 27% of engagement impressions (C1, C4) |
| /blog/london-couples-photography-everything-...-2026-guide/ | London Couples Photography: Everything You Need To Know... | same | london couples photography | wear, timing, locations | informational couples | 4% of couples impressions (C1) |
| /blog/london-couple-photographer/ | London Couple Photographer | London Couple Photographer | **london couple photographer** (a real session, Yana & Roger) | none | real session | Title and H1 are the engagement page's couples primary. 0 impressions in 90 days, so latent (C1) |
| /blog/how-to-plan-a-surprise-proposal-in-london-...-2026/ | How To Plan A Surprise Proposal In London: A Complete Guide (2026) | same | how to plan a surprise proposal | locations, checklist | informational proposal | Self-links its "see full proposal packages" line (C6) |
| /blog/surprise-proposal-photoshoot-in-pergola-gardens-...-sagar-tanya/ | Surprise Proposal Photoshoot In London Pergola Gardens - Sagar & Tanya | same | real session | none | real session | None (thin, ~40 words of own text) |
| /blog/london-couple-engagement-photoshoot-anne/ | London Couple Engagement Photoshoot - Anne | same | real session | none | real session | None (thin) |
| /blog/summer-portrait-photoshoot-in-london-erika/, /blog/male-street-fashion-photography-in-london-correy/, /blog/editorial-street-fashion-photography-london/ | portrait sessions | same | real sessions | none | portrait support | None (thin) |
| /blog/how-to-install-presets-..., /blog/how-to-use-lightroom-presets-... | Lightroom how-tos | same | presets | none | shop support (shop offline) | None |

Canonicals: every one of the 26 pages has a self-referencing canonical; no page carries a robots meta tag. Near-duplicates: none left. The largest shared block between two pages is about 185 words (engagement and portrait pages, 4% and 9% of their own text); the two elopement guides share about 93 words.

---

## 3. Conflicts, ranked

Shares are of impressions within the query cluster. Positions only where the row clears the floor of 10 impressions a week (130 in 90 days, 40 in 28 days); everything else is "low sample" and is not acted on. Clicks are near zero in every cluster, so no click split can be read; these are impression splits.

### C1. Couples, engagement and pre-wedding: homepage vs engagement page vs three posts. REAL, WORST.

| Cluster (UK) | 90 days | 28 days |
|---|---|---|
| couples + pre-wedding (76 queries, 3,971 impressions, 5 clicks) | / 46% (1,821, 5 clicks); engagement page 38% (1,520); pre-wedding post 12% (464); couples guide 4% (166) | / 37% (484, 2 clicks); engagement page 50% (648); pre-wedding post 12% (151) |
| engagement (71 queries, 3,150 impressions, 4 clicks) | engagement page 37% (1,154); / 32% (1,016, 3 clicks); locations post, old root URL 27% (857, 1 click) + /blog/ URL 1% (37); proposal page 3% | engagement page 45% (471); locations post 25% + 4%; / 24% (249) |

Query level, 90 days, UK: "couple photoshoot london" 341 impressions, / 190 at average topmost position 10.7 (the homepage's best non-brand row), engagement page 103 (low sample), couples guide 48. "london couple photoshoot" 293, / 185 at 9.7, engagement page 79. "engagement photographer london" 428, / 285 at 16.4 (3 clicks), locations post 113, engagement page 29. "london engagement photographer" 293, / 141 at 37.1, locations 95, engagement page 57. "pre wedding photography london" 208, / 179 at 12.1, pre-wedding post 29. In the last 28 days the homepage rows fell back: "london couple photoshoot" 16.2 on 73, "couple photoshoot london" 20.4 on 52, "pre wedding photography london" 18.2 on 41.

Why: same intent, three page types, and the intended owner is the weakest page (old copy, 2,975 impressions in 90 days at a page-level average of 68.8, 0 clicks). The homepage carries the couples H2 and links "pre-wedding photoshoot in London" to the blog post, not the engagement page. The blog post "London Couple Photographer" uses the couples primary as its title and H1 (0 impressions so far).

Owner: /london-engagement-photographer (engagement, couples, pre-wedding commercial); the posts keep the informational versions ("best engagement photo locations", "what to wear", "why do a pre-wedding shoot").

Fix (R1, must wait for the rebuild): rebuild the engagement page; at ship, the link package re-points the homepage's "pre-wedding photoshoot in London" link to the engagement page and adds "London engagement photographer" / "couples photographer in London" links from the locations post, the couples guide and the pre-wedding post (the locations post already links "engagement photographer in London" to it); the Copywriter retitles the Yana & Roger post so it no longer carries "London Couple Photographer" (remove the phrase; a real-session title). **Do not touch the homepage couples H2 now:** it holds the only couples positions near page 1 and 5 of the cluster's clicks; it stays until the engagement page holds the couples phrases for four weeks (decision of 6 Dec).

### C2. Elopement: the handover from the homepage has not started yet. REAL, BASELINE, TOO EARLY.

| Cluster (UK) | 90 days | 28 days |
|---|---|---|
| elop (58 queries, 1,284 impressions, 1 click) | / 58% (745); elopement guide 14% (179); pricing 11% (142); best-places 7% (84, 1 click); /blog/ 5% (64); engagement page 2%; gallery 2%; /lightroom-presets/ 1%; **elopement page 0.4% (5)** | / 57% (295); guide 15%; pricing 12%; best-places 8%; /blog/ 5%; **elopement page 1% (5)** |

"elopement photographer london", 90 days: 400 impressions over 9 pages; / 189 at 17.3, guide 95, pricing 46, /blog/ 29, engagement page 19, elopement page 1. "london elopement photographer": 323 over 7 pages; / 155 at 26.1, guide 65, pricing 50, elopement page 0.

This is the conflict the 6 Dec ship was built to fix (homepage title and H1 no longer say elopement; footer tagline on 27 pages and four in-body links now point at the elopement page). Nothing more to change. The guide's slug still contains "london-elopement-photographer", but changing a URL resets its history and needs a redirect; the title already says "How to Elope in London". Leave it.

Fix: **leave, watch.** Weekly `cannibal --match "^(elopement photographer london|london elopement photographer)$" --days 28 --fresh`. Day-30 check 6 Jan 2027: the elopement page should have impressions on both primaries. Judge 6 Mar 2027.

### C3. Proposal searches landing on the engagement page. REAL, SMALL.

Proposal cluster, 90 days: proposal page 84% (495), engagement page 13% (79), / 2%. One query does most of it: "proposal photographer near me", 76 impressions, 75 to the engagement page (low sample). 28 days: 85% / 13%.

Owner: /surprise-proposal-photographer-london. Fix: part of R1 (the engagement brief keeps proposal to one link out with the phrase "surprise proposal photographer"); plus C6 now.

### C4. Engagement-locations post: two URLs for one post. REAL, RESOLVING ITSELF.

Old root URL /best-engagement-photo-locations-london/ 931 impressions in 90 days (UK), /blog/ URL 57. Live check 8 Dec: the root URL, with and without the trailing slash, answers 301 to the /blog/ URL in one hop. Google needs to recrawl to move the signals.

Fix: **leave, watch.** By 6 Jan the /blog/ URL should carry most of this post's impressions. If the root still does by then, ask Hadi for URL Inspection on the root.

### C5. The wedding guide still labelled with the homepage's primary. SIGNAL, LATENT.

The 6 Dec retitle changed the title tag, H1 and og:title only. Still saying "London Wedding Photographer: How to Choose the Right One...": the schema headline, two breadcrumb/schema names, three card links and two card titles on the blog index (with title attributes), the meta description ("find the perfect London Wedding Photographer"), and on the micro-wedding post the anchor "London wedding photographer 2026 guide". Search Console shows the guide at 0 impressions on the wedding head terms (90 days, UK), so no split yet; Google does use anchor text and on-page titles as title-link and relevance sources [G, title-link doc; links doc].

Fix (safe now): Jodie syncs the schema headline, schema names and blog-index card titles to the live title (a factual sync, not new copy). Copywriter: the guide's meta description loses "London Wedding Photographer" as a phrase; the micro-wedding post anchor loses "London wedding photographer" (anchor to say how to choose one) and, in the same post, "London elopement photographer complete guide" loses "London elopement photographer" (it points at the how-to-elope guide, not the elopement page).

### C6. Proposal anchors pointing at the wrong pages. SIGNAL.

- Engagement page, "More to explore" card "Surprise Proposal Photographer" goes to the proposal **blog guide**; on the other 18 pages the same card goes to the service page.
- Proposal page: in-body "London proposal photographer" links to /about; the heading "How to plan your London proposal" links to /gallery.
- Proposal guide: "→ See full proposal packages and get in touch here." links to the guide itself.

Fix (safe now, Jodie, link re-pointing only): engagement card → /surprise-proposal-photographer-london; proposal page "London proposal photographer" → unlink (it is the page's own phrase on its own page); "How to plan your London proposal" → the proposal guide; guide's "See full proposal packages" → /surprise-proposal-photographer-london.

### C7. "wedding photoshoot locations london": homepage venues heading vs the locations post. REAL ON PAPER, LOW SAMPLE, CREATED 6 DEC.

90 days, UK: 102 impressions; locations post 84 (root 64 + /blog/ 20), / 17, all low sample. The homepage heading "Town halls and wedding photoshoot locations in London" went live 6 Dec, after this window. The query reads as "list of places" (the post's job).

Fix: **leave, watch until 6 Jan.** If the homepage takes over half of this query's impressions without a position gain, the Copywriter drops "photoshoot locations" from the heading and keeps "town halls" (and the Old Marylebone venue page will carry the venue phrases anyway).

### C8. Wedding pricing: homepage vs an elopement-titled pricing page. INTENT GAP, LOW SAMPLE.

Pricing cluster, 90 days: / 72% (184), pricing page 19% (48). "wedding photography packages london" 103 impressions: / 92, pricing page 11 (low sample). The homepage's "wedding collections and prices" and "wedding prices" links go to a page whose title and H1 say elopement packages.

Fix: **leave; Hadi's decision later**, not tonight: whether the pricing page becomes "wedding and elopement packages" (title and H1 change, Copywriter) once the engagement page is done. No meta work: no row is above the floor.

### C9. Category tags sending phrases to the blog index. SIGNAL, MINOR.

"couple photoshoot" (8 links on 7 posts), "elopements" (3), "portraits" (2), "proposal" (1) are WordPress category tags now pointing at /blog/. Fix (optional, with the R1 link package): re-point each tag to its service page, or unlink. Two-way, ten minutes.

### Not conflicts

- **Wedding head terms:** 98% to the homepage in 90 days (3,817 of 3,894), 96% in 28 days.
- **Style cluster (documentary, alternative, creative, natural, fun, candid, photojournalism + wedding):** 100% to the homepage, 246 impressions in 90 days, 58 in 28, no row above the floor.
- **Portrait:** 98% to the portrait page.
- **Shop addresses** (/lightroom-presets/ 13, /shop/happy-anniversary/ 2) answer 302 to /contact on purpose until the shop returns.
- **Technical note:** /elopement-photography-london/ (trailing slash) and /elopement-photography-london.html answer **307** (temporary) to the clean URL, as do /index.html and the other pages' variants. Canonicals are self-referencing, so Google consolidates; Jodie may switch these to 301 when convenient. Not urgent.

---

## 4. Anchor table (internal links carrying a target phrase, live 8 Dec)

Sitewide (menu, footer, "More to explore" and related-posts blocks) listed separately from in-body. Wrong-destination rows marked ✗.

**Sitewide**
| Anchor | Pages | Points to | Verdict |
|---|---|---|---|
| Elopement / London elopement photography / Elopement wedding photographer (menu + footer tagline) | 26 | /elopement-photography-london | right |
| Couples / engagement photoshoots (menu) | 26 | /london-engagement-photographer | right |
| Portrait(s) / fashion photography (menu) | 26 | /portrait-photographer-london | right |
| Pricing; Pricing & packages (menu) | 26; 25 | /london-elopement-packages | right |
| London Engagement Photographer ("More to explore") | 19 | /london-engagement-photographer | right |
| Surprise Proposal Photographer ("More to explore") | 18 | /surprise-proposal-photographer-london | right |
| Surprise Proposal Photographer ("More to explore", engagement page only) | 1 | proposal blog guide | ✗ C6 |
| Elopement/wedding gallery | 16 | /gallery | right |
| Related posts: "Best Places to Elope...", "Micro Wedding Photographer London...", "Pre-Wedding Photoshoot London..." | 17 each | the posts | fine (titles) |
| Category tags: couple photoshoot / elopements / portraits / proposal | 7 / 3 / 2 / 1 | /blog/ | ✗ minor, C9 |

**In-body, by phrase**
| Phrase | From | To | Verdict |
|---|---|---|---|
| london wedding photographer | /london-elopement-packages | / | right |
| london wedding photography | /elopement-photography-london | / | right |
| documentary wedding photographer in london | /about | / | right |
| documentary wedding photography | wedding guide | / | right |
| London Wedding Photographer: How to Choose... (cards) | /blog/ (×2, plus title attributes) | wedding guide | ✗ C5 |
| london wedding photographer 2026 guide | micro-wedding post | wedding guide | ✗ C5 |
| london elopement photographer | /, best-places post, wedding guide, engagement page | /elopement-photography-london | right |
| elopements; london elopements | / | elopement page | right |
| intimate wedding photography in london; london elopement; get in touch and tell me about your elopement; elopement photography experience | best-places post, elopement guide | elopement page | right |
| london elopement photographer complete guide | micro-wedding post | elopement guide | ✗ C5 |
| how to elope in london | elopement page | elopement guide | right |
| london engagement photographer; engagement photographer in london; london couples/engagement photography | locations post | engagement page | right |
| engagement and couples photography (service) | pricing page, wedding guide | engagement page | right |
| couples sessions | / (×2) | engagement page | right (anchor also picks up inline CSS text; harmless) |
| pre-wedding photoshoot in london | / | pre-wedding post | ✗ at engagement ship (C1) |
| pre-wedding shoot | micro post, engagement page | pre-wedding post | fine (informational) |
| couples photography in london; romantic photoshoot for couples | pre-wedding post, engagement page | couples guide | fine until the engagement rebuild, then review |
| surprise proposal photography (works) | pricing page, proposal guide | proposal page | right |
| surprise proposal photographer; surprise proposal shoot; surprise proposals (in london) | engagement page, micro, pre-wedding, best-places posts | proposal guide | mixed: "surprise proposal photographer" from the engagement page ✗ C6; the rest informational, fine |
| London proposal photographer | proposal page | /about | ✗ C6 |
| How to plan your London proposal | proposal page | /gallery | ✗ C6 |
| See full proposal packages and get in touch here | proposal guide | itself | ✗ C6 |
| wedding collections and prices; wedding prices | / | /london-elopement-packages | intent gap, C8 |
| elopement prices; london elopement prices; UK and destination elopement prices; pricing page | elopement page | pricing page | right |
| portrait photography | pricing page | portrait page | right |

---

## 5. "Not in the first 12 pages": the honest read

**What Search Console shows for "documentary wedding photographer london" (UK, web, homepage only, every row low sample):**

| Window | Impressions | Clicks | Position |
|---|---|---|---|
| 16 months (12 Aug 2025 to 4 Dec 2026; crosses the 2025 to 2026 mis-logging break) | 48 | 0 | low sample; no month ever above 11 impressions |
| 90 days (8 Sep to 6 Dec) | 7 | 0 | low sample |
| 28 days (9 Nov to 6 Dec) | 5 | 0 | low sample |

Variants: "london documentary wedding photographer" 7 in 16 months (1 in the last 90 days); "documentary wedding photographer" 2; "documentary style wedding photography london" 1. All UK, all to the homepage. The 5 Dec correction already said this: seven impressions in 90 days is not a ranking. The earlier "position 3" came from a 16-month average on 48 impressions; Search Console counts image packs as position 1, so a small number of image-result appearances would produce exactly that average with no blue-link ranking at all (my inference; Google does not say which).

Search Console logs an impression only when our result is on the results page the person actually loads [G, Performance report help]. Seven impressions in 90 days means almost nobody ever reached us for this query. That fits Hadi not finding the site in 12 pages. **Both are consistent with not ranking in the top ~100 for this query before the ship.**

**Where the homepage stood on the wedding head terms before the ship** (UK, 28 days to 6 Dec, almost all old version): "wedding photographer london" average topmost position 51.1 across 173 impressions; "london wedding photographer" 56.6 across 166 (2 clicks); "wedding photography london" 45.7 across 164. Over 90 days: 45.6 (597), 51.4 (593), 29.8 (692).

**What two days can and cannot show.** Google has recrawled the homepage (it showed the new description verbatim on the brand query, see serp-check-8-dec.md), so the new title and H1 are probably in the index. Re-ranking is a different clock. Google: small sites take "a few weeks for most pages to move", and quality re-evaluation "could take several months" and may wait for the next core update [G, site-move and core-updates docs, as quoted in canon §4]. Mueller: site-wide re-evaluation after big changes takes "months (6+ months)" [G, playbook §3]. Only 5.7% of new pages reached the top 10 within a year in Ahrefs' study, and the winners took 61 to 182 days [S, playbook §3]. The playbook's gates: weekly data is for anomalies, initiatives are judged at 90 days (gate 4). So two days shows nothing; the first readable week is 7 to 13 Dec (read about 16 Dec), and that week can show at most that Google started testing the page on these queries, not where it will settle.

**What actually moves this query on a low-authority domain.** The page change gave Google the relevance signal (the word "documentary" was not in the homepage title or H1 until 6 Dec). The rest is authority. The sites on page 1 (5 Dec read: Lyndsey Goddard, Kristian Leven, Jamie Melville, Emis, Simon Dewey and others) are specialist documentary wedding photographers with years of features and venue links. Two levers do the work:
1. **Links and mentions:** real-wedding features in UK wedding publications, venue and supplier "recommended" pages, the WSJ feature used everywhere it can be, curated best-of lists. Referring domains are the strongest correlating factor in every large study [S, playbook §0, §5].
2. **The style cluster carried by more than the homepage:** the About page (now: old "cinema" wording, no visible WSJ mention), and the venue pages (each real wedding written up as documentary work), all linking to the homepage with the documentary phrase. Plus GBP: the "Documentary wedding photography" service and a steady flow of new reviews help the map pack on "wedding photographer london" style searches [S, Whitespark 2026, via canon §1.3].

Honest expectation, not a forecast: page 1 for this query inside 90 days would be unusual on this domain. Reduced volatility and the homepage appearing at all (impressions, any position) by early March is what "on curve" looks like.

---

## 6. Next 30 days (from 9 Dec)

Ordered by effect and dependency. Full recommendation format for R1 to R5; watch items after.

```
R1. RECOMMENDATION: Rebuild /london-engagement-photographer as the single owner of engagement, couples and pre-wedding searches, and ship it with a link package (C1, C3, C9).
EVIDENCE: C1 above: couples cluster 90 days UK, / 46% (1,821) vs engagement page 38% (1,520); engagement cluster, engagement page 37%, / 32%, locations post 28%; the engagement page has 0 clicks on 2,975 impressions (90 days, UK). Google: one fantastic page beats unnecessary duplication [G, Mueller 22 Sep 2025]; anchors are a relevance signal [G, links doc].
EXPECTED EFFECT: conservative, the engagement page takes most cluster impressions but no position change in 90 days; expected, it overtakes the homepage on "london engagement photographer" and "couples photographer london" impressions by day 30 and sits on page 2 to 3 by day 90; aggressive, page 1 for "engagement photographer london" by day 90.
EFFORT: SEO brief 9 to 11 Dec (SEO Expert, ~4 h); Hadi's Step 1 words (30 min); Copywriter deck and preview (~1 day); Jodie ship + links (~2 h). Target ship 16 to 18 Dec, or 5 Jan if Hadi's input slips past 14 Dec.
CONFIDENCE: medium (Google docs on intent and links; the same play is in progress on the elopement page, unjudged).
RISK AND REVERSIBILITY: two-way for copy and links; same URL kept. Risk: the homepage loses couples clicks (5 of the cluster's clicks in 90 days) before the engagement page gains them; the homepage couples H2 stays to cover this.
MEASURE: cannibal --match "engagement|couples? photo|couple photo|pre.?wedding" --days 28 --fresh, UK, weekly; page-groups --page /london-engagement-photographer.
JUDGE ON: 90 days after ship (about 17 Mar 2027).
```

```
R2. RECOMMENDATION: Make the safe link and label fixes now: C5 (sync the wedding guide's schema headline, schema names and blog-index cards to its live title), C6 (the four proposal links), plus the Copywriter's two small phrase removals (wedding guide description; the two micro-wedding anchors).
EVIDENCE: anchors and on-page titles feed relevance and title links [G, links doc; title-link doc]; C5 and C6 in section 3. Guide at 0 impressions on wedding head terms, so this prevents a conflict rather than curing one.
EXPECTED EFFECT: no measurable traffic effect (conservative and expected); keeps the homepage and proposal page as the only targets for their phrases (aggressive: the proposal page gains a little on "london proposal photographer").
EFFORT: Jodie 45 min + deploy + IndexNow; Copywriter 20 min under the protocol.
CONFIDENCE: high that it is correct hygiene; low that it moves anything measurable.
RISK AND REVERSIBILITY: two-way.
MEASURE: curl the four links and the schema after deploy; cannibal --match "proposal" monthly.
JUDGE ON: 6 Jan 2027 (done / not done; no traffic judgement).
```

```
R3. RECOMMENDATION: Build the Old Marylebone Town Hall venue page from the Tannaz and Chris wedding (one real wedding, many photos), linking to the homepage with "documentary London wedding photographer" and to the elopement page.
EVIDENCE: venue pages are the most-cited photographer play; venue searches run several times photographer searches and are less contested [P, Fuel Your Photos 15 Aug 2025; playbook §4]; Old Marylebone is the most-named venue on competing elopement pages (5 Dec research, §5). Our own data: no venue queries yet (venue cluster 298 impressions in 90 days, all location lists), so demand is unmeasured for us.
EXPECTED EFFECT: conservative, indexed and a handful of venue impressions by day 90; expected, page 1 to 2 for "old marylebone town hall wedding photographer" within 90 days; aggressive, first venue-led enquiry.
EFFORT: Hadi photos + his story (1 h); SEO brief (3 h); Copywriter; Jodie build. Start after R1's brief, ship early January.
CONFIDENCE: medium (practitioner consensus, no controlled study).
RISK AND REVERSIBILITY: two-way. Must not repeat the homepage's wedding title (its own venue phrase only).
MEASURE: queries --match "marylebone" --days 28, UK.
JUDGE ON: 90 days after ship.
```

```
R4. RECOMMENDATION: Close Hadi's GBP items this week: a Product or Update linking to the elopement page; the "Documentary wedding photography" service when Edit services unlocks; restart reviews (Selina first, then every delivery email); add photos a few a week towards 100+.
EVIDENCE: map pack takes ~42 to 44% of local clicks; review quantity, recency and a sustained flow rank in Whitespark's top factors [S, playbook §4; canon §1.3]. Last new Google review: May 2026. GSC barely records the map pack [G/P, Sterling Sky].
EXPECTED EFFECT: conservative, more profile views; expected, more website clicks and calls in GBP Performance by February; aggressive, map-pack presence for "wedding photographer near me" style searches in central London.
EFFORT: Hadi, 30 min now, then 5 min per delivery.
CONFIDENCE: medium (expert survey, correlational).
RISK AND REVERSIBILITY: two-way.
MEASURE: GBP Performance screenshot from Hadi on 6 Jan (searches, website clicks, calls), review count and date of newest.
JUDGE ON: 6 Mar 2027.
```

```
R5. RECOMMENDATION: Start the authority list: I write it (venues and suppliers Hadi has worked with, UK wedding publications that take real weddings, journalist request platforms); Hadi sends the first five asks before Christmas; the WSJ feature goes visibly onto the About page (it is only in schema there now) and onto GBP.
EVIDENCE: referring domains are the strongest correlating factor in every large study; curated lists are Whitespark's #1 AI-visibility factor [S, playbook §5; canon §1.3]. Competitors for "documentary wedding photographer london" are established specialists (5 Dec read).
EXPECTED EFFECT: conservative, 1 to 2 new referring domains by March; expected, 3 to 5 and the first published real wedding; aggressive, a feature that brings enquiries directly. No published benchmark for link velocity (playbook §9).
EFFORT: SEO Expert 3 h (list by 18 Dec); Hadi 1 h a week; Copywriter for the About WSJ line.
CONFIDENCE: medium on direction, low on timing.
RISK AND REVERSIBILITY: two-way; no paid links.
MEASURE: count of new referring domains (Search Console Links report, Hadi screenshot) monthly.
JUDGE ON: 6 Mar 2027 for the first count; strategy at 6 to 12 months.
```

| When | Item | Owner | Needs | Leading indicator |
|---|---|---|---|---|
| 9 to 11 Dec | Engagement page SEO brief (R1) | SEO Expert | live SERPs, this audit | brief green-lit by Hadi |
| 9 to 14 Dec | Step 1 words for the engagement page | Hadi | who books, what they say, the "awkward" fear, crowds/timing at named places | input received |
| 9 to 10 Dec | Link and label fixes C5, C6 (R2) | Jodie (+ Copywriter for two phrases) | this audit | curl shows new targets |
| this week | GBP items (R4) | Hadi | GBP access | Product/Update live; review asked |
| 9 to 14 Dec | URL Inspection on / and the elopement page (section 7) | Hadi | phone | 6 Dec version indexed |
| 16 Dec, then weekly (23, 30 Dec, 6 Jan) | Weekly read: `page-groups --page / --days 28 --fresh`; `cannibal` on the wedding primaries and the two elopement primaries | SEO Expert | tool | elopement page impressions > 0 on its primaries; homepage share of wedding terms holds ≥ 90% |
| 16 to 18 Dec (or 5 Jan) | Engagement copy deck, preview, ship + link package (R1, C1, C9) | Copywriter, Jodie | brief + Step 1 | engagement page share on couples queries rising |
| by 18 Dec | Authority list (R5) | SEO Expert, then Hadi | Hadi's venue and supplier names | asks sent |
| after R1 brief; ship early Jan | Old Marylebone venue page (R3) | Hadi photos, SEO Expert brief, Copywriter, Jodie | photos, story | indexed; any "marylebone" impressions |
| January | About page old wording ("magic of cinema" etc.), WSJ line visible, documentary phrase | Copywriter | protocol prep | done |
| 6 Jan | Day-30 check: elopement handover, locations duplicate (C4), venues heading (C7) | SEO Expert | tool | as in section 3 |
| 6 Mar 2027 | Judge: homepage and elopement page | SEO Expert | 90 days of data | on curve / off curve |

Not in the next 30 days: snippet or title rewrites on any page below position 10 (gate 1); the pricing page decision (C8); any change to the homepage couples H2.

---

## 7. Hadi's two phone tasks

1. **URL Inspection in Search Console** on `https://www.hadiphotographylondon.com/` and on `https://www.hadiphotographylondon.com/elopement-photography-london`: screenshot "Last crawl" date, "Page indexing", and "Google-selected canonical". Then "View crawled page" → HTML and check the title says "London Wedding Photographer, Documentary in Style | Hadi" (or the elopement equivalent). That tells us whether the 6 Dec versions are the indexed ones.
2. **Two searches, screenshots of pages 1 and 2 each**, in a private browser tab, signed out, from London: "documentary wedding photographer london" and "london elopement photographer". I want to see who ranks, whether there is a map pack, an image strip or an AI Overview at the top, and how far down the first organic result sits (gate 6). One screenshot per screen is enough; no need to go to page 12 again.

---

## 7b. The results pages, read (8 Dec)

Source: `serp-snapshot-8-dec.md` (Hadi's phone, private tab, signed out, London, 8 Dec). One screen for the documentary query; four screens (pages 1 to 2) for the elopement query. One person, one location, one evening: this is what one London searcher saw, not a ranking report.

**Indexing first.** /elopement-photography-london: indexed, last crawl 7 Dec 21:18, Google-selected canonical = itself, so the 6 Dec rewrite is the indexed version. Tonight's preferred-image and schema change (8 Dec) came after that crawl and is not in the index yet. The homepage was not inspected (Hadi inspected /blog/ instead); the brand-search snippet showing the new description is good enough evidence that the 6 Dec homepage is indexed. Re-inspecting / is optional.

### (a) Gate 6 on both queries

**"documentary wedding photographer london".** Order on screen: one organic result (Beatrici), then an AI Overview, then organic results 2 to 4 (Nathalie Delente, Abigail Steed, Lyndsey Goddard). No classic map pack, no image strip. Inside the AI Overview sits a "Top-Rated & Award-Recognised Options" unit holding a **Business Profile card** (Kristian Leven, 5.0 from 148 reviews, Call / Directions / Website). So:
- The only local unit on this page is a GBP card, and it is picked on rating, review count and "award-recognised" signals. Our profile shows 98 Google reviews and its newest is from May. That is the gap this unit exposes; content work on the homepage does not touch it.
- The organic plan still matters: results 1 to 4 are ordinary organic pages (two homepages, one dedicated "Documentary Wedding Photographer London" page, one homepage with the style words in its title). The homepage is the right page type for this query. But it is not on 12 pages, so organic is a months-long job (section 5), while the GBP card is reachable on review signals alone.
- AI Overview citations count as position 1 in Search Console [G, Performance report help; playbook section 10]. If the homepage is ever cited there, Search Console will show a "position 1" that is not a blue link. Read it that way.

**"london elopement photographer".** Five organic results come before anything else (Lex Fleming, Siobhan Amy, Alina Pullen, Olly Knight, Matilda Delves), then an AI Overview mid-page, then more organic results, People also ask, sponsored results (collapsed) on page 2. No map pack. Nearly every result carries a photo or a three-photo strip. The organic-first plan is right for this query: the blue links are the battlefield, and photos are part of every listing.

**Does GBP (R4) move up?** Yes: R4 moves to joint first with R1. Reasons: it is the only lever that reaches the one local unit on the documentary query; it costs Hadi about 30 minutes plus a review request per delivery; it depends on nothing else. Review recency and a sustained flow are in Whitespark's top pack factors [S, Whitespark 2026, via canon section 1.3]. Whether Google's AI Overview uses the same signals is not documented; the visible card shows rating and review count, which is all the evidence there is. Confidence: low to medium.

### (b) Venue pages: R3's shape and priority

Three venue-specific pages rank on pages 1 to 2 for "london elopement photographer": Charlie Britz, "Marylebone Old Town Hall Elopement | London Wedding ..." (a blog post about one wedding, 29 Dec 2023); Fiona Kelly, "Islington Town Hall wedding - An intimate London elopement" (a blog post about one wedding); Olly Knight, "Fitzrovia Chapel Elopement Photographer" (a service-style venue page). Two of three are real-wedding posts, and both name the venue plus "elopement" or "wedding" in the title. A styled-shoot post (Katrina Matthews) also ranks. Google does not rank posts and pages differently [G, Mueller 4 Jun 2021, via canon section 3]; what these share is a named venue, one real day and a lot of photos. Fuel Your Photos says the same: real-wedding posts support venue guides, and their titles should not compete with the guides [P, 15 Aug 2025].

**Shape call: a real-wedding post, not a service-style venue page.** It should be about Tannaz and Chris at Old Marylebone Town Hall: one wedding, many photos, the venue name plus "wedding" in the title and H1, and a short practical section on the venue (ceremony rooms, the steps, portrait spots nearby, timing). Facts for that section come from Hadi. Reasons:
- It is the shape winning on this results page.
- We have one wedding there, not several. A service-style "Old Marylebone Town Hall wedding photographer" page built on one wedding would be thin next to Olly Knight's.
- It is first-hand content [G, helpful content doc].
- A service-style venue hub can come later, once there are two or three Marylebone weddings to link from it. The post then becomes its supporting story.

Cannibalisation guard for the brief: the title carries the venue phrase, not "London elopement photographer" or "London wedding photographer". It links to the homepage with the documentary wedding phrase and to the elopement page with the elopement phrase. Charlie Britz's title shows a venue post can surface on the head term anyway; ours should do that by its venue relevance, not by repeating the service page's phrase.

Our own demand data is empty: UK, 16 months, no query with "marylebone" plus wedding or elopement (one unrelated fashion query, 20 impressions), and "chelsea" / "town hall" variants total under 10. That shows we never ranked for venue searches, not that nobody searches them.

**Priority call: alongside the engagement page, not before it.** The engagement rebuild fixes the biggest existing split (couples cluster 3,971 impressions in 90 days, UK, section 3 C1). The venue post opens a new door with a proven shape on the live page. They need different inputs from Hadi (Step 1 words vs photos and the story of the day) and different briefs. So both briefs start this week and whichever input arrives first ships first. R3 moves ahead of R5 in the order.

### (c) People also ask and "published pricing": the elopement page's FAQ and price line

Checked against the live HTML of /elopement-photography-london (8 Dec). The page has nine FAQ questions; no FAQPage schema. That is fine: FAQ rich results were withdrawn on 7 May 2026 (tool's break list), so FAQ schema would buy nothing.

| PAA question (8 Dec, London) | Answered on the page? | Note for the Copywriter (no copy) |
|---|---|---|
| How much is a wedding photographer for elopement? | **Yes.** FAQ 01 "How much does a London elopement photographer cost?" gives £1,400 from 2 hours, £3,200 UK, £4,200 destination; the hero line also says "From £1,400" | None |
| Do I need a photographer for elopement? | **No.** Nothing answers "why have a photographer at all" | Gap. Candidate question; the answer must come from Hadi (what couples say afterwards, what a two-person day loses without one), not inference |
| Is eloping legal in the UK? | **Partly.** FAQ 02 "We live abroad. How do we get legally married in London?" covers notice, witnesses (FAQ 03) and links gov.uk. It does not say plainly that an elopement is a legal marriage, nor the symbolic-ceremony alternative (the elopement guide covers that) | Small gap: the question wording or the first sentence of FAQ 02 could carry "legal" plainly, from gov.uk facts; or a link to the guide's legal section |
| What is the 30-5 minute rule for weddings? | No | I could not verify what this rule is, and it does not read as an elopement-photography question. Not a target unless Hadi knows it and it fits |

**"Photographers with Published Pricing & Details"** (AI Overview section on the elopement query). The page already publishes everything such a section can quote: "From £1,400" in the first paragraph and FAQ 01, "coverage from 2 hours", UK £3,200 and destination £4,200, plus Service schema with an Offer (price 1400.00 GBP, "Starting price"). Nothing to add. Keep the price in plain text near the top; that is what the competitors listed with prices (Diana V, Lex Fleming, Matilda Delves) also do. Google does not document how an AI Overview picks these, so this is a "keep", not a lever.

Search Console support for these questions is thin: "how much does elopement photography cost" 10 impressions in 16 months, UK, low sample; no rows for the legality or "need a photographer" phrasings. The PAA box is the stronger evidence here.

### (d) Curated lists for the R5 authority list

- **Peerspace, "The Best Elopement Photographers in London" (27 Jul 2026).** It ranks on page 2 for the elopement query, and Alina Pullen quotes it in her own snippet ("Dubbed #1 Elopement Photographer in London by The Peerspace"). Named target #1 for R5. Whitespark's #1 AI-visibility factor is presence on curated best-of lists [S, Whitespark 2026, via canon section 1.3]. How Peerspace builds the list (editorial pick, listed providers, or paid) is not known; the first step is finding out, ideally from an existing listed photographer or Peerspace's own pages, before Hadi contacts them.
- **"Top-Rated & Award-Recognised Options"** (AI Overview, documentary query). This is not a list we can be added to, but it names the signal: awards. Two ranking photographers lead with awards (Olly Knight, "UK wedding photographer of the year 2026"; Lyndsey Goddard, "multi-award-winning"). Add to R5: which UK wedding photography awards Hadi has entered or could enter. I have no name list verified; the R5 list will name them with sources.
- No other curated list appeared on the captured screens. "People also search for" was not transcribed.

### (e) The three-photo strips and tonight's preferred images

No change to tonight's work. The strips confirm Google shows about three photos per result here, so the first three declared picks (3at3km, then 5o2ktn, 9hktga) are the ones that count. They are set but not yet crawled (the last crawl was 7 Dec, before the change). Optional: Hadi presses Request indexing on the elopement page once more. Judge by screenshot on 5 Jan as planned; Google still chooses [G, Google Images doc].

### Order after this read

R4 (GBP) and R1 (engagement brief) first, in parallel. R3 (Old Marylebone real-wedding post) alongside R1. R2 (link and label fixes) is Jodie's, same week. R5 (authority list, now with Peerspace named and awards added) by 18 Dec. Judge dates unchanged.

---

## 8. Sources

- [G] Google, Search Console data anomalies (checked 8 Dec 2026): https://support.google.com/webmasters/answer/6211453
- [G] Google, Performance report: how impressions, position and clicks are counted: https://support.google.com/webmasters/answer/7042828
- [G] Google, Links crawlable / anchor text: https://developers.google.com/search/docs/crawling-indexing/links-crawlable
- [G] Google, Title links: https://developers.google.com/search/docs/appearance/title-link
- [G] Google, Canonicalization: https://developers.google.com/search/docs/crawling-indexing/canonicalization
- [G] Google, Core updates (timing of re-evaluation): https://developers.google.com/search/updates/core-updates
- [G] Mueller on multiple pages in one result and unnecessary duplication, Bluesky 22 Sep 2025, via SEJ: https://www.searchenginejournal.com/google-answers-seo-question-about-keyword-cannibalization/556472/
- [S] Ahrefs ranking-timeline study; Whitespark Local Search Ranking Factors 2026; BrightLocal click study (via `.claude/skills/seo-playbook/SKILL.md` §2 to §5 and `references/expert-seo-canon.md` §1.3, §2, §3, §4)
- [G] Google, Image SEO best practices: https://developers.google.com/search/docs/appearance/google-images
- [G] Google, Creating helpful content: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- Results-page record: `08-12-26/serp-snapshot-8-dec.md`
- [P] Fuel Your Photos, venue pages (15 Aug 2025): https://www.fuelyourphotos.com/write-about-wedding-venues/
- Our earlier work: `05-12-26/keyword-research-elopement-engagement.md` (§4, §5, §9), `05-12-26/prep-elopement-page-v2.md`, `06-12-26/prep-homepage-brief.md`, `08-12-26/serp-check-8-dec.md`
- Data: `tools/seo_data.py` (cannibal with `--limit 1000`, pages, page-groups, trend; UK; windows as stated). Cluster shares are sums of the tool's query-by-page rows. Live HTML via curl, 8 Dec 2026; redirects checked on 24 old addresses with and without the trailing slash.
