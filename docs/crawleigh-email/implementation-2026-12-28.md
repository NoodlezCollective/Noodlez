# Flow corrections implemented on 28 December 2026

Klaviyo account VXSrV6 (Craw-leigh). The account was confirmed immediately before every write.

Every change below was made by editing template HTML only. Each live template was:
1. backed up byte-exact first
2. updated
3. read back and confirmed byte-identical to the approved file

After the uploads, flow triggers, filters, delays, subject lines, preview text, sender, tracking and status were re-read and are unchanged. Campaign 09 was not touched and stays unscheduled.

## Live changes

| Live template | Flow / email | Change | Saved (UTC) |
|---|---|---|---|
| Y2Auq7, Rwpvcd, Y63eEM | Post-purchase | 5 retired (404) products replaced with available ones | 05:38–05:42 |
| Y2Auq7 | Post-purchase | Quarter-Zip tile rebuilt at 600×780 with the same overlay as its neighbours, from the original product photo | 06:24 |
| VVDzQD | Abandoned checkout email 2 | Replaced with the UA5fUM design (details below) | 06:27 |
| TuUdZs | Browse abandonment email 2 | Replaced with the UM7wJD "How to wear it" design (details below) | 06:31 |
| SHsNkX | Welcome 1 | Details below | 06:34 |
| Yr8Leg, TvBDCE | Welcome 2 and 3 | "no. 1" → "best-selling", backed by data; unsupported "order most" wording made neutral | 06:31, 06:32 |
| XNBG9f, UQLXJU | Abandoned cart email 2 | Customer-count claim removed; "first order" removed | 06:24, 06:24 |
| V37dne | Abandoned cart buyer email 1 | Details below | 06:29 |
| TNPZkE, Wn7G4p | Browse email 1 and FAQ email | Details below | 06:26, 06:27 |
| TJMZ3C | Abandoned checkout email 1 | "Saved for a limited time" → "Ready when you are." | 06:25 |

### Details of the larger changes

**VVDzQD (abandoned checkout email 2, now the UA5fUM design)**
- Basket-focused layout with no cross-sells.
- Prices display correctly in all 8 checkout currencies.
- Bundle & Save box removed: its tiers include 15%, it doesn't apply on top of discount codes, and it is unverified for NZD and AUD.

**TuUdZs (browse abandonment email 2, now the UM7wJD design)**
- Men's and women's versions are chosen by product category, which covers 100% of December's men's views.
- Fixed £ look prices show only to viewers on GBP prices.
- No discount wording.

**SHsNkX (Welcome 1)**
- "first order" → "order", in the copy and in a rebuilt hero image.
- Instagram blocks removed.
- Delivery promise replaced with a link to the shipping page.

**V37dne (abandoned cart buyer email 1)**
- Customer-count claim → "Secure checkout".
- Stock claim ("ready to ship" / "in stock") removed.
- Bundle row removed.

**TNPZkE and Wn7G4p (browse email 1 and the FAQ email)**
- A price line is shown only when the event's own formatted price is in £, €, zł or Kč. Prices in "$" are hidden, because "$" alone doesn't say which dollar.
- The FAQ email also lost its customer-count claim and its delivery promise.

## Evidence behind the claims

- **"Best-selling coat":** the Sherpa-Lined Puffer Coat is the top coat and the top product overall (Ordered Product, last 90 days: 662 units, against 151 for the next coat). The men's hooded puffer is the top men's coat.
- **WELCOME10:** the conditions live only in Shopify, which wasn't checked. The wording is limited to "10% off your order": no first-order, expiry or minimum-spend claims.
- **Browse price data:** Viewed Product `Price` is a pre-formatted string in the viewer's currency. 30% of December views were not in GBP.

## Browse abandonment targeting (proposal only, not applied)

The data covers 13 Aug to 28 Dec 2026: 3,014 sends across the whole flow.

| Exclusion: Placed Order in the last N days | Sends removed | Attributed orders lost | Unsubscribe rate, removed vs kept |
|---|---|---|---|
| 7 days | 7.5% | 0 | 0.9% vs 1.6% |
| **14 days (recommended)** | 26.7% | 1 (£54.73) | 0.87% vs 1.81% |
| 30 days | 46.1% | 4 (£140.71) | 0.94% vs 2.09% |

- **Who would be removed:** 40% of email 2 sends went to someone viewing a product they had already bought. A 14-day window catches 57% of those.
- **Same-product exclusion:** Klaviyo filters can't compare the viewed product with order history, so this needs work outside Klaviyo.
- **December unsubscribes:** the December rise affected non-buyers too, so the old discount creative was part of the cause.

## Monitoring

- **When:** 4 Jan, 11 Jan, 27 Jan and 26 Feb 2027.
- **Baseline:** abandoned checkout email 2 over 30 days had 368 recipients, 1.13% unique click rate, 1 order (£0.17 per recipient) and 1.69% unsubscribes.
- **Targets at 60 days:**
  - click rate of 2.0% or more
  - 4 or more orders
  - unsubscribe rate of 1.7% or less

## Still open (needs the owner)

1. **Subject and preview lines** still carry unsupported wording. They are flow settings, so they were not changed:
   - Browse email 2 preview: "the more you choose, the more you save".
   - V37dne subject and preview: "ready to ship" / "In stock".
   - Yr8Leg subject and preview: "most-loved" / "order most".
   - R2vUzW subject: "ready to ship".
2. **The 14-day recent-buyer filter** on the browse abandonment flow.
3. **Bundle & Save / "Buy any 2" wording** remains in Y2Auq7, Rwpvcd and Y63eEM. The site banner itself advertises a 15% tier.
4. **The post-purchase hero image** still shows the retired Snowflake jumper.
5. **No orders outside GBP in 60 days,** although about 18% of checkouts are in other currencies.
6. **Abandoned checkout emails 3 and 4** are drafts.
