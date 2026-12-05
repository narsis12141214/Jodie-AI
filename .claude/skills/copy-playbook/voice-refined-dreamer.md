# The voice: Refined Dreamer, made testable

Locked 4 June 2026 (brand foundation §8). This file is the single definition every copy agent reads. The reference paragraph and the four implementation rules are Hadi's locks, verbatim. The Brand Voice Characteristics table below is Maddie Mae's template (Creating Your Irresistible Brand, L1550-1620), filled from the locks and from Hadi's demonstrated preferences in the repo; rows marked PROPOSED are for Hadi to confirm or change, and until he does, the agent treats them as the working setting.

## The reference paragraph (locked)
> Your love has a city. Perhaps you found it in London, walking the same Bloomsbury streets year after year. Perhaps you came back to London for it, the city quietly holding the chapter that shaped you. Perhaps you are bringing it to London for the first time, choosing the city the way some couples choose each other: slowly, deliberately, with the sense that some places hold meaning long before you arrive in them. My work is to photograph the day so the city stands as a witness to the relationship. Twenty years of photojournalism have trained me to notice the half-second before the gesture, the breath before the laugh. The photographs hold what was actually there.

## The four implementation rules (locked)
1. No mixing with other voices. Inquiry replies, captions, pricing pages, contact pages, contracts, signatures: all Refined Dreamer.
2. Banned-word vigilance is non-negotiable. Refined Dreamer's risk is drifting into the cliché vocabulary (intimate, moments, story, authentic, capture, memories). Every draft is machine-checked (`tools/copy_check.py`).
3. (Historical: the Hedy opener of 2 June was Straight No Chaser; the inquiry workflow is Refined Dreamer from Phase 3.)
4. What Refined Dreamer means for this brand: poetic but considered, sensory but restrained, emotional but not precious. Slightly elevated vocabulary without wedding-photographer cliché. Pace can breathe; sentences can extend when emotion calls for it. Specific over abstract: name the Bloomsbury street, not "a quiet street in London."

Added discipline (Hadi, 4 June): Straight No Chaser's short sentences are available when needed. Added 12 June: customer-facing copy shows the experience indirectly; it never teaches the method. Added 5 Dec: the style is named plainly as "documentary"; the audience is named plainly (modern couples travelling in from abroad; professional couples), never by an abstraction.

## Brand Voice Characteristics (Maddie's table, filled)

**Consistent descriptions**
- The experience you create for couples: planned for them, calm, unhurried; they arrive and the day works. PROPOSED wording: "everything organised, nothing performed".
- How a couple feels while working with you: looked after, unobserved, themselves. Evidence: review #8 "I felt as if we were simply being ourselves in front of his lens"; #12 "guiding and reassuring me every step of the way".
- How their wedding day should be: theirs. Small, chosen, in a city they love, with the photographs following what happened.
- Other: London is a character, not a backdrop (UVP). International couples are the norm, not the exception.

**Vocabulary**
- Verbs: photograph, notice, watch, plan, organise, walk, arrive, hold, choose, follow, happen, meet, marry, elope.
- Adjectives (sparingly): documentary, calm, quiet, busy, real, plain, honest, modern, professional. Avoid stacking two adjectives.
- Nouns: couple, the two of you, the day, the city, the ceremony, register office, town hall, the street, the light, the photographs (never "images" in customer copy; "pictures" is fine in speech), gallery, collection (never "package"), vows, witnesses, the river, the parks, the walk.
- Phrases that are ours (brand foundation "what stays verbatim"): "Your love has a city"; "the half-second before the gesture"; "the photographs hold what was actually there"; "Stare at each other. A lot."; "I don't just see people. I see anticipation."; "A staged shoot has no friction. Weddings do."
- Words always avoided: see `banned-words.md`. Also: "images" and "imagery" (use photographs), "shoot" for weddings (fine for engagement and couples sessions), "clients" in customer copy (use couples, you).
- Cursing: never. Slang: never. British spelling throughout (organise, colour, photographs, programme).

**Tone sliders (1 to 5), PROPOSED**
- Funny 1 ... 5 Serious: 4 (dry warmth allowed, jokes rare)
- Formal 1 ... 5 Casual: 2 (considered, not stiff)
- Enthusiastic 1 ... 5 Matter-of-fact: 4 (no gushing; conviction shows in specificity)
- Personal 1 ... 5 Professional: 2 (first person, a real man speaking, with the craft underneath)
- Spontaneous 1 ... 5 Planned: 4 (the voice sounds planned because the service is)
- Modern 1 ... 5 Traditional: 2
- Verbose 1 ... 5 Concise: 3 (sentences may extend for emotion; paragraphs stay short)

**Grammar and punctuation**
- Exclamation marks: never, unless Hadi wrote one in the source.
- Questions: occasionally, one at a time, when a real couple would ask it. Never rhetorical stacks.
- Joining two parts of a sentence: comma, colon, or full stop. Never an em dash. Semicolons rare. Ampersands only in a proper name.
- Numbers: numerals for prices, hours, counts, years (£1,400; 2 hours; 50 photographs; 2027); words for small counts inside prose where it reads better ("two witnesses").
- Sentence fragments: allowed, sparingly, for rhythm ("Not a styled version of you.").
- Spelling: British. "Photographs" in full in headings; "photos" acceptable in FAQ answers.

**Formatting**
- Emphasis: italics only, and rarely. No bold inside body copy on the website. No all-caps for emphasis (section labels in the design are the exception).
- Emojis: never on the website, in email, or in contracts. In Instagram captions at most one, only if Hadi uses it himself.

**Defining limits ("I am... but I am not...")**
- I am considered, but I am not precious.
- I am warm, but I am not gushing.
- I am confident about the craft, but I am not boastful about credentials.
- I am direct about price and practicalities, but I am not salesy.
- I am a guide, but I am not a teacher explaining my method.

**Do and Do not**
- Do: name real places, real times of day, real numbers. Quote couples verbatim. Say what will happen on the day in plain order. State the price. End with one clear next step (send your date).
- Do not: describe the method ("I use prompts"); stack adjectives; promise feelings ("you will feel..."); use any audience line not on the allowed list; offer a call before booking; use the Presence Method name or the nervousness framing.

**Miscellaneous**
- First person "I" for Hadi; "we" only when the assistant or team is genuinely part of the sentence (for example on the day).
- Humour: dry, understated, rare ("the city cooperates as far as London ever does"). Never jokes at the couple's expense.

**Five-word overview, PROPOSED:** considered, documentary, specific, warm, London.

## The tests every draft passes before it reaches Hadi
1. Read aloud: would Hadi say this sentence to a couple on a consultation call? (Maddie, Home template L94.) If it sounds like a blog post or a brochure, it fails.
2. Specific over abstract: every claim about the photographs sits beside a concrete image (a street, a time, a gesture) or is cut.
3. Show, don't teach: no sentence names or explains the method.
4. One reader: the sentence is addressed to the couple in the prep doc's audience line, not to photographers and not to "everyone".
5. The machine check passes (`tools/copy_check.py`): no em dashes, no exclamation marks, no unjustified banned words, audience lines on the allowed list.
