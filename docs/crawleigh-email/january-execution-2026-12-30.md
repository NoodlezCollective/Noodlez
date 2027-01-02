# Crawleigh January recovery — execution log, 30 Dec 2026

Klaviyo account VXSrV6 (Craw-leigh, craw-leigh.com, Europe/London), confirmed before every change.
Scope: the approved January recovery plan (`january-2027-recovery-strategy.md`). Shopify was not touched. Nobody was contacted.
Every new piece of work below is a **draft template not attached to any flow or campaign**, unless it is marked LIVE.

## 1. LOW ROAS notes: investigation (priority 1)

**Question:** can the internal ad notes in product titles (e.g. "[LOW ROAS 23-11 …]") reach a customer through a live email or a dynamic product block?

| Source checked | Result |
|---|---|
| Klaviyo catalog | 888 items carry a "ROAS" or "CVR" note in the title. All of them are unpublished on the storefront (their product `.js` returns 404). |
| Viewed Product, Added to Cart, Lasso Checkout Started, Placed Order (1 Nov – 30 Dec) | 0 events with a note in the product name fields that live emails use |
| Fulfilled Order, Ordered Product | 0 |
| Delivered Shipment | 211 of 2,019 events have the note in `line_items[].product.title` only. `line_items[].title`, the field shown to customers, has 0 matches. |
| Live flow templates (all flows) and the campaign 09 HTML | No "ROAS"/"CVR" text |
| Dynamic fields used by live templates | Browse: `event.Name`. Cart: `event['Product Name']`. Checkout: `event.cart_items[].name`. Post-purchase (Rwpvcd, Y63eEM): `event.extra.fulfillment.line_items.0.title`. None of them reads `product.title` or catalog titles. |

**Conclusion:** no customer-facing exposure was found.

**Remaining risk:**
- A future block that uses `line_items[].product.title`, or a catalog/feed block, would show the notes.
- The rule from now on: dynamic product blocks must use the event's line-item title or name, never `product.title` or catalog titles.
- The real fix sits outside Klaviyo: the store owner cleans the Shopify titles (section 6).

The affected products with the most orders are a one-shoulder satin maxi dress, a strapless corset maxi and a halter sequin mini.

## 2. Live change made today (approved)

| ID | What | Change | Unchanged and verified |
|---|---|---|---|
| XaYTsR (flow action 114449642), Browse email 2 | Preview text | "…Explore our winter favourites." → "Still thinking about it? Explore our winter pieces." | Subject, template TuUdZs, filters, Smart Sending, tracking and live status were re-read after the update. A backup of the previous settings is kept in the session scratchpad. |

## 3. Draft templates created today (none in any flow)

| ID | Replaces (live) | What changed |
|---|---|---|
| **Sz5ECU** | Checkout 2, YyYfiH / VVDzQD | Redesign: the first cart item is the hero (image, name, price), then an "Also in your bag" list, one "Return to checkout" CTA, a trust strip and a sizing help panel |
| **WqZGLL** | Checkout 3 (currently a draft, TZaEbp) | Rebuild: cart list of up to 3 items, then Q&A panels for size chart, delivery (free, with shipping confirmation and tracking where available, linked to the shipping policy) and returns (30 days, linked to the refund policy), and the CTA |
| **UQdk8v** | Welcome 2, Yr8Leg | Best-selling women's sherpa coat hero at £59.95, a two-up of the men's puffer and the cable-knit cardigan, a "Finding your fit" panel and a trust strip |
| **RD66Jk** | Welcome 3, TvBDCE | WELCOME10 reminder ("10% off. One use per customer." No expiry and no first-order claim), the best-selling coat and a men's link |
| **U6U32S** | Order journey "Packed", UHghRf | Order information only. Removed the promo banner, "Before you forget", the Buy 2–5+ tiers, "Most often bought together" and "Add to your order". Kept the status, progress bar, tracking button and tracking note. Added the footer fix. |
| **XxFMrL** | Order journey "Nearly there", U6ffeC | The same removals plus "Pairs with" and the second "Add to your order". Kept the returns-portal block. Added the footer fix. |
| **XAThEZ** | Checkout 1, TJMZ3C | Footer fix only: Preferences link and `{{ organization.name }}, {{ organization.full_address }}` |
| **UpL4gQ** | Browse 1, TNPZkE | Footer fix only |
| **ThyHCd** | Browse 3, Wn7G4p | Footer fix only |
| **QNF3er** | Campaign J1, variant A | Best-selling women's longline sherpa coat (data-backed: the top-selling product this winter) |
| **WqqGFT** | Campaign J1, variant B | Men's hooded quilted puffer, for men's-product viewers |

**Checks done on every draft:**
- It renders through the Klaviyo render API. The order-journey drafts need `person.locale` and `fulfillments` in the context; the live UHghRf fails the same way without them.
- Product images come from the store's own CDN (HTTP 200) and were checked by eye against the product.
- Prices and sizes were read from the live product pages on 30 Dec. Only the current price is shown, with no compare-at or strike-through price.
- There are no discounts other than WELCOME10 on the welcome emails, no delivery dates, no urgency, no reviews and no customer counts.

**Rule for the footer address:** the drafts use Klaviyo's organisation fields, so no address is hard-coded.

**Address verification:**
- The site's legal pages (contact, terms, privacy, refund, about) name **SLCollective Limited, Office 3906, 39th [floor] The Center, 99 Queen's Road Central, Central, Hong Kong**.
- The Klaviyo account address (Office 3906, 99 Queen's Road Central, Central, Hong Kong Island) matches it.
- Klaviyo leaves out "The Center" and the legal entity name. Whether to add them is the owner's call (section 6).

**Flagged in the existing live copy (not changed):**
- UHghRf: "it usually arrives in around 2 weeks from dispatch"
- U6ffeC: "We'll email you on the morning it goes out for delivery"

Both read as delivery promises. Drafts U6U32S and XxFMrL keep these lines word for word until the owner decides.

## 4. J1 campaign (Thu 7 Jan): prepared, not created as a campaign

- Templates: QNF3er (A, women's coat) and WqqGFT (B, men's puffer).
- **Subject line ideas** (pick at approval):
  - A: "Our best-selling coat this winter"
  - B: "The hooded puffer for cold, windy days"
- **Audience:** built on send day under `AUDIENCE_QUALIFICATION_STANDARD.md`:
  - who: viewed or added a coat or jacket in the last 60 days with no coat bought, plus engaged in the last 30 days and never bought;
  - routing: men's-product viewers get B and everyone else gets A;
  - exclusions: the four standing exclusion segments, plus anyone who ordered in the last 14 days or got a post-purchase or browse email in the last 48 hours.
- **Not created yet, on purpose:**
  - The campaign object and its static list wait for the campaign 09 72-hour review (reminder set for 1 Jan, 19:15 UK). That review can change the audience rules, per strategy section 7.
  - Nothing will be scheduled without approval and a passing Gmail test.
- **Before sending:** recheck the price (£59.95), stock and sizes on the day.

## 5. Popup and browse frequency: proposals only (need approval)

### Popup Tk5rE4 (live version 30560813)

**Current settings, read today:**
- shows to unidentified visitors only;
- **homepage only** (product pages blocked);
- 10-second delay;
- shown again 5 days after a close or submit;
- no teaser.

| # | Proposal | Why |
|---|---|---|
| P1 | Also show on `/collections/*` (keep product pages blocked) | Assumed, not verified: most paid traffic lands on collection and product pages, so the homepage-only rule likely hides the form from most visitors. Check the landing-page split in Shopify analytics first. |
| P2 | Trigger at 20 seconds **or** 40% scroll, instead of a flat 10 seconds | Shows to engaged visitors only. It targets the 85% close rate. |
| P3 | Add a minimised "10% off" teaser tab after a close | Recovers people who close it but would sign up later |
| P4 | Show again after 14 days instead of 5 | Lowers repeat interruptions for people who closed it |

Keep the offer as it is (10%, WELCOME10). The discount strategy is the owner's call.

**Ways to apply it:**
- build a new draft form version and A/B test it against the live version, which keeps a backup; or
- edit the live version.

Both are form edits that need approval. **Target:** submit rate of 4% or more, up from 3.0%.

### Browse abandonment XMZW5u (live)

**Current setup:**
- Email 1 after 2 hours.
- Email 2 (XaYTsR) 1 day later.
- The FAQ email 3 days after that.
- Re-entry every 14 days.
- Email 2 had unsubscribes of 1.7–2.7%.

| # | Proposal | Why |
|---|---|---|
| B1 | Delay before email 2: 1 day → 2 days | Two emails within about 26 hours of one product view feels like pressure |
| B2 | Add an email 2 filter: no Placed Order since the flow started (keep the existing filters) | Belt and braces: a buyer should never get the next email |
| B3 | Flow re-entry: 14 days → 30 days | Frequent browsers currently get the full series twice a month |
| B4 | Watch for 14 days | Target: email 2 unsubscribes under 1% |

These are live-flow edits and need approval. Each one would be made with the full action definition, preserving the existing filters and status, and read back afterwards.

## 6. External dependencies (outside email; owner action)

The email work goes ahead without waiting for these.

| # | Issue | Owner | Effect on email |
|---|---|---|---|
| E1 | Ad spend dropped from 14 Dec (sessions and new sign-ups fell) | Ads / owner | Fewer new browsers, carts and sign-ups feeding the flows |
| E2 | Unverified product-page claims (see the sales audit) | Store owner | Emails avoid repeating them, but the landing pages still carry them |
| E3 | "[LOW ROAS …]" notes in Shopify product titles (888 items, all unpublished) | Store owner | No email exposure today (section 1). Clean them before any product is republished or any catalog/feed block is used. |
| E4 | GBP-only checkout, with about 24–30% of product views from non-UK visitors | Store owner | Limits conversion from EU traffic. The emails are English only. |
| E5 | The address wording on the site ("39th The Center" probably needs "Floor") and the Klaviyo organisation address (no "The Center" or legal name) | Store owner | The footers use the Klaviyo organisation fields. Correct the account address in Klaviyo settings if the owner confirms the full form. |

## 7. Approvals needed (one by one)

1. Swap Sz5ECU into checkout email 2 (YyYfiH).
2. Put WqZGLL into checkout email 3 and set it live.
3. Swap UQdk8v and RD66Jk into Welcome emails 2 and 3.
4. Swap U6U32S and XxFMrL into the order-journey flow.
5. Apply the footer fixes (XAThEZ, UpL4gQ, ThyHCd) to checkout 1, browse 1 and browse 3.
6. Delivery-promise lines in UHghRf and U6ffeC: keep, soften or remove.
7. Popup P1–P4 and browse B1–B3.
8. Gmail tests (to the approved test address only), then build J1 after the 72-hour review.

---

## Addendum: 30 Dec pre-replacement checks (aggregate figures only)

### Tomorrow (31 Dec)
No campaign is scheduled. Nothing was created or scheduled. The next planned send is J1 (7 Jan), which is held until the campaign 09 72h review on 1 Jan.

### Gmail tests sent (to the approved test inbox only)
| Group | Template | What it is |
|---|---|---|
| A1 | Sz5ECU | Checkout 2 v4: the chosen piece + questions about it (colour, fabric, styling); no sizing content |
| A2 | WqZGLL | Checkout 3: fit / delivery / returns risk |
| B1 | UQdk8v | Welcome 2 |
| B2 | RD66Jk | Welcome 3 (WELCOME10) |
| C1 | U6U32S | Order journey "Packed": no delivery estimate, order info + tracking only |
| C2 | XxFMrL | Order journey "Nearly there": no morning-email promise, tracking only |

Footer drafts XAThEZ / UpL4gQ / ThyHCd are prepared but no test has been sent (awaiting approval).

Checkout objection split: email 1 (live) = reminder; email 2 = reconnect with the chosen piece + questions about it; email 3 = fit, delivery, returns.
A render check with a 2-item GBP basket confirmed the hero image, item names, £ prices, the "also in your bag" row and the checkout CTA.

### WELCOME10 (Klaviyo order data, since Sep)
- 189 orders, 189 distinct customers, 0 repeat uses. This is consistent with one use per customer.
- Applied to all items ("all/across"), at about 10% of the basket. The smallest order using it was £26.96.
- Last used 25 Dec. There is no Klaviyo coupon object; the code lives in Shopify only.
- The site FAQ and terms publish no code terms.
- Still unverifiable without Shopify admin: active status, expiry, minimum spend.
- The RD66Jk copy ("10% off. Enter the code at checkout. One use per customer.") matches the observed behaviour.

### Popup Tk5rE4
| Period | Views | Submits | Rate |
|---|---|---|---|
| Previous version, last 90d | 22,744 | 847 | 3.72% |
| Current version 30560813 (since 23 Dec) | 158 | 2 | 1.27% |
| Whole form, last 30d | 6,662 | 188 | 2.82% |

Daily views fell from about 160–340/day (13–22 Dec) to about 15–35/day after 23 Dec. That coincides with the homepage-only allow list plus the */products/* deny list.

Landing pages (Active on Site, identified visitors, last 90d; excluding the tracking page):
| Landing page | Sessions | Share of shopping landings |
|---|---|---|
| Product | 2,095 | about 57% |
| Homepage | 858 | about 23% |
| Collection | 605 | about 16% |
| Other | ~150 | about 4% |

- All paid sessions landed on product pages (942).
- Tracking pages (/apps/parcelpanel, all locales) accounted for 8,869 sessions. These are existing customers and should stay excluded.
- Caveat: Active on Site covers identified visitors only, so anonymous ad traffic is under-counted. That makes the product-page share a floor.

Proposed targeting (draft only, not applied):
- Allow product + collection + homepage.
- Exclude /apps/parcelpanel*, /cart, /checkout and policies.
- Product pages: show after 20s, or at 40% scroll.

### Browse abandonment XMZW5u: 90-day impact
- Baseline sends:
  - email 1: 817 sends, 8 attributed orders, £503
  - email 2: 923 sends, 4 attributed orders, £213
  - email 3: 817 sends, 2 attributed orders, £128
- **B1 (email 2 delay 1d to 2d):**
  - Within 24h of email 2, 3 recipients ordered (£138) and 12 added to cart. They would be filtered out of a later email 2.
  - 2 of email 2's 4 attributed orders (£104) fell inside that 24h window. Attribution would likely move to email 1 rather than be lost.
- **B2 (no-order filter on email 2):** 0 orders occurred between email 1 and email 2. The flow filter already covers this, so B2 is redundant. Drop it.
- **B3 (re-entry 14 to 30 days):** this excludes 26 re-entries (25 profiles) in 90 days, which produced 0 attributed orders. Low risk.

---

## Addendum 2: decisions of 30 Dec and items staged for approval

**Decisions recorded**
- No campaign on 31 Dec. J1 stays on 7 Jan and will be finalised after the campaign 09 review.
- Browse email 2 timing: kept at 1 day (B1 rejected). The no-order filter (B2) is dropped as redundant.
- Welcome drafts UQdk8v / RD66Jk stay pending until the WELCOME10 terms are confirmed. No expiry, minimum-spend or eligibility claims will be added.
- No live template is replaced until the Gmail review is complete.

**Footer previews:** Gmail tests sent for XAThEZ, UpL4gQ and ThyHCd.

**Popup: draft form V5Z73E (status draft, not live)**
- Content, list UP4R5A, static WELCOME10 coupon and "Unsubscribe any time." text are identical to the live Tk5rE4.
- Kept from live: show to unidentified visitors only; 5-day cooldown after closing or submitting.
- Behaviour: 20 seconds OR 40% scroll ("any").
- Pages shown: homepage (all 4 locale homepages included), */products/*, */collections/*.
- Pages excluded: */apps/parcelpanel*, */cart*, */checkout*, */policies/*, */account*.
- Publishing plan (needs approval): publish V5Z73E and unpublish Tk5rE4 in the same step, so two popups never run at once. Rollback: reverse both.
- Monitoring after activation: views, submits and submit rate at +24h, +48h and +72h, against the pre-23 Dec baseline (3.72%) and the current version (1.27%).

**Browse re-entry: staged, needs approval**
- XMZW5u `reentry_criteria` changes from 14 to 30 days. Nothing else in the flow changes.
- 90-day history: this would have excluded 26 re-entries; those re-entries had 0 attributed orders.

---

## Addendum 3: activation, 30 Dec ~01:26 UTC

**Popup: live**
- 01:24 UTC: Tk5rE4 unpublished (now draft; kept for rollback). 01:26 UTC: V5Z73E published (live version 30660695).
- Check afterwards: V5Z73E is the only live form in the account.
- Rollback: republish Tk5rE4 (its draft version 28353018 has the same content and homepage-only targeting), then unpublish V5Z73E.
- Verified: the Klaviyo onsite script (company VXSrV6) loads on homepage, collection, product and cart pages.
- Verified: a URL-rule simulation shows it on home, locale homepages, products and collections, and hides it on parcelpanel, cart, checkout, policies, account, FAQ and search pages.
- Verified: list UP4R5A still triggers the live welcome flow WVjBYy.
- Desktop/mobile render: checked manually by the user on 30 Dec, displays correctly.
- Monitoring: +24h 31 Dec, +48h 1 Jan, +72h 2 Jan (01:30 UTC each).

**Browse re-entry: not applied**
- The Klaviyo API/MCP can only change a flow's status, not its re-entry setting. The flow is unchanged (14 days).
- Manual step in the Klaviyo UI: Flows → "Claude - Browse abandonment" → Trigger → Re-entry: change 14 to 30 days. Nothing else changes.
- Monitoring: +7d 6 Jan, +14d 13 Jan, +30d 29 Jan. Each check first confirms that re-entry is 30 days.

**Browse re-entry: applied (30 Dec, manually in the Klaviyo UI).** Verified through the API: XMZW5u `reentry_criteria` = 30 days. Trigger, filters, emails, templates and the 2h/1d/3d delays are unchanged; the flow is still live. Monitoring on 6, 13 and 29 Jan.

---

## Addendum 4: campaign 10, New Year thank-you (scheduled 30 Dec 19:00 UK)
- Campaign 01MB2AMN8M09PWYX0XW073PCNE, template copy Xvzx2F (source TGQZ84). Status: scheduled for 2026-12-30 19:00 UTC/UK.
- Subject: "Happy New Year from Craw-leigh 🥂". Preview: "Thank you for a wonderful year. Wishing you a warm start to the new season."
- Audience: same as 09. List VB4nKJ, excluding RbTymS, TcR6Bf, WzqGSf and XkRVCd. Smart Sending on.
- The proposed "sale is ending" version was dropped: the site shows no end date (the countdown code is left over from Black Friday and ended 1 Dec).
- Content claims are limited to free delivery (per the FAQ), 30-day returns, and Bundle & Save at 10% for 2 or more items (applied automatically). No deadlines, no 50% or 15% offers, no delivery dates.
- Two Gmail tests were sent; the second carries the final preview text.

---

## Addendum 5: January strategy decision (30 Dec): adjusted plan A
The approved baseline stays `january-2027-recovery-strategy.md`; that file is unedited. These adjustments apply on top of it:
1. The campaign 09 review (1 Jan 19:15) is judged mainly on clicks, because campaign 10 overlaps it. Campaign 10 gets its own 72h review on 2 Jan at 19:15.
2. J1 (Thu 7 Jan) is built by Mon 4 Jan for a Gmail test and approval.
3. Checkout email upgrades move to 4–8 Jan, after the user's Gmail review.
4. The welcome email 2/3 rebuild is brought forward, still pending WELCOME10 confirmation in Shopify.
5. A/B tests are judged on clicks; orders are a sanity check only (samples too small).
6. A January list-cleanup (sunset) step is added to protect deliverability: draft segment and proposal only, needs approval.
7. J2–J4 are decided after each 72h review, not fixed.
8. Fallback plan B (J1 and J3 only, flow-first) applies if both 09 and 10 show unsubscribes of 1% or more.
9. Owner-side website trust items (outside email): the open-ended "Up to 50% off" banner, leftover countdown code, and product-page claims.

## Addendum 6 (30 Dec): three targeted Monday sends added

Approved by the user. These are added alongside the Thursday main sends. All are proposed only. Each is built as a draft after the review of the send before it, and is scheduled only with approval.

| Date | Send | Audience | Offer |
|---|---|---|---|
| Mon 11 Jan 19:00 | M1 Still deciding? | Viewed or added to cart in the last 14 days, no order since | Buy 2 or more, save 10% |
| Mon 18 Jan 19:00 | M2 Complete the look | Bought 30-180 days ago, engaged in the last 90 days | Buy 2 or more, save 10% |
| Mon 25 Jan 19:00 | M3 His winter edit | Men's product viewers in the last 60 days, excluding J4's dress audience | Buy 2 or more, save 10% |

- Frequency guard: a new segment excluding anyone who got 2 or more campaigns in the previous 5 days. It's built and tested before M1 and applied to every January send. Limit: at most 2 campaigns per person in any 6 days.
- Plan B: if it's triggered (09 and 10 both have unsubscribes of 1% or more), M1-M3 are dropped first.
- The January strategy document is unchanged.

## Addendum 7 (2 Jan): popup V5Z73E, final 72-hour check

This was a read-only check and nothing was changed. V5Z73E is the only live form, and Tk5rE4 is still a draft, kept for rollback.

| Day (UK) | Views | Sign-ups | Sign-up rate |
|---|---|---|---|
| Wed 30 Dec | 255 | 3 | 1.18% |
| Thu 31 Dec | 206 | 7 | 3.40% |
| Fri 1 Jan | 254 | 5 | 1.97% |
| **3 days** | **715 (about 238/day)** | **15** | **2.10%** |

(Another 17 views and 0 sign-ups came early on 2 Jan, up to 01:30.)

- Baselines: the old version 28353063 got 3.72% from about 160-340 views a day. The homepage-only version 30560813 got 1.27% from about 15-35 views a day.
- Welcome flow WVjBYy: email 1 reached 15 recipients, matching the 15 sign-ups, and email 2 reached 4. One order worth £42.61 was credited to welcome email 1.
- Verdict: **keep** the new popup. Views are back at the old level, and the sign-up rate is above the homepage-only version but below the old 3.72%. With only 15 sign-ups, the gap isn't conclusive yet. After a 7-day check, a single adjustment could be proposed for approval, such as the delay timing.
