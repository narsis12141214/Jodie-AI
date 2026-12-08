# SERP check, 8 Dec 2026: Hadi's two screenshots

SEO Expert. Live pages fetched with curl on 8 Dec 2026. Search Console through `tools/seo_data.py`, UK unless stated. The tool gained a `--fresh` option today (window ends yesterday, includes Google's preliminary rows, labelled in the output) because the default window ends 4 Dec, before both pages shipped. Even with it, the newest Search Console day is 6 Dec, so **no Search Console number below reflects the rewritten pages for more than a few hours**. I did not see the screenshots; the photo matching relies on Jodie's descriptions of them.

## Verdicts

1. **Elopement snippet (first paragraph instead of our description): CORRECT BEHAVIOUR.** Google's documented default is page text; the paragraph it picked carries the primary phrase, the audience and a reason to click. No change, and too early to judge.
2. **Image strip: CHANGE NEEDED (small, Jodie).** Google picked the four photos that sit 6th to 9th on the page, straight after the hero. We never told it otherwise: the elopement page has no primaryImageOfPage and its business schema image is the logo. Hadi picks four or five photos; Jodie sets them the way the homepage's were set.
3. **Homepage title link "Hadi photography" on the brand query: CORRECT BEHAVIOUR, title tag stays.** The exact string, lower-case p, is the footer link text pointing at the homepage on 27 of 28 pages. Changing the footer label's casing is HADI'S CHOICE and cosmetic.

---

## 1. Elopement page snippet

**Checked live:** title tag "London Elopement Photographer, Documentary in Style | Hadi" (58 characters); meta description "London elopement photographer for modern couples travelling in from abroad. Planned with you, photographed in a documentary style. From £1,400." (143 characters). Both match Jodie's facts. The title link Hadi saw is our title tag with "| Hadi" dropped; Google says it "may omit the site name" when the site name is already shown in the result [G, title-link doc].

**The snippet is our new 6 Dec first paragraph**, which means Google has already crawled and indexed the rewrite. That is the useful news in screenshot 1.

**Why Google did this.** Google: "Google primarily uses the content on the page to automatically determine the appropriate snippet"; it uses the meta description when it "gives users a more accurate description than would be possible purely from the on-page content"; and it "might show different snippets for different searches" [G, snippet doc]. Ahrefs found Google rewrote 62.78% of meta descriptions across 20,000 keywords (59.65% on head queries, 65.62% on long-tail) [S, Ahrefs 2020; old, correlational, still the largest public sample]. A rewrite is the normal case, not a fault.

**Is Google's choice any good?** Side by side, the first ~160 characters Google showed against our description:

| What a searcher needs | Google's pick (first paragraph) | Our meta description |
|---|---|---|
| Primary phrase | "a London elopement photographer", in the first sentence | "London elopement photographer", first words |
| Audience | "live abroad, work demanding jobs, and want a small wedding in a city that matters" | "modern couples travelling in from abroad" |
| Reason to click | Recognition: the reader sees their own situation | Planned with you, documentary, From £1,400 |
| Lost in the cut | "documentary" and "From £1,400" fall after the ~160-character cut | nothing |

Both are good. Google's is the warmer of the two for the reader we want; ours carries the style word and the price. Neither is weak enough to touch. The paragraph already says "documentary" and "From £1,400" in its third and fourth sentences, so a longer snippet on a different query may show them.

**Should anything change?** No.
- Gate 1 (position-realism) applies: snippet copy only earns clicks in the top 10. The elopement page has no measurable position yet: 1 UK impression on "elopement photographer london" and 0 on "london elopement photographer", 30 Nov to 6 Dec (7 days, UK, fresh data), low sample.
- The page was rewritten two days ago and indexing was requested the same night. Google often settles on a snippet over weeks, and the snippet varies by query; one screenshot of one query is not a pattern.
- Rewriting the first paragraph to chase a snippet would trade the page's best-written sentence for a guess. Not worth it.

**Search Console, the two primaries, UK:**

| Query | Window | Page | Impressions | Clicks | Position |
|---|---|---|---|---|---|
| elopement photographer london | 30 Nov to 6 Dec (7 days, fresh) | / | 19 | 0 | 51.1 |
| | | elopement guide (blog) | 11 | 0 | 92.9 |
| | | /london-elopement-packages | 8 | 0 | low sample |
| | | /elopement-photography-london | 1 | 0 | low sample |
| london elopement photographer | 30 Nov to 6 Dec (7 days, fresh) | / | 15 | 0 | 56.7 |
| | | /london-elopement-packages | 9 | 0 | low sample |
| | | elopement guide (blog) | 5 | 0 | low sample |
| | | /elopement-photography-london | 0 | 0 | none |
| elopement photographer london | 7 Nov to 4 Dec (28 days) | / | 88 | 0 | 28.9 |
| | | elopement guide | 44 | 0 | 63.3 |
| | | /elopement-photography-london | 0 | 0 | none |
| london elopement photographer | 7 Nov to 4 Dec (28 days) | / | 80 | 0 | 33.5 |
| | | /elopement-photography-london | 0 | 0 | none |

The 28-day window crosses Google's 9 to 11 Nov AI-impressions logging error. All windows are almost entirely before the 6 Dec ship, so they are the baseline, not a verdict. The handover we are watching for (impressions moving from / to /elopement-photography-london) has not started in the data yet; the first readable week is 7 to 13 Dec, available around 16 Dec. Judge date stays 6 Mar 2027.

**Live check by query:** I could not test branded vs non-branded snippets. WebSearch is not Google's UK results page, and a test search returned nothing from our site at all. Hadi can check on his phone: search "london elopement photographer" and "hadi elopement photographer" and see whether the snippet differs. Expect it to.

## 2. The image strip

**The four photos, matched** (contact sheet of every photo on the page; DOM order counts every `<img>`, including the menu and logo):

| Screenshot | File (id) | DOM position | Block | Alt text |
|---|---|---|---|---|
| 1. Couple in a field, sequinned dress | ...yxx4g3 | 6 | the-most-important-moments-in-life-are-fleeting | "A candid moment shared between a couple captured by London elopement photographer" |
| 2. St Dunstan, red saree, white jacket | ...0uwo0y (likely; ...i4leeh in the divider strip is the other St Dunstan red-saree photo) | 7 | why-we-do-it | "Lovely photo of Indian couple cuddling posing for London elopement photographer" |
| 3. Old Royal Naval College colonnade, couple small | ...3at3km (likely; ...nkcnmu is a closer portrait-shaped shot of the same colonnade) | 8 | your-memories-deserve-to-be-more-than-ordinary | "London elopement photographer Hadi Photography" |
| 4. Narrow sunlit street, grey dress | ...7fhh0c | 9 | your-love-story-authentically | "Image of Chinese couple posing for London elopement photographer Hadi Photography" |

They are the four consecutive photos straight after the hero. Google skipped the two hero photos, including our og:image (...1grh8k). My inference, labelled as such: the same photograph also appears in the menu panel as a separate file (...mijdwd) with alt text "...London engagement photographer...", and Google may have treated the hero as a duplicate or as decoration. I cannot confirm why.

**Did we choose them?** No. Google did. The page has og:image set (the hero), but no WebPage primaryImageOfPage, and the business schema's `image` is the logo (logo-500-alwyjy.webp). Google says preview images are "completely automated", that you can steer the choice with schema.org `primaryImageOfPage` and with `og:image`, that the preferred image should be "relevant and representative of the page", and that you should avoid "a generic image (for example, your site logo)" [G, Google Images doc]. The homepage got this treatment on 5 Dec (`27-11-26/tools/preferred_image.py`); that script edits `rebuild/index.html` only.

**What to set on the elopement page, in this order:**
1. WebPage `primaryImageOfPage` = Hadi's first pick (ImageObject with URL, width, height, caption).
2. WebPage `image` = the full list of his picks, in his order.
3. `og:image` and `twitter:image` = the first pick, at 1600 wide.
4. Leave the business logo where it belongs (`logo`), not as the page's image.
5. Optional, Hadi's call: fix the menu image's alt text ("engagement" on the elopement page). It appears on every page.

**What cannot be controlled:** whether Google shows a strip at all, how many photos, and which ones. These are signals, not settings. Today's four are decent elopement photos, so nothing is broken; the change is about choosing rather than accepting.

**Photos for Hadi to choose from** (DOM order, excluding the menu image, logos and frame graphics; the full file names are in the page HTML):

| # | Id | Where on the page | Alt text (shortened) |
|---|---|---|---|
| 4 | 1grh8k | Hero, left (current og:image) | Intimate moment of couple posing for London elopement photographer |
| 5 | k83a3s | Hero, right | Urban engagement photography, St Paul's in the background |
| 6 | yxx4g3 | First text block | Candid moment between a couple (field, sequinned dress), **in strip** |
| 7 | 0uwo0y | Why we do it | Indian couple cuddling, St Dunstan, **in strip** |
| 8 | 3at3km | Memories block | Old Royal Naval College colonnade, **in strip** |
| 9 | 7fhh0c | Love story block | Couple in a sunlit narrow street, **in strip** |
| 10 | zuztwm | Reviews block | Couple in London historic streets (black and white) |
| 14 | 0lid54 | Reviews | Couple in front of St Paul's Cathedral |
| 16 | mweiuz | Reviews | Couple after marrying at Old Marylebone Town Hall |
| 20 | rltni1 | Our approach | Couple kissing, Pergola garden |
| 22 | 5zcc0r | Our approach | Indian couple, St Dunstan in the East |
| 23 | nkcnmu | Our approach | Black wedding dress, Old Royal Naval College Greenwich |
| 25 | frhsah | Booking step 1 | Old Marylebone Town Hall, confetti (the homepage's first pick) |
| 27 | 71vm4w | Booking step 3 | Bride in traditional attire, historic church |
| 28 | 9hktga | Booking step 4 | Couple walking an old London street |
| 29 | 5o2ktn | What makes us different | Couple in black, Millennium Bridge and St Paul's |
| 32 | d4ffrv | UK elopements | Durdle Door, Dorset |
| 33 | wmosxw | How we can help | Couple dancing, Tower Bridge (black and white) |
| 36 | t7xaxs | Divider strip | Groom twirling bride, Big Ben |
| 37 | 9kswap | Divider strip | Couple marrying in a historic London street |

Suggestion only, Hadi decides: one image that is unmistakably London plus a marriage (Old Marylebone mweiuz or frhsah, St Paul's 0lid54), one landmark-led wide shot, one candid couple shot. Avoid using the same first image as the homepage (frhsah) if he wants the two results to look different side by side.

## 3. Homepage title link "Hadi photography"

**Checked live:** title tag "London Wedding Photographer, Documentary in Style | Hadi" (56 characters). Meta description "Documentary London wedding photographer for small, calm weddings, often with family from abroad. Help all day, nothing staged. From £1,400." Google showed the description verbatim, so the homepage has been recrawled since the 6 Dec ship. (Jodie relayed "£1400" without the comma; I cannot tell whether that is Google or the transcription.)

**Where "Hadi photography" comes from.** Case-sensitive search of the live HTML and the rebuild folder:
- It appears **once per page, on 27 of the 28 HTML pages**, as the footer link to "/" (block footer_12, styled as a title): `<a href="/"><p>Hadi photography</p></a>`.
- It is not in any title, H1, og:title or schema name. Schema names are "Hadi Photography London" (WebSite, LocalBusiness), alternateName "Hadi Photography" (LocalBusiness, capital P), "Hadi Yazdani" (Person). Image alts end "Hadi Photography" (capital P).
- Internal links to "/" across the 7 main pages: 25 logo images with empty alt, 35 "Home"/"HOME", 7 "Hadi photography", 3 logo images with alt "Hadi Photography London elopement wedding photographer", plus single in-body links ("London wedding photographer", "London wedding photography", "documentary wedding photographer in London").

Google lists "Anchor text on the page" and "Text within links that point to the page" among title-link sources [G, title-link doc]. On a brand query, the only descriptive internal anchor that is a brand name is the footer link, and its casing matches what Google showed letter for letter. **This is the most likely source** (my inference; Google does not tell us).

**Is it correct behaviour?** Yes. On a navigational query Google picks the text that names the destination, and our title tag carries a short "| Hadi", not the full brand. Zyppy (81,000 titles) found Google rewrote about 61%, many of them "minor changes such as adding a brand name", with length the biggest factor and boilerplate a cause [S, Zyppy; study date not stated]. Google keeps the HTML title "more than 80% of the time" by its own 2021 count [G, Sullivan 2021]; the two figures measure different things.

**Should the title change?** No.
- The brand query works: homepage first with six sitelinks; "hadi photography", 28 days to 6 Dec, UK: 54 impressions, 2 clicks (homepage 9 impressions, 2 clicks; About, Contact, Gallery, Pricing, Portrait 9 impressions each, the sitelinks), low sample.
- The title's job is the non-brand wedding queries. Homepage, 9 Nov to 6 Dec (28 days, UK, fresh, almost all before the ship): "wedding photographer london" 173 impressions, 0 clicks, position 51.1; "london wedding photographer" 166 impressions, 2 clicks, position 56.6. **Gate 1 applies**: at positions 51 to 57, the title link is not what is limiting clicks.
- "| Hadi Photography London" would make it 76 characters, past the ~60 that shows, and long titles get rewritten more (Zyppy). "| Hadi Photography" is 68, still past it. Spending the characters on the brand weakens the non-brand title to fix a brand result that already works.

**Non-brand check:** not verified. I cannot see Google's UK results for "london wedding photographer". At ~position 51 the homepage is on page 5 or 6, so Hadi would need to scroll there. Worth one look in about two weeks, once the new title has been shown on non-brand queries, to see whether Google keeps our title tag there.

**Cosmetic option, Hadi's choice:** the footer label could read "Hadi Photography" (capital P) to match the brand everywhere else. That would probably make the brand-query title link read "Hadi Photography". It is a sitewide label, two-way, and changes nothing in ranking.

---

## Flags

**F1. Sitelink snippets: three of the five come from the old Showit pages, not from today's site.**

| Sitelink | Live meta description (exact, 8 Dec) | Chars | Where Google's sitelink snippet came from |
|---|---|---|---|
| About | "Meet Hadi, a passionate London elopement and wedding photographer dedicated to capturing love stories authentically. Discover the heart and vision behind Hadi Photography." | 171 | **Old site.** "Intentional, artful wedding & elopement photography in London, Dubai and beyond..." was the Showit menu-panel text, on every old page. It is not on the live site. |
| Gallery | "Browse Hadi Photography's gallery of breathtaking elopement and engagement moments in London and UK. Get inspired by timeless love stories beautifully captured." | 160 | **Live meta description.** Retired words: breathtaking, timeless, love stories, captured. |
| Portrait | "Offering portrait photoshoots and street fashion photography in London" | 70 | **Live body text.** "From edgy urban settings to sophisticated fashion photography on location..." is still on the page. The description is too thin for Google to prefer. |
| London Elopement Packages | "Elopement packages in London for couples who want the city to be part of the day, not just the location. From £1,400. Over 550 five-star reviews." | 145 | **Live meta description.** No retired words. The sitelink title "London Elopement Packages" is the H1; the title tag is "London Elopement Wedding Packages \| Hadi Photography" (52). |
| London Engagement | "Relaxed engagement and couples photography across London. No awkward posing, no stiff smiles. Over 550 five-star reviews. Sessions from £680." | 141 | **Old site.** "Artful, cinematic wedding and elopement photography in London and beyond..." was the old Showit footer text, now replaced. |

The About and Engagement snippets will update when Google recrawls those pages; nothing to do but wait (or have Hadi request indexing on /about). Rewrite now vs later:
- **Gallery and About descriptions: rewrite now.** They show on the brand search, which is the warmest traffic the site gets. They are the only two live descriptions still carrying retired words. Small job: two descriptions, Copywriter under the protocol. Stakes are small: 9 UK impressions each in 28 days.
- **Portrait: when the portrait page is next touched.** Note for the brief: a description of real length, or Google keeps showing the "edgy urban" body line.
- **Engagement: with the engagement rebuild (next in the queue).** Its description is already clean; the page body still carries "cinematic" (2), "Cinematic" (1), "intentional" (1).
- **Pricing: leave.**

**F2. Pricing page title: does "packages" earn its place?** UK, 16 months (12 Aug 2025 to 4 Dec 2026, crossing Google's 2025 to 2026 mis-logging break, so impressions are indicative only). Every row is low sample:
- "packages" wording: about 53 impressions across 9 queries ("elopement wedding packages london" 15, "elopement packages london" 13, "elopement packages" 9, "photography elopement packages" 5, others 1 to 4).
- "pricing / cost / prices" wording: about 64 impressions across 5 queries ("elopement photography pricing" 47, "how much does elopement photography cost" 10, others 2 to 3).
- "collections": 0 impressions.
- Last 90 days: "elopement photography pricing" 11, "elopement wedding packages london" 2.

Verdict: the data does not separate "packages" from "pricing", and it rules out "collections" as a title word. Keep "packages" in the title. If the page is rebuilt, the brief can test carrying both ("packages and pricing"). Clicks are 0 on all of them, and no position is readable, so gate 1 says no title change for CTR now.

**F3. Other differences from what we shipped:**
- The elopement page's business schema `image` is the logo, the image type Google says not to prefer. It is fixed by action J1.
- The menu panel's photo (...mijdwd, the same shot as the elopement hero) carries alt text "...London engagement photographer..." on every page.
- Google's 5 Dec anomaly (branded-query reclassification) affects only Search Console's own branded filter. Added to the tool's list; our regex filters are unaffected.

---

## Actions

**Hadi**
- H1. Pick four or five photos for the elopement page from the table in section 2, in order.
- H2. Optional: decide whether the footer label "Hadi photography" becomes "Hadi Photography".
- H3. Optional, two minutes: Request indexing on /about in Search Console so the old menu text leaves the About sitelink.
- H4. In about two weeks, search "london wedding photographer" and check whether the homepage title link is our title tag there.

**Jodie**
- J1. After H1: set primaryImageOfPage, WebPage image list, og:image and twitter:image on `rebuild/elopement-photography-london.html`, generalising `preferred_image.py` to take a page and a list. Then deploy, run IndexNow, and run `schema_fix.py` and the image script in that order. Recommendation format:
  - RECOMMENDATION: Declare Hadi's chosen photos as the elopement page's preferred images.
  - EVIDENCE: Google picked four photos by its own choice (screenshot 1); the page has no primaryImageOfPage and its schema image is the logo; Google Images doc [G].
  - EXPECTED EFFECT: conservative, no change in the strip; expected, the first pick appears in the strip within a few weeks of recrawl; aggressive, the strip shows his picks in order. Not a ranking effect.
  - EFFORT: 30 minutes, Jodie, after Hadi's picks.
  - CONFIDENCE: medium. Google doc says these are signals, not settings.
  - RISK AND REVERSIBILITY: two-way door; schema-only change.
  - MEASURE: Hadi's phone screenshots of the same query.
  - JUDGE ON: 5 Jan 2027.
- J2. If Hadi says yes to H2: change the footer label sitewide. It is a brand label, not new copy.
- J3. Weekly watch (already scheduled): `cannibal` on the two elopement primaries, now with `--fresh` for the latest week. First readable post-ship week: 7 to 13 Dec, around 16 Dec.

**Copywriter (through the protocol)**
- C1. New meta descriptions for /gallery and /about: retired words out, page-specific, from the canonical files.
- C2. Portrait description: into the portrait page's eventual brief, not now.

**None**
- Elopement snippet, homepage title tag, pricing page title, engagement description (handled in its rebuild).

## Sources

- [G] Google, Control your snippets in search results: https://developers.google.com/search/docs/appearance/snippet
- [G] Google, Influencing your title links in search results: https://developers.google.com/search/docs/appearance/title-link
- [G] Google, Search Central blog, Update to generating page titles (24 Aug 2021): https://developers.google.com/search/blog/2021/08/update-to-generating-page-titles
- [G] Google, Image SEO best practices: https://developers.google.com/search/docs/appearance/google-images
- [G] Google, Sitelinks: https://developers.google.com/search/docs/appearance/sitelinks
- [G] Search Console data anomalies (checked 8 Dec 2026): https://support.google.com/webmasters/answer/6211453
- [S] Ahrefs, meta description study (20,000 keywords, updated 9 Oct 2020): https://ahrefs.com/blog/meta-description-study/
- [S] Zyppy, 81,000 title rewrites study: https://zyppy.com/title-tags/beat-google-title-rewrites/
- Data: `tools/seo_data.py` (cannibal, pages, page-groups, queries; UK; windows as stated). Live HTML via curl, 8 Dec 2026. Old site: `projects/photography/27-11-26/site-capture/html/`.
