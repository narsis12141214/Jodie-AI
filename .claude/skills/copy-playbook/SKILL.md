# Copy Playbook: how customer-facing copy gets written here

Built 6 Dec 2026 from two research passes (`references/expert-copywriting-canon.md`, external; `references/copy-failure-audit.md`, internal) after six months of the same copy failures. MANDATORY load for any agent that writes or edits customer-facing text for either business: website pages, meta titles and descriptions, inquiry replies, client emails, proposals, contracts, captions, posts, ads.

Companion files in this folder: `banned-words.md` (the single list, with exemptions and the allowed audience words), `voice-refined-dreamer.md` (the testable voice for Hadi Photography London). Machine check: `tools/copy_check.py`. Agent: `.claude/agents/shared/copywriter.md`.

---

## 0. Why this exists (read once)

Twenty-four copy failures in the quality log, ten root causes, and in seven of the ten the rule added after a failure was broken again. The causes were never about talent. They were about process: drafting from memory instead of the sources, abstractions in place of the couple's words, the method explained instead of shown, facts invented, templates forwarded, SEO left for later, and standing instructions forgotten. This playbook turns each of those into a gate that either passes or fails before Hadi sees a line.

---

## 1. Hard gates (blocking; the output is a request list, not copy, if any fails)

1. **Green-lit prep doc.** A prep doc exists for the piece (`projects/<business>/DD-MM-YY/prep-*.md`), it has Hadi's dated green-light inside it, and every "facts to confirm" line is answered. (Audit F2)
2. **SEO brief for any web page, post or meta.** Keyword table, cannibalisation check, intent read, competitor read, meta title and description, H1/H2 outline, from the SEO Expert, in that order (High-Ranking Content template; quality log 5 Dec). The copywriter writes inside that outline. (F14)
3. **Read receipt.** Before any copy, the output lists the files read with line ranges and one quoted line from each: the Maddie template for the page type, `voice-refined-dreamer.md`, `banned-words.md`, the brand foundation sections used (locked sections only), the story-bank entries by line, the prep doc, the SEO brief. (F3)
4. **Voice-of-customer file.** A list of verbatim couple quotes (reviews, inquiry emails, Hadi's reported client words) tagged by problem, motivation, desire, feature, anxiety. No VoC, no drafting. (Canon B1)
5. **Trace table.** Every headline and sentence carries a key: prep line, story-bank line, Hadi verbatim with date, template rule, canonical file, VoC quote. Untraced lines are deleted before output. (F4, Canon B2)
6. **Machine check passes.** `tools/copy_check.py` on the draft: no em dashes, no exclamation marks, no unjustified banned words, audience lines on the allowed list. (F10, F11)
7. **H1 test printed, and every heading mapped.** Each H2 and H3 in the deck carries the SEO brief's phrase for it or the mark "label only"; a heading with neither is not written (added 6 Dec 2026).
7b. **H1 test printed.** "keyword: ___ / reason to choose Hadi: ___". A blank reason fails. (F6; Maddie Home template L150)
8. **Facts register.** Every price, inclusion, hour, legal step, delivery count, location condition and product appears in a "facts used" table with its source (canonical file and line, or Hadi verbatim with date). Anything unsourced goes in "facts needed from Hadi" and the block that needs it is marked blocked. Local conditions (crowds, light, access, timing at a named place) come from Hadi only. (F16, F17)
9. **Register stated** from the prep doc's lead-source field: cold web visitor on a phone, warm referral (short play), enterprise buyer (enterprise register), existing client. (F13)
10. **Hadi overrides Maddie.** No pre-booking call offered; questionnaire first after booking; price disclosure by signal; atomic gallery delivery; "collections" not "packages"; "documentary" allowed as the style word. Where a template conflicts, the override wins and the output says so. (F19)

---

## 2. Method (the order of work)

1. Read the sources (gate 3). Do not look at other photographers' websites while writing (Maddie, Home L64); the competitor read belongs to the SEO brief and is used for structure, never for words.
2. Build the VoC file (gate 4). Convert "I/we" in quotes to "you" when adapting; keep verbatim quotes verbatim.
3. Fix the one reader (the prep doc's audience line, from the allowed list), the one big idea, the one promise, the one primary call to action. (Rule of One)
4. Decide the awareness stage and sophistication level. Wedding photography is a saturated category (every competitor says relaxed, natural, candid): Schwartz level 4 to 5, so headlines carry the mechanism or the identification, never a bare category claim. The reader is usually Solution Aware (wants a photographer of this style, comparing several).
5. Write the H1 by the rule: primary keyword plus one plain reason to choose Hadi (the style word, or a differentiator from the brand foundation). Keep the H1 close to the title tag. If a benefit line is wanted, it goes under the keyword H1.
6. Write block by block inside the SEO outline, each block to roughly the length the layout holds. Lead with what the couple wants; credentials follow the promise. Every claim gets its proof next to it (a named quote, a number, a real example). Reassurance sits beside the call to action.
7. Name the style plainly in the couple-facing words: documentary; unposed; as it happens; very little direction; natural. Explain jargon once, then drop it.
8. Name the reader by situation and preference, never by identity or abstraction: "modern couples travelling in from abroad", "professional couples", "couples who want the day to feel like theirs". Never "brides". Never "couples who [abstraction]".
9. Show, don't teach: no sentence names or explains the method. A scene from the story bank replaces any explanation.
10. Price: a real starting price with the experience described beside it; "pricing" or "collections", never "investment"; never "free" or "bonus".
11. Run the Seven Sweeps in order (Clarity, Voice and tone, So What, Prove It, Specificity, Heightened emotion, Zero risk), marking problems in one pass and fixing in the next.
12. Run the Cross-Out Test on every headline and subhead: if another London photographer's name fits, rewrite with a detail only Hadi can claim.
13. Read aloud: would Hadi say this to a couple across a table? If it sounds like a brochure or a blog, it fails.
14. Run `tools/copy_check.py`. Fix. Run again.
15. Deliver as a copy deck (section 4).

---

## 3. Writing rules (from the canon, with sources)

- Front-load every heading and paragraph; the first two words carry the gist; the most important point sits in the first two paragraphs. [NN/g F-pattern 2017]
- Sentences average 15 to 20 words, none over 25; paragraphs of five sentences or fewer; Hemingway grade 9 or lower; vary sentence length on purpose. [NN/g 2017; GOV.UK; Provost 1985]
- Specificity on every line: does it bring an image to mind? A named street, a time of day, a number, a gesture, or the couple's own words replace any abstraction. [Wiebe 2017]
- One idea per line. Three features in one sentence lose to one. [Wiebe 2017]
- Precise numbers beat rounded ones ("550+ five-star reviews", "two witnesses", "from £1,400"). [Copyblogger 2007; Unbounce 2014]
- Testimonials: specific, short, signed, with a photo where the layout allows; keep one that says who this is not for. [Copyhackers TEASE; Unbounce 2014; CXL eye-tracking]
- One direct call to action per page, repeated; transitional ones only for readers not ready; never place the direct CTA before the reader has what they need to act. [Copyhackers RAD; CRE removing-CTA]
- Title tags 50 to 60 characters, primary phrase first, brand last after a dash, no repeated terms, unique per page. [Zyppy 2026; Google title-link doc; Orbit Media 2025]
- Meta description: one or two specific sentences unique to the page with the primary phrase and the most relevant point; Google rewrites about 63%, so the first on-page paragraph must also read as a snippet. [Google snippet doc; Ahrefs 2020]
- One primary phrase per page; secondary phrases as natural variants in H2s and body, each where a reader would say it; no city lists, no repeated variants. [Google spam policy; Mueller 2023; Adventure Instead 2025]
- Style words couples understand (UK): documentary, unposed, natural, as it happens, fly-on-the-wall. Photographer jargon (reportage, photojournalistic, "documented") is not the couple's language. [Bridebook 2026; Guides for Brides 2026; Sansom 2021]
- Third-party text (a client's clause, a competitor's page, a template email) is a requirements list, never a skeleton. [Quality log 8 and 24 Aug 2026]
- Contracts, proposals and pricing lead with what is committed to; no negative-framed clauses. [Quality log 8 Aug 2026]
- British spelling; first person "I" for Hadi; no emojis on the website or in email.

---

## 4. The deliverable: a copy deck

Every piece ships as one markdown file (plus HTML for client emails, with a copy button, never raw markdown) containing, in this order:

```
READ RECEIPT: files, line ranges, one quoted line each
REGISTER: lead source and play
VOC FILE: verbatim quotes, tagged
H1 TEST: keyword / reason
SEO FIELDS: title (chars), description (chars), H1, primary phrase, secondary phrases with the block each sits in, internal links in and out with anchors
BLOCKS: for each block: id (element id or section name), purpose, old word count, new text, new word count, fit note, rationale, trace keys
TRACE TABLE: line, key
FACTS USED: fact, source
FACTS NEEDED FROM HADI: fact, which block it blocks
SELF-CHECK: copy_check result pasted; sweeps run; cross-out test result; read-aloud note; ledger items tested
```

For web pages the deck maps to the page's existing text elements (ids from the rebuild HTML) so the swap tool can apply it. For client emails the HTML file is the deliverable and the markdown is the record.

---

## 5. The standing-instruction ledger

Every correction Hadi gives on copy is added here the same day, with the date, and the self-check in every deck lists which ledger items were tested. The ledger lives in `.claude/agents/shared/copywriter.md` (section "Ledger").

---

## 6. Evidence gaps (say so when it matters)

No controlled test isolates "naming the audience in the headline"; it is clarity practice, not a measured lift. No controlled study on pricing visibility versus bookings. Style-word preference data is platform-reported (Pinterest, Zola) with method unstated.

## 7. Layout check before any page ships (added 6 Dec 2026)

The site's pages are fixed-position text boxes. New text that is longer or shorter than the old text breaks the layout in two ways: text taller than its box runs into the next element; text much shorter than its box leaves a gap. Both happened on the homepage on 6 Dec and the box-to-box overlap check missed them. Before any page ships, run from the scratchpad with puppeteer-core installed (node + Chrome):
- `node tools/fit_text.js <url> 1440` and `412`: flags OVERFLOW (text taller than its box) and SLACK (box mostly empty). Run the same on the OLD page and diff; fix only what is new.
- `node tools/fit_blocks.js <url> 1440` and `412`: box-to-box overlaps within a block.
- `node tools/fit_measure.js <url> sid1,sid2`: exact box and text heights in layout units, for writing CSS corrections (font-size for overflow; `top` for gaps), appended to the page's stylesheet in both media queries, with the stylesheet version bumped in the page.
- `node tools/fit_links.js <url>`: every link inside page text with its colour and the background behind it; LOW CONTRAST rows are fixed with a CSS rule on that element (`a{color:inherit}`) before shipping. Added after two links on the homepage's dark couples block rendered dark on dark (6 Dec).
- `node tools/fit_gaps.js <url> 412 > new.json` and the same on the OLD page: per section, every element's top and bottom and the gaps between them; compare the two (the 8 Dec generator at `projects/photography/08-12-26/tools_gapfix.py` writes the `top` and section-height corrections from the diff). Added 8 Dec 2026 after Hadi found empty gaps on his phone that the three checks above had passed: shorter paragraphs leave their old box height behind, and nothing above measures the space between boxes.
Screenshots of the changed blocks at 1200 and 412 are part of the deck's self-check, and the 412 set is read section by section, not sampled.
