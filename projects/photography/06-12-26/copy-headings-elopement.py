# Copy module: three NO PHRASE headings on /elopement-photography-london. Copywriter agent, 6 Dec 2026.
# Brief: 06-12-26/heading-phrase-pass.md, items E1, E2, E3 (Workflow A2: each heading carries its phrase).
# Deck: 06-12-26/copy-deck-elopement-page.md, "REVISION 5 (6 Dec, headings)".
# Format: RAW = [(exact old html, new html)]; each old string occurs exactly once in
# 27-11-26/rebuild/elopement-photography-london.html. Nothing here is live.
#
# E1, H2 our-approach-sticky_2. Old "Everything is organised before you land" (6 words, 40 chars).
#   Option 1 (PICK): "London elopement wedding photography, organised before you land" (7 words, 64 chars)
#   Option 2:        "Elopement wedding photography in London, already planned" (7 words, 56 chars)
#   Why: keeps the planning promise and "organised before you land" from the live heading; phrase as subject.
#
# E2, FAQ 08 question (open state h3 + closed state p, same text; both swapped so the toggle matches).
#   Old "08. Can we have video as well?" (7 words incl. number, 30 chars).
#   Option 1 (PICK): "08. Can we have elopement photography and videography?" (8 words, 54 chars)
#   Option 2:        "08. Do you offer elopement photography and videography?" (8 words, 55 chars)
#   Why: keeps the couple's question form and does not claim Hadi films (answer: trusted videomakers, reels add-on).
#
# E3, H3 our-approach-text_7 (item 02). Old "Where in London you can marry" (6 words, 29 chars).
#   Option 1 (PICK): "London elopement venues where you can marry" (7 words, 43 chars)
#   Option 2:        "Choosing your London elopement venue" (5 words, 36 chars)
#   Why: same claim as the live heading (where couples marry), points at venues, not "best places" (guide owns that).

RAW = [
('<h2 class="se-t sie-our-approach-sticky_2-text st-m-heading st-d-heading se-rc">Everything is organised before you land<br></h2>',
 '<h2 class="se-t sie-our-approach-sticky_2-text st-m-heading st-d-heading se-rc">London elopement wedding photography, organised before you land<br></h2>'),
('<h3 class="se-t sie-question-10_open-answer_1-text st-m-subheading st-d-subheading"><b>08. Can we have video as well?</b><br></h3>',
 '<h3 class="se-t sie-question-10_open-answer_1-text st-m-subheading st-d-subheading"><b>08. Can we have elopement photography and videography?</b><br></h3>'),
('<p class="se-t sie-question-10_close-answer_1-text st-m-subheading st-d-subheading"><b>08. Can we have video as well?</b><br></p>',
 '<p class="se-t sie-question-10_close-answer_1-text st-m-subheading st-d-subheading"><b>08. Can we have elopement photography and videography?</b><br></p>'),
('<h3 class="se-t sie-our-approach-text_7-text st-m-heading st-d-title se-rc">Where in London you can marry<br></h3>',
 '<h3 class="se-t sie-our-approach-text_7-text st-m-heading st-d-title se-rc">London elopement venues where you can marry<br></h3>'),
]

# For tools/copy_check.py (reads NEW): the three new headings.
NEW = [
("Everything is organised before you land", "London elopement wedding photography, organised before you land"),
("08. Can we have video as well?", "08. Can we have elopement photography and videography?"),
("Where in London you can marry", "London elopement venues where you can marry"),
]
