# Prep doc: the thank-you page (`/thank-you`)

Written 17 Dec 2026 by Jodie, Step 2 of the Customer-Facing Copy Protocol. Status: **GREEN-LIT 17 Dec 2026** (Step 1 in section 9; Hadi: "yes, 24 to 48 hours. It is. Let's go for hello@hadiphotographylondon.com. Yes, send them to add three guide links"). Copywriter dispatched 17 Dec.

## 0. Why now
The Dubsado contact form sends every enquirer to `www.hadiphotographylondon.com/thank-you` after they press submit. The old Showit site had that page; the 3 Dec rebuild did not, so since the cutover every enquiry has ended on the 404 page ("That page has moved"). Found in GA4 on 17 Dec (`projects/photography/17-12-26/404-read-17-dec.md`); Hadi confirmed it with his own test submission on 12 Dec. The old page's text cannot be recovered (Showit host offline, no capture, no Wayback snapshot), so this is new copy and goes through the protocol.

## 1. Lead source and relationship temperature
**Inbound, hot.** The reader has just filled in the enquiry form, probably on a phone, seconds ago. They are at the most excited point of the whole journey and the most anxious: did it go through, what happens now. Register: existing conversation, very short play. Not a sales page; nothing to sell them, nothing to ask of them except one small action.

## 2. Purpose (Maddie Mae, Contact Page template, "Don't forget: create a confirmation or thank-you page", L160 to L172)
Maddie's three required parts, quoted: "Confirmation their inquiry went through"; "Explanation of next steps and expectations for when they'll hear back from you personally"; "Something for them to do in the meantime (encourages engagement with your brand by linking to your most popular content or asking them to follow you on social media)". Her pro tip: if an automated email reply is sent, "the thank-you page is a very important opportunity to tell couples to check their email immediately", including the spam and promotions folders, because "Email providers (such as Gmail) get more aggressive every year".

## 3. Locked brand foundation that applies
- Voice: Refined Dreamer (`.claude/skills/copy-playbook/voice-refined-dreamer.md`), first person "I".
- Audience named plainly if at all (allowed list in `banned-words.md`); this page needs no audience line.
- Style word "documentary" only if a style line is natural; the page does not need one.
- No pre-booking call offered, no calendar link (CLAUDE.md non-negotiables, 21 Sept 2026). "What happens next" is Hadi's reply, then holding the date.
- Delivery and planning facts, if any are used, from `.claude/agents/shared/presence-method-packages.md` only.

## 4. Source material
- Maddie's thank-you page guidance, above (pattern, not words; ledger 6 Dec).
- Hadi's own first-reply practice: `.claude/templates/inquiry-follow-up-playbook.md` Track A (standard) and Track B (urgent: hour-0 email and WhatsApp together, L74). The page's timing promise must match what Hadi actually does (section 9, Q2).
- Current contact page intro, for what the reader has just read (`rebuild/contact.html`, `intro_3`, `intro_4`): "We'll start crafting your dream day as soon as you fill out the form below..." and "Your dream day begins here!" Both are pre-lock copy (exclamation marks, "dream day", an em dash in `get-in-touch_8`) and are NOT a model for this page; the contact page gets its own copy pass later.
- Voice of customer: no review in the catalogue (`story-bank.md` L267 to L321) speaks about the enquiry stage; the Copywriter uses Hadi's reported words from section 9 and the inquiry emails already in the repo (Selina 22 Aug, Steva 12 Aug, Michael and Carly 4 Sept) for how couples write at this stage.

## 5. SEO
None. The page is `noindex`, outside the sitemap, canonical to itself, title "Thank you | Hadi Photography London" (Copywriter may propose another). No keyword, no heading phrase table needed (every heading "label only").

## 6. What this page must NOT do
- Sell, upsell, list prices or collections, or ask for a review.
- Offer a call, a calendar, "no pressure", "free", "bonus".
- Use exclamation marks or em dashes; use "dream day", "unforgettable", "capture", "journey" or any crutch on the banned list.
- Claim a reply time Hadi has not stated (section 9, Q2) or describe a next step he does not take.
- Echo the 404 page's wording or the contact page's pre-lock lines.
- Run long: the whole page is one heading, one or two short paragraphs, one line pointing to something to do meanwhile. About 60 to 90 words.

## 7. What good looks like
A couple who pressed submit on their phone reads it in ten seconds and knows three things: it arrived, when Hadi himself will write back and where to look for it, and one thing to do while they wait. They feel the same warmth they will meet in his first email.

## 8. Build notes (Jodie, not copy)
Page built from `rebuild/contact.html`: keep `top-menu-black`, `trigger-dropdown-menu`, `more-to-explore` (this is Maddie's "something to do in the meantime": engagement and proposal pages already there) and `footer`; the `intro` block carries the new heading and paragraph in its two text elements; the `get-in-touch` block (the Dubsado form) is removed. `<meta name="robots" content="noindex">`; not added to `sitemap.xml`. Fit checks at 1440 and 412 (Copy Playbook section 7) before the preview goes to Hadi. Ship with the Worker deploy; Hadi then re-points the Dubsado form to `/thank-you` if he changed it in the meantime. Add `/thank-you/` (slashed) handling: the Worker's trailing-slash branch already covers it.

## 9. Step 1: Hadi's answers (verbatim, dated)
**Q1. Does the Dubsado form send an automatic email reply the moment someone submits?** If yes, what does it say in one line, and from which address? (Decides whether the page says "check your inbox, and the spam or promotions folder".)
**Q2. When do you personally reply to a new enquiry?** The real number you keep to (same day, within 24 hours, within 48 hours), and whether it differs at weekends or when you are shooting.
**Q3. What happens in your first reply?** In your words: availability for their date, the collection that fits, and then holding the date? Anything else you always include?
**Q4. What should they do in the meantime?** One pick: the gallery, a particular guide, Instagram, or nothing.
Optional: anything you always say to a couple who has just written to you.

Answers (Hadi, 17 Dec 2026, verbatim): "Dubsado will redirect the user after hitting Submit or pressing Submit to the thank you page, and they don't automatically email anyone. There was a thank-you page already set up on the previous website, exactly using Maddie's template, suggesting that we will get back to them within 24 to 48 hours. If they didn't hear back after that time, we prompted them to send an email directly to hadiphotographylondon@gmail.com, and send a follow-up."

So: Q1 no automatic email (the page carries no "check your inbox" line; instead it tells them when and how Hadi's own email arrives). Q2 and Q3: a personal reply within 24 to 48 hours; if nothing has arrived by then, write directly to the address. **To confirm before drafting:** (a) 24 to 48 hours is still the number he keeps to; (b) the address to publish on the page (he named hadiphotographylondon@gmail.com; the site elsewhere publishes a different address, see Jodie's note below); (c) Q4, the one thing to do meanwhile. Old page not recoverable (checked 17 Dec: Wayback none, archive.ph unreachable, Common Crawl no record, Showit host offline, November capture none).

**Hadi, 17 Dec, second round (verbatim):** "yes, 24 to 48 hours. It is. Let's go for hello@hadiphotographylondon.com. Yes, send them to add three guide links: Couple engagement guide regarding that one; Guide regarding elopement; A wedding. Three guides. I'm going to be moving away from Dopsado, and we will be using our own app, Click. So that will be done later."

Resolved facts: reply within 24 to 48 hours (Hadi, 17 Dec); address on the page hello@hadiphotographylondon.com (Hadi, 17 Dec; same as the site's published address); meanwhile: three guide links, the couples guide, the elopement guide, the wedding guide (URLs in section 10). Automatic reply email: later, with the move from Dubsado to Click; the page says nothing about an inbox email beyond Hadi's own reply.

## 10. The three guides (live URLs, titles as published)
See the Copywriter's deck for the anchor text. URLs verified 17 Dec from the rebuild:
