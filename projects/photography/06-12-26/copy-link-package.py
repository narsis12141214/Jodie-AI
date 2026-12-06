# Internal-link package that ships with the homepage refocus. Copywriter agent, 6 Dec 2026.
# Source: 06-12-26/seo-audit-homepage-preview.md items 24 and 31, Recommendation 2. Deck: 06-12-26/copy-deck-link-package.md.
# Format: RAW = [(exact_old_html, new_html), ...]. The comment line above each entry names its page (paths under 27-11-26/rebuild/).
# Each old string occurs exactly once in its page (checked 6 Dec against the rebuild files). Nothing here is live.
# The homepage resource-card label is changed in copy-homepage.py, not here. The sitewide menu label is a find-and-replace for the ship step (deck item 4).

GUIDE = 'blog/london-wedding-photographer-how-to-choose-the-right-one-for-your-day-2026-guide/index.html'

RAW = [
# PAGE: elopement-photography-london.html  (FAQ 04, "How many guests can we have?"; anchor "London wedding photography")
('<p class="se-t sie-answer-5_0-text st-m-paragraph st-d-paragraph se-rc">As many as feels right. Around 30 is typical for the elopements I photograph, and more is fine: the number is a guide, not a rule.<br></p>',
 '<p class="se-t sie-answer-5_0-text st-m-paragraph st-d-paragraph se-rc">As many as feels right. Around 30 is typical for the elopements I photograph, and more is fine: the number is a guide, not a rule. For a fuller wedding with family and friends, see my <a href="/">London wedding photography</a>.<br></p>'),

# PAGE: about.html  ("My Story" paragraph; anchor "documentary wedding photographer in London")
('<p class="se-t sie-our-approach_1-text st-m-paragraph st-d-paragraph se-rc">From my childhood, enchanted by the magic of cinema, to a career in photojournalism capturing the world’s darkest moments, I ultimately found true fulfillment in wedding photography, where my lifelong love for storytelling now celebrates love and happiness.</p>',
 '<p class="se-t sie-our-approach_1-text st-m-paragraph st-d-paragraph se-rc">From my childhood, enchanted by the magic of cinema, to a career in photojournalism capturing the world’s darkest moments, I ultimately found true fulfillment in wedding photography, where my lifelong love for storytelling now celebrates love and happiness. Today I am a <a href="/">documentary wedding photographer in London</a>, for small weddings and relaxed days, with help from the first hour to the last.</p>'),

# PAGE: london-elopement-packages.html  ("London Micro Wedding Photography" paragraph; anchor "London wedding photographer")
('<p class="se-t sie-offer-1_3-text st-m-paragraph st-d-paragraph se-rc">If you’re inviting just a handful of guests, I also offer London micro wedding photography. The focus remains on intimacy, while still documenting the presence of your closest family and friends. Whether it’s a registry office ceremony followed by portraits or a private dinner celebration, you’ll have a timeless record of the people who matter most.</p>',
 '<p class="se-t sie-offer-1_3-text st-m-paragraph st-d-paragraph se-rc">If you’re inviting just a handful of guests, I also offer London micro wedding photography. The focus remains on intimacy, while still documenting the presence of your closest family and friends. Whether it’s a registry office ceremony followed by portraits or a private dinner celebration, you’ll have a timeless record of the people who matter most. If you are planning a wedding rather than an elopement, start with how I work as a <a href="/">London wedding photographer</a>.</p>'),

# PAGE: GUIDE  (section 1, "What to Look for Instead"; anchor "documentary wedding photography")
('<p>Ask to see full galleries from real weddings, not just highlights. Ask specifically about weddings in conditions similar to yours. If your ceremony is at 4pm in November in a dimly lit London venue, ask to see work from that exact kind of environment, not just summer golden hour portraits along the river.</p>',
 '<p>Ask to see full galleries from real weddings, not just highlights. Ask specifically about weddings in conditions similar to yours. If your ceremony is at 4pm in November in a dimly lit London venue, ask to see work from that exact kind of environment, not just summer golden hour portraits along the river. To see real London weddings as I photograph them, start with my <a href="/">documentary wedding photography</a>.</p>'),

# PAGE: GUIDE  (title tag)
('<title>London Wedding Photographer: How To Choose The Right One For Your Day (2026 Guide)</title>',
 '<title>How to Choose a Wedding Photographer in London (2026 Guide)</title>'),

# PAGE: GUIDE  (og:title)
('<meta property="og:title" content="London Wedding Photographer: How To Choose The Right One For Your Day (2026 Guide)" />',
 '<meta property="og:title" content="How to Choose a Wedding Photographer in London (2026 Guide)" />'),

# PAGE: GUIDE  (H1)
('<h1 class="se-t sie-post-header_3-text st-m-title st-d-title se-wpt" data-secn="d">London Wedding Photographer: How to Choose the Right One for Your Day (2026 Guide)</h1>',
 '<h1 class="se-t sie-post-header_3-text st-m-title st-d-title se-wpt" data-secn="d">How to Choose a Wedding Photographer in London (2026 Guide)</h1>'),
]

# Text only, for tools/copy_check.py (the four added sentences and the homepage card label).
NEW = [
("elopement FAQ 04", "For a fuller wedding with family and friends, see my London wedding photography."),
("about My Story", "Today I am a documentary wedding photographer in London, for small weddings and relaxed days, with help from the first hour to the last."),
("pricing micro wedding", "If you are planning a wedding rather than an elopement, start with how I work as a London wedding photographer."),
("guide section 1", "To see real London weddings as I photograph them, start with my documentary wedding photography."),
("homepage resource card 1", "How to choose your wedding photographer"),
("guide title and H1", "How to Choose a Wedding Photographer in London (2026 Guide)"),
]
