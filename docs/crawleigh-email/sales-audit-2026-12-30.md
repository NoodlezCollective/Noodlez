# Crawleigh sales audit: why recent campaigns produced almost no sales (30 Dec 2026)

Klaviyo account VXSrV6 (Craw-leigh). Read-only audit. Data pulled on 30 Dec 2026 from Klaviyo reporting, metric aggregates and K-SQL.

Throughout, **confirmed** means it was read directly from data. **Assumption** means it fits the data but has not been verified.

## Summary

- **Confirmed:** store-wide orders fell about 93% between early December and the week of 21 Dec. Product views, checkouts and new sign-ups all fell at the same rate, so the main cause is fewer people reaching the store, not a broken checkout or broken emails.
- **Confirmed:** campaigns were a small source of revenue even in the peak weeks. From 1 to 30 Dec they produced 4 orders and £297, about 0.7% of store revenue. Flows produced 33 orders and £1,904, about 4.2%.
- **Confirmed:** the main email weakness is the click rate. The 10 December campaigns averaged 0.6% (49 unique clicks from 8,266 recipients). Opens and delivery were normal.
- **Assumption:** the traffic drop comes from reduced paid ads and the Christmas delivery cut-off. Section 4 sets out the evidence and what is still unverified.

## 1. Store-wide trend (Klaviyo events, Europe/London weeks)

| Week starting | Orders | Revenue | Product viewers* | Checkouts started (Lasso) | Added to cart | New list sign-ups |
|---|---|---|---|---|---|---|
| 23 Nov | 360 | £22,633 | 282 | 488 | 152 | 362 |
| 30 Nov | 329 | £21,075 | 285 | 435 | 152 | 337 |
| 7 Dec | 271 | £16,385 | 236 | 397 | 136 | 270 |
| 14 Dec | 174 | £10,100 | 181 | 282 | 102 | 180 |
| 21 Dec | 26 | £1,368 | 97 | 66 | 20 | 21 |
| 28 Dec (part week to 30 Dec, 12:00) | 11 | £754 | 38 | 20 | 5 | 8 |

\*Klaviyo counts only identified visitors, so real traffic is higher. The trend is what matters.

Shopify's own "Checkout Started" metric stopped recording on 14 Dec. The Lasso checkout metric is now the only reliable checkout signal, and the table uses it.

## 2. Email contribution, 1–30 Dec

| Source | Orders | Revenue | Share of store revenue |
|---|---|---|---|
| Whole store | about 748 | about £45,500 | 100% |
| Flows | 33 | £1,904 | 4.2% |
| Campaigns | 4 | £297 | 0.7% |

Top earners:
- Checkout email 1 WrFkpK: 10 orders, £613
- Welcome 1 QV2UQu: 14 orders, £796

## 3. Campaign diagnostics (10 December campaigns)

| Factor | Finding | Status |
|---|---|---|
| Click rate | 0.6% on average. Healthy fashion brands typically see 1.5–3%; that benchmark is an industry rule of thumb, not Crawleigh data. | Confirmed weakness |
| Open rate | 31–46%. Campaign 09 was 17% at 13 hours (early). | Normal |
| Delivery | Bounces 0–1.2%; spam complaints 0–1 per send | Normal |
| Unsubscribes | 1.1–1.5% on the broad Engaged-90-day sends (01, 07, 05B) | Too high |
| List size | About 2,200 engaged contacts. At 0.6% clicks that is about 13 visitors per send. | Confirmed ceiling |
| Offer | "Up to 50% off" is shown site-wide, so emails add no new reason to buy | Confirmed on site |
| Landing pages | Product pages show "Ends today" (countdown stuck at zero), "Almost sold out" with every variant in stock, a hard-coded "4.8 · 6500 reviews", and "Order before midnight · Ships next day", which contradicts the shipping policy | Confirmed 29 Dec |
| International | 15.7% of orders ship outside the UK (60 days), but all prices are charged in GBP. Non-GBP checkouts end in an order 52.5% of the time against 73.9% for GBP. | Confirmed 28 Dec |
| Timing | Campaigns 06–09 went out after the probable Christmas delivery cut-off, mostly to recent buyers | Confirmed send dates; effect assumed |

## 4. Paid traffic and Christmas cut-off: confirmed vs assumed

**Confirmed:**
- Sign-ups (mostly made at checkout) and orders fell together. That is the pattern of fewer new visitors, not lower conversion.
- Catalog product titles in Klaviyo carry internal notes such as "[LOW ROAS 17-12, 14d Google: …]". So someone reviewed ad performance per product around 23 Nov and 17 Dec.
- The shipping policy states a 5pm cut-off, 1–2 days of handling and 5–8 days of transit. An order placed after about 14–16 Dec would not normally arrive by 25 Dec.
- Traffic did not recover in the week of 28 Dec, when post-Christmas sales usually lift traffic.

**Not verified (needs the ad accounts or Shopify analytics):**
- Whether ad spend was cut or paused, and when.
- Whether shoppers avoided ordering because of delivery times, as opposed to some other cause.
- Total sessions, including anonymous visitors.

## 5. Recommendations

The full plan is in [january-2027-recovery-strategy.md](january-2027-recovery-strategy.md).

1. Store owner: check ad spend from 14 Dec onwards.
2. Store owner: remove the false urgency and review claims from product pages.
3. Email: put flows ahead of campaign volume.
4. Email: send fewer, sharper, segmented campaigns with a specific reason to buy.
5. Email: judge each campaign at 48–72 hours, not at 13 hours.
