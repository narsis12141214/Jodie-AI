# Copy deck: the thank-you page (`/thank-you`)

Copywriter, 17 Dec 2026. Workflow A (web page), new page built by Jodie from `rebuild/contact.html` (prep doc section 8). Gate 1: prep doc GREEN-LIT 17 Dec (Hadi's answers verbatim in section 9). Gate 2: not applicable, the page is noindex and outside the sitemap (prep section 5, Jodie's decision as orchestrator on the SEO Expert's data: a form-confirmation page has no search role); no keyword table; every heading "label only". Gate 7 satisfied the same way. No HTML build; Jodie applies this deck.

---

## READ RECEIPT

| File | Lines | One line quoted |
|---|---|---|
| `.claude/agents/shared/copywriter.md` | 1-99 | "A missing fact blocks the block." |
| `.claude/skills/copy-playbook/SKILL.md` | 1-109 | "Every headline and sentence carries a key" |
| `.claude/skills/copy-playbook/voice-refined-dreamer.md` | 1-75 | "I am warm, but I am not gushing." |
| `.claude/skills/copy-playbook/banned-words.md` | 1-79 | "Not an absolute prohibition. These words are banned as crutches" |
| `references/copy-failure-audit.md` | A (L9-29), D (L57-69) | Root cause 6: "Invented or unverified facts" |
| `references/expert-copywriting-canon.md` | 1 to 3 (L7-157) | Sansom: "Show. Don't tell." |
| Maddie, `Wedding Inquiry-to-Booking Email Templates - All Brand Voices.md` | L79-110 (thank-you page; Version 2 applies) | "If you are not sending an automated email reply to couples when they fill out your contact form, this is the 'Thank-You Page' template to use" |
| Maddie, `Market - Contact Page Copy _ Flow Template ...md` | L160-172 | "Confirmation their inquiry went through" |
| `projects/photography/17-12-26/prep-thank-you-page.md` | L1-60 | Hadi: "yes, 24 to 48 hours. It is. Let's go for hello@hadiphotographylondon.com." |
| `projects/photography/28-05-26/brand-foundation-draft.md` | §6 L152-160, §7 L343-366, §8 header, §9 locked note L402 | Locked CTA: "Begin with a message" |
| `projects/photography/story-bank.md` | L267-321 (review catalogue) | #12: "it took faith and trust to hire a random person from another country" |
| Inquiry emails in the repo | `12-08-26/email-steva-inquiry-reply.md` L14; `22-08-26/email-selina-inquiry-reply.md` L1-8; `04-09-26/email-michael-carly-inquiry-reply.md` L1-6 | Steva: "Your original form message landed in our spam folder" |
| Guide H1s (rebuild) | the three `blog/<slug>/index.html` | "How to Elope in London: The Complete Guide (2026)" |
| `rebuild/404.html` | title | "Page not found | Hadi Photography London" |

Canonical price files not read for this deck: the page carries no price or inclusion (prep section 6).

## REGISTER

Inbound, hot (prep section 1). The couple pressed submit seconds ago, most likely on a phone. Short play: confirm, set the reply time, give one fallback, give something to read. Nothing sold, nothing asked except the fallback email if the reply is late.

## VOC FILE

No review speaks about the enquiry stage (prep section 4). What couples show at this stage, from the repo:
- Anxiety (did it arrive, will they hear back): Steva's form message landed in spam and she had to email again (`12-08-26` L14). This is why the spam line and the written-out address are on the page.
- Anxiety (trusting someone they have not met): review #12, "Being from the USA, it took faith and trust to hire a random person from another country." Answered by the plain promise of a reply from Hadi himself, with a time.
- Desire (direct answers): Michael and Carly asked four direct questions, availability, pricing, photograph count, turnaround (`04-09-26` L5). Couples at this stage want specifics, so the page gives a number of hours, not "soon".
- Motivation (reading before they book): the three guides are the questions couples ask before booking, in Hadi's own published words.

## H1 TEST

Not applicable: noindex, label only. (The heading is a confirmation, not a search heading.)

## SEO FIELDS

- Title: **Thank you | Hadi Photography London** (35 characters). Brand last, the site's pattern for utility pages (404: "Page not found | Hadi Photography London"). Alternative: "Message received | Hadi Photography London" (42).
- Meta description: none (noindex).
- Robots: noindex; outside `sitemap.xml` (prep section 5 and 8).
- Headings: `intro_4` = label only. `intro_5` lead-in = label only (styled as a paragraph, not a heading).
- Primary and secondary phrases: none.
- Internal links out (3), anchors from each destination's H1, none carrying the homepage's "London wedding photographer" phrase (8 Dec cannibalisation guard):

| Anchor | Destination | Destination H1 words carried |
|---|---|---|
| London couples photography | /blog/london-couples-photography-everything-you-need-to-know-before-booking-a-shoot-2026-guide/ | "London Couples Photography" |
| How to elope in London | /blog/london-elopement-photographer-the-complete-guide-to-eloping-in-london-2026/ | "How to Elope in London" |
| How to choose a wedding photographer | /blog/london-wedding-photographer-how-to-choose-the-right-one-for-your-day-2026-guide/ | "How to Choose a Wedding Photographer" |

- Internal links in: the Dubsado form redirect only.

## BLOCKS

### `<title>`
- Old: new page. New: **Thank you | Hadi Photography London**. 35 characters.
- Rationale: plain, matches the 404 page's pattern; the tab label a couple sees if they switch away.
- Trace: P5, T4.

### `intro_4` (heading, label only)
- Purpose: confirm receipt in the first two words a thumb sees.
- Old word count: new page (the contact page's element is replaced, not edited).
- **PICK: Your message has reached me** (5 words, 27 characters)
- Alternative A: I have your message (4 words, 19 characters)
- Alternative B: Your message has arrived (4 words, 24 characters)
- Fit: the stylesheet sets uppercase; 27 characters breaks into two short lines at 412 ("YOUR MESSAGE HAS / REACHED ME"). Alternative A is the shortest if the box is tighter than expected.
- Rationale: "message" echoes the locked CTA they have just acted on ("Begin with a message"), so the page continues the same thought. "Reached me" says received and says who has it, in one phrase; Hadi's own reply is the promise of the page. Plain enough to read on a phone in one glance; no gushing (voice: "warm, but not gushing").
- Trace: M1, BF1, V1.

### `intro_3` (paragraph)
- Purpose: Maddie's second part, the next step and when they will hear back, plus the fallback.
- Old word count: new page.
- **PICK (44 words):**

  Thank you for writing to me about your plans. I will reply to you personally within 24 to 48 hours. It can land in spam or promotions, so please look there too. If nothing has arrived by then, write to me directly at hello@hadiphotographylondon.com.

- Alternative (44 words): Thank you. Within 24 to 48 hours you will have a reply from me, written by me for the two of you. If it is not in your inbox, look in spam or promotions. Still nothing by then? Write to me directly at hello@hadiphotographylondon.com.
- Fit: 44 words, one paragraph, inside the 40 to 55 range; shorter than the contact page's current `intro_3`, so the box will run short at 412: Jodie's `fit_gaps.js` pass applies. The address must be a `mailto:` link (tap to write); it is 31 characters with no spaces, so check it does not overflow the box at 412 (allow a break or reduce letter spacing on that link if it does).
- Rationale: opens with thanks in Hadi's register (Maddie's Version 2 pattern: confirm, then the timing, then spam, then fallback; her words not used). "Personally" answers the trust anxiety (VoC #12) and is the fact Hadi gave. "It can land" states a possibility, not a claim about his email history (Maddie's point; Steva's spam case). The fallback uses Hadi's address, written out. No inbox email is promised because none is sent (Hadi, 17 Dec). Four sentences, longest 13 words.
- Trace: H1, H2, H3, M2, M3, VoC-A1, VoC-A2.

### `intro_5` (new element: lead-in and three links)
- Purpose: Maddie's third part, something to do in the meantime.
- Old word count: new element.
- **New text:**

  Three guides to read while you wait:
  - London couples photography
  - How to elope in London
  - How to choose a wedding photographer

- Word count: lead-in 7; anchors 3, 5 and 6. Element total 21.
- Fit: a short line plus a three-item list; links styled as the site's text links (check contrast with `fit_links.js`, the 6 Dec rule).
- Rationale: "three guides" tells the reader what they are getting before they tap; "while you wait" ties it to the reply time above. Order as Hadi gave it (couples, elopement, wedding). Anchors are short and carry the destination H1's words (anchor rule, 18 May 2026); the wedding anchor drops "London" to keep the homepage phrase off it.
- Trace: H4, M4, A1.

**Page total (picks): 70 words** (heading 5, paragraph 44, lead-in 7, anchors 14). Inside the 60 to 90 target.

## TRACE TABLE

| Line | Key |
|---|---|
| Title | P5 (prep section 5, title proposed there); T4 (404 page title pattern) |
| Your message has reached me | M1 (Maddie: "Confirmation their inquiry went through"); BF1 (locked CTA "Begin with a message", decisions 2026-06-04); V1 (voice limits) |
| Thank you for writing to me about your plans. | M2 (Maddie Version 2 opens with receipt and thanks; pattern only); V1 |
| I will reply to you personally within 24 to 48 hours. | H1 (Hadi 17 Dec: "within 24 to 48 hours"; second round "yes, 24 to 48 hours. It is."); M2 ("when they'll hear back from you personally"); VoC-A2 (review #12) |
| It can land in spam or promotions, so please look there too. | M3 (Maddie pro tip on spam and promotions folders); VoC-A1 (Steva, form message in spam, 12 Aug) |
| If nothing has arrived by then, write to me directly at hello@hadiphotographylondon.com. | H2 (Hadi 17 Dec: "If they didn't hear back after that time, we prompted them to send an email directly"); H3 (Hadi 17 Dec: "Let's go for hello@hadiphotographylondon.com") |
| Three guides to read while you wait: | H4 (Hadi 17 Dec: "send them to add three guide links"); M4 (Maddie: "Something for them to do in the meantime") |
| London couples photography / How to elope in London / How to choose a wedding photographer | H4; A1 (destination H1s, rebuild, 17 Dec; anchor rule 18 May 2026; cannibalisation guard 8 Dec) |

## FACTS USED

| Fact | Source |
|---|---|
| The form redirects here; no automatic email is sent | Hadi, 17 Dec, prep section 9 |
| Hadi replies within 24 to 48 hours | Hadi, 17 Dec, prep section 9 (both rounds) |
| Fallback: email directly if nothing arrives by then | Hadi, 17 Dec, prep section 9 |
| Address: hello@hadiphotographylondon.com | Hadi, 17 Dec, prep section 9 (second round) |
| Three guides, order couples, elopement, wedding | Hadi, 17 Dec, prep section 9; URLs and titles per dispatch, verified live 17 Dec |
| Guide H1s | rebuild `blog/<slug>/index.html`, read 17 Dec |
| Page is noindex, outside the sitemap | prep sections 5 and 8 |

## FACTS NEEDED FROM HADI

None. No block is blocked.

## SELF-CHECK

**copy_check**, run on the copy only (title, picks and alternatives) at `/private/tmp/claude-501/-Users-hadi-Developer-Jodie-AI/c1e7e74f-83a6-4d71-9c4e-7679ffa4dd4d/scratchpad/thank-you-copy.md`, command `python3 tools/copy_check.py <file>`:

```
Sentences 18, words 129, average sentence 7 words, longest 20.

## PASS (blocking checks)

## Warnings
- ALL-CAPS words: ALTERNATIVES
```
(The one warning is the scratch file's own section label, not copy.) The deck file itself was also run with `--deliverable`; result pasted below.

Deck, `python3 tools/copy_check.py projects/photography/17-12-26/copy-deck-thank-you.md --deliverable`:
```
## PASS (blocking checks)

## Warnings
- sentence(s) over 25 words: all in the deck's tables and notes, none in the copy
- ALL-CAPS words: the deck's section labels only
```

**Sweeps**
- Clarity: a phone reader gets received, when, where to look, what to do, in that order.
- Voice and tone: first person, warm, short; read aloud, nothing a couple would hear as a brochure.
- So what: every line answers one of the three questions the couple has after pressing submit.
- Prove it: the hours are a number; the address is written out.
- Specificity: "24 to 48 hours", "spam or promotions", the full address, three named guides.
- Heightened emotion: kept low on purpose; the warmth is in "thank you", "personally" and "please".
- Zero risk: the fallback removes the fear of being missed.

**Cross-out test:** the heading and paragraph are generic in shape by necessity (every thank-you page confirms receipt); what makes them Hadi's is the reply time, his address and his three guides. Accepted for a utility page.

**Read aloud:** passes; no sentence over 13 words in the picks.

**Must-not list (prep section 6 and the dispatch):** no exclamation marks, no em dashes, none of the dispatch's banned openers or crutches, no audience line, no price, no collection, no call, no planning step beyond the reply, no inbox-email claim, no echo of the 404 page or the contact page's old lines. Checked.

**Ledger items tested:** 2026-04-13 (no em dashes); 2026-04-09 (no banned sales phrases); 2026-05-13 (no inferred terms: only Hadi's stated facts); 2026-06-02 (emotional lead, no credentials); 2026-06-04 (Refined Dreamer, no mixing); 2026-06-12 (method not mentioned); 2026-08-08 (positive framing); 2026-09-04 (no ground conditions); 2026-09-21 (no pre-booking call, no "next step" phrasing); 2026-12-06 (no audience line; Maddie's lines used as pattern only).
