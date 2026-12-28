# Crawleigh flow audit, 28 Dec 2026 (read-only)

Account VXSrV6. Nothing was changed: no live flow, template or Shopify setting was edited. Every correction listed below needs the owner's approval.
Data covers the last 30 days unless stated otherwise. Figures are aggregates only.

## 1. Welcome series WVjBYy: bounces

**Setup**
- Trigger: subscribed to the Email list UP4R5A.
- Flow filter: no order since the flow started. Each email also requires no order ever.
- Emails: 1 sends immediately, 2 after 2 days, 3 after 3 more days. Smart Sending is on.

**Results:** 256 recipients, 13 orders, £796. Easily the best-performing flow.

**Bounces:** 7 in 30 days (2.7%). Email 1 (QV2UQu) had 5 of 138 (3.6%). In the last 7 days there were 2 bounces from 26 sends.

| Bounce type | Domain | Count |
|---|---|---|
| Soft | interia.pl | 3 |
| Soft | gmail.com | 3 |
| Hard | outlook.com | 1 |

- There are no bot addresses and no typo domains.
- Soft bounces are temporary: a full mailbox or the provider slowing delivery. Klaviyo retries them, and repeat soft bounces are suppressed automatically.
- interia.pl (Poland) is a strict provider, and Poland is a market the store sells to.

**Verdict:** this is not a configuration fault. 2 bounces out of 26 sends is too small a sample to show a trend.

**Recommendations**
1. No flow change.
2. Watch the bounce rate on interia.pl and other Polish domains. If it stays above 2% over 30 days, add address validation (for example a typo check) to the sign-up form.

## 2. Browse abandonment XMZW5u, email 2 XaYTsR "More in this style": unsubscribes

**Setup**
- Trigger: Viewed Product. Filters: no add to cart, no order and no checkout since the flow started. Re-entry every 14 days.
- Email 1 (VnyZWn) sends after 2 hours. XaYTsR sends 1 day later. The FAQ email (SX85Pg) sends 3 days after that. All have Smart Sending on.

**Results for XaYTsR:** 336 recipients, a 4.8% click rate and 1 order (£55). There were **9 unsubscribes (2.7%)** and **1 spam complaint (0.30%, three times the 0.1% limit)**. In the last 7 days the unsubscribe rate was 3.3%.

**What causes it (template TuUdZs)**
- The subject promises "More in this style", but the email shows **the same product the person already viewed** again ("if that one wasn't quite right…"). There are no alternatives.
- The only links to browse are **women's maxi, midi and mini dresses**, whatever was viewed. In December only about 35% of product views were dresses. Coats and jackets were about 37%, **menswear about 17%**, and knitwear and footwear about 10%. About 65% of recipients are sent to a category they weren't looking at, and men are sent only to women's dresses.
- Two emails in about 26 hours after a single product view feels like pressure.
- About 24% of product views came from the Polish, French or Slovak versions of the site, but every email is in English.

**Recommendations**
1. Replace TuUdZs with draft **UM7wJD**, which already exists. It shows outfit ideas with men's and women's branches, uses the details of the viewed product, and has been Gmail-tested.
2. Move the email to day 3 or later.
3. Optionally, add a flow filter so XaYTsR skips anyone who has received any marketing email in the last 24 hours.

## 3. Abandoned checkout VyqwJ3, email 2 YyYfiH "Your bag is still here": revenue

**Setup**
- Trigger: Lasso Checkout Started. Flow filter: no order since the flow started. Re-entry every 10 days.
- Email 1 (WrFkpK) sends after 1 hour. YyYfiH sends 20 hours later. Emails 3 and 4 are now in draft.
- Since 21 Dec, emails 1 and 2 have a filter that skips bot addresses (`@storebotmail.jo`), and it works: no bot bounces since 21 Dec.

**Results**

| Email | Recipients | Click rate | Orders / revenue | Revenue per recipient |
|---|---|---|---|---|
| Email 1 | 372 | 3.5% | 10 / £613 | £1.77 |
| YyYfiH | 368 | 1.1% (4 clicks) | 1 / £60 | £0.17 |

YyYfiH also had 6 unsubscribes (1.7%) and a 3.8% bounce rate (mostly bots before 21 Dec). In the last 7 days it had 22 recipients and no orders.

**Data checks**
- Lasso checkout events include the basket items, the checkout link and the recovery link in more than 99.9% of cases, so the basket section and the button do render.
- Checkout-to-order within 3 days: GBP checkouts 74% (678 of 914 people), other currencies **54% (203 of 374)**. So people outside the UK are about 42% of checkout abandoners. They paid in CZK, EUR, PLN, USD, NZD, CAD or AUD, but they get English emails.

**What causes it (template VVDzQD)**
- The second email repeats the first. The button is the same, and the reassurance (free delivery, 30-day returns) is weaker than email 1's.
- Below the basket it promotes two unrelated products (the sherpa coat and a maxi dress), which pulls attention away from the person's own basket.
- It calls the sherpa coat **"Our no. 1 coat"**. That is an unverified claim and breaks the house rule (say "best-selling", not "No. 1").
- After one click, the recovery link opens a checkout. The behaviour of that checkout (payment errors, the conversion drop noted in item C3) can't be checked from here.

**Recommendations**
1. Replace VVDzQD with draft **UA5fUM**, which already exists. It puts the basket first, has one call to action and no unrelated products.
2. Remove the "no. 1" wording in the meantime.
3. Consider versions in the customer's language (CZ, PL, FR) for checkouts not in GBP.
4. Justin needs to check that the Lasso recovery link keeps the Bundle & Save discount (checklist item m).

## 4. Post-purchase v2 Vbit8r, email 2 VD4Z4g "Complete the look": no clicks and unsubscribes

**Setup**
- Trigger: Shopify Delivered Shipment. Filters: no refund and no cancellation since the flow started. Re-entry every 30 days.
- After 2 days it splits on whether the customer has more than one order. First-time buyers get email Tifjgy "How's it fitting?", then VD4Z4g 6 days later (8 days after delivery). Smart Sending is on.

**Results**

| Period | Recipients | Clicks | Unsubscribes | Orders |
|---|---|---|---|---|
| Last 30 days | 505 | 5 (1.0%) | 5 (1.0%) | 0 |
| Last 7 days | 222 | 0 | 4 | 0 |

Email 1 (Tifjgy) gets a 4.2% click rate from the same customers.

**What causes it (template Y2Auq7)**
- **Five product links lead to "404 Not Found" pages**, because those products no longer exist. I checked twice on 28 Dec, with GBP cookies:

  | Product | Address (handle) | Branch it appears in |
  |---|---|---|
  | Waffle Knit Turtleneck Jumper | `womens-waffle-knit-turtleneck-jumper-relaxed-fit-ribbed-trim` | Women's Jackets, Boots and Jumpers |
  | Round Toe Chelsea Boots | `women-s-round-toe-block-heel-boots-comfortable-everyday-ankle-boots` | Women's Jackets, Boots and Jumpers |
  | Cape Coat with Built-In Scarf | `women-s-cape-coat-with-built-in-scarf-elegant-longline-winter-wrap-jacket` | Dresses |
  | Suede Chelsea Ankle Boots | `women-s-suede-block-heel-ankle-boots-round-toe-smart-casual-boots` | Dresses |
  | Snowflake jumper | `womens-snowflake-knitted-jumper-contrast-trim-relaxed-fit` | The "More winter favourites" grid, which every recipient sees |

  - **Every women's cross-sell branch except the fallback points only at dead products.** That covers Women's Jackets (544 of 1,115 deliveries, 49%), Dresses (266, 24%) and Boots (59, 5%). Only the men's branch and the fallback work.
  - The images still load, so the email looks normal, but "Shop now" leads to a 404.
- **The same 4 dead links are in the two other live post-purchase emails:** Rwpvcd (first-time buyers, day 2, message Tifjgy) and Y63eEM (repeat buyers, message WkHi2h).
- The other links work, at the stated prices and in stock: the men's jumper (£34.95) and Chelsea boots (£64.95), the satin maxi (£59.95), the Mirabella maxi (£59.95) and /collections/bestsellers.
- Delivery data shows the product-category branching works: 1,105 of 1,115 delivery events carry collection data.
- Every click lands on product pages that carry the site-wide "Save 50%" and "Ends in 00h 00m 00s" claims.
- Timing: the median transit time is 197 hours (about 8 days), and this email goes out 8 days after delivery. In December that coincided with almost daily campaign emails, so customers were tired of email.

**Recommendations**
1. **Urgent:** swap the 5 dead products for live, in-stock ones in Y2Auq7, and the 4 in Rwpvcd and Y63eEM. The draft **X76Gsy** (built 23 Dec from this template) must be checked for the same links before use.
2. Until it's fixed, consider pausing VD4Z4g. Pausing one message changes a live flow, so it needs approval.
3. After that, keep the cross-sell but leave the "More winter favourites" grid out of recipients' first 14 days after delivery.

## 5. Abandoned cart RXzvFX: setup, status and what stops orders

**Setup**
- Live. Trigger: Added to Cart.
- Filters: no Shopify checkout, no Lasso checkout and no order since the flow started. Re-entry every 14 days.
- After 30 minutes it splits on whether the customer has ever ordered:
  - Past buyers: email 1 V37dne, then email 2 UQLXJU after 1 day.
  - New customers: email 1 R2vUzW, then email 2 XNBG9f after 1 day.
- Emails 3 and 4 in both branches (SXHPT3, RHFJDM, YkZuqu, ST6zxD) are **draft**, so the flow sends only 2 emails.
- Each email also skips anyone with 2 or more bounces in the last 30 days.
- Email 1 has Smart Sending **off**, which is normal for a 30-minute cart reminder. Email 2 has it on.

**Results:** 84 recipients, a 3.7% click rate, 1 order (£99), no unsubscribes and a 2.4% bounce rate.

**Volume check:** in the last 30 days 437 people added to cart. 287 (66%) started checkout within 30 minutes and so moved to the Abandoned Checkout flow. 273 (62%) ordered within 2 days. That leaves about 125 real cart abandoners. 84 recipients after the consent and bounce filters is consistent with that, so the trigger and filters work as intended.

**What stops orders**
- Volume is small: most people who add to cart go straight to checkout.
- The new-customer branch relies on WELCOME10, which doesn't combine with Bundle & Save.
- R2vUzW still contained unverified claims until 23 Dec. They were removed with approval.
- Links: see the link check below.

**Recommendations**
1. No structural change.
2. Turn on email 3 only once its copy is verified (multi-buy savings, no false urgency), and only with approval.


## Link check of all live flow emails (read-only, 28 Dec)

**Scope:** 15 templates (12 live and 3 drafts), 51 unique craw-leigh.com links, 4 seconds between requests, GB/GBP cookies.

**Broken links**
- The only broken links are the 404 products listed in section 4. They appear only in the post-purchase emails: Y2Auq7, Rwpvcd and Y63eEM.

**Other checks**
- Every other link returns 200.
- Every fixed price matches the live price.
- Every linked product has all variants in stock.
- The abandoned cart emails (V37dne, R2vUzW, UQLXJU, XNBG9f) link to /cart, which returns 200. The cart is stored in the shopper's browser, so someone who opens the email on another device sees an empty cart. That probably contributes to the low cart conversion.

**Copy that breaks the house rules or isn't verified (not changed; needs approval)**
- "first order" (WELCOME10 shouldn't claim to be first-order only):
  - Welcome 1 SHsNkX: 4 times (banner, body, code box and image alt text).
  - Cart-new-2 XNBG9f: "10% off your first order".
  - Post-purchase Rwpvcd: "Thank you for choosing us for your first order". This one is factual, so it's acceptable.
- "Our no. 1 coat" (the rule is to say "best-selling"): Welcome 2 Yr8Leg, Welcome 3 TvBDCE, checkout email 2 VVDzQD, and the draft X76Gsy.
- Customer counts that contradict each other and aren't verified: the browse FAQ email Wn7G4p says "30,000+ customers", while V37dne, UQLXJU and XNBG9f say "6,000+ customers this year".
- Browse emails TNPZkE and Wn7G4p show the price as `{{ event.Price }}`, with no £ sign or formatting.
- The checkout email TJMZ3C says "Your bag is saved for a limited time". That is a vague urgency claim.

## Fixed on 28 Dec (approved)

The dead product links in the three live post-purchase emails were replaced with live, in-stock products. The templates were Y2Auq7, Rwpvcd and Y63eEM.

| Removed (404) | Replacement | Price |
|---|---|---|
| Waffle Knit Turtleneck Jumper | Cable Knit Roll Neck Jumper | £59.95 |
| Round Toe Chelsea Boots | Fleece-Lined Lace-Up Ankle Boots | £49.95 |
| Cape Coat | Quilted Hooded Sherpa-Lined Jacket | £59.95 |
| Suede Chelsea Ankle Boots | Fleece-Lined Lace-Up Ankle Boots | £49.95 |
| Snowflake jumper (grid only) | Quarter-Zip Knitted Jumper | not shown |

- **Not changed:** the copy, the design, and the flow settings or timing.
- **Verified:** the live HTML matches the edited version, and all 19 storefront links return 200.
- **Next check:** compare VD4Z4g's click rate after 7 days of sends.

## Priority order (all need approval; item 1 is done)

1. ~~Post-purchase: replace the dead product links in Y2Auq7, Rwpvcd and Y63eEM.~~ **Done 28 Dec.**
2. Browse XaYTsR: swap in draft UM7wJD or move the email later. This is because of the spam complaint.
3. Copy fixes: remove "first order" (SHsNkX, XNBG9f), "no. 1" (Yr8Leg, TvBDCE, VVDzQD) and the unverified customer counts.
4. Checkout YyYfiH: swap in draft UA5fUM, and consider versions in the customer's language.
5. Welcome and abandoned cart: no structural change. Keep watching.
