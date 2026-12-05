# Audit: why customer-facing copy keeps failing Hadi's review

Internal, read-only audit of the repo, 6 Dec 2026. Paths relative to the repo root. This file is part of the copywriter agent's canon: it is the list of failure classes the agent's gates exist to make impossible.

**Headline finding.** The 20 June protocol (CLAUDE.md, Customer-Facing Copy Protocol) describes the right gate but has no enforcement mechanism in any agent file: no agent requires reading the brand foundation by path, none runs a banned-word or H1 check, none produces a trace table, and the "canonical" brand foundation file itself carries pre-lock drafts in sections 4, 9, 10 and 11 that contradict the locked decisions. Six copy agents carry five different banned-word lists, three different positions on "cinematic", four different descriptions of the voice, and four references to a copywriter file (`photography/copywriter.md`) that does not exist. The quality log shows 24 copy-related entries; the rule added after each was followed by a recurrence of the same class in 7 of 10 groups.

---

## A. Failure taxonomy (memory/quality-log.md)

24 copy or drafting entries out of 36. Line 48 of the log holds five concatenated entries (04 Sept, 11 Sept, 14 Sept x2, 21 Sept), cited as L48a-e.

| # | Root cause | Count | Entries | Rule added | Broken again? |
|---|---|---|---|---|---|
| 1 | **Drafted from memory instead of the source documents** (Maddie template, brand foundation, Hadi's demonstrated practice) | 4 logged + 1 session-log only | 06-08 L42: Block 2 drafted without reading the Home Page template. 06-12 L43: "no one is directing you" premise never checked against the brand foundation. 09-21 L48e: pre-booking call offered because Maddie's template says so, when four prior Hadi replies showed the opposite. 12-05 L54: 118-block elopement page drafted without the templates or keyword research. Session log 06-23: Maria reply drafted from memory. | Read the matching Maddie template first (L42); verify premise in brand foundation + story bank (L43); no pre-booking call (L48e); keyword table, cannibalisation, intent, competition, meta, outline, copy, in that order (L54) | **Yes.** L42 rule (8 June) broken 23 June and again 5 Dec on the same template class. |
| 2 | **Feature-led or credential-led when emotional needed** | 1 | 06-02 L41: three UVP drafts led with "twenty years of photojournalism"; Hadi: "don't touch the client's heart". | First drafts lead emotional, credentials back | Adjacent recurrence 12-05: the H1 carried neither a reason nor a style word. |
| 3 | **Cliché, trope or abstraction in place of the couple's words** | 4 logged + 2 unlogged | 04-08 L29: "Love that you're keeping the seasonal momentum going". 04-09 L31: "genuinely impressive", "No pressure", "Free". 06-08 L42: banned list misread as absolute. 12-05 L54: "photographs to be about them... means nothing to a couple". 6 Dec: "magazine-style photographs", "for couples who think differently". | Compliment ban (L29); reminder (L31); banned list recalibrated to anti-crutch (decisions 2026-06-08) | **Yes.** 04-08 to 04-09 next day; 12-05 to 6 Dec next day. |
| 4 | **Teaching the method instead of showing it** | 1 | 06-12 L43: "the direction I give is different. It is not a pose. It is a prompt." Hadi: "That's not how I talk to my couples." | "Would Hadi say this on a consultation call?" test | **Yes, unlogged.** Withdrawn 5 Dec draft: "Real reactions, not held poses", "Direction that feels like conversation", "No stiff poses, and no one telling you to look natural", despite its own prep doc saying "Show it". |
| 5 | **Template or third-party language forwarded instead of built from our evidence** | 4 | 08-08 L45: "NO TRIAL PERIOD" clauses forwarded from the Heny template. 08-24 L47: licence clause mirrored the videographer's skeleton. 09-14 L48c: volume tiers for a restrained specialist. 09-21 L48e: Maddie's consult-call step. | Positive framing only (L45); third-party text is a requirements list (L47); volume is a positioning decision (L48c) | **Yes.** 08-08 to 08-24 in 16 days; Hadi: "I see them happening again and again and again". |
| 6 | **Invented or unverified facts** (offer terms, local conditions, products, premises, defects) | 5 | 05-13 L35: discounts Hadi never offered. 05-14 L36: brand animation called a broken H1. 09-04 L48a: "the mews are silent" at Tower Bridge. 09-21 L48e: two invented videography options. 11-03 L50: seven-hour plan built on an unasked question. | Confirm terms per deal; confirm intent; ground conditions from Hadi only; do not invent products; resolve unknowns first | **Yes.** Same class, new fact type each time. Withdrawn 5 Dec draft: "I photographed wars, natural disasters" is in no source (story bank says "dangerous zones"); the 29-day notice claim had no cited source. |
| 7 | **SEO absent or basics missed in copy** | 7 entries | 04-01 L22/23/25; 04-13 L34; 05-07 L32; 05-18 L37; 06-08 L42; 08-22 L46; 12-05 L54. | Keyword in first 100 words; meta block; pre-publish checklist; anchor rules; playbook gates; template order | **Yes, six times.** CLAUDE.md's protocol still lists SEO prep as only "H2 keyword, secondary keywords, current ranking position". |
| 8 | **Wrong register or position conceded** | 2 | 07-23 L44: small-studio register for an enterprise buyer. 09-14 L48d: apology conceded a sound recommendation. | Enterprise register default; hold the position | Not re-logged; agency/copywriter.md has no register rule. |
| 9 | **Standing instruction ignored after being given** | 4 | 04-09 L31 (banned phrases). 04-13 L33 (em dashes). 08-08 L45 ("we've discussed this a lot before"). 10-20 L49 (markdown emails twice). | "Write it down the first time" | **Yes.** 10-20 is itself the second occurrence. |
| 10 | **Canonical drift carried into copy** | 1 logged + live | 05-14 L36: retired tier names on the live homepage. Live today: agency/copywriter.md lists Starter £297 / Growth £597 / Business £997, which me.md marks dead. | Same-day audit after a canonical change | **Yes.** The agent file was never audited. |

Observations on the log itself: its own rule says "if the same error recurs after a rule was added, the rule was written wrong; rewrite it". Every recurrence was met with an added rule. The patterns table was last updated 8 June. CLAUDE.md declares the pattern "structurally addressed"; L54 shows it was not. Hadi's 6 Dec reactions were recorded nowhere until this audit.

---

## B. Existing agents: gaps and contradictions

| Agent | What it has | What it lacks or gets wrong |
|---|---|---|
| photography/master-copywriter.md (editor) | Two-pass review, verdict blocks, read-aloud test | Never names brand-foundation-draft.md, story-bank.md or any Maddie file. Puts SEO after copy. "Cinematic acceptable when couples describe it" (no evidence: me.md says cinematic never appeared unprompted in 25 reviews). "Paste into WordPress" (stale). Says REJECT with nothing to check against. |
| photography/blog-copywriter.md | Names the knowledge base and story bank by path (the only one); five trigger questions; anchor rules | Never names Refined Dreamer; model sentence uses "authentically"; example reader "nervous about being photographed" (retired); tells the writer to "cite real permit requirements, real seasonal conditions", which conflicts with the rule that local conditions come from Hadi only. |
| photography/social-copywriter.md | Format templates | Example hooks use the retired nervous framing and the "no posing" trope; hashtag sets use #intimatewedding and #authenticphotography (banned). |
| photography/content-director.md | Brief templates | Points to photography/copywriter.md (does not exist); audience 25-38 vs locked ICAs; "How I help nervous couples". |
| photography/strategist.md | Reads the knowledge base first | Says the voice is not locked (locked 4 June); treats the banned list as absolute (recalibrated 8 June) and bans "documentary" (adopted 5 Dec); marks Vision, Mission, Values, UVP, Voice, Brand Story "NOT WRITTEN"; four dangling references to photography/copywriter.md. |
| agency/copywriter.md | DM, proposal and caption formats; tone check | Dead pricing (£297/£597/£997); no em-dash rule; no lead-source field; no enterprise-register rule; no positive-framing rule; no HTML-email rule; Closer forbidden phrases not mirrored. |

Cross-agent contradictions: (1) CLAUDE.md registers `photography/copywriter.md`, which does not exist, plus four more dangling references. (2) "Cinematic": banned in three files, allowed in three. (3) Five banned-word lists plus Hadi's 5 Dec list, which lived only in a prep doc. (4) Four descriptions of the voice; communication-style.md never names the locked voice. (5) Stale platform lines (WordPress/Showit). (6) Shared files every agent is told to read carry retired positioning: `shared/ica-hadi-photography-london.md` names the primary avatar "THE INTENTIONAL COUPLE" (banned word) and requires nervousness-to-ease "in all content"; `shared/presence-method-packages.md` says "The Presence Method is the named mechanism, use consistently across all copy". Both contradict the 4 June locks. `context/me.md` lines 35-40 and 57 and CLAUDE.md's "UNDER REBUILD" line are also pre-lock.

---

## C. What the brand foundation and story bank contain, and who is told to read them

**projects/photography/28-05-26/brand-foundation-draft.md.** Line 24: "Every piece of customer-facing copy traces back to THIS document." Usable locked material: UVP (L345); voice reference paragraph and four implementation rules (L379-386: "poetic but considered, sensory but restrained; specific over abstract, name the Bloomsbury street"); Primary ICA (L152-221) including occupations, "what they want family and friends thinking" (ready-made lines in the couple's register), fears, objections (L217 "We do not want this to feel cinematic or styled"); Secondary and Tertiary ICAs; differentiators summary (L12); values (L52-65); "what stays verbatim" (L453-457); combined banned list (L460).

**The file contradicts its own lock summary.** Only the header and sections 5-8 were updated after the June locks. Section 4 Specialty is the 28 May draft ("quietly nervous"); the locked text (decisions 2026-06-01) is not in the file. Section 9 Brand Story is the pre-lock draft; its Plan step 1 "A real conversation before anything is booked" breaks the 21 Sept no-pre-booking-call rule. Section 10 says "Nervousness-to-ease... stays. It gets reinforced" while L19 says retired, and keeps the Presence Method and old tagline that L19 retires. Section 11 asks "Lock Straight No Chaser?" while L365 locked Refined Dreamer. A copywriter obeying L24 and reading sections 4, 9 and 10 would reinforce exactly the framing the 5 Dec prep doc had to ban.

**projects/photography/story-bank.md.** 21 entries. Highest-yield for web copy: origin story (L81-104, "I wanted to photograph people at the start of something"); decisive moment (L124-144); pre-wedding mechanism (L147-165); staged-shoot belief (L192-215, "A staged shoot has no friction. Weddings do."); "not the hours" (L218-238); proposal rescue (L241-264); camera-shy husband (L325-347); thank-you booking (L351-369); night-before (L373-395); Josh and Catherine (L422-445, "London had a special place in their heart. It was where they met."); presence over perfection (L474-496); "Technical skill gets you hired. Emotional skill gets you remembered." (L500-527); anticipation (L564-603, "Most people notice the kiss, the hug, the laugh. I notice the half-second before that."). Review catalogue L267-321: 17 reviews, six patterns, ten power quotes. CLAUDE.md and me.md cite a "25 client review catalogue"; the 25 are not in the story bank and no agent file gives their path. Client quotes contain banned words verbatim ("authentically", "capture"); Maddie says use client quotes everywhere, so the banned-word rule needs an explicit verbatim-quote exemption, which no file stated.

**Who is told to read them:** brand-foundation-draft.md by path: no agent. story-bank.md by path: blog-copywriter only. Maddie knowledge base by path: blog-copywriter and strategist only.

---

## D. Hadi's six reactions (5 to 6 Dec) mapped to root causes

| # | Hadi | Root cause | Evidence |
|---|---|---|---|
| 1 | "we should point out a differentiation fact, like what type of photography you do" | 1 + 7 | Maddie's Home template: "main headline includes at least 1 clear reason why they should hire you over the other people in your area". The style word was already locked ("documentary", 5 Dec). |
| 2 | "'photographs to be about them' means nothing to a couple" | 3 + 4 | The couple's words were in the prep doc ("hate those touristy images... They want to be seen"). Brand foundation: "Specific over abstract". Maddie: "Would I actually SAY these things to a client on a consultation call?" |
| 3 | "drafting something out of nowhere" | 1 + 7 | The prep doc's "facts to confirm" were unresolved and the SEO brief did not exist; drafting proceeded anyway. |
| 4 | "not really keen on magazine-style photographs... double-check what Maddie offers as a sample" | 6 + 3 + 1 | "magazine-style" appears in no canonical file, no review, none of Hadi's words. Maddie's samples teach pattern, not words: keyword + one concrete reason; audience named by value or situation. |
| 5 | "We don't really suppose to say 'for couples who think differently'" | 3 + 5 | Same construction as Maddie's banned "not your average photographer", "for the wild at heart", and the old homepage H2 "for couples who want more than a photographer". |
| 6 | "I would prefer words like 'modern couples,' 'professional couples,' or 'alternative couples'" | 1 | "Professional couples" was already in Hadi's 5 Dec input and the ICA ("two demanding professional careers"). Maddie's examples name audiences concretely: "for alternative couples", "couples who value artistry and often work in the fashion industry". Locked 6 Dec: "modern couples travelling in from abroad". |

---

## E. Maddie Mae knowledge base: where the samples are, and her tests

**Files with actual sample copy:** `Brand - Creating Your Irresistible Brand.md` (specialty, UVP and success-statement examples); `Market - Home Page Copy _ Flow Template.md` (one headline example, block instructions); `Market - About Page Copy _ Flow Template.md` (one headline example); the two Inquiry-to-Booking email template files (full email bodies in four voices); `Market - Content Idea Bank.md` (example topics). Instruction-only: Contact and Pricing templates, High-Ranking Content template, Website Audit Checklist, questionnaires, interview template.

**Sample lines:**
1. Home L148: "I'm more than just an elopement photographer, I co-create your 'just us' wedding experience" (marked DO NOT COPY; it contains her own banned phrase "more than just", so her examples teach structure, not vocabulary).
2. Home L150: "Make sure your main headline includes at least 1 clear reason why they should hire you over the other people in your area that offer the same service."
3. Home L161-163: "Catchy, clever headline (question, bold statement, curiosity)... Lead with what your couple wants... This should start off like the beginning of a personal email or letter."
4. Home L169: "The myth/objection/misconception that's on your dream clients mind, in their own words."
5. About L144-145: "Headline that introduces you and uses words your clients use to describe you... EXAMPLE: Meet your elopement photographer Maddie."
6. Brand book L492: "I specialize in Portland elopement photographer for alternative couples who want to immerse themselves in the culture of the city on their wedding day and have it documented with colorful photography because I was born and raised in Portland..."
7. Brand book L514: "...specialize in upscale urban weddings and elopements for couples who value artistry and often work in the fashion industry, and I accomplish this through a highly-personalized and thorough workflow, as well as a very practiced editorial style of photography."
8. Brand book L832: "For couples who are planning joyful, family-focused backyard weddings, I am a photographer with a background in photojournalism who knows how to capture those candid moments so you can focus on what's important, spending quality time with your loved ones."
9. Brand book L1330, success statements: "an all-inclusive, done-for-you experience where you can just relax and enjoy"; "a wedding day where you're fully supported, celebrated, and can be your truest self".
10. Elopement email template L190, one idea in four voices (Straight No Chaser / Refined Dreamer / Client BFF / Hype Human): "What I love most about my job is helping couples create an elopement experience that's seamless and stress-free" / "My main job title might be 'photographer,' but I have a few other special skills up my sleeve." / "I don't believe my job starts and ends with photography, I believe I'm here to serve as your guide, problem-solver, and all-around elopement BFF." / "Listen, I know planning an elopement can feel like A LOT. But guess what?"
Also Brand book L255-262: her category vocabulary, Style of Wedding Day "Alternative... Modern... Minimalist", Style of Photography "Documentary, Editorial, Photojournalistic, Cinematic, Moody, Film".

**Her banned-word list** (Home L70-93, identical in About, Contact, Pricing): authentic, timeless, intentional, moments, memories, capture, telling your story / visual storyteller, unforgettable, documentary, stress-free, intimate, meaningful, unique, personal/personalized, connection, not your average photographer, more than just a photographer, wild at heart, for the passionately in love, adventurous / for adventurous souls, modern romantic, capture how it felt, you deserve. Framed as "avoid entirely if possible".

**Her tests:** "Read your website copy OUT LOUD... Would I actually SAY these things to a client on a consultation call?" (Home L94). Record and transcribe consultation calls; "use how you naturally talk to your clients" (L66). "Analyze your client reviews carefully and use their quotes everywhere" (L68). "Do not look at any other photographers websites" while writing (L64). Pricing Guide L32: "would it sound like you are talking to that one specific dream couple who is reading it?" High-Ranking Content: keyword table, cannibalisation, intent, competition before any outline; H1 includes the primary keyword; read aloud. Brand book L1550-1620: the Brand Voice Characteristics table (descriptions, vocabulary, words to avoid, tone sliders, punctuation including em dash, "I am... but I am not...", five-word overview). None of this had been filled in for Hadi anywhere in the repo before 6 Dec.

---

## F. Structural requirements for the rebuilt copywriter agent

1. One copywriter, one path, registry corrected (removes the dangling `photography/copywriter.md` references).
2. Hard input gate, refuse to draft: prep doc present, dated green-light from Hadi, every "facts to confirm" answered; otherwise the output is a request list.
3. Read-receipt block before any copy: files read, line ranges, one quoted line from each.
4. Per-line trace table: every headline and sentence keyed to a prep line, story-bank line, Hadi verbatim, template rule or canonical file; untraced lines deleted.
5. Audience naming only from an allowed list (Hadi's verbatim words plus ICA descriptors); any "for couples who [abstraction]" rejected.
6. H1 test printed as "keyword: ___ / reason: ___"; blank reason fails.
7. Style word fixed to "documentary" as an explicit exemption; no other style descriptor unless in Hadi's quoted words.
8. Concreteness check on every claim about the photographs; abstractions sit beside a concrete image or are cut.
9. Show-don't-teach scan: sentences that name or explain the method are replaced by a scene.
10. One banned-word file, machine-run, with exemptions (documentary; verbatim client quotes; accurate use with written justification); every other agent points at it.
11. Em dash and exclamation scan as a blocking check.
12. Voice made testable: reference paragraph, implementation rules, filled Brand Voice Characteristics table, in one file.
13. Register set from lead source and stated in the output.
14. SEO brief is an input, not a review: no web copy without keyword table, cannibalisation, intent, competition, meta and outline.
15. Internal-link rules applied to service pages too.
16. Facts register in the output: every price, inclusion, hour, legal step, delivery count, local condition and product with its source; "facts needed from Hadi" blocks the affected blocks.
17. Local conditions and craft claims from Hadi only, everywhere.
18. Third-party text is a requirements list, never a skeleton.
19. Hadi-overrides list checked against Maddie (no pre-booking call; questionnaire first; price disclosure by signal; atomic delivery; "collections" not "packages"; documentary allowed). Where Maddie conflicts, Hadi wins and the agent says so.
20. Positive-framing scan for contracts, proposals and pricing.
21. Output format locked by artefact type (client emails as HTML with copy button; web copy as a block map keyed to element ids with fit notes).
22. Standing-instruction ledger: every Hadi correction becomes a dated line in the agent file in the same session; the self-check lists which ledger items were tested.
23. Stale-source guard with the sources fixed first: brand foundation sections 4, 9, 10, 11 brought level with the June locks or marked superseded; shared ICA and packages copy notes marked; me.md and CLAUDE.md pre-lock lines updated.
24. Canonical facts by reference, never copied into agent files.
25. Mandatory self-check section in every deliverable: read receipt, trace coverage, banned-word hits, em dash and exclamation counts, H1 test, facts table, register, read-aloud note, ledger items tested. Missing section: the editor rejects by rule.
