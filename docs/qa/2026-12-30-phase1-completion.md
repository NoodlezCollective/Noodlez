# SCULP UK — audience protection Phase 1: completion report (30 Dec 2026)

Account checked before every write: Klaviyo QWzdRr / TheSculpStore / GBP / Europe/London. Shopify (read-only queries only): TheSculpStore (thesculpstore.com).
This file contains no customer names, emails or coupon codes. Profile and customer IDs are kept only in the private tracker, outside the repo.
Backups: `docs/klaviyo-backups/2026-12-30/phase1/` (`segment_X79vh2_before/after.json`, `campaign_audiences_before/after.json`).

Not touched: Shopify, flows and flow actions, forms, consent and subscriptions, list SJPazY membership, lists Yg46rB and SYGsqL, all sent campaigns, the "Campaign Exclusion — TEST DRAFT" campaign. Nothing was scheduled or sent. Nobody was suppressed or unsubscribed. Justin was not contacted.

## 1. What changed

| # | Object | Change | Before | After |
|---|---|---|---|---|
| 1 | Segment **Y2tNE5** "EXCL — Repeat buyer, recent order undelivered (promo exclusion)" | New. Placed Order (XteH8d) ≥1 in last 21 days AND Delivered Shipment (QTUrUx) = 0 in last 14 days | — | 651 (same as test segment Ud32L9) |
| 2 | List **S9ZS6C** "HOLD — Order issue (promo exclusion)" | New static list. 15 profiles added, each with at least one confirmed open order issue | — | 15 |
| 3 | Segment **X79vh2** | Added "member of S9ZS6C" as an extra OR condition in both condition groups (same pattern as SJPazY / Yg46rB) | 648 | **656** |
| 4 | 7 draft campaigns | Added S9ZS6C and Y2tNE5 to excluded; added UcpjR4 (sunset) to SCULP 10 and 11. All still Draft | see §5 | see §5 |
| 5 | 8 measurement segments | Deleted after the dependency check | 8 | 0 |

Unchanged counts: YunCMD 518, SJPazY 6.

X79vh2 grew by 8, not 15. The 6 SJPazY profiles were already in it, and one more HOLD customer was already inside the 28-day window.

## 2. Repeat-buyer rule: the 7 extra customers, checked one by one

These are the 7 customers that the rule catches beyond X79vh2 + YunCMD. Each one was checked in Shopify, read-only.

| Newest order(s) | Placed | Fulfilled | Carrier (4PX) status, last event | Earlier delivered order | Exclusion justified? |
|---|---|---|---|---|---|
| #SS183251 + #SS183571 | 13–14 Dec | 14 Dec | IN_TRANSIT, 24/25 Dec | #SS161701 (delivered 23 Nov), #SS171291 (delivered 9 Dec). Also #SS157001, IN_TRANSIT since 10 Nov | Yes |
| #SS181081 | 9 Dec | 10 Dec | IN_TRANSIT, 23 Dec | #SS169481 (delivered 6 Dec) | Yes |
| #SS184251 | 15 Dec | 15 Dec | IN_TRANSIT, 24 Dec | #SS170071 (delivered 2 Dec) | Yes |
| #SS183271 | 13 Dec | 14 Dec | IN_TRANSIT, 24 Dec | #SS171401 (delivered 9 Dec) | Yes |
| #SS183981 | 14 Dec | 15 Dec | IN_TRANSIT, 25 Dec | #SS172701 (delivered 10 Dec) | Yes |
| #SS183331 | 13 Dec | 14 Dec | IN_TRANSIT, 27 Dec | #SS172881 (delivered 9 Dec) | Yes |
| #SS183441 | 13 Dec | 14 Dec | IN_TRANSIT, 25 Dec | #SS172911 (delivered 9 Dec) | Yes |

- All 7 have a newest order that the carrier still shows in transit.
- None of them shows delivered at the carrier while missing a Klaviyo Delivered Shipment event. Klaviyo and Shopify agree for all 7.
- In each case the earlier order was delivered. That delivery is why X79vh2 (which looks for no delivery in 28 days) missed these customers.

## 3. Order Issue Hold list: per-order verification

Every order was checked in Shopify, read-only. The rules:

- **Confirmed issue:**
  - an AfterSell line is still unfulfilled; or
  - a partial fulfilment has an open line that no refund covers; or
  - the order is paid and unfulfilled after more than 3 days with no covering refund; or
  - the carrier's current status is an exception and the order was fulfilled more than 21 days ago.
- **Tracking gap:** stale in-transit or out-for-delivery status, or no tracking events at all. These were not added. Missing delivery data is not treated as non-delivery.
- **Resolved:** the order was refunded in full, or the open line was refunded.

**Decision on partial refunds.** All partial refunds in this store are money-only: Shopify records refunded quantity 0. The refunded quantity therefore cannot show whether the open line was refunded. Instead, the refund amount was compared with the open line's value, and the refund note was read.

- If the refund equals the open line exactly (notes such as "Wrong upsell" or "cancelled order"), the order is classed as RESOLVED, pending CS confirmation.
- If the refund does not match the open line, the order stays CONFIRMED.

These customers were never on the hold list, so this removes nobody. Adding them later is a one-step change.

### 3a. Confirmed: added to HOLD (15 orders, 15 customers)

| Order | Category | Reason | Evidence |
|---|---|---|---|
| #SS115411 | AfterSell | AfterSell line unfulfilled, no refund | PARTIALLY_FULFILLED, PAID; main item delivered 16 Sep |
| #SS135081 | AfterSell | same | main item delivered 19 Oct |
| #SS136771 | AfterSell | same | main item delivered 20 Oct |
| #SS138031 | AfterSell | same | main item delivered 23 Oct |
| #SS150311 | AfterSell | same | main item delivered 6 Nov |
| #SS153711 | AfterSell | same | main item delivered 9 Nov |
| #SS188451 | AfterSell | AfterSell line (£29.97) unfulfilled; a £0.00 refund was recorded on 29 Dec | Main item fulfilled 28 Dec, no tracking events yet. Was not in SJPazY; SJPazY was left unchanged |
| #SS142101 | Partial fulfilment | Open line £34.95 is not covered. The £26.22 "Wrong Upsell" refund matches a different, fulfilled line | PARTIALLY_REFUNDED; shipped part delivered 29 Oct |
| #SS123851 | Unfulfilled, paid | Unfulfilled since 21 Sep, no refund | UNFULFILLED, PAID, 3 lines |
| #SS134161 | Unfulfilled, paid | Unfulfilled since 4 Oct, no refund | UNFULFILLED, PAID, 2 lines |
| #SS159941 | Delivery exception | ATTEMPTED_DELIVERY on 19 Nov | Fulfilled 9 Nov, PAID |
| #SS164011 | Delivery exception | ATTEMPTED_DELIVERY on 8 Dec | Fulfilled 16 Nov |
| #SS168441 | Delivery exception | ATTEMPTED_DELIVERY on 10 Dec | Fulfilled 24 Nov |
| #SS174331 | Delivery exception | ATTEMPTED_DELIVERY on 11 Dec | Fulfilled 30 Nov |
| #SS175251 | Delivery exception | ATTEMPTED_DELIVERY on 15 Dec | Fulfilled 1 Dec |

No customer currently has more than one confirmed order. The tracker keeps one row per order, so a customer stays on the list while any of their confirmed rows is open.

### 3b. Resolved: not added (10 orders)

| Order | Why it is resolved |
|---|---|
| #SS139731 | Open lines £34.95 + £28.47 = £63.42, which equals the refund of £63.42 ("Wrong Upsell") |
| #SS141521 | Open line £24.72 equals the refund of £24.72 ("Wrong upsell"); a second refund of £32.95 was also made |
| #SS142231 | Open line £22.47 equals the refund of £22.47 ("Wrong upsell") |
| #SS153171 | Open line £29.97 equals a refund of £29.97 (another refund of £19.97 was also made) |
| #SS157391 | Open line £26.22 equals the refund of £26.22 ("Wrong upsell") |
| #SS158501 | Open line £26.22 equals the refund of £26.22 ("Wrong upsell") |
| #SS144681 | Unfulfilled line £39.95 equals the refund of £39.95 ("cancelled order"); £3.99 shipping was kept |
| #SS144841 | Unfulfilled lines £29.95 + £22.47 = £52.42, which equals the refund of £52.42 ("cancelled order") |
| #SS161471, #SS172141 | Refunded in full |

Customer service (CS) should confirm the 8 value-matched refunds. Add any order that CS says is still open.

### 3c. Tracking gap or unconfirmed: not added, for CS review (23 orders)

All 23 are PAID and shipped by 4PX. Status and last carrier event:

- **No tracking events at all:** #SS177921 (fulfilled 5 Dec), #SS179381 (7 Dec), #SS179831 (8 Dec), #SS180091 (9 Dec).
- **Stale for more than 30 days:**
  - In transit: #SS157001 (10 Nov), #SS158151 (8 Nov), #SS159431 (15 Nov), #SS159641 (14 Nov), #SS161761 (15 Nov), #SS169721 (26 Nov).
  - Out for delivery: #SS158941 (18 Nov), #SS162631 (28 Nov).
- **Out for delivery, 14 to 17 Dec:** #SS175871 (15 Dec), #SS176881 (17 Dec; already held in Yg46rB).
- **Still moving (last event 16–29 Dec):**
  - #SS177551: attempted on 28 Dec, out for delivery again on 29 Dec.
  - In transit: #SS174711 (28 Dec), #SS177871 (24 Dec), #SS178051 (25 Dec), #SS178361 (24 Dec), #SS178681 (24 Dec), #SS179241 (16 Dec), #SS180041 (24 Dec).
  - Out for delivery: #SS180211 (24 Dec).

Suggested CS priority: first the 4 with no events, then the 8 that have been stale for more than 30 days. Add an order to HOLD only once CS confirms it was not received.

## 4. Scheduled-campaign audit (read-only)

There are 29 non-archived campaigns: 7 Draft (plus the TEST draft) and 21 Sent. **None is Scheduled, Sending or Queued.** No scheduled campaign is missing protections, and none was edited.

Several sent campaigns since 8 Dec excluded only UcpjR4 and/or UMimVA, without SJPazY or X79vh2. This is historical and cannot be changed. It is a reminder to start future campaigns from the protected draft pattern.

## 5. Draft campaign audiences: final (read back after the update; all still Draft)

| Campaign | Included | Excluded (final) |
|---|---|---|
| New year, new fit 01MA35J4RF3MZ2MKKPF97FDXPH (audience 01MA35J4SQP8PB07QTRZQHZ9WH) | `["RSFTCV","YmPEPY"]` | `["S9ZS6C","SJPazY","UcpjR4","Ufd4YQ","X79vh2","Y2tNE5","YunCMD"]` |
| New year, new routine 01MA35J5YJX9T19V8D3KYEYD2D | `["Ufd4YQ"]` | `["S9ZS6C","SJPazY","TTaKhy","U8tghn","UcpjR4","UjJM8F","VZvsiP","X79vh2","Y2tNE5","YunCMD"]` |
| W1 Bras 01MAXPQNY08SV6DQH79SVBE45E | `["U8tghn"]` | `["S9ZS6C","SJPazY","UcpjR4","X79vh2","Y2tNE5"]` |
| W1 Shapewear 01MAXPQXDXZ9QQHB56VH0ZDNZA | `["TTaKhy"]` | `["S9ZS6C","SJPazY","U8tghn","UcpjR4","X79vh2","Y2tNE5"]` |
| W1 Mixed 01MAXPR5BQ9Z16W4X7NHRCA5FF | `["UjJM8F"]` | `["S9ZS6C","SJPazY","TTaKhy","U8tghn","UcpjR4","X79vh2","Y2tNE5"]` |
| DRAFT SCULP 10 01M76YZTQNB5CDHE5YJA3SA5J7 | `["RSFTCV"]` | `["S9ZS6C","SJPazY","UcpjR4","X79vh2","Y2tNE5"]` |
| DRAFT SCULP 11 01M76YZVVHHKQE3FVHGGMNMWG5 | `["RSFTCV"]` | `["S9ZS6C","SJPazY","UcpjR4","X79vh2","Y2tNE5"]` |

- **Drafts without YunCMD** (it was not added, as instructed): W1 Bras, W1 Shapewear, W1 Mixed, SCULP 10 and SCULP 11.
  - The W1 winback segments already require no order after 5 Nov, so for them YunCMD would be redundant.
- **New year, new fit** still has the past stored send time of 29 Dec. It must be rescheduled before use.
- **Recipient estimates:** one refresh was requested for each of the 7 messages. The estimates were still not ready when checked, so no figures are reported. Re-check them in the Klaviyo UI before sending.

## 6. Deletions

UGsyPA, Td7WAw, Ud32L9, XtmLpx, UuGxVp, Y3xiMQ, T82cce and YiXzVD were deleted after these checks:

- Each segment had no flow triggers.
- None appears in the audience of any of the 29 non-archived campaigns.
- None appears in the action filters of any of the 20 flows (all 92 actions were read live).
- None is referenced in any segment definition. Only segments updated on 30 Dec could reference them; those were checked.
- None appears in the backup or proposal JSON files.

A read-back confirms that all 8 are gone.

## 7. TRK0 / TRK2 (Order journey, flow XsRdFz): recommendation only, nothing changed

**What is in them now:**

| | TRK0 118643698 "Packed and on its way" (template RviKh3) | TRK2 118643700 "Your SCULP order update" (template WBp8JD) |
|---|---|---|
| Transactional flag | **false** | **false** |
| Smart Sending | **on** | **on** |
| Filters | Not delivered AND not out for delivery since flow start | same |
| Preview text | "…plus three bestselling bras" | "…plus a few pieces that pair well with it" |
| Promotional content | "Adding a bra? Buy 2, get 1 free" heading, 3 product tiles with prices, "Shop bras" button, offer terms | "Pairs well with your order" heading, 3 product tiles with prices, "Buy 2, get 1 free" copy, "Shop bestsellers" button, offer terms |
| Essential content | Tracking link (ParcelPanel with tracking number), "Track my order" button, support contact | same |

**Risks:**

1. **Unsubscribed customers get no tracking email at all.** Because the emails are marked non-transactional, Klaviyo only sends them to people who can receive marketing.
2. **Smart Sending can skip the tracking email** for anyone who received a campaign or flow email within the Smart Sending window.
3. **Promotions reach held customers.** HOLD, SJPazY and undelivered customers receive these promotions inside their tracking email. That includes AfterSell and attempted-delivery cases, the very people the hold list protects.
4. **Compliance.** Simply switching on the transactional flag would not be compliant while the emails carry offers. Klaviyo's transactional approval and UK PECR / ICO guidance both require transactional messages to be free of promotional content.

**Recommended structure (prepare and approve before building):**

- **A. Preferred.** Clone each template as a "service" version that keeps only the header, the tracking hero, the greeting and the "Track my order" button, and support/policy links in the footer.
  - Remove the product tiles, the offer copy and the promotional preview text.
  - Example neutral preview: "Your tracking link is inside."
  - Then ask Klaviyo to mark TRK0 and TRK2 as transactional and turn Smart Sending off.
  - Essential order information then reaches every customer, whatever their marketing consent or hold status.
- **B. If promotion must stay.** Wrap the promotional rows in a conditional block that only renders for eligible profiles: subscribed, AND not in S9ZS6C / SJPazY / X79vh2 / Y2tNE5.
  - Keep the email non-transactional, but turn Smart Sending off.
  - Klaviyo template conditionals cannot test segment membership directly, so this needs a profile property kept in sync (for example "promo_eligible"). Option A is simpler and safer.
- **C. Alternative.** Keep the tracking email purely transactional and move the "pairs well" content into a separate, filtered marketing email (for example the existing Cross-sell flow after delivery).

## 8. Monitoring (add to the daily AfterSell check; proposal wording, the scheduled task itself was not edited)

**Daily:**

- Record the counts of X79vh2, YunCMD, Y2tNE5, S9ZS6C and SJPazY.
- Re-check every open tracker row in Shopify.
- Propose additions when an order meets an entry rule:
  - an AfterSell line is open after the batch;
  - a partial fulfilment has an uncovered open line;
  - an order is paid and unfulfilled after more than 3 days;
  - the carrier shows an exception and the order was fulfilled more than 21 days ago;
  - CS confirms a case.
- Propose a removal only when **every** confirmed row for that customer is resolved:
  - delivered, or
  - the open line was fulfilled and delivered, or
  - a full refund, or a refund that covers the open line, was confirmed by a person, or
  - CS closed the case.
- A partial refund on its own never removes anyone.
- Record for each addition or removal: the order number, the reason, the Shopify evidence, the audience impact (the change in X79vh2) and any unresolved cases.

**Tracking-gap list:** re-check the 23 orders in §3c daily, and escalate to CS any that stay without a scan.

**Weekly:**

- Spot-check 5 HOLD customers and 5 Y2tNE5 customers against Shopify.
- Confirm that no promotional email reached them.
- Confirm that the TRK emails still sent to HOLD customers.

## 9. Remaining limitations

- Shopify money-only partial refunds do not record a quantity. Whether an open line was refunded is inferred from the amount and the note, and needs CS confirmation.
- Klaviyo receives no partial-refund events and no Cancelled Order events, so the hold list has to be maintained from Shopify.
- Y2tNE5 is a time-window heuristic. In the snapshot, 3 repeat buyers with an undelivered order are still missed. The rule's counts change from day to day.
- There is no CS data source. CS issues can only be entered manually.
- Recipient estimates were not available.
- TRK0 and TRK2 still carry promotion and are non-transactional (§7).
- Phase 2 (flow filters) and Phase 3 remain pending approval.

## 10. Rollback

- **Campaigns:** restore `excluded` from `phase1/campaign_audiences_before.json`, removing only S9ZS6C and Y2tNE5 (and UcpjR4 on SCULP 10 and 11). Never remove SJPazY, X79vh2 or UcpjR4 from the others.
- **X79vh2:** restore `phase1/segment_X79vh2_before.json`, which drops the S9ZS6C condition. Expect the count to return to about 648.
- **Y2tNE5:** remove it from the campaign exclusions first, then delete it. Nothing else references it.
- **S9ZS6C:** remove it from X79vh2 and the campaigns first. Leave the list empty rather than deleting it until every reference is gone.
- **SJPazY:** untouched throughout, so AfterSell protection survives any rollback.
- **Measurement segments:** the deletions are not reversible, but the definitions are recorded in the measurement report and can be recreated.
