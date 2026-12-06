# Copy deck: internal-link package for the homepage refocus

Copywriter agent, 6 Dec 2026. Module: `06-12-26/copy-link-package.py` (RAW = 7 exact-match entries, page named above each; NEW = text for the check). Card label changed directly in `06-12-26/copy-homepage.py` line 116. Nothing live, nothing in `27-11-26/rebuild/` changed. Each RAW old string verified to occur exactly once in its page.

## Read receipt (short)
- `.claude/agents/shared/copywriter.md` (full): "A missing fact blocks the block."
- `copy-playbook/banned-words.md` (full): "documentary when it names the photography style" (exempt).
- `copy-playbook/voice-refined-dreamer.md` L1-80: "Specific over abstract."
- `copy-playbook/SKILL.md` §1 gates.
- SEO brief for this piece: `06-12-26/seo-audit-homepage-preview.md` item 24 (L47), item 31 (L82), Recommendation 2 (L111-123): "one in-body link to / with a wedding phrase from the elopement page, about page, pricing page and wedding guide (vary the wording)".
- Homepage deck/module as the locked context: `copy-homepage.py` L13 "Small weddings, relaxed days, and help from the first hour to the last."; L112 "None of it staged."
- Gate 1 (prep doc): covered by the homepage brief `prep-homepage-brief.md`; these are link sentences inside that ship. Hadi still signs off the four sentences (Rec 2: "Hadi signs off the sentences under the copy protocol").

## 1. Four in-body links to `/`

| Page | Element | Anchor | Added sentence | Why here | Trace |
|---|---|---|---|---|---|
| Elopement (`elopement-photography-london.html`) | `answer-5_0`, FAQ 04 "How many guests can we have?" (26w → 38w; accordion, no fit risk) | London wedding photography | For a fuller wedding with family and friends, see my London wedding photography. | The answer already says "more is fine"; a reader with a bigger guest list wants the wedding page next | answer-5_0 (locked 6 Dec); homepage hero `copy-homepage.py` L13-14 |
| About (`about.html`) | `our-approach_1`, "My Story" (38w → 64w, FIT +68%, check box height in preview) | documentary wedding photographer in London | Today I am a documentary wedding photographer in London, for small weddings and relaxed days, with help from the first hour to the last. | The paragraph ends at wedding photography; this is where the story arrives today | homepage tagline L13 and L14 "I'm Hadi, a documentary London wedding photographer"; ledger 6 Dec (help conveyed with "documentary") |
| Pricing (`london-elopement-packages.html`) | `offer-1_3`, "London Micro Wedding Photography" (56w → 75w, FIT +34%) | London wedding photographer | If you are planning a wedding rather than an elopement, start with how I work as a London wedding photographer. | Only wedding-with-guests paragraph on a page about elopements | Rec 2; homepage is the wedding page (audit item 38) |
| Wedding guide | §1 "What to Look for Instead", first paragraph (body text, flows) | documentary wedding photography | To see real London weddings as I photograph them, start with my documentary wedding photography. | The paragraph tells readers to ask for real weddings; the link answers it | guide §1 own line "a styled shoot has no friction. Real weddings do."; homepage L112 "None of it staged." |

Note: the about and pricing paragraphs keep their old retired wording ("magic", "storytelling", "intimacy", "timeless"); only the added sentence is new and checked. Those pages are still due their own rewrite.

## 2. Homepage resource card (copy-homepage.py L116)
"Choosing a London wedding photographer" → **"How to choose your wedding photographer"** (6 words; old element 5w, FIT +20%). No "London wedding photographer"/"wedding photographer london". Names the question the guide answers. Supersedes the deck row 19 suggestion ("How to choose a wedding photographer in London", 8 words, over fit).

## 3. Wedding guide title, og:title, H1
- Old: "London Wedding Photographer: How To Choose The Right One For Your Day (2026 Guide)"
- New title, og:title and H1: **"How to Choose a Wedding Photographer in London (2026 Guide)"** (59 characters). Pattern of "How to Elope in London: The Complete Guide (2026)"; the question first, "wedding photographer in London" later, not the homepage's exact primary.
- URL kept. For the ship step, not in RAW: the same old title also sits in the guide's JSON-LD (L104, L113, L129, L144; L113 and L144 identical strings) and the comment form's hidden `title` input (L256). Set them to the new title so schema and H1 agree; re-run `schema_fix.py` only if it preserves them.

## 4. Sitewide menu label (no entry)
"ELOPEMENT / wedding photography" → **"London elopement photography"** confirmed, same wording as the menu item already fixed on 28 pages. Ship step: find-and-replace on the 26 pages.

## Facts used / needed
Used: small weddings, relaxed days, help all day, documentary style (homepage module, locked 6 Dec); "around 30 is typical" (elopement FAQ, locked). Needed from Hadi: sign-off on the four sentences.

## Ledger tested
2026-04-13 no em dashes; 2026-06-04 Refined Dreamer; 2026-06-12 method not taught; 2026-12-05 "documentary" as the style word; 2026-12-06 documentary never reads as left alone (about sentence carries "with help"); 2026-12-06 audience named plainly (no abstract audience line used).

## Self-check: copy_check output
```
# copy_check: projects/photography/06-12-26/copy-link-package.py

Sentences 6, words 88, average sentence 15 words, longest 24.

## PASS (blocking checks)

## Warnings
- 'I/we' (5) outnumber 'you' (2); Maddie's audit: talk to the couple
```
Warning accepted: four of six lines are link sentences that name Hadi's own work by design; three still address "you".
