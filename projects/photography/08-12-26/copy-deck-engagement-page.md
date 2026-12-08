# Copy deck: Engagement page (`/london-engagement-photographer`)

Copywriter agent, Workflow A + A2 + B. Tuesday 8 Dec 2026, evening. Draft for Hadi's review on the rendered preview. Nothing in `27-11-26/rebuild/` or on the live site was changed; nothing deployed; nothing committed.

- Module: `projects/photography/08-12-26/copy-engagement.py` (170 elements by id, plus title and description).
- Apply script: `projects/photography/08-12-26/apply_engagement_preview.py` (swaps by element id, text only; keeps each element's leading bold wrapper and trailing line breaks; writes the head fields; re-points one link wrapper, see block 25).
- Preview: `projects/photography/08-12-26/preview/london-engagement-photographer.html`. Verified after apply: tag sequence, every class and every id identical to the rebuild file; 170 of 170 ids swapped; the only untouched text is the step numbers (01. to 06., 01 to 04) and the decorative "H" and "d" in the divider; BLOCKED markers 0; em dashes 0.
- Layout checks (fit_text, fit_blocks, fit_links at 1440 and 412): not run here, Jodie runs them. Every block below carries a fit note with old and new word and character counts.

**BLOCKED blocks: none.** Every fact on the page is in the brief's register (section 10) or Hadi's 8 Dec answers (9b, 9c). Items to confirm with Hadi are listed under FACTS NEEDED; none of them stops a block, because each line that depends on them is written without the unconfirmed detail (no names, no places, no prices).

## Gate status (playbook section 1)
| Gate | Status |
|---|---|
| 1 Green-lit prep doc | PASS. `09-12-26/prep-engagement-page.md` status line: "GREEN-LIGHT: GIVEN by Hadi, 8 Dec 2026, about 16:30 (9c)". Step 1 answers verbatim in 9b and 9c; facts register section 10. |
| 2 SEO brief | PASS. Same document, sections 2 to 7 (keyword table, link package L1 to L13, intent, London competitor read, meta, H1 test, outline mapped to element ids, FAQ table). |
| 3 Read receipt | Below. |
| 4 VoC file | Below. |
| 5 Trace table | Below (block-level keys in each block; line-level keys in the TRACE TABLE). |
| 6 Machine check | PASS (pasted in the self-check). |
| 7 Headings mapped | Every heading maps to a row of the brief's section 7 table (SEO FIELDS, heading map). None written outside it. |
| 7b H1 test | Below. |
| 8 Facts register | Below. |
| 9 Register | Below. |
| 10 Hadi overrides Maddie | Applied: no call before booking (Maddie's How It Works suggests scheduling a call; overridden, 21 Sept and Hadi's 8 Dec closing note); questionnaire first after booking (25 Aug); "collections" for the wedding offer, and the old pricing heading word retired; "documentary" used as the style word (Maddie bans it; Hadi locked it 5 Dec); price shown plainly. |

## READ RECEIPT
| File | Lines read | One line quoted |
|---|---|---|
| `.claude/agents/shared/copywriter.md` | all (L1-99) | "A missing fact blocks the block." |
| `.claude/skills/copy-playbook/SKILL.md` | all (L1-108) | "Every claim gets its proof next to it (a named quote, a number, a real example)." |
| `.claude/skills/copy-playbook/voice-refined-dreamer.md` | all (L1-75) | "I am a guide, but I am not a teacher explaining my method." |
| `.claude/skills/copy-playbook/banned-words.md` | all (L1-79) | "couples travelling in from abroad" (allowed audience words) |
| `references/copy-failure-audit.md` | A (L9-26), D (L57-69), and B, C, E, F | D, Hadi reaction 2: the abstract line about the photographs "means nothing to a couple" |
| `references/expert-copywriting-canon.md` | sections 1 to 3 (L7-157) | "the competitor test ('Cross-Out Test')... If the copy still fits, you've a problem" |
| Maddie, `Market - Home Page Copy _ Flow Template` | L55-230 (guidance, banned list, block flow to How It Works) | L150: "Make sure your main headline includes at least 1 clear reason why they should hire you over the other people in your area" |
| `projects/photography/09-12-26/prep-engagement-page.md` | all (L1-603) | 9c: "do not mention any price for the additional image. This has to be negotiated afterwards." |
| `projects/photography/08-12-26/search-snapshot-engagement-couples-8-dec.md` | all (L1-53), for structure and People also ask only | "People also ask: 'What is a good price for a couple's photoshoot?', 'How much does a photoshoot cost in London?'..." |
| `projects/photography/28-05-26/brand-foundation-draft.md` | L69-71 (locked Specialty, superseded note), L152-221 (Primary ICA), L343-366 (UVP), L367-399 (voice), L402 and L445 notes | L345: "Your love has a city." |
| `projects/photography/story-bank.md` | L160-200 (tenth anniversary), L265-321 (reviews), L325-372 (husband; thank-you booking), L560-603 (anticipation) | L182: "They felt like they were falling in love with each other again." |
| `.claude/agents/shared/presence-method-packages.md` | L185-200 | L191: "Pre-wedding, engagement or couples session (up to 90 minutes; 70 edited photographs chosen from 300 to 400 proofs...)" |
| Enquiry records: `12-08-26/email-kanaka-inquiry-reply.md`, `22-08-26/email-selina-inquiry-reply.md`, `04-09-26/email-michael-carly-inquiry-reply.md`, `21-09-26/email-arijit-raima-inquiry-reply.md`, `24-07-26/email-samantha-followup.md` | headers and bodies | Kanaka: "Greenwich is where we first met... so want to do the photo shoot there." |
| `27-11-26/rebuild/london-engagement-photographer.html` | every text element (`tools/els.py` plus an id-exact pass), link wrappers, section ids, CSS boxes for the values strip, hero, ticker and headings | `what-we-stand-for` rows pair by position: `_1`/`_3`, `_4`/`_2`, `_6`/`_5`, `_8`/`_7`, `_10`/`_9`, `_12`/`_11` |
| Couples guide `#what-to-wear` section; pre-wedding post H2s; locations post title (rebuild files) | sections named | Couples guide: "Think about the setting first, then the outfit." |
| `06-12-26/copy-deck-elopement-page.md`, `06-12-26/copy-elopement-v2.py`, `27-11-26/tools/copy_swap.py`, `06-12-26/ship_homepage.py` | format and apply method | (precedent; no line reused: the elopement page's "Choosing a photographer you have never met...", "What couples say / From over 550...", "It could be right if" were avoided on purpose) |

## REGISTER
Cold web visitor, usually on a phone, usually comparing several photographers' tabs (brief §4: Solution Aware). Most live abroad and are coming to London to mark a new chapter; Londoners book for the engagement itself (Hadi Q1). Refined Dreamer, first person "I", British spelling. Play: name the reader by situation, state the style and the price in the first screens, prove it with three kinds of proof (reviews, WSJ, specific numbers), show the first minutes as a scene, one action repeated (send your date). No call before booking; the call comes after, on Zoom, WhatsApp or the phone.

## VOC FILE (verbatim, tagged)
| Quote | Source | Tag |
|---|---|---|
| "We are awkward in front of the camera. This is our first time we are being pictured, or we are doing a professional photo shoot." | Hadi reporting couples, 9b Q3 | anxiety |
| "In particular, in London, they're worried about the weather as well." | Hadi, 9b Q3 | anxiety |
| "They know they want beautiful photos. They know they appreciate candid and fun photos. They don't like touristy images." | Hadi, 9b Q2 | desire; problem with current solutions |
| "They want the photos to serve as a keepsake of their life in London" | Hadi, 9b Q2 | motivation |
| "They want the photos for save-the-dates and wedding website. They want the photos just for the two of them." | Hadi, 9b Q1 | motivation |
| "a memory of them travelling to London, as the first place they visited after their engagement" | Hadi, 9b Q1 | motivation |
| "Most of my Londoners... book the engagement shoot for their engagement ceremony. For example, Nikah" | Hadi, 9b Q1 | situation |
| "Greenwich is where we first met... so want to do the photo shoot there." / "casual, relaxed, natural, easygoing" | Kanaka and Prashant, 12 Aug | motivation; desire |
| "the first time you met is still the best memory" (their form answer) | Arijit and Raima, 21 Sept | motivation |
| first light for streets without crowds (their request, paraphrased); "new to couples photography"; "candids plus polished portraits" | Michael and Carly, 4 Sept | anxiety; desire (and the crowd belief Hadi corrected) |
| "glamorous black and white for their wedding site" | Selina and Marli, 22 Aug | feature (website use) |
| "I felt as if we were simply being ourselves in front of his lens." | Review #8, story bank L278 | desire met |
| "Despite it being our first session, Hadi immediately put us at ease with his warm demeanor." | Review #10, L281 | anxiety met |
| "Hadi doesn't just stand behind the camera and hope for the best... made clothing suggestions, and provided posing instruction." | Review #16, L294 | feature (help) |
| "Hadi made the whole experience incredibly easy and fun." | Klaudia and Ivan, live page | desire met |
| "Being from the USA, it took faith and trust to hire a random person from another country." | Review #12, L285 | anxiety (trust at distance) |

## H1 TEST
keyword: **London engagement photographer** / reason to choose Hadi: **documentary** (the locked style word; decisions 5 Dec; brief §6).
H1: **Documentary London Engagement Photographer** (4 words, 42 characters). Same pattern as the two shipped pages. The title carries the keyword first and "Couples Photoshoots" (title A), so the H1 and title share the keyword and Google has no mismatch to rewrite from.

## SEO FIELDS
| Field | Option 1 (pick) | Option 2 |
|---|---|---|
| Title | `London Engagement Photographer, Couples Photoshoots \| Hadi` (58), Hadi's pick A (9c) | (B, not used) `London Engagement Photographer, Documentary in Style \| Hadi` (59) |
| Description | `London engagement photographer for couple photoshoots, documentary in style. From £680: up to 90 minutes, then 70 photographs chosen from 300 to 400 proofs.` (156) | `Engaged, or in London together? Documentary couple photoshoots from £680: up to 90 minutes, proofs in 2 to 3 days, and 70 you choose from 300 to 400.` (149) |

Why 1: keyword first, then the style word, then the three things a couple comparing tabs decides on (price, length, what they receive), with 70 always beside the choice from 300 to 400. The 550+ figure moved out of the description to make room for the choice line; it sits in the first screens of the page (jump list, block 13, block 14). Option 2 opens with the reader's situation and carries the 2 to 3 day proofs, but the keyword is not at the start. Both pass copy_check.

**First on-page text (stands in if Google rewrites the description)**, block 2: lead `capturing-..._3`: "From £680 for up to 90 minutes in one area of London. You choose 70 edited photographs from 300 to 400 proofs, which arrive within 2 to 3 days." Then `_4` opens: "I'm Hadi, a London engagement photographer. Most couples who book with me come from abroad to mark a new chapter."
Primary phrase in the first 100 words: yes (H1, then `_4` sentence 1).

**Heading map (A2): every heading, its brief row, and its phrase or "label only".**
| Element | Heading | Brief §7 row | Phrase / label |
|---|---|---|---|
| `text-for-header-don-t-delete_0` (H1) | Documentary London Engagement Photographer | 1 | london engagement photographer + documentary |
| `text-for-header-don-t-delete_2` (H2) | A couple photoshoot in London, for couples travelling in from abroad and Londoners getting engaged | 1 | couple photoshoot London |
| `capturing-..._1` (H2) | Engagement photoshoot in London, up to 90 minutes | 2 | engagement photoshoot London |
| `capturing-..._3` (H3) | From £680 for up to 90 minutes... | 2 | label only (lead sentence) |
| `capturing-..._6/_13/_18/_23/_28/_33` (H3) | Who books / Where we go / The session / What couples say / Booking / Guides and questions | 3 | label only |
| `who-is-this-shoot-for_2` (H2) | Who books a couples photographer in London | 4 | couples photographer London |
| `engaged-couples-..._0` (H2) | Engaged? Your pre-wedding photoshoot in London | 5 | pre-wedding photoshoot London |
| `couples-looking-for-wedding-invitation-photos_0` (H2) | Save-the-dates and websites | 6 | label only |
| `couples-celebrating-anniversary-milestone_2` (H2) | Anniversary photoshoots | 7 | anniversary photoshoot (weak) |
| `romantic-and-adventurous-..._0` (H2) | London photoshoot for couples travelling in from abroad | 8 | photoshoot for couples London (word order), allowed audience line |
| `london-top-photo-locations-..._1` (H2) | Where we go for your engagement photos in London | 9 | engagement photos London (weak) |
| `london-top-photo-locations-..._3` (H3, link card) | See the 25 best engagement photo locations in London | 9 | label only (names the destination) |
| `you-re-in-the-right-place_4/_5` (H2), `_6` to `_9` (H3) | A London session for the two of you / Perhaps you are: / four situations | 10 | label only |
| `engagement-experience-reviews_1` (H3) | "Simply being ourselves in front of his lens." | 11 | label only (review) |
| `capturing-your-timeless-love-in-london_0` (H2) | Send your date and the area you would like | 12 | label only |
| `our-strengths-and-specialties_1` (H2), `_2` to `_6` (H3) | Before you choose / five facts | 13 | label only |
| `couple-photoshoot-reviews_2` (H2), review quotes (H3) | Over 550 five-star reviews / three quotes | 14 | label only |
| `our-approach-sticky_0` (H2) | The first minutes | 16 | label only |
| `our-approach-sticky_2` (H3) | A candid couple photoshoot starts like this | 16 | candid couple photoshoot (weak) |
| `our-approach-text_3/_7/_11/_15` (H3) | Before the day: your plan / On the day: the first minutes / The places, by season and hour / After: proofs, then your gallery | 17 | label only |
| `image-divider_4` (H2) | London engagement photography, step by step | 18 | London engagement photography |
| `image-divider_5` (H2) | How to book, and what happens after | 18 | label only |
| `the-process-0N_2` (H3) | Tell me your date and area / Hold your date / Your questionnaire, then my plan / Your session in London | 19 | label only |
| `what-make-our-work-different_0` (H2) | Why book a professional couple photoshoot in London with me | 21 | professional couple photoshoot London (weak) |
| `what-make-our-work-different_2..12` (H3) | six labels | 21 | label only |
| `how-much-does-..._3` (H2) | How much does an engagement photoshoot in London cost? | 22 | cost phrase, question form (engagement photoshoot London + cost) |
| `service-4_0` (H2), `_12` to `_15` (H3) | What your session includes / list | 23 | label only |
| `how-many-hours-do-we-need_3` (H2) | How long is an engagement shoot? | 24 | how long is an engagement shoot (weak) |
| `how-we-can-help_2` (H2), `_3/_6/_9` (H3) | Three guides, if you're not ready to book / Engagement photo locations / What to wear / Why do a pre-wedding shoot | 26 | label only (each names its destination) |
| `faq-1_0/_1` (H3), 11 question slots | Questions before you book / Cost, timing, weather and photographs. / FAQ 1 to 11 | 27 | header label only; questions per the brief's FAQ table |
| `simple-cta_0` (H2) | Send me your date and the area | 28 | label only |

**Secondary phrases, placed:** couple photoshoot London (hero H2; block 21 H2 "professional couple photoshoot"); couples photographer London (block 4 H2); pre-wedding photoshoot London (block 5 H2; FAQ 6 and 10 as "pre-wedding shoot"); engagement photoshoot London (block 2 H2; block 22 H2); London engagement photography (block 18 H2); engagement photos London (block 9 H2); the block 8 H2 phrase (photoshoot, couples, London); couples photoshoot London (FAQ 3 and 5); candid couple photoshoot (block 16); anniversary photoshoot (block 7). Price: description; block 2 lead; block 22; block 23 (`_12`, `_20`); FAQ 5.

**Internal links (the brief's package, this page's part):**
| # | Where | Anchor | Target |
|---|---|---|---|
| L9 locations | block 9 link card (wrapper unchanged); block 26 card 1 | "See the 25 best engagement photo locations in London"; "the best engagement photo locations in London" | `/blog/best-engagement-photo-locations-london/` |
| L9 couples guide | block 26 card 2; FAQ 3 | "what to wear to a couples photoshoot" | `.../london-couples-photography-everything-you-need-to-know-before-booking-a-shoot-2026-guide/#what-to-wear` |
| L9 pre-wedding post | block 5; block 26 card 3 | "why every couple should do a pre-wedding photoshoot" (the post's title, not the commercial phrase) | `/blog/pre-wedding-photoshoot-london/` |
| L9 wedding | FAQ 10 | "London wedding photographer" | `/` |
| L8 proposal (the one link) | FAQ 11 | "surprise proposal photographer" | `/surprise-proposal-photographer-london` |
| L9 removed | block 25 `brand-bio_3` | "Elopement Photoshoot Packages / Prices" link to `/london-elopement-packages` | removed from the copy; wrapper re-pointed to `#faq-1` in the preview (see block 25) |
| removed | block 2 `_4` and block 6 `_1` inline links to the pre-wedding post (anchors "pre-wedding shoot", "pre wedding photoshoot"); block 8 H2 link to the couples guide (old anchor, the block 8 H2 phrase) | they pointed commercial phrases at blog posts |
| contact | every button (wrappers unchanged) | Send a date / Ask about your date / Send your date / See the gallery (to /gallery) | `/contact` |
No anchor carries a retired word. "Proposal" appears on the page only in FAQ 11, the one link out (L8, L13).

Not in this deck (Jodie or another round): L1 homepage re-point, L3 couples guide link, L4 pre-wedding post link, L5 Yana and Roger retitle, L6 Anne post, L7 tags. The Copywriter owns the new sentences in L3, L4, L5 and L6; they belong to the link-package round with the engagement ship, not to this page's deck.

## REVISION 1 (8 Dec, after Jodie's layout checks)
Nine short elements did not fit their fixed boxes at 1440 or 412 (fit_text, fit_blocks, screenshots). Each got a shorter line inside the character limit Jodie measured from the old text; meaning, voice and label status unchanged; no new facts.

| Element | Was | Now (characters / limit) | Note |
|---|---|---|---|
| `text-for-header-don-t-delete_1` | Engagements, couples, pre-wedding | Engagements, couples (20 / 21) | pre-wedding is carried by the block 5 H2 and FAQ 6 |
| `you-re-in-the-right-place_7` | Needing photographs for save-the-dates or a wedding website | Planning your wedding website (29 / 34, Revision 2) | Revision 1 line was 44 and broke after "save-the-" at 412; block 6 keeps save-the-dates in full; Hadi Q1 |
| `our-strengths-and-specialties_5` | In The Wall Street Journal | Wall Street Journal (19 / 19) | the full "Featured in The Wall Street Journal" stays in block 21 |
| `what-we-stand-for_2` (row PLACES) | Two to four nearby | 2 to 4 nearby (13 / 14) | numerals per the voice file |
| `what-we-stand-for_11` (row CALL) | Zoom, WhatsApp or phone | If you'd like (13 / 14) | the channels stay in blocks 17, 21 and 23 |
| `what-we-stand-for_7` (row OUTFITS; the note named `_5`, the text identifies `_7`) | Your style and outfit guide | A style guide (13 / 14) | canonical L193 |
| `what-we-stand-for_3` (row PLANNING) | Questionnaire first | Questionnaire (13 / 14) | the order is stated in blocks 17 and 19 |
| `capturing-your-timeless-love-in-london_2` (button) | Check your date | Send a date (11 / 11) | plain action |
| `simple-cta_2` (button) | See more photographs | See the gallery (15 / 18) | links to /gallery |
| `simple-cta_4` (button) | Check your date | Send a date (11 / 12) | plain action |
| `faq-1_1` | Cost, timing, weather and what you receive. | Cost, timing, weather and photographs. (38 / 39) | label only |
| `our-approach-sticky_3` (optional trim) | ...even me when I'm the one being photographed... | ...even me when I'm photographed... (three words fewer) | scene kept |

## BLOCKS
Each table row is one swapped element in the module's order. Old and new counts are words/characters. Block numbers follow the brief's section 7. Paragraph targets are the brief's ("Length the box holds"); where the brief asked for a shorter paragraph (blocks 17, 22, 24, FAQ), new text is shorter than the old and a gap below the box at 1440 is possible: Jodie's fit_text SLACK rows decide whether a `top` correction is needed.

### Block 1: Hero (Maddie: above-the-fold, keyword + reason + CTA)

**Headings:** H1 CARRIES london engagement photographer + documentary. _1 LABEL. _2 H2 CARRIES couple photoshoot London.

**Trace:** H1: brief §6 H1 test; decisions 5 Dec. _1: brief §7 row 1 LABEL; Hadi Q1 and Q9 (one page for engagement, couples, pre-wedding). _2: brief §2 couples row; banned-words.md allowed list (couples travelling in from abroad); Hadi Q1 (most from abroad; Londoners book for the engagement ceremony).

**Fit note:** H1 42 characters against 30 in a box that held 3 words: expect one extra line on phone; Jodie runs fit_text at 412 (elopement needed a #hero-fit override for the same shape). _1 20 vs 21 characters, one line (revised after Jodie's fit check: the first line wrapped onto the H2). _2 15 words vs 16 old.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `text-for-header-don-t-delete_0` | h1 | 3/30 | Documentary London Engagement Photographer | 4/42 |
| `text-for-header-don-t-delete_1` | p | 4/21 | Engagements, couples | 2/20 |
| `text-for-header-don-t-delete_2` | h2 | 16/123 | A couple photoshoot in London, for couples travelling in from abroad and Londoners getting engaged | 15/98 |

### Block 2: Opening: who books, the style shown, price in the first screen

**Headings:** _1 CARRIES engagement photoshoot London. _3 LABEL (lead sentence).

**Trace:** _3: facts register (£680, up to 90 min, one area, 70 from 300 to 400, proofs 2 to 3 days). _4: Hadi Q1 (abroad, new chapter; Londoners for the engagement, Nikah); Hadi Q2 ("they don't have a clear picture... beautiful photos... candid and fun... don't like touristy images"); ledger 2026-12-06 (documentary = not staged, help throughout, look good); facts register (twenty years, ten years); voice file Do (name real things).

**Fit note:** _3 is a sentence in a heading tag: 29 words vs 34, 143 vs 243 characters, so the box will have room (slack, acceptable: the paragraph below starts lower only if the box grows, it does not). _4 117 words vs 166: the old paragraph was the longest box on the page; check the gap below it at 1440.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `capturing-your-timeless-love-in-london-s-secret-corners_1` | h2 | 10/81 | Engagement photoshoot in London, up to 90 minutes | 8/49 |
| `capturing-your-timeless-love-in-london-s-secret-corners_3` | h3 | 34/243 | From £680 for up to 90 minutes in one area of London. You choose 70 edited photographs from 300 to 400 proofs, which arrive within 2 to 3 days. | 29/143 |
| `capturing-your-timeless-love-in-london-s-secret-corners_4` | p | 166/994 | I'm Hadi, a London engagement photographer. Most couples who book with me come from abroad to mark a new chapter. Couples who live here usually book for the engagement itself, a Nikah for example. Most don't arrive with a clear picture. They know they want beautiful photographs, candid and fun, with London in them and none of the tourist shots. That is what I photograph, in a documentary style: nothing is staged, and you are never left to work it out on your own. I'm with you the whole time, helping you and making sure you look good. Twenty years as a photojournalist and ten years photographing London mean I know where to take you, and when. | 117/649 |
| `capturing-your-timeless-love-in-london-s-secret-corners_13` | h3 | 7/44 | Where we go | 3/11 |
| `capturing-your-timeless-love-in-london-s-secret-corners_14` | p | 9/58 | Six places I use, and when they fill up. | 9/40 |
| `capturing-your-timeless-love-in-london-s-secret-corners_18` | h3 | 2/12 | The session | 2/11 |
| `capturing-your-timeless-love-in-london-s-secret-corners_19` | p | 10/67 | From the first minutes to your final gallery. | 8/45 |
| `capturing-your-timeless-love-in-london-s-secret-corners_33` | h3 | 5/29 | Guides and questions | 3/20 |
| `capturing-your-timeless-love-in-london-s-secret-corners_34` | p | 10/56 | Cost, timing, what to wear, and the weather. | 8/44 |

### Block 3: Jump list (six items)

**Headings:** LABEL (all six).

**Trace:** Labels match each jump target in the HTML: 01 #who-is-this-shoot-for, 02 #london-top-photo-locations..., 03 #our-mission (lands before the reviews and the session steps), 04 #couple-photoshoot-reviews, 05 #the-process-01, 06 #how-we-can-help (guides, then FAQ).

**Fit note:** Numbers 01. to 06. untouched. Labels 1 to 3 words (old 2 to 7); lines 7 to 9 words (old 9 to 10).

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `capturing-your-timeless-love-in-london-s-secret-corners_6` | h3 | 4/16 | Who books | 2/9 |
| `capturing-your-timeless-love-in-london-s-secret-corners_7` | p | 10/56 | Engaged, about to marry, visiting, or living here. | 8/50 |
| `capturing-your-timeless-love-in-london-s-secret-corners_23` | h3 | 2/11 | What couples say | 3/16 |
| `capturing-your-timeless-love-in-london-s-secret-corners_24` | p | 9/59 | Three couples, from over 550 five-star reviews. | 7/47 |
| `capturing-your-timeless-love-in-london-s-secret-corners_28` | h3 | 2/11 | Booking | 1/7 |
| `capturing-your-timeless-love-in-london-s-secret-corners_29` | p | 10/56 | How to hold your date, and what follows. | 8/40 |

### Block 4: Who books

**Headings:** _2 CARRIES couples photographer London.

**Trace:** Hadi Q1 verbatim reasons (save-the-dates and wedding website; just for the two of them; first place visited after the engagement; keepsake of a year or two lived here; Londoners for the engagement ceremony).

**Fit note:** 78 vs 74 words.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `who-is-this-shoot-for_2` | h2 | 10/56 | Who books a couples photographer in London | 7/42 |
| `who-is-this-shoot-for_3` | p | 74/492 | Most of the couples I photograph come from abroad. Some want photographs for their save-the-dates and wedding website. Some want them just for the two of them. For some, London is the first place they visit after the engagement, and the photographs are the record of that trip. Others have lived here for a year or two and want a keepsake of their life in London before they go home. Londoners usually book for the engagement ceremony itself. | 78/442 |

### Block 5: Engaged couples, pre-wedding (same session), link to the pre-wedding post

**Headings:** _0 CARRIES pre-wedding photoshoot London.

**Trace:** Hadi Q1 ("couples' engagement shoots are literally the same thing"); Hadi Q9 (one page); Hadi Q3 ("This is our first time... doing a professional photo shoot"); L9 anchor (the post's title, not the commercial phrase).

**Fit note:** H2 6 words vs 10. p 73 vs 91 words. Inline link: anchor "why every couple should do a pre-wedding photoshoot" to /blog/pre-wedding-photoshoot-london/.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `engaged-couples-looking-for-an-engagement-shoot_0` | h2 | 10/69 | Engaged? Your pre-wedding photoshoot in London | 6/46 |
| `engaged-couples-looking-for-an-engagement-shoot_1` | p | 91/519 | An engagement shoot and a pre-wedding shoot are the same session. Couples simply call it different things. Some book it to mark the engagement, some before the wedding. For many it is their first time in front of a professional camera together. The time, the places and what you receive are the same either way. If you are weighing it up, I wrote about [why every couple should do a pre-wedding photoshoot](/blog/pre-wedding-photoshoot-london/). | 73/406 |

### Block 6: Save-the-dates and wedding websites

**Headings:** _0 LABEL.

**Trace:** Hadi Q1 ("They want the photos for save-the-dates and wedding website"; Selina's website, not named); decisions 25 Aug (questionnaire first); facts register (300 to 400 proofs).

**Fit note:** H2 27 characters vs 29. p 62 vs 83 words. The old inline link to the pre-wedding post (anchor "pre wedding photoshoot") is removed with the old text (L9).

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `couples-looking-for-wedding-invitation-photos_0` | h2 | 3/29 | Save-the-dates and websites | 3/27 |
| `couples-looking-for-wedding-invitation-photos_1` | p | 83/517 | Many couples book for a practical reason: the photographs are for their save-the-dates or their wedding website. If that is yours, say so in your questionnaire, with the look you have in mind. I plan the places and what to wear around it. With 300 to 400 proofs to choose from, there is room to find the ones that suit each use. | 62/328 |

### Block 7: Anniversaries

**Headings:** _2 CARRIES (weak) anniversary photoshoot.

**Trace:** story bank L168-190 (tenth anniversary; lawyer and doctor; under fifteen minutes a day together; "tearing up"; "drifting apart"; "They felt like they were falling in love with each other again."). Unnamed: no initials, no place.

**Fit note:** p 55 vs 73 words. Permission: story bank marks the entry "initials only (check with Hadi)"; it is written with no initials at all. Listed in facts needed (confirm, not blocking).

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `couples-celebrating-anniversary-milestone_2` | h2 | 3/29 | Anniversary photoshoots | 2/23 |
| `couples-celebrating-anniversary-milestone_3` | p | 73/468 | A lawyer and a doctor booked a session for their tenth anniversary. Their days were so full that they often had less than fifteen minutes together. Near the end of the session she started to tear up. They had been drifting apart, she said, and this felt like falling in love with each other again. | 55/297 |

### Block 8: Couples travelling in

**Headings:** _0 CARRIES the phrase (photoshoot, couples, London) with the allowed audience line.

**Trace:** Hadi Q5 (one area, Westminster or Tower Bridge, 2 to 4 nearby places); Hadi Q1 ("the first place they visited after their engagement"); banned-words.md allowed list.

**Fit note:** H2 55 vs 42 characters (+31%) in a 561x143 desktop box, 264x90 phone: may add a line; fallback without London "Photoshoots for couples travelling in from abroad" (48) needs the SEO Expert's say, as it drops the city from the phrase. The old H2 link to the couples guide is removed (it pointed the commercial couples phrase at the guide; L9). p 59 vs 82 words.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `romantic-and-adventurous-couples-visiting-london_0` | h2 | 6/42 | London photoshoot for couples travelling in from abroad | 8/55 |
| `romantic-and-adventurous-couples-visiting-london_1` | p | 82/509 | If you are here for a few days, you don't need to know the city. You choose one area, such as Westminster or Tower Bridge, and I plan a route of two to four places close together. London is often the first place couples travel to together after the engagement, and the photographs are the record of that trip. | 59/309 |

### Block 9: Places and when they fill up; link to the locations post

**Headings:** _1 CARRIES (weak) engagement photos London. _3 LABEL (link card, destination's phrase).

**Trace:** Hadi Q4 and 9c only: the six places (St Dunstan in the East and Hill Gardens and Pergola confirmed 9c); busiest: Tower Bridge, the Westminster Bridge area, St James's Park; the archway opposite Big Ben, queue through the day, time agreed in advance "to prevent disappointment on the day".

**Fit note:** p 73 vs 66 words. _3 52 vs 104 characters in a link-card heading: shorter, no overflow risk. Wrapper link to /blog/best-engagement-photo-locations-london/ unchanged.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `london-top-photo-locations-secret-corners-and-hidden-gems_1` | h2 | 11/72 | Where we go for your engagement photos in London | 9/48 |
| `london-top-photo-locations-secret-corners-and-hidden-gems_2` | p | 66/392 | The places I take couples most are Tower Bridge, Westminster, St Dunstan in the East, Kew Gardens, Richmond Park, and Hill Gardens and Pergola. The busiest are Tower Bridge, the streets around Westminster Bridge and St James's Park. At the archway opposite Big Ben, next to Westminster Bridge, people queue for a picture all day. If that spot matters to you, we agree the time in advance, so nothing disappoints on the day. | 73/423 |
| `london-top-photo-locations-secret-corners-and-hidden-gems_3` | h3 | 17/104 | See the 25 best engagement photo locations in London | 9/52 |

### Block 10: Perhaps you are (four situations)

**Headings:** LABEL (all).

**Trace:** Hadi Q1, each line: marking the engagement; save-the-dates or wedding website; going home after a year or two; Londoners booking for the engagement ceremony, Nikah.

**Fit note:** _7 "Planning your wedding website", 29 characters (Revision 2: limit 34 and no long hyphenated compound at 412; the earlier versions ran to three lines into item 4). _9 13 vs 17 words. _4 is the large marquee line.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `you-re-in-the-right-place_4` | h2 | 8/41 | A London session for the two of you | 8/35 |
| `you-re-in-the-right-place_5` | h2 | 4/22 | Perhaps you are: | 3/16 |
| `you-re-in-the-right-place_6` | h3 | 9/59 | Coming to London to mark your engagement | 7/40 |
| `you-re-in-the-right-place_7` | h3 | 5/40 | Planning your wedding website | 4/29 |
| `you-re-in-the-right-place_8` | h3 | 6/35 | Going home after a year or two in London | 9/40 |
| `you-re-in-the-right-place_9` | h3 | 17/112 | Living in London, and booking for your engagement ceremony, a Nikah for example | 13/79 |
| `you-re-in-the-right-place_10` | p | 6/28 | Then send me your date. | 5/23 |

### Block 11: First proof (review #8)

**Headings:** LABEL (review).

**Trace:** story bank L278 (#8, verbatim excerpt; the opening clause, which uses two retired words, is cut with an ellipsis, so the quote stays exact); L274 permission public (Google Reviews).

**Fit note:** _2 45 vs 37 words (+22%; 224 vs 237 characters, so the box should hold); _1 pull quote 46 vs 49 characters. Attribution has no name (none on file): facts needed.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `engagement-experience-reviews_0` | p | 9/46 | From a couple who weren't sure about the camera | 9/47 |
| `engagement-experience-reviews_1` | h3 | 8/49 | “Simply being ourselves in front of his lens.” | 8/46 |
| `engagement-experience-reviews_2` | p | 37/237 | “...as soon as we met Hadi, he was not only friendly and welcoming, but he spent some time talking to us and getting to know us, and from that point forward, I felt as if we were simply being ourselves in front of his lens.” | 45/224 |
| `engagement-experience-reviews_3` | p | 4/19 | A couple, Google review | 4/23 |

### Block 12: Mid-page action

**Headings:** LABEL.

**Trace:** decisions 21 Sept (no call; the next step is the date); facts register (30% deposit holds the date, said in block 19).

**Fit note:** _1 12 vs 13 words.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `capturing-your-timeless-love-in-london_0` | h2 | 10/61 | Send your date and the area you would like | 9/42 |
| `capturing-your-timeless-love-in-london_1` | p | 13/93 | If the date is open, I'll tell you how to hold it. | 12/50 |
| `capturing-your-timeless-love-in-london_2` | p | 2/11 | Send a date | 3/11 |

### Block 13: Five facts

**Headings:** LABEL (all).

**Trace:** facts register: twenty years photojournalist; ten years London; over 550 five-star reviews; featured in The Wall Street Journal (nothing more, Hadi Q10); proofs in 2 to 3 days. Intro: Hadi Q1 (most from abroad); decisions 21 Sept (no meeting before booking).

**Fit note:** Labels 19 to 25 characters; _5 "Wall Street Journal" (19, limit 19 at 412, revised after Jodie's fit check; the page states WSJ in full in block 21). _0 24 vs 34 words; old had two bold words, new has none (voice file: no bold in body).

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `our-strengths-and-specialties_0` | p | 34/253 | Most couples book me from abroad, without meeting first. So here, in five lines, is who will be photographing you, and what you receive. | 24/136 |
| `our-strengths-and-specialties_1` | h2 | 4/29 | Before you choose | 3/17 |
| `our-strengths-and-specialties_2` | h3 | 2/15 | Photojournalist, 20 years | 3/25 |
| `our-strengths-and-specialties_3` | h3 | 3/21 | Ten years in London | 4/19 |
| `our-strengths-and-specialties_4` | h3 | 3/23 | 550+ five-star reviews | 3/22 |
| `our-strengths-and-specialties_5` | h3 | 2/19 | Wall Street Journal | 3/19 |
| `our-strengths-and-specialties_6` | h3 | 1/13 | Proofs in 2 to 3 days | 6/21 |

### Block 14: Three reviews

**Headings:** _2 LABEL (names the 550+ figure).

**Trace:** Klaudia & Ivan (on the live page, verbatim excerpt, cut at the ellipsis before the exclamation mark); #10 story bank L281; #16 L294. Carolos & Athena and Tannaz & Chris removed (wedding days; brief §7 block 14).

**Fit note:** #10 is 16 words in a box that held 31: visible gap likely; the story bank has only that sentence. #16 29 vs 28. Klaudia 20 vs 32.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `couple-photoshoot-reviews_2` | h2 | 5/28 | Over 550 five-star reviews | 4/26 |
| `couple-photoshoot-reviews_first-review_0` | h3 | 32/161 | “Hadi made the whole experience incredibly easy and fun. We were aiming for photos with an elegant and romantic vibe...” | 20/120 |
| `couple-photoshoot-reviews_first-review_2` | p | 6/32 | Klaudia &amp; Ivan | 3/14 |
| `couple-photoshoot-reviews_first-review-2_0` | h3 | 31/184 | “Despite it being our first session, Hadi immediately put us at ease with his warm demeanor.” | 16/93 |
| `couple-photoshoot-reviews_first-review-2_2` | p | 6/30 | A first session, Google review | 5/30 |
| `couple-photoshoot-reviews_first-review-1_0` | h3 | 28/162 | “Hadi doesn't just stand behind the camera and hope for the best. He took the time to get to know us personally, made clothing suggestions, and provided posing instruction.” | 29/173 |
| `couple-photoshoot-reviews_first-review-1_2` | p | 6/30 | A married couple, Google review | 5/31 |

### Block 15: After you book (six label rows)

**Headings:** LABEL (all).

**Trace:** Hadi Q5 (questionnaire after booking; 2 to 4 nearby places; recommendations on what to wear; Zoom, WhatsApp or phone call, 9c); Hadi Q4 (by season and hour); decisions 25 Aug (48-hour check); canonical L193 (style and outfit guide). Permits left out (9c).

**Fit note:** Pairs confirmed from the CSS (same row): _1/_3, _4/_2, _6/_5, _8/_7, _10/_9, _12/_11. Big labels kept within the old character count of their own box (Planning 8 vs 12 for the old first label; Places 6 vs Empathy 7; Timing 6 vs 11; Outfits 7 vs 9; Weather 7 vs 15; Call 4 vs 11). _3 is hidden on phone in the original CSS. Revised after Jodie's fit check (limit 14 at 1440): _3 "Questionnaire" (13), _2 "2 to 4 nearby" (13), _7 "A style guide" (13), _11 "If you'd like" (13; the channels Zoom, WhatsApp or phone stay in blocks 17, 21 and 23).

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `what-we-stand-for_0` | p | 4/17 | After you book | 3/14 |
| `what-we-stand-for_1` | p | 1/12 | Planning | 1/8 |
| `what-we-stand-for_3` | p | 3/12 | Questionnaire | 1/13 |
| `what-we-stand-for_4` | p | 1/7 | Places | 1/6 |
| `what-we-stand-for_2` | p | 4/18 | 2 to 4 nearby | 4/13 |
| `what-we-stand-for_6` | p | 1/11 | Timing | 1/6 |
| `what-we-stand-for_5` | p | 3/27 | By season and hour | 4/18 |
| `what-we-stand-for_8` | p | 1/9 | Outfits | 1/7 |
| `what-we-stand-for_7` | p | 4/31 | A style guide | 3/13 |
| `what-we-stand-for_10` | p | 3/15 | Weather | 1/7 |
| `what-we-stand-for_9` | p | 2/20 | 48-hour check | 2/13 |
| `what-we-stand-for_12` | p | 1/11 | Call | 1/4 |
| `what-we-stand-for_11` | p | 4/19 | If you'd like | 3/13 |

### Block 16: The first minutes (the awkward worry as a situation)

**Headings:** _0 LABEL. _2 CARRIES (weak) candid couple photoshoot.

**Trace:** Hadi Q3 (a professional model feels it at the start; "Even I... when I'm having my photos taken"; "break the ice... start with some fun"); Hadi Q2 (candid and fun). No "prompt", no "pose" (ledger 12 June).

**Fit note:** _3 32 vs 33 words (trimmed by three after Jodie's 412 check). Sticky heading block: check _2 (43 characters vs 64) against _3 at phone width.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `our-approach-sticky_0` | h2 | 2/11 | The first minutes | 3/17 |
| `our-approach-sticky_2` | h3 | 10/64 | A candid couple photoshoot starts like this | 7/43 |
| `our-approach-sticky_3` | p | 33/175 | The first minutes feel strange for almost everyone, even professional models, and even me when I'm photographed. So we begin with something light and fun, and I'm beside you the whole way. | 32/188 |

### Block 17: The session in order (01 to 04)

**Headings:** LABEL (four step names).

**Trace:** 01: decisions 25 Aug; Hadi Q5 and closing note; 9c (Zoom, WhatsApp or phone); canonical L193. 02: story bank L325-349 (warning before the session, bad past experience, photographs shown halfway, "Can we add more hours"), unnamed; ledger 2026-12-06 (help named). 03: Hadi Q4 ("walk them through what would be the best places... depending on the time of the year and time of the day"; not flexible: discussed; one place no matter what: time agreed in advance "to prevent disappointment"); 9c (7 to 8:30 rush hour, 7am runs into it, summer very busy, winter different). 04: facts register (proofs 2 to 3 days, 300 to 400, 70, two weeks, atomic delivery 23 Aug, more can be bought, no price).

**Fit note:** 01 69 vs 87 words; 02 57 vs 64; 03 103 vs 150 (brief target ~100); 04 72 vs 139 (brief target ~80). Step numbers untouched.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `our-approach-text_3` | h3 | 6/44 | Before the day: your plan | 5/25 |
| `our-approach-text_4` | p | 87/501 | Once your date is held, I send a short questionnaire: what you hope for, what the photographs are for, and anything you need help with. From your answers I send my recommendations on what to wear, which area and which places, and the details. Your style and outfit guide comes with them. If you'd like to talk it through, we have a call on Zoom, WhatsApp or the phone. | 69/368 |
| `our-approach-text_7` | h3 | 10/60 | On the day: the first minutes | 6/29 |
| `our-approach-text_8` | p | 64/402 | One session began with a warning. She wrote beforehand that her partner didn't like having his photograph taken, after a bad experience with another photographer. Halfway through, I showed them some of the photographs, and he asked if we could add more hours. I'm with you the whole way, helping you and making sure you look good. | 57/330 |
| `our-approach-text_11` | h3 | 10/53 | The places, by season and hour | 6/30 |
| `our-approach-text_12` | p | 150/884 | Which places, and when, depends on your day. When we build your plan, I walk you through the best places for that date and time of year. Around Tower Bridge, the hours between 7 and 8:30 in the morning are rush hour, and even a 7am start runs into it. In summer it is very busy at that hour. Winter is different. If your time is fixed, we talk it through and choose the places that suit it. And if there is one place you want a photograph at whatever happens, we settle its time in advance, so nothing disappoints on the day. | 103/525 |
| `our-approach-text_15` | h3 | 6/36 | After: proofs, then your gallery | 5/32 |
| `our-approach-text_16` | p | 139/799 | Your proof gallery arrives within 2 to 3 days: 300 to 400 photographs to look through. You see every one of them before you choose, so the choice is yours, not mine. You choose the 70 you want edited. Your final gallery, edited and in high resolution, arrives within two weeks of your choice, all at once. If you love more than 70, you can purchase additional high-res images at an extra charge. [REVISION 2, 8 Dec evening, Hadi's words verbatim: "If you love more than 70, you can purchase additional high-res images at an extra charge." Replaces the Copywriter's line in step 04.] | 72/377 |

### Block 18: Divider

**Headings:** _4 CARRIES London engagement photography. _5 LABEL.

**Trace:** brief §7 row 18.

**Fit note:** _4 43 vs 42 characters; old had a line break after "Hadi", new is one phrase, so the wrap is the box's. The decorative "H" and "d" untouched.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `image-divider_4` | h2 | 5/42 | London engagement photography, step by step | 6/43 |
| `image-divider_5` | h2 | 13/62 | How to book, and what happens after | 7/35 |

### Block 19: How to book (four steps)

**Headings:** LABEL (four step names).

**Trace:** decisions 21 Sept (no call); Hadi Q5 (30% deposit; booking proposal per the old step 02, a live fact on the page); decisions 25 Aug (questionnaire, 48-hour check); Hadi closing note (weather: another date or a later time the same day).

**Fit note:** Paragraphs 30 to 46 words vs 34 to 62; step 01 34 vs 57 (gap possible).

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `the-process-01_2` | h3 | 6/29 | Tell me your date and area | 6/26 |
| `the-process-01_3` | p | 57/310 | Use the contact form. Tell me the date, the area you'd like, such as Westminster or Tower Bridge, roughly what time suits you, and what the photographs are for. Nothing else needs deciding yet. | 34/193 |
| `the-process-02_2` | h3 | 4/21 | Hold your date | 3/14 |
| `the-process-02_3` | p | 46/267 | If the date is open, I send you a booking proposal. A 30% deposit holds the date. Planning starts as soon as it is yours, and everything else, from the places to what to wear, comes after. | 37/188 |
| `the-process-03_2` | h3 | 8/43 | Your questionnaire, then my plan | 5/32 |
| `the-process-03_3` | p | 34/245 | Your answers tell me what you hope for. I come back with recommendations on what to wear, where to go and which places, and a call if you want one. | 30/147 |
| `the-process-04_2` | h3 | 6/30 | Your session in London | 4/22 |
| `the-process-04_3` | p | 62/333 | Two days before, I check the forecast and confirm the exact start time. If the weather isn't right for photographs, we move to another date or a later time the same day. Then we meet, and you have up to 90 minutes together in the city. | 46/235 |

### Block 20: One line

**Headings:** LABEL.

**Trace:** story bank L564-602 ("Most people notice the kiss, the hug, the laugh. I notice the half-second before that."); voice file "phrases that are ours".

**Fit note:** 15 vs 25 words.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `large-quote_0` | p | 25/133 | “Most people notice the kiss, the hug, the laugh. I notice the half-second before that.” | 15/88 |
| `large-quote_1` | p | 2/6 | Hadi | 1/4 |

### Block 21: What you can count on (six pairs)

**Headings:** _0 CARRIES (weak) professional couple photoshoot London. H3s LABEL.

**Trace:** Ledger 2026-12-06 (unposed + help); facts register (twenty years; WSJ; 550+; proofs; two weeks; planning after booking); Hadi Q4 (places fill up, time agreed in advance). "Expert advice on permits, marriage licences" removed (9c).

**Fit note:** _0 10 vs 11 words. Pairs 15 to 25 words vs 16 to 36.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `what-make-our-work-different_0` | h2 | 11/72 | Why book a professional couple photoshoot in London with me | 10/59 |
| `what-make-our-work-different_1` | p | 32/181 | Couples compare several photographers before they write. These are the things you can check, and hold me to. | 18/108 |
| `what-make-our-work-different_2` | h3 | 4/43 | Unposed, with help throughout | 4/29 |
| `what-make-our-work-different_3` | p | 18/96 | Twenty years as a photojournalist taught me to be ready before things happen. I help you the whole way through. | 20/111 |
| `what-make-our-work-different_4` | h3 | 3/28 | Places planned around crowds | 4/28 |
| `what-make-our-work-different_5` | p | 16/121 | I know which places fill up and when, so the time and the route are agreed before the day. | 19/90 |
| `what-make-our-work-different_6` | h3 | 3/31 | Proofs in 2 to 3 days | 6/21 |
| `what-make-our-work-different_7` | p | 22/139 | 300 to 400 photographs to choose from within 2 to 3 days, and you pick the 70 you want edited. Nothing is chosen for you. | 25/121 |
| `what-make-our-work-different_8` | h3 | 7/48 | Your gallery within two weeks | 5/29 |
| `what-make-our-work-different_9` | p | 29/179 | Your final gallery arrives within two weeks of your choice, all at once, edited and in high resolution. | 18/103 |
| `what-make-our-work-different_10` | h3 | 8/49 | Featured in The Wall Street Journal | 6/35 |
| `what-make-our-work-different_11` | p | 18/106 | Alongside over 550 five-star reviews across platforms. A few of them are on this page. | 15/86 |
| `what-make-our-work-different_12` | h3 | 5/35 | Planned after you book | 4/22 |
| `what-make-our-work-different_13` | p | 36/196 | Your date first. Then a questionnaire, my recommendations, and a call on Zoom, WhatsApp or the phone if you want one. | 21/117 |

### Block 22: Cost

**Headings:** _3 CARRIES the cost phrase in question form (engagement photoshoot London + cost).

**Trace:** facts register (from £680; up to 90 min; 2 to 4 places, one area; recommendations; proofs 2 to 3 days; 70 from 300 to 400; 30% deposit; more photographs and extra time: no price, agreed with the couple, 9c).

**Fit note:** 75 vs 109 words (brief target ~70).

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `how-much-does-an-engagement-shoot-cost-in-london_3` | h2 | 9/49 | How much does an engagement photoshoot in London cost? | 9/54 |
| `how-much-does-an-engagement-shoot-cost-in-london_4` | p | 109/668 | Sessions start at £680. For that you have up to 90 minutes of photography at two to four places in one area of London. You also have my recommendations on where to go and what to wear, and your proofs within 2 to 3 days. From 300 to 400 proofs you choose 70 edited photographs. A 30% deposit holds the date. More photographs, or extra time, can be arranged, and we agree those with you. | 75/386 |

### Block 23: What your session includes

**Headings:** _0 LABEL (the old retired word removed). _12 LABEL (no proposal wording, C3). _20 LABEL (fact).

**Trace:** Each line from the facts register; old claims (album design, retouching list, drone, sneak peek, printing rights, permit assistance) removed (§10 OUT; 9c).

**Fit note:** Inclusion lines 10 to 51 words vs 11 to 51. Bold lead-ins kept as in the original lines.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `service-4_0` | h2 | 4/37 | What your session includes | 4/26 |
| `service-4_12` | h3 | 12/96 | Your London engagement or couples session, from £680, includes: | 9/63 |
| `service-4_13` | h3 | 27/178 | - <b>Up to 90 minutes</b> of photography at two to four places in one area of London, such as Westminster or Tower Bridge. | 23/115 |
| `service-4_14` | h3 | 51/358 | - <b>Planning after you book:</b> a short questionnaire, then my recommendations on what to wear, where to go and which places. Your style and outfit guide, and a call on Zoom, WhatsApp or the phone if you'd like one. Two days before, I check the forecast and confirm the start time. | 51/276 |
| `service-4_15` | h3 | 24/188 | - <b>70 edited photographs</b>, chosen by you from 300 to 400 proofs, which arrive within 2 to 3 days of your session. | 23/112 |
| `service-4_16` | p | 11/70 | - <b>Your final gallery</b> within two weeks of your choice. | 10/53 |
| `service-4_18` | p | 5/35 | Ask about your date | 4/19 |
| `service-4_20` | h3 | 3/16 | From £680 | 2/9 |

### Block 24: How long

**Headings:** _3 CARRIES (weak) how long is an engagement shoot.

**Trace:** Hadi Q5 (up to 90 minutes; one area; Westminster and Tower Bridge too far apart for 90 minutes); 9c (extra time can be arranged, no price).

**Fit note:** 63 vs 130 words (brief target ~70). Expect a gap below at 1440; the old paragraph was 794 characters.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `how-many-hours-do-we-need_3` | h2 | 6/26 | How long is an engagement shoot? | 6/32 |
| `how-many-hours-do-we-need_4` | p | 130/794 | Up to 90 minutes. In that time we photograph at two to four places close together in one area, such as Westminster or Tower Bridge. That way the time goes on photographs rather than travel. The two areas are too far apart to share one session. If you would like longer, extra time can be arranged: mention it when you send your date. | 63/333 |

### Block 25: Bridge to booking

**Headings:** LABEL. _3 re-labelled and re-pointed.

**Trace:** UVP (brand foundation L345, locked; voice file reference paragraph); VoC (Kanaka "Greenwich is where we first met"; Arijit and Raima "the first time you met"); Hadi Q1.

**Fit note:** _0 40 vs 49 words. _3: the old "Elopement Photoshoot Packages / Prices" link (L9 removes it). In the preview, text "Questions before you book" and the wrapper href of brand-bio_3 and its line brand-bio_4 changed from /london-elopement-packages to #faq-1 (attribute only, no element removed). Jodie decides at ship: keep the jump, or delete the two wrappers.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `brand-bio_0` | p | 49/280 | Your love has a city. Perhaps it is where you met, where you lived for a year or two, or the first place you went together after the engagement. Send me your date, and I'll plan the photographs around it. | 40/204 |
| `brand-bio_1` | p | 2/14 | Send your date | 3/14 |
| `brand-bio_3` | p | 5/38 | Questions before you book | 4/25 |

### Block 26: Three guides

**Headings:** H2 LABEL. H3s LABEL (each names the destination).

**Trace:** L9 anchors: "the best engagement photo locations in London" (locations post), "what to wear to a couples photoshoot" (couples guide #what-to-wear; its section read 8 Dec: setting first, coordinate don't match, dress for the temperature), "why every couple should do a pre-wedding photoshoot" (pre-wedding post; its H2s read 8 Dec: what it is, how I run one, how to book).

**Fit note:** Lines 18 to 31 words vs 34 to 50: some slack. old first label removed (a retired price word).

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `how-we-can-help_2` | h2 | 10/47 | Three guides, if you're not ready to book | 8/41 |
| `how-we-can-help_3` | h3 | 4/29 | Engagement photo locations | 3/26 |
| `how-we-can-help_4` | p | 35/191 | Twenty-five places across London, from the landmarks to quieter corners: [the best engagement photo locations in London](/blog/best-engagement-photo-locations-london/). | 18/120 |
| `how-we-can-help_6` | h3 | 4/26 | What to wear | 3/12 |
| `how-we-can-help_7` | p | 34/238 | Setting first, then the outfit: colours that suit the place, coordinated rather than matching, and dressed for the weather. More in [what to wear to a couples photoshoot](/blog/london-couples-photography-everything-you-need-to-know-before-booking-a-shoot-2026-guide/#what-to-wear). | 29/170 |
| `how-we-can-help_9` | h3 | 7/34 | Why do a pre-wedding shoot | 5/26 |
| `how-we-can-help_10` | p | 50/274 | If the wedding is coming, this guide explains what a pre-wedding shoot is, how it runs and how to book one. Read [why every couple should do a pre-wedding photoshoot](/blog/pre-wedding-photoshoot-london/). | 31/166 |

### Block 27: FAQ (11 slots)

**Headings:** Header lines LABEL; questions as the brief's FAQ table.

**Trace:** per question in the trace table.

**Fit note:** Answers 34 to 67 words (brief 40 to 80; FAQ 10 at 34); old answers 65 to 153. FAQ 10 (`question-12_*`) is now 13 words vs 7 old in a question row; check wrap. Open and close versions of each question carry the same text.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `faq-1_0` | h3 | 3/26 | Questions before you book | 4/25 |
| `faq-1_1` | h3 | 6/39 | Cost, timing, weather and photographs. | 5/38 |
| `question-1_open-answer_1` | h3 | 12/60 | 01. What is the best time for an engagement photoshoot in London? | 12/65 |
| `question-1_close-answer_1` | p | 12/60 | 01. What is the best time for an engagement photoshoot in London? | 12/65 |
| `answer-1_0` | p | 153/928 | It depends on the place and the season, so we agree it in advance. The busiest places are Tower Bridge, the streets around Westminster Bridge and St James's Park. Around Tower Bridge, 7 to 8:30 in the morning is rush hour, and in summer even 7am is very busy. Winter is different. Tell me when you can come, and I'll suggest the places that suit that hour. | 67/356 |
| `question-2_open-answer_1` | h3 | 10/42 | 02. What if we feel awkward in front of the camera? | 11/51 |
| `question-2_close-answer_1` | p | 10/42 | 02. What if we feel awkward in front of the camera? | 11/51 |
| `answer-2_0` | p | 142/848 | Almost every couple tells me so, often because it is their first professional photoshoot. “We are awkward in front of the camera,” they say. A professional model feels the same at the start, and so do I when I'm the one being photographed. It is normal. I'm with you the whole time, helping you and making sure you look good. | 60/325 |
| `question-3_open-answer_1` | h3 | 11/59 | 03. What should we wear to a couples photoshoot? | 9/48 |
| `question-3_close-answer_1` | p | 11/59 | 03. What should we wear to a couples photoshoot? | 9/48 |
| `answer-3_0` | p | 65/404 | After you book, I send my recommendations on what to wear, with a style and outfit guide. They are planned around your places and the look you want. For a head start, my couples photography guide covers [what to wear to a couples photoshoot](/blog/london-couples-photography-everything-you-need-to-know-before-booking-a-shoot-2026-guide/#what-to-wear) in London. | 46/250 |
| `question-5_open-answer_1` | h3 | 9/44 | 04. What if it rains on the day? | 8/32 |
| `question-5_close-answer_1` | p | 9/44 | 04. What if it rains on the day? | 8/32 |
| `answer-5_0` | p | 114/706 | In London, most couples ask. I check the forecast 48 hours before and confirm the exact start time with you. If the weather isn't right for photographs, we move to another date or a later time the same day. | 39/206 |
| `question-6_open-answer_1` | h3 | 8/54 | 05. How much does a couples photoshoot in London cost? | 10/54 |
| `question-6_close-answer_1` | p | 8/54 | 05. How much does a couples photoshoot in London cost? | 10/54 |
| `answer-6_0` | p | 81/477 | From £680. That covers up to 90 minutes at two to four places in one area, and my recommendations on where to go and what to wear. Your proofs arrive within 2 to 3 days, and you choose 70 edited photographs from 300 to 400. More photographs and extra time can be added, and we agree those together. A 30% deposit holds your date. | 64/329 |
| `question-7_open-answer_1` | h3 | 8/53 | 06. Is an engagement shoot the same as a pre-wedding shoot? | 11/59 |
| `question-7_close-answer_1` | p | 8/53 | 06. Is an engagement shoot the same as a pre-wedding shoot? | 11/59 |
| `answer-7_0` | p | 78/459 | Yes. It is one session with different names. Some couples book it to mark the engagement, some before the wedding for their save-the-dates and website, and some just for the two of them. The price, the time and what you receive are the same. | 44/241 |
| `question-9_open-answer_1` | h3 | 8/39 | 07. How many photographs do we receive, and when? | 9/49 |
| `question-9_close-answer_1` | p | 8/39 | 07. How many photographs do we receive, and when? | 9/49 |
| `answer-9_0` | p | 107/640 | Your proof gallery arrives within 2 to 3 days of the session, with 300 to 400 photographs. You choose 70, and I edit them. Your final gallery arrives within two weeks of your choice, all at once, in high resolution. | 40/215 |
| `question-10_open-answer_1` | h3 | 14/74 | 08. Can we have more photographs? | 6/33 |
| `question-10_close-answer_1` | p | 14/74 | 08. Can we have more photographs? | 6/33 |
| `answer-10_0` | p | 109/668 | Yes. If you love more than 70 of your 300 to 400 proofs, you can add as many as you like from the same gallery. We agree the extra photographs together after your session, once you have seen them all. | 40/200 |
| `question-11_open-answer_1` | h3 | 7/39 | 09. We are visiting London. Can you plan the route? | 10/51 |
| `question-11_close-answer_1` | p | 7/39 | 09. We are visiting London. Can you plan the route? | 10/51 |
| `answer-11_0` | p | 105/624 | Yes. Most couples who book with me come from abroad, and you don't need to know the city. Your questionnaire tells me what you hope for. Then I recommend one area, such as Westminster or Tower Bridge, and two to four places in it that suit your date and time. | 50/259 |
| `question-12_open-answer_1` | h3 | 7/40 | 10. Is a pre-wedding shoot included if we book our wedding with you? | 13/68 |
| `question-12_close-answer_1` | p | 7/40 | 10. Is a pre-wedding shoot included if we book our wedding with you? | 13/68 |
| `answer-12_0` | p | 112/703 | Yes, it is included in my larger wedding collections. If you are also looking for a [London wedding photographer](/), mention your wedding date when you write. I'll tell you which collections include it. | 34/199 |
| `question-13_open-answer_1` | p | 11/55 | 11. Do you photograph surprise proposals? | 6/41 |
| `question-13_close-answer_1` | h3 | 11/55 | 11. Do you photograph surprise proposals? | 6/41 |
| `answer-13_0` | p | 122/719 | Yes. A proposal is planned differently from a couples session: the place, the timing and keeping it a surprise each need their own preparation. So it has its own page, with how it works and what it costs: [surprise proposal photographer](/surprise-proposal-photographer-london) in London. | 43/246 |

### Block 28: Final call to action

**Headings:** LABEL.

**Trace:** decisions 21 Sept (send your date, no call).

**Fit note:** _1 30 vs 28 words. Buttons 3 words each.

| Element id | Tag | Old w/c | New text | New w/c |
|---|---|---|---|---|
| `simple-cta_0` | h2 | 6/46 | Send me your date and the area | 7/30 |
| `simple-cta_1` | p | 28/157 | Say when you'll be in London, the area you'd like, and what the photographs are for. You'll hear back with whether the date is open and how to hold it. | 30/151 |
| `simple-cta_2` | p | 3/18 | See the gallery | 3/15 |
| `simple-cta_4` | p | 3/12 | Send a date | 3/11 |

## TRACE TABLE (line level)
Keys: **B** = brief `09-12-26/prep-engagement-page.md` (section); **H** = Hadi verbatim, 8 Dec (9b question or 9c); **SB** = story bank line; **R** = facts register row (brief §10); **D** = decisions.md date; **C** = canonical `presence-method-packages.md` line; **V** = voice file; **L** = ledger date in `shared/copywriter.md`; **E** = enquiry record. Labels, step names and transitions not listed here trace to their brief §7 row (heading map above).

| Line (element) | Key |
|---|---|
| H1 "Documentary London Engagement Photographer" | B §6 H1 test; D 5 Dec |
| "A couple photoshoot in London, for couples travelling in from abroad and Londoners getting engaged" | B §2 couples row; banned-words.md allowed list; H Q1 ("coming from abroad"; Londoners "book the engagement shoot for their engagement ceremony") |
| "Engagements, couples" | H Q1 ("couples' engagement shoots are literally the same thing"); H Q9 |
| "From £680 for up to 90 minutes in one area of London." | R price; R up to 90 min; R one area; C L191 |
| "You choose 70 edited photographs from 300 to 400 proofs, which arrive within 2 to 3 days." | R 70 (H 9c); R proofs (D 23 Aug; E 4 Sept) |
| "Most couples who book with me come from abroad to mark a new chapter." | H Q1 ("people who come to London to celebrate a new chapter") |
| "Couples who live here usually book for the engagement itself, a Nikah for example." | H Q1 |
| "Most don't arrive with a clear picture. They know they want beautiful photographs, candid and fun, with London in them and none of the tourist shots." | H Q2 (verbatim content); E Michael and Carly ("candids") |
| "nothing is staged, and you are never left to work it out on your own. I'm with you the whole time, helping you and making sure you look good." | L 2026-12-06 (documentary never reads as left alone; help named) |
| "Twenty years as a photojournalist and ten years photographing London mean I know where to take you, and when." | R twenty years; R ten years; H Q4 (timing by season and hour) |
| Block 4 reasons (save-the-dates and website; just for the two of them; first place after the engagement; keepsake of a year or two; Londoners for the ceremony) | H Q1, each clause |
| "An engagement shoot and a pre-wedding shoot are the same session." | H Q1; H Q9; B Recommendation A |
| "For many it is their first time in front of a professional camera together." | H Q3 ("This is our first time... doing a professional photo shoot") |
| "The time, the places and what you receive are the same either way." | C L191 (one product, one price) |
| Block 6 "the photographs are for their save-the-dates or their wedding website" | H Q1; E Selina (website) |
| Block 6 "tell me in your questionnaire... I plan the places and what to wear around it" | H Q5 (questionnaire, then recommendations); D 25 Aug |
| Block 7 the tenth-anniversary scene, each sentence | SB L168-190 ("couldn't spend more than 15 minutes together"; "started tearing up"; "drifting apart"; L182 quote) |
| Block 8 "You choose one area, such as Westminster or Tower Bridge, and I plan a route of two to four places close together." | H Q5 |
| Block 8 "London is often the first place couples travel to together after the engagement" | H Q1 |
| Block 9 the six places | H Q4; H 9c (St Dunstan in the East, Hill Gardens and Pergola confirmed) |
| Block 9 "The busiest are Tower Bridge, the streets around Westminster Bridge and St James's Park." | H Q4 |
| Block 9 the archway sentence and "so nothing disappoints on the day" | H Q4 ("people queuing up there to take a picture"; "to prevent disappointment on the day") |
| Block 10 four situations | H Q1 |
| Block 11 quote and pull quote | SB L278 (#8), verbatim excerpt |
| Block 11 "From a couple who weren't sure about the camera" | SB L278 (the review's opening clause), restated without its two retired words |
| Block 12 "If the date is open, I'll tell you how to hold it." | D 21 Sept; R 30% deposit |
| Block 13 "Most couples book me from abroad, without meeting first." | H Q1; D 21 Sept (no call before booking) |
| Block 13 five labels | R (twenty years; ten years; 550+; WSJ, H Q10; proofs 2 to 3 days) |
| Block 14 three quotes | Klaudia and Ivan (live page); SB L281 (#10); SB L294 (#16) |
| Block 15 six rows | H Q5; H 9c (Zoom, WhatsApp or phone); H Q4 (season and hour); D 25 Aug (48-hour check); C L193 (style and outfit guide) |
| Block 16 "The first minutes feel strange for almost everyone, even professional models, and even me when I'm the one being photographed." | H Q3 ("even a super professional model feels awkward... Even I... get stressed") |
| Block 16 "So we begin with something light and fun, and I'm beside you the whole way." | H Q3 ("break the ice at the beginning... start with some fun"); L 2026-12-06 |
| Block 17 01, each sentence | D 25 Aug; H Q5 and closing note; H 9c; C L193 |
| Block 17 02 the warning-before-the-session scene | SB L325-349 ("doesn't like having his photos taken"; "bad experience with a photographer in the past"; "showed them some of the photos mid-session"; "Can we add more hours") |
| Block 17 03 "When we build your plan, I walk you through the best places for that date and time of year." | H Q4 |
| Block 17 03 Tower Bridge 7 to 8:30, 7am, summer, winter | H 9c |
| Block 17 03 "If your time is fixed, we talk it through" | H Q4 ("Sometimes they're not flexible... this has to be discussed with them") |
| Block 17 03 "one place you want a photograph at whatever happens, we settle its time in advance" | H Q4 ("if they have a definitive location, and no matter what, they want to take a picture there") |
| Block 17 04, each sentence | R proofs; R 70 from 300 to 400; R two weeks; D 23 Aug (all at once); H 9c (more photographs, agreed afterwards, no price) |
| Block 17 04 "You see every one of them before you choose, so the choice is yours, not mine." | H Q5 ("they get between 300 and 400 photos to choose from") |
| Block 19 steps | D 21 Sept; R 30% deposit; old step 02 and the booking flow (booking proposal); D 25 Aug; H closing note (weather) |
| Block 20 quote | SB L600; V "phrases that are ours" |
| Block 21 pairs | L 2026-12-06; R; H Q4; D 25 Aug |
| Block 22, every figure | R (from £680; up to 90 min; 2 to 4 places; proofs; 70 from 300 to 400; 30% deposit; extra time and more photographs with no price, H 9c) |
| Block 23 inclusion lines | R; C L193; D 25 Aug (48 hours = "two days before") |
| Block 24 "The two areas are too far apart to share one session." | H Q5 ("It's impossible to do a 90-minute shoot in Westminster and Tower Bridge due to the distance") |
| Block 25 "Your love has a city." and the three Perhaps clauses | brand foundation L345 (UVP); V reference paragraph; E Kanaka and Arijit (where you met); H Q1 (lived here; first place after the engagement) |
| Block 26 card 2 line | couples guide `#what-to-wear` (read 8 Dec): setting first, coordinate don't match, dress for the temperature |
| Block 26 card 3 line | pre-wedding post H2s (read 8 Dec) |
| FAQ 1 | H Q4; H 9c. No early-morning claim; no Kyoto Garden (B §7 FAQ 1) |
| FAQ 2 | H Q3 (couples' words, the model, Hadi himself); L 2026-12-06 |
| FAQ 3 | H Q5; C L193; L9 anchor |
| FAQ 4 | H Q3 (weather worry); D 25 Aug (48-hour check); H closing note |
| FAQ 5 | R (as block 22); B §7 FAQ 5 (People also ask) |
| FAQ 6 | H Q1; H Q9 |
| FAQ 7 | R proofs, 70, two weeks; D 23 Aug |
| FAQ 8 | H 9c |
| FAQ 9 | H Q1; H Q5 |
| FAQ 10 | H Q6; R ("my larger wedding collections", no name); L9 anchor |
| FAQ 11 | B L8; the proposal page itself (planning, price on page, priorities 5 Dec) |

## FACTS USED
| Fact | Where on the page | Source |
|---|---|---|
| From £680 | description; block 2; 22; 23; FAQ 5 | R; C L191 |
| Up to 90 minutes of photography | blocks 2, 19, 22, 23, 24; FAQ 5 | H Q5 |
| Two to four nearby places in one area; Westminster or Tower Bridge; never both in one session | blocks 8, 15, 22, 23, 24; FAQ 5, 9 | H Q5 |
| 70 edited photographs chosen from 300 to 400 proofs | description; blocks 2, 17, 21, 22, 23; FAQ 5, 7, 8 | H 9c; C L191 |
| Proofs within 2 to 3 days | blocks 2, 13, 17, 21, 22, 23; FAQ 5, 7 | D 23 Aug; E 4 Sept |
| Final gallery within two weeks of selection, all at once | blocks 17, 21, 23; FAQ 7 | D 23 Aug |
| More photographs can be bought; no price | blocks 17, 22; FAQ 5, 8 | H 9c |
| Extra time can be arranged; no price | blocks 22, 24; FAQ 5 | H 9c; R |
| 30% deposit holds the date | blocks 19, 22; FAQ 5 | H Q5 |
| Booking proposal on a yes | block 19 | old page step 02; booking flow (session log, Steva, Selina) |
| After booking: questionnaire, then recommendations (what to wear, where, which places, details), then a Zoom, WhatsApp or phone call if wanted; never before booking | blocks 6, 15, 17, 19, 21, 23; FAQ 3, 9 | H Q5, 9c, closing note; D 25 Aug, 21 Sept |
| Style and outfit guide | blocks 15, 17, 23; FAQ 3 | C L193 |
| 48-hour weather check and exact start time | blocks 15, 19, 23; FAQ 4 | D 25 Aug |
| Bad weather: another date or a later time the same day | block 19; FAQ 4 | H closing note |
| Places: Tower Bridge, Westminster, St Dunstan in the East, Kew Gardens, Richmond Park, Hill Gardens and Pergola | block 9 | H Q4, 9c |
| Busiest: Tower Bridge, the Westminster Bridge area, St James's Park; the archway opposite Big Ben has a queue through the day, time agreed in advance | block 9; FAQ 1 | H Q4 |
| Tower Bridge: 7 to 8:30 rush hour, a 7am start runs into it, summer very busy, winter different | block 17; FAQ 1 | H 9c |
| Pre-wedding shoot included in the larger wedding collections (not named) | FAQ 10 | H Q6; R |
| Over 550 five-star reviews across platforms | blocks 3, 13, 14, 21 | D 5 Dec |
| Twenty years as a photojournalist; ten years photographing London | blocks 2, 13, 21 | R |
| Featured in The Wall Street Journal (nothing more) | blocks 13, 21 | H Q10 |
| Most couples come from abroad; Londoners book for the engagement (Nikah) | blocks 1, 2, 4, 10, 13; FAQ 9 | H Q1 |
| Engagement, couples and pre-wedding are one session | blocks 1, 5; FAQ 6 | H Q1, Q9 |

Facts deliberately left off (per 9c and §10): permits; printing rights; outfit changes as a rule; any price for extras or extra time; album design, retouching list, drone, sneak peek, make-up, transport; travel charge; video as a deliverable; the 6:45 figure; any early-morning-is-quiet line.

## FACTS NEEDED FROM HADI
None blocks a block. Each is a confirmation; the page reads correctly without it.
| # | Fact | Blocks it touches | What the page does meanwhile |
|---|---|---|---|
| 1 | **Session names (Q7)**: which couples sessions to feature by name, and names for reviews #8, #10 and #16 if they may be signed | 11, 14 | Attributions are unnamed and factual ("A couple, Google review"; "A first session, Google review"; "A married couple, Google review"). Klaudia & Ivan keep their names (already on the live page). |
| 2 | Were Klaudia & Ivan, #8, #10 and #16 couples or engagement sessions, not weddings? | 11, 14 | Chosen because none of the four mentions a wedding day; #16 and #10 speak of a session, clothing suggestions and a first session. If any was a wedding, swap in #11 (L280) or #13 (L300). |
| 3 | Permission to tell two stories unnamed: the tenth-anniversary couple (lawyer and doctor) and the partner who asked for more hours | 7; 17 step 02 | Both are told with no names, initials, places or dates. Story bank marks both "initials only (check with Hadi)". Fallback for block 7 if he says no: "Long-married couples book too: a session for a tenth anniversary is the same 90 minutes, in one area, for the two of you." |
| 4 | Guests (no guests unless added in advance at a charge) | none | Not on the page: the brief's FAQ list has no slot for it. If Hadi wants it, it replaces FAQ 8 or 11. |
| 5 | Heading without a phrase (A2): none written. One fallback needs the SEO Expert if the block 8 H2 wraps badly: "Photoshoots for couples travelling in from abroad" drops "London" | 8 | Current H2 keeps the phrase and the city. |

## SELF-CHECK
**copy_check, module** (`python3 tools/copy_check.py projects/photography/08-12-26/copy-engagement.py --justify "elegant:verbatim client quote, Klaudia & Ivan, on the live page since before 6 Dec"`, run 8 Dec after the last edit):
```
# copy_check: projects/photography/08-12-26/copy-engagement.py

Sentences 306, words 2953, average sentence 10 words, longest 45.

## PASS (blocking checks)

Banned words kept (in quotes or justified):
- elegant: verbatim client quote, Klaudia & Ivan, on the live page since before 6 Dec: We were aiming for photos with an elegant and romantic vibe...”

## Warnings
- 3 sentence(s) that name or explain the method (show, don't teach)
- 1 sentence(s) over 25 words

Method-teaching sentences:
- He took the time to get to know us personally, made clothing suggestions, and provided posing instruction.”
- What if we feel awkward in front of the camera?
- What if we feel awkward in front of the camera?

Over 25 words:
- “...as soon as we met Hadi, he was not only friendly and welcoming, but he spent some time talking to us and getting to know us, and from th
```
Exit 0. The three warnings, each kept on purpose: (a) "awkward" twice: it is the FAQ 2 question, in the couples' own word and the autocomplete phrase "awkward couple photoshoot london" (B §2); the answer shows the reassurance and names no method. (b) "posing instruction": the second sentence of review #16, verbatim; it says Hadi helps, which the 6 Dec ledger asks every style line to convey. (c) The one long sentence is review #8, verbatim.

**copy_check, title and both descriptions** (scratch module of the three strings): PASS, no warnings.

**copy_check, this deck** (`--deliverable`): see the result appended at the end of this file.

**Sweeps (marked in one pass, fixed in the next):**
- Clarity: every heading front-loads its subject; paragraphs 5 sentences or fewer; average sentence 10 words; the longest written by me is 25. Fixed: eleven sentences over 25 words split on the first check.
- Voice and tone: Refined Dreamer, first person; "Perhaps" construction used once (block 25) from the reference paragraph; no gushing; dry warmth only ("so nothing disappoints on the day").
- So what: each fact carries why it matters to the couple (300 to 400 proofs: "the choice is yours, not mine"; one area: "the time goes on photographs rather than travel").
- Prove it: claims sit beside proof: 550+ beside three reviews; documentary beside twenty years; the first-minutes worry beside a real session (block 17) and a review (block 11).
- Specificity: named places, named hours (7 to 8:30), numbers (£680, 90, 2 to 4, 70, 300 to 400, 2 to 3 days, two weeks, 30%), a Nikah, the archway opposite Big Ben.
- Heightened emotion: two scenes only (the anniversary, the partner who wanted more hours), both from the story bank, both unnamed.
- Zero risk: reassurance beside each action (block 12 "If the date is open, I'll tell you how to hold it"; block 19 "Nothing else needs deciding yet"; block 28).
**Cross-out test:** pass for the H1 (style word plus city), blocks 2, 9, 17 and FAQ 1 (Nikah, the six places, the archway queue, Tower Bridge at 7 to 8:30, 300 to 400 proofs, WSJ cannot be claimed by a competitor). Weakest: the hero H2 and block 8 H2, which any London photographer serving visitors could write; they carry search phrases, and the lines under them carry Hadi's detail.
**Read-aloud:** every paragraph read as Hadi across a table. Changed on that pass: the word for "available" became "open" in three places, so it never reads as a price word; a "For many..." opener became "London is often the first place couples travel to..."; the what-to-wear anchor now reads "to a couples photoshoot" (also cleared a false audience-line hit).
**Ledger items tested:** 2026-04-13 (no em dash: 0 in module and preview); 2026-04-09 (none of the Closer phrases, no price-word misuse, no compliment openers); 2026-05-13 (every price and inclusion from the register; no price for extras); 2026-06-02 (emotional lead in block 2 and the hero before the credentials); 2026-06-04 (Refined Dreamer only); 2026-06-08 ("documentary" accurate use; "elegant" only inside a verbatim quote); 2026-06-12 (no "prompt", no "pose" in my lines; the first minutes shown as a scene); 2026-08-08 (no "no X" clauses in the inclusion list; "Nothing is chosen for you" and "nothing is staged" are statements about the work, not exclusions of the offer); 2026-08-23 (gallery "all at once"; no expedite offered); 2026-08-25 (questionnaire first after booking); 2026-09-04 (every ground condition is Hadi's: places, busiest, archway, Tower Bridge hours; no "early morning is quiet"; no 6:45); 2026-09-21 (no call before booking; the next step is always the date); 2026-12-05 (H1 names the style; no abstract line about the photographs); 2026-12-06 (no style label beyond documentary, no abstract audience line; "documentary" always beside help: blocks 2, 16, 17, 21).

## NOTES FOR JODIE (not copy; outside a text swap)
1. **Hero fit.** H1 42 vs 30 characters; the elopement page needed a `#hero-fit` override for the same shape. Eyebrow `_1` now 20 characters (Revision 1).
2. **Block 25 link.** `brand-bio_3` and its line `brand-bio_4` were wrappers to `/london-elopement-packages` (L9 removes them). The preview changes only their `href` to `#faq-1`, with the label "Questions before you book". At ship: keep the jump, or delete both wrappers (a structure change).
3. **Head and schema.** The apply script writes `<title>`, meta description, og and twitter title and description. The JSON-LD WebPage name and description and any Service description still carry the old text: sync with the same strings at ship (as `ship_homepage.py` did).
4. **Sitewide, not this deck:** the footer on this page still reads "Pricing &" plus the retired pricing word, "Elopement Wedding photographer" and the old "All skin colors" line (it ends in an exclamation mark) (the elopement module changed its own copies on 6 Dec). The engagement page should get the same footer lines at ship.
5. **Slack to watch at 1440:** block 2 `_4` (649 vs 994 characters), block 17 step 04 (377 vs 799), block 22 (386 vs 668), block 24 (333 vs 794), review #10 (93 vs 184), FAQ answers (the brief asked for 40 to 80 words).
6. **Text preserved by design:** step numbers, the decorative "H" and "d", menu, footer, More to explore.

## copy_check on this deck (appended, after Revision 1)
`python3 tools/copy_check.py projects/photography/08-12-26/copy-deck-engagement-page.md --deliverable --justify "elegant:..." --justify "packages:..."`
```
# copy_check: projects/photography/08-12-26/copy-deck-engagement-page.md

Sentences 998, words 14187, average sentence 14 words, longest 179.

## PASS (blocking checks)

Banned words kept (in quotes or justified):
- packages: part of a canonical file name (presence-method-packages.md), not copy: | `.claude/agents/shared/presence-method-packages.md` | L185-200 | L191: "Pre-wedding, engagement or couples s
- elegant: verbatim client quote, Klaudia & Ivan, on the live page since before 6 Dec: We were aiming for photos with an elegant and romantic vibe...” | 20/120 |

## Warnings
- 14 sentence(s) that name or explain the method (show, don't teach)
- 132 sentence(s) over 25 words
- ALL-CAPS words: BLOCKED, BLOCKS, CALL, CARRIES, CHECK, CSS, FACTS, FIELDS, FILE, FOR
```
Exit 0. The deck's warnings come from its internal tables and notes (long table rows, section labels in capitals, the word "awkward" where the notes name the FAQ question); the page copy is the module, checked in the self-check.
