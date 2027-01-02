# Campaign 09 "Complete the look (multi-buy)": audience and website audit, 28 Dec 2026

Account VXSrV6 (Craw-leigh).
- Campaign: 01MA3477EKV91CTCF0XJ1R1405
- Message: 01MA3477JWH453BXBNAFA4YF33, status **draft, not scheduled**
- Template: TNXKpH
- Subject: "Winter Looks. Better Prices."

This file holds aggregate figures only. Profile-level IDs live only in Klaviyo list VB4nKJ.

## Audience history

| Step | Include | Exclude | Emailable |
|---|---|---|---|
| Original | Engaged 90d (WwRueF) | XkRVCd | – |
| 28 Dec (a) | High-intent 30d (XnugGD) | XkRVCd, TcR6Bf | ~964 |
| 28 Dec (b) | XnugGD | + RbTymS (ordered 7d) | 942 |
| 28 Dec (c) | XnugGD | + WzqGSf (transactional-click-only; 90 removed, 77 emailable) | ~865 |
| 28 Dec (d) | Static list VB4nKJ, current intent | XkRVCd, TcR6Bf, RbTymS, WzqGSf | 463 |
| 28 Dec (e) | VB4nKJ, minus browse-only 15–30 days | same four | 343 |
| 28 Dec (f) | VB4nKJ, minus single-day browse-only (49) | same four | **294** |

Each step was backed up before the change. Smart Sending-style throttling ("throttle-for-campaigns-and-flows"), tracking, UTM settings and the design are unchanged.

## Findings

### Population
The base population is 1,006 profiles (XnugGD after exclusions, no order in 7 days).
- 601 completed a purchase after their latest cart or checkout.
- 410 of those have done nothing since.

### Checkout opt-ins
598 of 748 "recent subscribers" signed up within 60 minutes of an order, so they are checkout opt-ins, not new subscribers.

### Genuine subscribers: 150 (140 + 10)
- 140 have never ordered.
- 10 ordered, but not within 60 minutes of their sign-up.
- An earlier figure of 154 compared sign-ups only with the latest order. 4 of those people signed up at checkout on an earlier order, so they no longer count.

### Group comparison, last 90 days (all profiles, including people now unsubscribed)

| Group | Profiles | Click rate per received email | Unsubscribe rate per received email |
|---|---|---|---|
| Marketing clickers | 103 | 16.7% | 1.35% |
| Browsed after purchase | 442 | 4.1% | 1.05% |
| Open cart or checkout | 120 | 2.3% | 0.56% |
| Genuine subscribers | 150 | 1.8% | 1.34% |
| No current intent | 506 | 0.3% | 1.66% |
| **Current intent, before reduction** | 500 (463 emailable) | 5.00% | 0.94% |
| Removed: browse-only, 15–30 days | 127 (120 emailable) | 0.37% | 0.93% |
| Current intent, after 1st reduction | 373 (343 emailable) | 6.67% | 0.94% |
| Removed: single-day browse-only (0–14 days) | 52 (49 emailable) | 0.00% | 0.00% |
| **Current intent, final** | 321 (**294 emailable**) | **7.21%** | 1.02% |

### People whose only signal was browsing (225 emailable before the reduction)
- **Last browsed:** 18 at 0–3 days, 33 at 4–7 days, 54 at 8–14 days, 120 at 15–30 days.
- **Who they are:** 231 of the 237 profiles bought in the last 90 days.
- **Engagement:** 0.26% click rate.

### People who browsed on only one day (120 in the 463 list)
- 71 last browsed 15–30 days ago and were removed by the approved rule.
- **49 remain**, not excluded automatically:
  - Last browsed: 9 at 0–3 days, 17 at 4–7 days, 23 at 8–14 days.
  - Across all 120: 83 viewed one product once, and 115 ordered in the last 90 days.
  - Across all 120: 109 also clicked a transactional email. This suggests they were checking an order they had already placed rather than shopping.
  - The 49 still in the list had 0 campaign clicks in 90 days.
- Removed on 28 Dec with the owner's approval. The list is now 294.

### Possible order-checkers still in the list (55)
These 55 people browsed on more than one day, and browsing is their only signal. 55 clicked a transactional email, 55 ordered in the last 90 days, and none clicked a campaign. They are kept and reported only; removing them needs approval. Without them the list would be 239.

The 294 by signal (people can have more than one):

| Signal | People |
|---|---|
| Marketing click | 93 |
| Open cart or checkout | 111 |
| Genuine subscriber | 133 |
| Browsing | 238 |

## Website audit, 28 Dec (read-only; GBP storefront)

Checked on the 4 product pages in the email:

| Product | Price | Compare-at | Variants available |
|---|---|---|---|
| Sherpa coat | £59.95 | £119.95 | 15/15 |
| Men's puffer | £59.95 | £119.95 | 10/10 |
| Cardigan | £49.95 | £99.95 | 24/24 |
| Boots | £49.95 | £99.95 | 66/66 |

| # | Issue | 28 Dec status |
|---|---|---|
| 1 | "Save 50%" against a compare-at price that has not been verified | **Present** on all 4 |
| 2 | "Winter Sale · Ends today" (seen on 18, 24, 25, 26 and 28 Dec) | **Present** on all 4 |
| 3 | "Almost sold out" while every size is available | **Present** on all 4 |
| 4 | "4.8 · 6,500 reviews", set by hand in the page code (`data-cr-manual-count="6500"`, `data-cr-manual-rating="4.8"`) | **Present** on all 4 |
| 5 | "Order before midnight · Ships next day" | **Present** on all 4 |

On issue 5, the shipping policy says otherwise:
- Order cut-off is 5:00 PM GMT.
- Handling takes 1–2 business days.
- Transit takes 5–8 business days.

Screenshots were taken at 390 px width (session scratch: `dec28/audit28/shots`).

## Other landing pages (28 Dec)

No page on craw-leigh.com is free of the problems:
- **Home, collection and search pages:** every product card shows "Save 50%" next to a £119.95 or £99.95 compare-at price.
- **Every page, including the cart, the shipping policy and About us:** a site-wide bar reads "Winter Sale · Up to 50% off · Ends in 00h 00m 00s".
- **Checkout links that skip the product page** (`/cart/<variant>:1`): these redirect to Shopify checkout, but this sandbox blocks the checkout host, so I could not check what the checkout page shows. These links also fix the size before the customer has chosen one.

## Flow check, last 7 days (no changes made)

| Flow | Recipients | Results |
|---|---|---|
| Welcome WVjBYy | 26 | 3 orders, £170.76. Bounce rate 7.7% (2 bounces) |
| Browse abandonment XMZW5u | 153 | 1 order, £54.73. Unsubscribe rate 2.0%; message XaYTsR at 3.3% |
| Abandoned checkout VyqwJ3 | 44 | 0 orders. Unsubscribe rate 2.3%. Email 2 (YyYfiH): 22 recipients, 0 orders |
| Abandoned cart RXzvFX | 12 | 0 orders |
| Post-purchase Vbit8r | 364 | 0 orders. Message VD4Z4g: 222 recipients, 0 clicks, 4 unsubscribes (1.8%) |
| Order journey XKJgAY | 177 | 33% click rate (order tracking). Bounce rate 0.6% |

## Recommendation: HOLD

- **Customer trust.** All five misleading claims are live on every landing page. Sending would drive the highest-intent customers to pages showing a fake deadline, false scarcity, a hardcoded review count and a delivery promise the policy contradicts. That carries a real risk of complaints and refunds, and it harms trust and the sender's reputation.
- **Commercial benefit is small.** Across 12 campaigns in 30 days, Klaviyo attributes 4 orders (£323). Click rates were 0–1%, and unsubscribe rates were up to 1.5%. With 294 recipients and a 7.2% historical click rate, about 20 clickers are likely, and at most a few orders.
- **Re-evaluate on 29 Dec.** Regenerate the audience, then recheck the five issues. Change to **GO** only if the misleading claims are removed or corrected.

## Options that avoid the problem pages (no Shopify changes)

Changing the email copy alone does not solve this, because any link to the shop lands on pages that carry the false claims.

1. **Recommended: a service email with no shop link.** Content: how delivery really works (5pm cut-off, 1–2 days handling, 5–8 business days in transit), how returns work, and how to track an order. It would link only to Track Your Order and the policy pages, and include an invitation to reply.
   - Those pages still show the site-wide sale bar. To avoid sending people to it, the email can carry all the information itself.
   - It builds trust and should reduce "where is my order?" contacts. It earns no direct revenue.
   - It needs a separately approved audience, design and Gmail test.
2. **Direct-to-checkout links** (`/cart/<variant>:<qty>`). These skip the product pages.
   - They are blocked until a real Gmail test click proves three things: the checkout shows no false claims, the price is right, and the bundle discount applies.
   - Size has to be chosen in the email, which means many links. That suits only the open-cart group, which the live flows already cover.
3. **Rely on the live flows.** Abandoned cart, Abandoned checkout and Browse abandonment already reach the people with the strongest intent.
4. **Hold campaign 09 until the five claims are fixed** on the site, then reuse the approved design and the 294 audience, refreshed on the send day.

Not viable: a Klaviyo-hosted lookbook or landing page. Its "shop" buttons would still lead to the same product pages.

## Flow audit, last 30 days (read-only, 28 Dec)

| Flow | Recipients | Orders / revenue | Bounce rate | Unsubscribe rate | Notes |
|---|---|---|---|---|---|
| Welcome WVjBYy | 256 | 13 / £796 | 2.7% | 1.2% | Best performer. Email 1 (QV2UQu) brought 13 orders; its bounce rate is 3.6%. |
| Abandoned checkout VyqwJ3 | 1,313 | 14 / £800 | **4.3%** | 1.3% | Email 1 (WrFkpK) bounces 7.0%. Since the bot filter went in on 21 Dec, the 7-day bounce rate is about 2.3% (baseline 5.3%), so it is improving. |
| Browse abandonment XMZW5u | 888 | 2 / £158 | 0.5% | 1.5% | Message XaYTsR: 2.7% unsubscribes and **1 spam complaint (0.30%, above the 0.1% limit)**. |
| Post-purchase v2 Vbit8r | 1,187 | 1 / £10 | 0.8% | 0.9% | Message VD4Z4g: 505 recipients, 1% click rate, 1% unsubscribes, no orders. |
| Abandoned cart RXzvFX | 84 | 1 / £99 | 2.4% | 0% | Low volume. |
| Order journey XKJgAY | 1,712 | n/a | 1.1% | 0.06% | 35% click rate, from people tracking orders. |

Also in the report: TGrCSn (now set to manual) and UV7yht (now in draft) still show sends from earlier in the 30-day window. Nothing was changed. Any edit to a live flow needs the owner's approval.

**Recommendations, all awaiting approval:**
1. Rework or pause browse-abandonment message XaYTsR, because of its spam complaint and unsubscribe rate.
2. Review the content and timing of post-purchase message VD4Z4g.
3. Extend the bot and typo-domain filter to abandoned-checkout emails 3 and 4 (item B2 in the action plan).
4. Turn on address validation in Lasso checkout, which needs Justin (item B4).

## 29 Dec recheck (10:13 UTC)

**Campaign status:** scheduled for 29 Dec 19:00 UK, at the user's approval. Before scheduling, the copy was corrected:
- subject "Winter Looks. Bundle & Save."
- only the 10% tier shown
- "sale", "favourites", "eligible" and "tracked" wording removed
- pre-change backup kept as template WWBRHb

I did not refresh the audience list VB4nKJ, because doing so would change the audience the user approved.

**Website claims (read-only, UK/GBP).** All five are still live on the 4 product pages:
- "Save 50%" against the compare-at price
- "Ends today"
- "Almost sold out", although every variant is available
- "4.8 · 6500 reviews", hard-coded (`data-cr-manual-count="6500"`)
- "Order before midnight · Ships next day", which contradicts the shipping policy

The site-wide bar "Winter Sale · Up to 50% off · Ends in 00h 00m 00s" is also still shown on the home and best-sellers pages.

**Recommendation:** HOLD under the 28 Dec rule. The email itself is accurate, but it sends recipients to pages carrying these claims. The decision to unschedule or send is the user's.
