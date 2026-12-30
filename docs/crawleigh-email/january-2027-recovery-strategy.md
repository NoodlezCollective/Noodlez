# Crawleigh January 2027 email recovery strategy

Klaviyo account VXSrV6 (Craw-leigh). Prepared 30 Dec 2026. The supporting audit is [sales-audit-2026-12-30.md](sales-audit-2026-12-30.md).

**Goal:** increase email revenue, not keep up campaign frequency.

**Status:** proposal only. Nothing in this plan has been built, activated or scheduled. Every change below stays a draft until it is approved one by one. Shopify, consent and suppression records are untouched, and no one has been contacted.

**Earlier plans:** this document does not replace or edit any earlier January plan. It is a separate proposal.

Labels used throughout:
- **[C] Confirmed:** read from Klaviyo data or the live site.
- **[A] Assumption:** fits the data but is not verified.
- **[E] Estimate:** a forecast with its method stated.

---

## 1. Customer-journey audit (90 days to 30 Dec unless stated)

### 1.1 Journey map and performance

| Stage | Flow (status) | Recipients | Orders | Revenue | Revenue per recipient | Click rate | Unsubscribe rate | Verdict |
|---|---|---|---|---|---|---|---|---|
| Sign-up | Popup Tk5rE4 "10% off" (live) | 18,361 viewers | 847 submits | n/a | n/a | n/a | n/a | 3.7% submit rate, falling to 3.0% since 25 Nov. Version 30560813 (23 Dec) is at 1.3% on 150 views, too few views to judge. [C] |
| Welcome | WVjBYy (live) | 259 | 14 | £796 | £3.16 (email 1: **£5.86**) | 4.0% | 1.2% | Email 1 is the **best email in the account**. Emails 2 and 3 produced 0 orders (about 60 recipients each). [C] |
| Browse abandonment | XMZW5u (live) | 2,572 | 14 | £844 | £0.33 | 3.3% | **1.7%** (follow-up email 2.4%) | Earns money but drives unsubscribes. [C] |
| Cart abandonment | RXzvFX (live) | 84 | 1 | £99 | £1.21 | 3.7% | 0% | Low volume by design: 66% of carts move to the checkout flow within 30 minutes (28 Dec audit). [C] |
| Checkout abandonment | VyqwJ3 (live) | 4,774 | 46 | **£2,599** | £0.56 (email 1: **£1.53**) | 2.1% | 1.4% | **Largest revenue flow.** Details in 1.2. [C] |
| Post-purchase | Vbit8r v2 (live) | 1,245 | 1 | **£10** | £0.01 | 3.0% | 1.0% | **Weakest live flow.** Cross-sell isn't converting, and only 11.5% of orders have 2+ items. [C] |
| Post-purchase (old) | TGrCSn (manual) | 3,773 | 6 | £169 | £0.05 | 5.2% | **2.0%** | Stopped (manual). The "Weekly Update" email had a 3.7% unsubscribe rate. Keep it off. [C] |
| Order updates | XKJgAY (live) | 1,728 | 1 | £40 | £0.02 | 35.5% | 0.06% | Transactional and working. Keep it free of promotion (decision pending). [C] |
| Winback | R8TFJ9 (**draft**) | 0 | 0 | 0 | n/a | n/a | n/a | **Missing in practice.** [C] |
| Sunset (list cleaning) | UyuW4j (**draft**) | 0 | 0 | 0 | n/a | n/a | n/a | **Missing in practice.** [C] |
| Back in stock | none | n/a | n/a | n/a | n/a | n/a | n/a | No back-in-stock sign-ups recorded since October, so there is no demand to serve yet. Low priority. [C] |

### 1.2 Checkout abandonment detail (VyqwJ3)

| Email | Status | Recipients | Orders | Revenue | Revenue per recipient | Click rate | Bounce rate | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 WrFkpK "You left something behind" | live | 1,335 | 32 | £1,947 | £1.53 | 5.1% | 4.6% (90 days; bot filter added 21 Dec) | Core earner |
| 2 YyYfiH bag reminder | live | 1,246 | 4 | £210 | £0.17 | **0.58%** | 2.8% | Weak: copy or design isn't earning clicks |
| TZaEbp "Pre-Order Inquiry" | **draft** | 1,124 (before it was set to draft) | 8 | £367 | £0.34 | 1.5% | 2.8% | Earned money while live, then was set to draft. Needs a compliant rebuild. |
| TBN8zv "Discount Offer" | **draft** | 1,069 | 2 | £75 | £0.07 | 0.67% | 2.1% | Weak. Keep it off. |

### 1.3 Revenue opportunities, missing flows, weak emails, links, overlap

1. **Checkout flow** [C]: email 2 converts at less than one-ninth of email 1's rate. TZaEbp earned £367 in 90 days and is now off. These two are the biggest recoverable gap.
2. **Welcome** [C]: email 1 earns £5.86 per recipient, but emails 2 and 3 earn £0. Separately, popup sign-ups since 25 Nov (256) far outnumber Welcome email 1 recipients (141). The flow filter "no order ever" removes people who buy straight after signing up, which is expected behaviour. [A] That accounts for most of the gap; checking it is listed in section 6.
3. **Winback and sunset** [C]: both are drafts. 1,274 people ordered in November and 727 in December. From February they reach 60–90 days since purchase. Only 316 people have ever ordered twice. Repeat purchasing is the largest untapped revenue pool.
4. **Post-purchase v2** [C]: 1,245 recipients for £10. It should move from selling to building a relationship (fit, care, styling), with one product block that relates to what was bought.
5. **Browse abandonment** [C]: unsubscribes of 1.7–2.4% on emails 2 and 3. Cut to two emails, or add a filter so that email 2 skips anyone who received any email in the last 24 hours.
6. **Broken product links** [C]: the one-pass audit of all 17 live emails (28–29 Dec) found and fixed 2 dead products in the order-update flow. Every product, price and link in live emails returned 200 on 29 Dec. This is re-checked weekly.
7. **Internal notes in product names** [C, scope unverified]: Klaviyo's product catalogue holds titles such as "[LOW ROAS 23-11 …] Women's Embellished Satin Corset Maxi Evening Dress". The storefront search doesn't show these products, so they may be unpublished. Any dynamic product block showing the title from the browse or cart event could show this note to a customer. The browse and cart flows need checking (section 6), and the store owner should clean the titles in Shopify.
8. **Audience overlap** [C]:
   - Campaigns 01, 05B, 07 and 08 all went to the same "Engaged (90 Days)" segment (about 2,200). Their unsubscribe rates were 1.1–1.4%.
   - Campaigns 06A–C went to recent buyers who were also in post-purchase v2: 495 recipients, **0 clicks**.
   - Rule for January: no campaign goes to anyone who received a post-purchase or browse email in the previous 48 hours, or who ordered in the last 14 days.

### 1.4 Products that sell (Nov–Dec orders) [C]

| Product | All orders (units) | Email-attributed (units) |
|---|---|---|
| Women's Longline Sherpa-Lined Puffer Coat | **634** (31% of all units) | 15 |
| Men's Hooded Quilted Puffer Jacket | 135 | 6 |
| Embellished Satin Corset Maxi Evening Dress | 89 | 2 |
| Waterproof Fleece-Lined Rain Boots | 88 | 2 |
| Longline Hooded Puffer Coat, High Neck | 61 | 2 |
| Occasion corset or satin maxi dresses (several) | 16–33 each | 1–3 each |

Only 11.5% of orders contain 2 or more items. So "complete the look" and multi-buy angles have little natural demand. [C] Single hero products sell.

---

## 2. Campaign review: best vs worst (15 campaigns, 26 Nov – 29 Dec)

| Campaign | Audience | Recipients | Click rate | Orders | Revenue | Revenue per recipient |
|---|---|---|---|---|---|---|
| **BF26 02 Black Friday** | Whole email list | 2,182 | 0.79% | 1 | £337 | **£0.155** |
| **05B Best-sellers 50% off** | Engaged 90 days, recent buyers excluded | 1,210 | 0.84% | 1 | £157 | £0.131 |
| **BF26 04 Cyber Monday** | Whole email list | 2,126 | 0.62% | 3 | £166 | £0.079 |
| 08 Boxing Day | Engaged 90 days | 2,185 | 0.41% | 1 | £80 | £0.037 |
| BF26 01 Sale is on | Engaged 90 days | 1,749 | **1.38%** | 1 | £12 | £0.007 |
| 09 Winter Looks (13 hours) | Fixed list of people showing current interest | 284 | **1.76%** | 0 | £0 | £0 |
| 03 No. 1 coat | Never-bought plus coat viewers | 482 | 1.05% | 0 | £0 | £0 |
| 01 New Year's Eve dress code | Engaged 90 days | 1,714 | 0.70% | 0 | £0 | £0 |
| 07 Customer appreciation | Engaged 90 days | 2,187 | 0.74% | 0 | £0 | £0 |
| 04 Still deciding? Sherpa | Cart or view, no order | 260 | 0.38% | 0 | £0 | £0 |
| 02 Winter edit, her & him | Engaged 90 days minus intent groups | 459 | **0.22%** | 0 | £0 | £0 |
| 06A / 06B / 06C Complete the look | Recent buyers | 206 / 61 / 228 | **0%** | 0 | £0 | £0 |

**What generated purchases** [C]:
- Peak-traffic sale moments (Black Friday, Cyber Monday) and a **best-sellers** angle.
- Every purchasing campaign led with price or best-sellers and linked to a broad collection.

**What didn't** [C]:
- Recent-buyer cross-sell ("complete the look"): 0 clicks.
- Generic "edit" or lookbook angles (02: 0.22%).
- An event-led style story (01 New Year's Eve: 0 orders).

**Limits of this evidence:**
- [C] There were only 128 unique campaign clicks in total and 7 attributed orders. That is far too few to rank designs, CTA wording or hero images with statistical confidence.
- [A] Intent-based audiences (03, 09) earned the best click rates, which points to segmentation as the strongest lever.
- January is therefore built as a series of controlled tests, not as conclusions drawn from December.

---

## 3. Popup and welcome incentive audit

| Item | Finding |
|---|---|
| Form | One live popup, Tk5rE4, offering 10% off (WELCOME10). [C] |
| Submit rate | 3.7% (90 days) and 3.0% (since 25 Nov). The 23 Dec version is 1.3% on 150 views, too small a sample. [C] |
| Close rate | 15,613 of 18,361 viewers closed it (85%). [C] |
| Incentive conflict | The site already shows "up to 50% off" and Bundle & Save. Against that, a 10% code is a weak hook. The cart shows WELCOME10 as not applicable with Bundle & Save, yet 27 orders combined both (28 Dec finding). [C] |
| Welcome email 1 | 9.6% of recipients ordered, earning £5.86 per recipient. [C] |

**Proposals** (discount strategy is your decision; I won't change any offer):
1. **Teaser and timing test.** Keep the 10% but show the popup after 15 seconds or 50% scroll instead of on entry, with a minimised teaser tab. [A] This should cut the 85% close rate. Target: submit rate of 4% or more.
2. **Clearer value message.** Replace "10% off" with a concrete promise that is true and allowed under the content rules. For example: "10% off your order. One per customer. Free delivery and 30-day returns." [C: delivery and returns are on the site]
3. **Optional, needs your decision:** test a non-discount hook, such as early access to new arrivals or a fit guide, against 10%, for 2 weeks each.
4. **Welcome emails 2 and 3:** rebuild around "our best-selling coat this winter". The best-seller claim is supported by data: the Sherpa coat is 31% of units. Do not quote a customer count, because units are not customers. Add one men's option and a sizing or fit block. Remind readers of WELCOME10 once, with no expiry claim.

---

## 4. Flow improvements, ranked by revenue impact

Estimates [E] use December or 90-day volumes and assume January traffic stays at about the late-December level. If ad traffic returns, scale them up roughly 3–5x.

| # | Change | Evidence | Estimated monthly impact [E] | Effort | Target week |
|---|---|---|---|---|---|
| 1 | **Checkout email 2 YyYfiH redesign**: hero the abandoned item, one CTA "Return to checkout", delivery and returns reassurance, no extra products | 0.58% clicks vs 5.1% on email 1 | +£60–150 (moving revenue per recipient from £0.17 to £0.50 on about 400 recipients a month) | Low | 4–8 Jan |
| 2 | **Rebuild checkout email 3 (replacing TZaEbp)** as a compliant "Questions about sizing or delivery?" email with reply-to support | Earned £367 in 90 days (about £120 a month) | +£40–120 | Low | 4–8 Jan |
| 3 | **Welcome emails 2 and 3 rebuild** (section 3) | £0 now; email 1 converts at 9.6% | +£30–80 | Medium | 11–15 Jan |
| 4 | **Popup timing and teaser test** | 85% close rate | +10–30% more sign-ups, which flow through Welcome email 1 at £5.86 per recipient | Medium (form edit needs approval) | 11–15 Jan |
| 5 | **Winback R8TFJ9 review and activation** (60/90/120 days since last order) | 2,000 Nov–Dec buyers reach 60+ days in Feb–Mar; only 316 repeat buyers ever | +£50 in Jan, rising to £150–400 a month from Feb | Medium | Build 18–22 Jan; go live in Feb |
| 6 | **Browse abandonment frequency fix** (two emails, or a 24-hour throttle on email 2) | Unsubscribes of 1.7–2.4% | Protects the list: about 15 fewer unsubscribes a month | Low | 11–15 Jan |
| 7 | **Post-purchase v2 rework**: care, fit and styling, with one related product | £10 from 1,245 recipients | +£20–50 | Medium | 18–22 Jan |
| 8 | **Sunset UyuW4j** (re-engage, then suppress anyone inactive 120+ days) | List health and inbox placement | Indirect | Low | 25–29 Jan |
| 9 | Back-in-stock flow | 0 sign-ups recorded | ~£0 | n/a | Not planned |

Total flow uplift estimate for January: **+£200–450** at late-December traffic.

---

## 5. January campaign calendar (one per week, Thursdays 19:00 UK)

Rules for every campaign:
- **Reason to buy:** each campaign has one specific reason to buy. No general "up to 50% off" lead.
- **No price claims:** no strike-through prices, 50% or 15% claims, false urgency, delivery promises or last-order dates.
- **Audience:** follows the Audience Qualification Standard. Exclude people who ordered in the last 14 days, people who got a post-purchase or browse email in the last 48 hours, recent bouncers, and inactive Outlook/Yahoo addresses.
- **Test design:** each campaign tests **one** main variable, either product, hero, CTA or segment. It uses an A/B split where the audience is 600 or more, otherwise a sequential comparison.
- **Review before the next send:** a written review at 72 hours (section 7) decides what the next campaign keeps or changes.

| # | Date | Reason to buy | Products | Segment | Test | Primary KPI |
|---|---|---|---|---|---|---|
| J1 | Thu 7 Jan | **"The coat customers chose most this winter."** Single-hero story about the best-seller (634 units, data-backed), focused on warmth, fit and sizes in stock. | Women's Sherpa-Lined Puffer Coat. Variant B shows the Men's Hooded Quilted Puffer to men's viewers. | Viewed or added a coat or jacket in the last 60 days with no coat bought, plus engaged in the last 30 days and never bought | **Segmentation:** a gender-matched hero (men's viewers see the men's puffer) against the women's coat for everyone | Click rate ≥ 1.5%; placed-order rate ≥ 0.3% |
| J2 | Thu 14 Jan | **"Made for wet, cold days."** A practical weather angle. | Waterproof Fleece-Lined Rain Boots, Hooded Puffer Coat (High Neck) | Women engaged 60 days; exclude boot buyers | **Product selection:** a boots-only hero against a 2-product (boots and coat) hero | Click rate; revenue per recipient |
| J3 | Thu 21 Jan | **"Find your fit."** Removes the risk of buying: size guide, free delivery, 30-day returns (all verified on the site). | The 4 most-ordered items in stock, with size notes | Viewed a product on 2 or more days in the last 30 days and didn't order (hesitant browsers) | **CTA:** "Find my size" (to the size guide, then the product) against "Shop now" | Click-to-open rate; placed-order rate |
| J4 | Thu 28 Jan | **"Occasion dresses for February plans."** The occasion category sold 16–89 units per style in Nov–Dec. No delivery promise. | Corset and satin maxi dresses that are in stock with verified prices | Women who viewed or bought dresses in the last 90 days | **Hero visual:** on-model lifestyle image against a clean product grid | Revenue per recipient |

Before each campaign is built:
- Check every product with a live UK/GBP request for availability, price and a working link, and confirm the images are original Crawleigh photography.
- Back up templates, read back the saved version, send a Gmail test to the approved test inbox, and get your approval.
- Schedule only after your explicit approval.

J2–J4 are **provisional**. Each will be confirmed, changed or replaced after the review of the campaign before it.

---

## 6. Items to verify early in January

1. [A → verify] The gap between Welcome sign-ups and email 1 recipients: count sign-ups who ordered within 60 minutes of signing up.
2. [verify] The "[LOW ROAS…]" notes in product names. Render browse and cart email previews for affected products. Ask the store owner to clean the Shopify titles (Shopify itself is not edited by me).
3. [verify] Campaign 09 final results at 72 hours (2 Jan), the first input to J1.
4. [owner] Ad spend from 14 Dec, and whether paid traffic is planned for January. All flow and campaign estimates depend on it.
5. [owner] Remove the product-page claims ("Ends today", "Almost sold out", 6,500 reviews, "Ships next day"). This is a trust gate for every campaign.

---

## 7. Post-campaign review (before preparing the next campaign)

At 72 hours after each send, record in this doc:
1. Delivery: bounce rate, spam complaints, unsubscribes against the guardrails.
2. Engagement: open rate, click rate, click-to-open rate, and clicks per link (which product or CTA was clicked).
3. Conversion: orders, revenue, revenue per recipient, products bought, and the split between new and returning buyers.
4. Test result: winner, margin, and whether the sample is large enough to trust.
5. Decision: keep, change or stop each element in the next campaign.

**Stop rule:** if any campaign has unsubscribes above 1% **or** any spam complaint rate above 0.1%, the next send narrows its audience before anything else changes.

---

## 8. January targets

The December baseline below covers the 10 December campaigns plus the flow totals.

| Metric | December baseline | January target | Guardrail |
|---|---|---|---|
| Campaign click rate | 0.6% | **≥ 1.5%** | n/a |
| Campaign placed-order rate (orders ÷ recipients) | 0.02% | **≥ 0.25%** | n/a |
| Campaign revenue per recipient | £0.04 | **≥ £0.15** | n/a |
| Campaign unsubscribe rate | 1.1–1.5% on broad sends | **≤ 0.8%** | Stop rule above 1% |
| Spam complaints | 0–1 per send | **0** | 0.1% |
| Bounce rate | 0–1.2% | ≤ 1% | 2% |
| Campaign revenue (4 sends) | £297 from 10 sends | **≥ £400** | n/a |
| Flow revenue | £1,904 | **≥ £1,900 at late-Dec traffic**; ≥ £3,000 if paid traffic returns | n/a |
| Email share of store revenue | 4.9% | **≥ 10%** | Read together with the absolute revenue: a falling store total inflates the share |
| Popup submit rate | 3.0% | ≥ 4.0% | n/a |
| Welcome email 1 order rate | 9.6% | ≥ 9% | n/a |
| Checkout email 2 click rate | 0.58% | ≥ 2% | n/a |

---

## 9. Implementation timeline

| Week | Email work (drafts, each needs your approval) | Owner actions (outside Klaviyo) |
|---|---|---|
| 30 Dec – 3 Jan | Audit and strategy saved. Campaign 09 72-hour review (2 Jan). Prepare J1 draft and checkout email 2 and 3 drafts. | Check ad spend. Remove false product-page claims. Clean product titles. |
| 4–8 Jan | Gmail tests. Approve and schedule J1 (7 Jan). Checkout email 2 and 3 changes. Existing flow check runs 4 Jan. | Decide on the popup offer test (section 3.3) |
| 11–15 Jan | J1 review, then build J2 (14 Jan). Welcome emails 2 and 3 rebuild. Browse frequency fix. Popup timing test (form edit). | n/a |
| 18–22 Jan | J2 review, then J3 (21 Jan). Winback review and build. Post-purchase rework. | n/a |
| 25–29 Jan | J3 review, then J4 (28 Jan). Sunset draft. January review and February plan. Existing flow check runs 27 Jan. | n/a |

## 10. Decisions needed from you

1. Approve this strategy as the January baseline.
2. Popup: timing and teaser test (yes/no), and whether to test a non-discount hook.
3. Checkout flow: rebuild email 3 and redesign email 2 as drafts for review.
4. Winback: build to activate in February (yes/no). Any offer is your decision.
5. The pending items from 29 Dec: footer address on 5 templates, the "winter favourites" preview in browse email 2 (XaYTsR), and promotional content in the order-update emails.
