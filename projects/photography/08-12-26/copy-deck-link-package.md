# Copy deck: engagement page link package, Copywriter items L3 to L6

Copywriter, Tuesday 8 Dec 2026, evening. Source: the green-lit brief `projects/photography/09-12-26/prep-engagement-page.md`, section 3 (rows L3, L4, L5, L6). **Nothing in `27-11-26/rebuild/` was edited.** Jodie places each change by exact match, ships with the engagement page (same deploy), then runs IndexNow.

Destination for every link: `/london-engagement-photographer`. Its new H1: "Documentary London Engagement Photographer". Its title: "London Engagement Photographer, Couples Photoshoots | Hadi".

**Summary**
| # | Page | Change | Anchor | Status |
|---|---|---|---|---|
| L3 | couples guide | one new paragraph at the end of section 3 | couples photographer in London | ready |
| L4 | pre-wedding post | one new paragraph after the standalone-session paragraph (plus an optional two-word fact fix, L4b) | pre-wedding photographer in London | ready |
| L5 | Yana and Roger post | new title (two options), new meta description, one sentence replaced to carry the link | London engagement photographer | ready, title needs Hadi's pick |
| L6 | Anne post | one new opening paragraph, a retitle (two options), a meta description where there is none | couple photoshoot in London | ready (facts from Hadi, 8 Dec ~18:00), title needs Hadi's pick |

---

## READ RECEIPT

| File | Lines read | One quoted line |
|---|---|---|
| `.claude/agents/shared/copywriter.md` | 1-99 | "A missing fact blocks the block." |
| `.claude/skills/copy-playbook/SKILL.md` | 1-108 | "Every headline and sentence carries a key" (gate 5) |
| `.claude/skills/copy-playbook/voice-refined-dreamer.md` | 1-75 | "Specific over abstract: name the Bloomsbury street, not 'a quiet street in London.'" |
| `.claude/skills/copy-playbook/banned-words.md` | 1-79 | "would removing this word make the sentence less accurate, or just less generic?" |
| `references/copy-failure-audit.md` | A (L9-29), D (L57-69) | "Drafted from memory instead of the source documents" (root cause 1) |
| `references/expert-copywriting-canon.md` | 2b-2e (L92-126) | "keep it close to the title tag, because Google rewrites titles from the H1" |
| Maddie Mae, High-Ranking Content Creation Template (blog posts) | full text | "Make sure **linked text** contains relevant keywords to this new page." |
| Brief `09-12-26/prep-engagement-page.md` | L1-16, L110-132 (section 3), L388-400 (9b Q1), L489-555 (9c, facts register) | L5 row: "a real-session title instead; the Copywriter writes it, Hadi approves" |
| `.claude/agents/shared/presence-method-packages.md` | L189-194 | "up to 90 minutes; 70 edited photographs chosen from 300 to 400 proofs" |
| `projects/photography/story-bank.md` | L267-300 (review catalogue) | "#12: guiding and reassuring me every step of the way" |
| `memory/quality-log.md` | 2026-05-18 and 2026-12-08 rows | "Anchor text must contain at least one keyword from the destination page's H1"; "A retitle is a sitewide search for the old title string" |
| The four post files in `27-11-26/rebuild/blog/` | body text between H1 and comments, title fields, schema | Yana post: "Yana had arranged for a surprise photoshoot to commemorate their special day" (paraphrase of the post's own line, see L5) |

Brand foundation sections were not needed: no block here states the UVP, the specialty or an audience line.

## REGISTER

Cold web visitor already reading one of Hadi's posts, usually on a phone. The play: one plain sentence that tells them where the full session details are, written in each post's existing voice (the couples guide and pre-wedding post are first person, practical; the Yana post is a story). No selling, no CTA beyond the link.

## VOC FILE (tagged; used for tone and to keep the new lines practical)

- Anxiety: "Being from the USA, it took faith and trust to hire a random person from another country." (story bank, review #12)
- Desire: "I felt as if we were simply being ourselves in front of his lens." (#8)
- Motivation (Hadi reporting couples, 9b Q1, 8 Dec): "people who come to London to celebrate a new chapter in their lives"; "They want the photos just for the two of them."
- Feature (Hadi, 9b Q5 and 9c, 8 Dec): "Includes up to 90 minutes of photography"; "let's go to 70 images".

## H1 TEST

Only L5 changes an H1. By design it carries **no primary phrase** (the brief's L5 row removes "London Couple Photographer" so the post stops competing with `/london-engagement-photographer`).
keyword: none on purpose (the place, "Hampstead Pergola", and "anniversary shoot" are the post's own natural terms) / reason to choose Hadi: n/a for a real-session post; the reason is the session itself, named truthfully.

## SEO FIELDS

| Item | Value |
|---|---|
| Links added | 4 in-body links to `/london-engagement-photographer` (L3, L4, L5, L6) |
| Anchors | "couples photographer in London" (L3), "pre-wedding photographer in London" (L4), "London engagement photographer" (L5), "couple photoshoot in London" (L6). L3 to L5 share "London" and "Photographer" with the destination H1; L6 shares "London" and carries the destination title's "Couples Photoshoots" half and the post's own category tag. All match the destination title's two halves (engagement; couples). 18 May rule met: every anchor sits on a sentence written to carry it, none on a nearby word |
| Headings | none added or changed, except the L5 and L6 H1s (retitles; neither carries a primary phrase, by design) |
| L5 title tag, H1, og:title, schema headline | the same text (options below) |
| L5 meta description | rewritten, 152 characters (below); the old one repeats the old title |

---

## BLOCKS

### L3. Couples guide

File: `projects/photography/27-11-26/rebuild/blog/london-couples-photography-everything-you-need-to-know-before-booking-a-shoot-2026-guide/index.html`

Where: section "3. How to Choose the Right Couples Photographer in London". The phrase is in the H2 but in none of the body sentences, so a new paragraph carries it. Insert it as a new `<p>` immediately AFTER this existing paragraph (exact match, raw HTML, occurs once), and BEFORE the `<hr class="wp-block-separator ...">` that opens section 4:

```
<p><strong>Check their reviews &#8211; and read between the lines.</strong> Look for patterns: did clients feel relaxed? Did the photographer communicate well? Did they deliver on time? I&#8217;ve had couples come to me after being let down last minute by photographers who seemed credible on Instagram but had no track record of reliability. Professionalism matters just as much as artistic talent.</p>
```

New paragraph (HTML to insert):

```
<p>If you are weighing me up as your <a href="/london-engagement-photographer">couples photographer in London</a>, everything a session includes is set out on one page. Up to 90 minutes of photography, and 70 edited photographs chosen from 300 to 400 proofs.</p>
```

- Anchor: "couples photographer in London". Href: `/london-engagement-photographer`.
- Word count: new paragraph, 0 to 38. Existing paragraphs unchanged.
- Fit note: the post body is a flowing WordPress text area, not a fixed box; one short paragraph adds about three lines on a phone. Run `fit_text.js` on the post at 412 as a precaution.
- Rationale: the section ends on "how to judge a photographer"; the natural next line for a reader still deciding is "here is mine, in full". The fragment carries two concrete facts so the link promises something specific. No contractions, so no `&#8217;` entity is needed.
- Trace: brief §3 L3; 18 May anchor rule; "up to 90 minutes" = brief §10 row 2 (Hadi 9b Q5); "70 edited photographs chosen from 300 to 400 proofs" = brief §10 row 4 (Hadi 9c) and packages L190.

### L4. Pre-wedding post

File: `.../blog/pre-wedding-photoshoot-london/index.html`

Where: section "How to Book a Pre-Wedding Photoshoot in London", option one (the standalone session). Insert a new `<p>` immediately AFTER this existing paragraph (exact match, occurs once) and BEFORE the `<div id="attachment_6558" ...>` image that follows it:

```
<p>The first is as a standalone service. A 90-minute session <a href="/london-elopement-packages">starts at £680</a>. This covers one location and is suited to couples who want a proper portrait session without a wedding booking attached. Whether you are getting married elsewhere, working with a different wedding photographer, or simply want a set of images that capture where you are as a couple right now.</p>
```

New paragraph (HTML to insert):

```
<p>If you want a <a href="/london-engagement-photographer">pre-wedding photographer in London</a> for a session on its own, everything it includes is set out on one page. You receive 70 edited photographs, chosen from 300 to 400 proofs.</p>
```

- Anchor: "pre-wedding photographer in London". Href: `/london-engagement-photographer`.
- Word count: new paragraph, 0 to 34.
- The existing "couples photography in London" link to the couples guide (section "What a Pre-Wedding Shoot Actually Is", paragraph beginning "By the time your wedding morning arrives") is untouched, as the brief requires.
- Fit note: flowing text area; as L3.
- Rationale: the paragraph above is the post's only place that describes the standalone session, so the reader who wants it on its own gets the link at the exact point they decide. Matches the post's voice (no contractions, "you").
- Trace: brief §3 L4; 18 May anchor rule; 70 from 300 to 400 = brief §10 row 4, packages L190.

**L4b, optional, two words (recommended, Hadi's fact):** in the same existing paragraph, "This covers one location" contradicts the engagement page, which now says a session covers two to four nearby places in one area (brief §10 row 3, Hadi 9b Q5). Change to "This covers one area of London". Paragraph 62 to 64 words. Without it, the post links to a page that says the opposite.

**Flag for Jodie (links only, not copy):** the "starts at £680" link in that paragraph points at `/london-elopement-packages` (elopement pricing). The standalone session's own page is now `/london-engagement-photographer`. Re-pointing it would give this post two links to the same page in consecutive paragraphs; leaving it sends a pre-wedding reader to elopement prices. SEO Expert's call; my suggestion is to re-point it to `/pricing` or whichever page now shows the £680 session, not to the engagement page.

### L5. Yana and Roger post

File: `.../blog/london-couple-photographer/index.html` (URL stays, per the brief).

What the post is, from its own text: an autumn session at the Pergola (the post calls it "Pergola Garden"; Hadi's names for it are "Hill Gardens and Pergola" and, in the pre-wedding post, "The Pergola at Hampstead Heath"), planned by Yana as a surprise for Roger "for their 7th year together", "to commemorate their special day". That is an anniversary, and a surprise. Nothing in it is an engagement or a wedding, which is why the old commercial title was wrong for it.

#### L5a. Title (title tag, H1, og:title, schema headline: same text)

| Option | Text | Characters |
|---|---|---|
| **A (my pick)** | Surprise Anniversary Shoot at Hampstead Pergola: Yana and Roger | 63 |
| B | Seven Years Together: Yana and Roger at the Hampstead Pergola | 61 |

Why A: it leads with what someone would search for and what the session actually was (a surprise, an anniversary, a named place), then the couple. B is the warmer line but carries no term a reader would type. Neither uses "couple photographer", "engagement" or "couples photoshoot", so the post stops competing with the engagement page. A is 3 characters over the 60 the canon prefers and inside Maddie's 40 to 65; Google rewrites titles over 70 almost always, under 65 rarely.
Trace: post body (7th year, surprise, autumn, Pergola Garden); brief §3 L5; brief §9c places ("Hill Gardens and Pergola"); pre-wedding post ("The Pergola at Hampstead Heath"); canon 2b (Zyppy length).

**Every place the old title appears (quality log 8 Dec: a retitle is a sitewide search).** Exact string "London Couple Photographer", found only in two files:

In `blog/london-couple-photographer/index.html` (10 occurrences):
1. `<title>London Couple Photographer</title>` : new title
2. `<meta property="og:title" content="London Couple Photographer" />` : new title
3. schema BreadcrumbList item `"name": "London Couple Photographer"` : new title
4. schema WebPage `"name": "London Couple Photographer"` : new title
5. schema BlogPosting `"headline": "London Couple Photographer"` : new title
6. schema BlogPosting `"keywords": "London Couple Photographer"` : replace with `"anniversary photoshoot, Hampstead Pergola"`
7. schema BlogPosting `"name": "London Couple Photographer"` : new title
8. `<h1 class="se-t sie-post-header_3-text ...">London Couple Photographer</h1>` : new title (run `fit_text.js` at 1440 and 412: the old H1 was 3 words; other posts' H1 boxes hold 70+ characters, but measure)
9. comment form `<input type="hidden" name="title" value="London Couple Photographer">` : new title
10. the meta description, og:description and schema BlogPosting description all end "...captured by a London Couple Photographer." : new description, L5b

In `blog/index.html` (3 occurrences, post-2 card): the card link `title="London Couple Photographer"` (twice) and the card H2 `<a href="/blog/london-couple-photographer/">London Couple Photographer</a>` : new title. Check the card heading box at 412 (fit_text).

If Jodie uses a JSON-aware edit for the schema, no character in either option needs escaping (no apostrophe, no ampersand).

#### L5b. Meta description (meta description, og:description, schema description: same text)

Old (all three): "On a crisp autumn morning in London, the golden sunlight creates a romantic backdrop for every moment captured by a London Couple Photographer." It repeats the retired title and the banned "every moment captured".

New (152 characters):
> For their seventh year together, Yana planned a surprise for Roger: an autumn photoshoot at the Hampstead Pergola, among leaves of red, orange and gold.

Trace: post body ("their 7th year together"; "surprise photoshoot"; "Vibrant leaves painted the landscape in shades of red, orange, and gold"). Fits either title.

#### L5c. The link sentence

The post already has one sentence that names the work, and it is the only place a link can sit honestly. Replace its first sentence (the old one carries "London couple and engagement photographer", "capturing" and "love stories"). Exact match, raw HTML, occurs once:

Old:
```
<p>As a London couple and engagement photographer, I have a huge passion for capturing love stories. With every click of the camera, Roger and Yana&#8217;s love shone brighter than the autumn sun.</p>
```

New:
```
<p>Most couples who book me as a <a href="/london-engagement-photographer">London engagement photographer</a> come to mark a new chapter. For Yana and Roger, the chapter was their seventh year together, and Yana wanted it photographed. With every click of the camera, Roger and Yana&#8217;s love shone brighter than the autumn sun.</p>
```

- Anchor: "London engagement photographer". Href: `/london-engagement-photographer`.
- Word count: paragraph 32 to 48. Only the first sentence is replaced; the second sentence is the post's and is left as it is.
- Rationale: removes the "London couple ... photographer" phrase the brief wants gone from this post; the anchor is the destination H1's phrase; the new lines tie this anniversary to the reason couples book Hadi, in his own words, without claiming the session was an engagement.
- Trace: brief §3 L5; Hadi 9b Q1, 8 Dec: "people who come to London to celebrate a new chapter in their lives"; post body ("their 7th year together"; Yana "had arranged for a surprise photoshoot").

**Flag, not changed (outside the brief):** the post's H2 is "A romantic couple Photoshoot in London" followed by an en dash and "Yana & Roger". After the retitle it still carries "couple photoshoot in London", the engagement page's secondary phrase, inside a heading. The SEO Expert decides whether it becomes "label only" (for example "Yana and Roger, autumn at the Pergola"); I have not written it because the brief gives it no row.

### L6. Anne post (unblocked 8 Dec, evening)

File: `.../blog/london-couple-engagement-photoshoot-anne/index.html` (URL stays; the slug is not touched).

Hadi's facts, verbatim, 8 Dec about 18:00: "the photoshoot happened in Old Royal Naval College, it was a couple shoot to celebrate their love. They came from the Netherlands. They had to change their shoot day a couple of times due to COVID restrictions. She initially booked the session in 2019, then COVID hit, and they had to reschedule."

What the post is: a couples session, not an engagement. The current title, H1 and schema call it "London Couple Engagement Photoshoot", which is both untrue to the session and the engagement page's own territory. Hence the retitle below.

#### L6a. The opening paragraph (the post's first words of its own)

Where: inside the post body text element `sie-post-content-area_1-text` (the flowing WordPress area that holds the 15 galleries). There is no empty text element to reuse; the element's first child is the first gallery. Insert the new `<p>` immediately after the element's opening tag and BEFORE the first gallery. Exact match (raw HTML, occurs once in the file; the `\n` is a literal newline):

```
se-wpt-pc">\n<figure class="wp-block-gallery alignwide columns-1 is-cropped wp-block-gallery-1 
```

Replace with:

```
se-wpt-pc">\n<p>Anne first booked this <a href="/london-engagement-photographer">couple photoshoot in London</a> in 2019: she and her partner were coming over from the Netherlands to celebrate their love. Then COVID hit, and restrictions moved the date more than once. When it could finally go ahead, I photographed the two of them at the Old Royal Naval College in Greenwich.</p>\n<figure class="wp-block-gallery alignwide columns-1 is-cropped wp-block-gallery-1 
```

So it sits below the featured image (`sie-post-content-area_0`) and above gallery 1 of 15.

- Anchor: "couple photoshoot in London". Href: `/london-engagement-photographer`. Matches the post's own category tag ("couple photoshoot", already linked to the same page in the sidebar) and the destination title's second half.
- Word count: post body 0 to 55 words (three sentences: 24, 11, 20).
- Fit note: flowing text area, not a fixed box; about five lines at 412. Run `fit_text.js` on the post at 1440 and 412 as a precaution, and `fit_links.js` for the anchor's contrast. No apostrophe or ampersand, so no entities needed.
- Rationale: told plainly in Hadi's order (booked in 2019, COVID, moved more than once, then the session). The only first person is "I photographed", which is what happened. Nothing is said about the college itself (no light, crowds, access or best time), since Hadi stated none. No partner name (not given); "her partner" follows Hadi's "She initially booked". "celebrate their love" is Hadi's phrase. Because the meta description was empty, this paragraph is also what Google will show as the snippet, so it leads with the place-and-why facts.
- Trace: Hadi 8 Dec ~18:00 (all facts); brief §3 L6 (anchor, destination); 18 May anchor rule; post sidebar category tag.

#### L6b. Title (title tag, H1, og:title, schema headline and names: same text)

| Option | Text | Characters |
|---|---|---|
| **A (my pick)** | Old Royal Naval College Photoshoot: Anne, from the Netherlands | 62 |
| B | Anne at the Old Royal Naval College, Greenwich | 46 |

Why A: it leads with the venue phrase someone would type ("Old Royal Naval College photoshoot"), then the couple and where they came from; it carries no engagement or couples phrase, so the post stops competing with `/london-engagement-photographer` (same treatment as L5). 62 is inside Maddie's range and 2 over the canon's 60. B is shorter and calmer, with Greenwich in it, but has no search term beyond the place name. Neither carries a retired word; no apostrophe or ampersand, so no escaping in the schema. Cross-out test: no other photographer's name fits "Anne, from the Netherlands".
Trace: Hadi 8 Dec (place, Netherlands); brief §3 L6; canon 2b (title length).

Retired by this change: "London Couple Engagement Photoshoot" (inaccurate: it was a couples session; and the engagement page's phrase) and the old " - Anne" hyphen format.

**Every place the old title appears (8 Dec retitle rule).** Searched the whole rebuild; the string "London couple engagement photoshoot" (any case) appears in two files only, plus the slug in `sitemap.xml` (URL only, unchanged).

In `blog/london-couple-engagement-photoshoot-anne/index.html` (9 occurrences):
1. L6 `<title>London Couple Engagement Photoshoot - Anne</title>` : new title
2. L11 `<meta property="og:title" content="London Couple Engagement Photoshoot - Anne" />` : new title
3. L103 schema BreadcrumbList `"name": "London couple engagement photoshoot – Anne"` (en dash) : new title
4. L112 schema WebPage `"name": "London Couple Engagement Photoshoot - Anne"` : new title
5. L128 schema BlogPosting `"headline"` : new title
6. L129 schema BlogPosting `"keywords": "London couple engagement photoshoot"` : `"Old Royal Naval College photoshoot, Greenwich"`
7. L142 schema BlogPosting `"name"` : new title
8. L161 `<h1 class="se-t sie-post-header_3-text ...">London couple engagement photoshoot &#8211; Anne</h1>` : new title (old H1 is 42 characters, new A is 62: run `fit_text.js` at 1440 and 412)
9. L251 comment form `<input type="hidden" name="title" value="London Couple Engagement Photoshoot - Anne">` : new title

In `blog/index.html` (3 occurrences, the post-2 card): the card link `title="London couple engagement photoshoot &#8211; Anne"` (twice, on `sie-post-2_view-1_0` and `_5`) and the card H2 link text : new title. Check the card heading box at 412.

#### L6c. Meta description (new; the page has none)

The page has `<meta name="description" content="">`, no og:description and no schema description. Fill the first and add the other two with the same text (og:description after the og:title line; `"description"` in the BlogPosting node):

> Anne and her partner booked from the Netherlands in 2019. COVID moved the date more than once, then the session went ahead at the Old Royal Naval College.

154 characters, 28 words, two sentences. Works with either title. "COVID moved the date" shortens Hadi's "due to COVID restrictions"; the body paragraph carries "restrictions".
Trace: Hadi 8 Dec ~18:00.

**Flag, not changed (outside the brief):** all 30 gallery photographs carry filename alt text ("london-couple-engagement-photoshoot-hadi-yazdani-photographer-w1500-2705"). Maddie's checklist asks for descriptive, accurate alt text, and these repeat the engagement phrase 30 times on a couples-session post. Describing them needs someone to look at each photograph; suggest a later alt pass (Jodie or the SEO Expert), alongside the homepage alt contact sheet.

---

## TRACE TABLE

| Line | Key |
|---|---|
| L3 "If you are weighing me up as your couples photographer in London, everything a session includes is set out on one page." | brief §3 L3 (anchor, section); 18 May anchor rule |
| L3 "Up to 90 minutes of photography, and 70 edited photographs chosen from 300 to 400 proofs." | brief §10 rows 2 and 4; Hadi 9b Q5, 9c; packages L190 |
| L4 "If you want a pre-wedding photographer in London for a session on its own, everything it includes is set out on one page." | brief §3 L4; post's own "standalone service" paragraph |
| L4 "You receive 70 edited photographs, chosen from 300 to 400 proofs." | brief §10 row 4; packages L190 |
| L4b "This covers one area of London" | brief §10 row 3; Hadi 9b Q5 |
| L5 title A / B | post body (surprise, 7th year, autumn, Pergola); brief §3 L5; §9c place names |
| L5 description | post body, three lines quoted above |
| L5 "Most couples who book me as a London engagement photographer come to mark a new chapter." | Hadi 9b Q1, 8 Dec |
| L5 "For Yana and Roger, the chapter was their seventh year together, and Yana wanted it photographed." | post body ("their 7th year together"; "Yana had arranged for a surprise photoshoot") |
| L6 "Anne first booked this couple photoshoot in London in 2019: she and her partner were coming over from the Netherlands to celebrate their love." | Hadi 8 Dec ~18:00 ("She initially booked the session in 2019"; "They came from the Netherlands"; "a couple shoot to celebrate their love"); brief §3 L6 (anchor) |
| L6 "Then COVID hit, and restrictions moved the date more than once." | Hadi 8 Dec ~18:00 ("then COVID hit"; "change their shoot day a couple of times due to COVID restrictions") |
| L6 "When it could finally go ahead, I photographed the two of them at the Old Royal Naval College in Greenwich." | Hadi 8 Dec ~18:00 ("the photoshoot happened in Old Royal Naval College"); Greenwich is the college's location (public fact, no condition asserted) |
| L6 title A / B | Hadi 8 Dec ~18:00 (place, Netherlands); brief §3 L6 |
| L6 description | Hadi 8 Dec ~18:00 |

## FACTS USED

| Fact | Source |
|---|---|
| Up to 90 minutes of photography | brief §10 row 2; Hadi 9b Q5, 8 Dec |
| 70 edited photographs chosen from 300 to 400 proofs | brief §10 row 4; Hadi 9c, 8 Dec; `presence-method-packages.md` L190 |
| One area per session | brief §10 row 3; Hadi 9b Q5, 8 Dec |
| Couples come to celebrate a new chapter | Hadi 9b Q1, 8 Dec |
| Yana and Roger: autumn, Pergola, surprise, seventh year together | the post itself |
| The Pergola is at Hampstead | pre-wedding post ("The Pergola at Hampstead Heath"); brief §9c |
| Anne: couples session to celebrate their love, at the Old Royal Naval College; came from the Netherlands; booked 2019; moved more than once by COVID restrictions | Hadi verbatim, 8 Dec ~18:00 |

No price is added anywhere. "£680" appears only where it already stands.

## FACTS NEEDED FROM HADI

| Fact | Blocks |
|---|---|
| Pick title A or B for the Yana and Roger post | L5a (A is used if he does not say) |
| Pick title A or B for the Anne post | L6b (A is used if he does not say) |
| Optional: Anne's partner's name, if he wants it in the paragraph or title | nothing blocked; the paragraph reads complete without it |
| Confirm L4b ("one area of London" in place of "one location") | L4b only; L4 ships without it |

## SELF-CHECK

**L6 addendum (8 Dec, evening).** `tools/copy_check.py` on a scratch module of the L6 paragraph, both titles and the description, file `/private/tmp/claude-501/-Users-hadi-Developer-Jodie-AI/c1e7e74f-83a6-4d71-9c4e-7679ffa4dd4d/scratchpad/l6_anne.py`, run with `--justify "COVID:acronym, proper noun"`:

```
Sentences 7, words 100, average sentence 14 words, longest 24.

## PASS (blocking checks)

## Warnings
- ALL-CAPS words: COVID
- 'I/we' (1) outnumber 'you' (0); Maddie's audit: talk to the couple
```

Both warnings kept on purpose: COVID is an acronym, not emphasis; a real-session post is written about the couple, not to the reader, and the one "I" is "I photographed". Ledger items tested for L6: 2026-04-13 (no em dash; the old en dash in the H1 goes with the retitle); 2026-05-13 (no price, no inclusion added); 2026-06-12 (method not mentioned); 2026-09-04 (nothing asserted about the college's crowds, light or access); 2026-12-06 (no audience line); 8 Dec retitle rule (all 12 occurrences listed). Retired words: none ("engagement" leaves the title because it was untrue, not because it is banned). Read aloud: it reads like Hadi introducing a couple whose session was a long time coming, told without drama.

**Original run (L3 to L5):**

`tools/copy_check.py` on a scratch module of every new line (the three paragraphs, the L4b words, both titles, the description), file `/private/tmp/claude-501/-Users-hadi-Developer-Jodie-AI/c1e7e74f-83a6-4d71-9c4e-7679ffa4dd4d/scratchpad/linkpkg_new.py`:

```
Sentences 10, words 154, average sentence 15 words, longest 25.

## PASS (blocking checks)

## Warnings
```

- No em dash, no exclamation mark, no banned word, no audience line, British spelling ("photographs", "organise" not used), no retired words. No contractions in the new lines, so no apostrophe entities are introduced.
- Sweeps: Clarity (each new line says where the details are and one concrete fact); So What (each link promises the session in full); Prove It (numbers, not adjectives); Specificity (90 minutes, 70 from 300 to 400, seventh year, Hampstead Pergola); Zero risk (no claim about conditions on the ground).
- Cross-out test on the L5 titles: no other photographer's name fits "Yana and Roger".
- Read aloud: L3 and L4 read like Hadi answering "so what do I get?"; L5 reads like Hadi introducing the couple.
- 18 May rule: every anchor sits on a sentence written to carry it, and each carries "London" and "Photographer" from the destination H1.
- 8 Dec retitle rule: every occurrence of the old L5 title listed above, in both files.
- Ledger items tested: 2026-04-13 (no em dashes); 2026-05-13 (no inferred terms: no price added, no extra-photograph price); 2026-06-12 (method not taught); 2026-09-04 (no ground conditions asserted); 2026-12-05 and 12-06 (no abstract audience line, no "magazine-style"); 2026-12-08 brief rule (no price for more photographs).
- Not done here, for Jodie at placement: `fit_text.js` at 1440 and 412 on the Yana post (H1) and the blog index (card heading); `fit_links.js` on the three posts for link contrast on the new anchors.
