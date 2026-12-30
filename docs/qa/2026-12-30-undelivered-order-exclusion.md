# SCULP: undelivered-order promo exclusion (2026-12-30)

Account verified: QWzdRr / TheSculpStore before each write. No flows touched. Nothing scheduled or sent. Shopify not used.

## 1. Segment

**X79vh2: "EXCL — Order not yet delivered (promo exclusion)"**

Plain-language rule:

> (Placed Order ≥ 1 in the last 28 days **AND** Delivered Shipment = 0 in the last 28 days)
> **OR** a member of list SJPazY (the unresolved AfterSell hold list)
> **OR** a member of list Yg46rB (second parcels still in transit)

How it is built in Klaviyo. Groups are ANDed; conditions inside a group are ORed. The rule is written as (A ∨ S1 ∨ S2) ∧ (B ∨ S1 ∨ S2), which equals (A ∧ B) ∨ S1 ∨ S2.

- Group 1: Placed Order (XteH8d) count ≥ 1 in the last 28 days | member SJPazY | member Yg46rB
- Group 2: Delivered Shipment (QTUrUx) count = 0 in the last 28 days | member SJPazY | member Yg46rB

The API allows only one group id per membership condition, so each list has its own condition. The full JSON is in `docs/klaviyo-backups/2026-12-30/campaign_audiences_after_X79vh2.json`.

The segment is dynamic. A customer leaves it when a Delivered Shipment event arrives or when their order is more than 28 days old. Members of SJPazY or Yg46rB stay in it until they are removed from those lists.

## 2. Tracking coverage and choice of N (K-SQL, event data)

### Delivered Shipment, 1 Nov – 30 Dec

There were 3,575 events. Every one carries the "Delivery Hours" property (order to delivery).

| Percentile | Hours | Days |
|---|---|---|
| Median | 312 | 13.0 |
| p75 | 356 | 14.8 |
| p90 | 404 | 16.8 |
| p95 | 433 | 18.0 |
| p99 | 526 | 21.9 |
| Max | 818 | 34.1 |

### Coverage

Klaviyo cannot match an order to its delivery directly; neither event schema exposes the order id. So coverage is measured at profile level.

- 2,773 profiles ordered between 1 Nov and 15 Dec.
- 2,559 of them (92.3%) have a Delivered Shipment event.
- 214 (7.7%) have none, even 15 or more days later.
  - 213 of those 214 have a Fulfilled Order event.
  - 10 have Marked Out for Delivery.
  - 4 have Refunded Order.

So about 7–8% of shipped orders never receive a Delivered event. Most likely the carrier tracking never reported delivery. A pure "no delivery" rule therefore holds these customers until their order is 28 days old, instead of releasing them at around day 13. That is about 15 extra days of exclusion for roughly 8% of buyers. This is acceptable: the error is on the safe side, and it ends at day 28.

### Choice of N = 28 days

- 28 days covers p99 (21.9 days) plus about 6 days of buffer.
- Membership barely moves with N: 21 days → 630, 25 → 637, 28 → 640, 35 → 642 (as of 30 Dec, before adding the two lists).

## 3. Test: predicted vs actual

- K-SQL prediction for the order-and-no-delivery part, as of 30 Dec: 640 profiles.
- SJPazY has 6 members and Yg46rB has 2. None of these 8 fall inside the 640: the AfterSell orders are older, and the in-transit customers already have a delivery.
- Prediction: 640 + 8 = **648**.
- Klaviyo count after processing: **648**, an exact match.
- All 8 list members were checked individually and are in X79vh2. Profile IDs are kept in the scratchpad only.

## 4. Campaign audiences (backed up before, read back after)

Backup: `docs/klaviyo-backups/2026-12-30/campaign_audiences_before_X79vh2.json`. After-state: `..._after_X79vh2.json`. All messages are still in **draft**.

| Campaign | Included | Excluded (final) | Est. before | Overlap with X79vh2 |
|---|---|---|---|---|
| New year, new fit 01MA35J4RF3MZ2MKKPF97FDXPH | RSFTCV, YmPEPY | SJPazY, UcpjR4, Ufd4YQ, X79vh2, YunCMD | 3,105 | ≤509 in the included groups. Most were already excluded by YunCMD, Ufd4YQ or SJPazY. Exact net change not available (see note) |
| New year, new routine 01MA35J5YJX9T19V8D3KYEYD2D | Ufd4YQ | SJPazY, TTaKhy, U8tghn, UcpjR4, UjJM8F, VZvsiP, X79vh2, YunCMD | 500 | ≤270 in the included group. Net change not available |
| W1 Bras 01MAXPQNY08SV6DQH79SVBE45E | U8tghn | SJPazY, UcpjR4, X79vh2 | 62 | 0 |
| W1 Shapewear 01MAXPQXDXZ9QQHB56VH0ZDNZA | TTaKhy | SJPazY, U8tghn, UcpjR4, X79vh2 | 135 | 0 |
| W1 Mixed 01MAXPR5BQ9Z16W4X7NHRCA5FF | UjJM8F | SJPazY, TTaKhy, U8tghn, UcpjR4, X79vh2 | 40 | 0 |
| DRAFT SCULP 10 Boxing Day v3 01M76YZTQNB5CDHE5YJA3SA5J7 | RSFTCV | SJPazY, X79vh2 (both new) | 3,834 | about 492 |
| DRAFT SCULP 11 New Year, new confidence 01M76YZVVHHKQE3FVHGGMNMWG5 | RSFTCV | SJPazY, X79vh2 (both new) | 3,834 | about 492 |

The before-estimates match the sizes of the included groups (62 / 135 / RSFTCV 3,834), so they look current.

**Skipped:** "Campaign Exclusion — TEST DRAFT" (01M6HB54N84T178JQZ3T7XFP9D). It excludes UcpjR4 only. It is a test object, not a send.

**Note on estimates.** The after-change recipient estimates returned "no results / out of date" one minute after the refresh. I did not retry them. Two K-SQL overlap queries also disagreed with each other (one joined on a different profile key), so the overlaps above are approximate upper bounds. **Refresh the recipient estimate in the UI during the 07:30 QA.** For New year, new fit, the drop should be small, because YunCMD and Ufd4YQ already remove most recent buyers.

**Not done:** UcpjR4 (sunset) was not added to the two stale drafts. It is outside this change. Add it if either draft is ever reused (see the standing rule).

## 5. Known gaps

1. **Repeat buyers.** Take someone whose earlier order was delivered inside the 28-day window and who has placed a new order that hasn't arrived yet. Their delivery count is ≥ 1, so the rule doesn't catch them. Klaviyo segments cannot compare one metric's count with another's ("Delivered < Placed"), so this cannot be expressed. Size from history: **13 profiles** in the last 28 days (≥ 2 orders, ≥ 1 delivery, fewer deliveries than orders). If any of them is a known problem case, add them to SJPazY.
2. **Untracked deliveries.** About 7.7% of orders never get a Delivered Shipment event. Those customers are excluded until their order is 28 days old. This is conservative.
3. **Very late parcels.** Orders still undelivered after 28 days drop out of the rule automatically (max observed delay: 34 days). AfterSell or warehouse problem cases must be in SJPazY to stay excluded.
4. **Cancelled orders.** Cancelled Order (RsVZY9) data was not available to K-SQL. A customer who cancels is excluded until day 28. This was not modelled.

## 6. Keeping it current

- The segment updates itself. There is nothing to maintain for normal orders.
- Add unresolved AfterSell, warehouse or missing-parcel customers to **SJPazY**. Remove them once the issue is resolved and delivery is confirmed.
- Remove in-transit customers from **Yg46rB** once their second parcel is delivered.
- Check the count weekly. Normal range is about 400–700 (it rises after big sends or sales). A sudden drop to about 0 means Delivered Shipment tracking has broken. A count close to the number of 28-day buyers means delivery events have stopped arriving.
- Re-check N each quarter against the Delivery Hours percentiles (keep N ≥ p99 + 5 days).

## 7. STANDING RULE

**Every future SCULP promotional campaign must exclude all three of these:**

- **SJPazY** (unresolved AfterSell orders)
- **UcpjR4** (Sunset)
- **X79vh2** (Order not yet delivered)

Campaign QA must check this exclusion list before any scheduling request. Transactional emails (the Order journey flow XsRdFz: TRK0, TRK2) must **not** use these exclusions.

## 8. Flows (not changed; needs Cheryl's approval)

The same exclusion could be added to each promotional email's own filters, as a condition group {profile-group-membership, is_member false, group_ids [X79vh2]}:

- **Live:**
  - QVLK3y Abandoned Checkout v3 (AC1–3)
  - U24xVC Browse Abandonment v2 (AB1–2)
  - Wbft4a Added to Cart (ATC1–2)
  - Rm28YB Winback v2 (WB1–2)
  - Rv2Rsn Welcome Series (WEL1–3)
  - RATU2M Review Request v2 (R1, R2B). It is triggered by delivery, so the exclusion is mostly redundant, but it is harmless.
- **Manual:**
  - YyJFb4 Cross-sell v4 (XS1). Recommended before activation.
  - SL2sGn Cross-sell v2 (PP2)
  - VJWpHq Review Request old (R1, R2B)
  - VZcEFt Sunset (SUN1–2) — borderline
- **Never:** XsRdFz Order journey (transactional).
