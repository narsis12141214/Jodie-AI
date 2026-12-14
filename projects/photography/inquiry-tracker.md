# Photography inquiry tracker: LIVE
**Canonical state for every open inquiry and every booked client's next milestone.**
Updated: 13 December 2026 (Selina and Steva review-flow rows; Steva Christmas gift). Jodie maintains this. It opens every morning brief.
Cadence and templates: `.claude/templates/inquiry-follow-up-playbook.md`

---

## ⚠️ OVERDUE TODAY

None. No open inquiry.

---

## OPEN INQUIRIES

None. Last inbound inquiry on record: Yusuf Cakar, 3 Oct 2026. Ten weeks without a new inquiry is the number behind the SEO and Google Business Profile work.

---

## BOOKED: next milestone

| Who | Event | Status | Next milestone | When |
|---|---|---|---|---|
| **Selina Khuu & Marli Oshlack** | Shot 12 Sept, Westminster. Grace collection, paid | Final gallery delivered 16 Oct; access fault fixed 19 Oct; they replied with a short thank-you (Hadi, 13 Dec); website status unknown | **Standalone Google review ask (link on file: g.page/r/CXSGTE0HQeKgEAE/review)** | **Drafting 13 Dec (Copywriter). Hadi signs off the HTML, sends, logs here** |
| **Steva Alexander & Percy Jacks** | Sat 10 Oct 2026, Bexleyheath. The Bloom £2,300, paid in full. Repeat client | Delivered (100 edited). Gallery email sent by Zizi WITHOUT the review paragraph (Hadi, 13 Dec). Additional-edit options (16 Oct) not taken; Hadi reads her as a little upset at the price | **Christmas gift email: 20 more edited photographs, no charge (prep `13-12-26/prep-steva-christmas-gift.md`). Review ask goes with the delivery of the 20, January** | **Drafting 13 Dec. Turnaround line needs Hadi's number before send** |

---

## CLOSED

| Who | Outcome | Date | Why it matters |
|---|---|---|---|
| **Nicole Wong & Ioannis Andoniou** | **SILENT, closed.** Declined the seven-hour plan 3 Nov (eleven-course tasting menu, one 19:15 sitting), four hours rebuilt and sent 3 Nov, no reply. Hadi, 27 Nov: ghosted. | 12 Dec | 17 Jun 2027 wedding, Islington Town Hall. A one-line January close-out costs nothing. Hadi's call. |
| **Margareth Cartagena & Liviu Tudor** | **SILENT, closed.** Discovery questions 21 Sept, follow-up drafted 29 Sept, send never confirmed. | 12 Dec | 24 May 2027, Chelsea Old Town Hall. Glow-shaped if it ever returns. |
| **Yusuf Cakar & Melike** | **SILENT, closed.** Reply 3 Oct (date held, £680 + floral setup quoted), no answer; proposal date 23 Oct passed. Hadi, 27 Nov: ghosted. | 12 Dec | Track B lead never phoned. Same failure as Michael & Carly. |
| **Arijit Deb & Raima Banerjee** | **LOST.** Said yes 21 Sept, asked for next steps, booking link sent, no payment, no reply. Shoot date 23 Sept passed. | 29 Sept | **Hadi's read (29 Sept): they opened the email, the link and the proposal, then went quiet. Their plans likely changed.** So this was probably a decision rather than an oversight, and a follow-up may not have converted it. What a day-1 call WOULD have done is tell us why, which is worth knowing. Still the Track C stage that killed LaMure, still no mechanism at the time. £680. |
| **Michael Curtis & Carly** | **LOST.** Silent since our reply 4 Sept. Day-5 phone trigger written into the priorities file, never fired. Shoot dates 23/24 Sept passed. | 29 Sept | **Track B failure.** Fixed travel dates from Orlando. The one lead type where email alone never works, and email alone is what they got. £680. |
| John Waite & Oksana Ryjouk | Silent since 24 Aug (36 days). 10 Jul 2027 wedding. Day-14 close-out never sent. | 29 Sept | Close out properly or leave dormant. Hadi's call. Wedding is 9 months out so a Track A close-out email costs nothing and may reopen it. |
| Implant + Perio Clinic (agency) | Parked. One-line touch diarised first week of Jan 2027. | 14 Sept | n/a |
| Kanaka, Samantha, Maria, Andrey (scam) | Lost / closed earlier | n/a | n/a |

**Two bookings lost to our own silence in September. £1,360.** Neither couple said no. Neither was asked twice.

---

## How this file stays true
1. **Every outbound message gets logged here the day it goes** (date + what + which track).
2. **Every reply resets the clock** and moves the stage.
3. **Jodie opens every morning brief with the OVERDUE TODAY table.** If it is empty, that is the report.
4. The n8n workflow (`projects/photography/n8n-inquiry-followup.json`) fires at 9am daily and emails Hadi the same list with the message text ready to send, so the cadence does not depend on a session happening.
