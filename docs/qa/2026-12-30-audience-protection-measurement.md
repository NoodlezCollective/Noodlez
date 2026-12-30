# SCULP UK — audience protection measurement (30 Dec 2026)

Status: **measurement only**. Nothing has been changed on any campaign, flow, list, form, consent or Shopify. All proposals below are pending approval.

- Klaviyo account checked before every write: QWzdRr / TheSculpStore / GBP / Europe/London.
- Shopify (read-only queries only): TheSculpStore (thesculpstore.com).
- No customer names, emails or coupon codes are in this file. Order numbers are used only for the refund cross-check.
- Event snapshot: all Placed Order events from 29 Sep 2026 (6,000) and all Delivered Shipment events from 16 Oct 2026 (5,000), analysed per order (Placed Order `$event_id` = Shopify order id = first part of the Delivered Shipment `$event_id`). "Now" = latest event, 30 Dec 00:37 UTC.

## 1. Recent-purchase exclusion: 14 vs 21 vs 28 days

The 14-day blanket exclusion is already in place: segment **YunCMD** "Placed order in last 14 days (campaign exclusion)" = Placed Order ≥1 in the last 14 days. It currently has 518 profiles and is already excluded from the New fit campaign. So 14 days is the current state, not a new proposal.

### Counts layered on X79vh2 (648, "order not yet delivered")

"Undelivered order" means a Placed Order in the last 28 days with no Delivered Shipment event for **that order id**.

| Blanket rule | Klaviyo count | Extra people beyond X79vh2 | …of whom have an undelivered order (needed) | …all orders delivered (excluded for no reason) | Extra people beyond X79vh2 + YunCMD | Engaged subscribers lost beyond current exclusions* |
|---|---|---|---|---|---|---|
| Placed Order last 14d (YunCMD, **current**) | 518 | 27 | 25 | **2** | — | — (already applied) |
| Placed Order last 21d | 877 | 246 | 33 | **213** | 219 (8 needed, 211 not) | **172** (≈4.5% of RSFTCV 3,834) |
| Placed Order last 28d | 1,295 | 654 | 35 | **619** | 627 (10 needed, 617 not) | **461** (≈12% of RSFTCV) |

\* Measured in segments Y3xiMQ / T82cce: subscribed AND opened or clicked in 90 days AND not sunset-suppressed AND not in lists SJPazY/Yg46rB AND not in X79vh2 AND not in YunCMD (the conditions are written inline because segments cannot reference other segments). This is close to, but not exactly, the New fit audience: it leaves out YmPEPY, list SAjQHu and Ufd4YQ.

### Repeat buyers with a newer undelivered order

When measured per order, **35** profiles are not in X79vh2 but have an undelivered order from the last 28 days. They had a delivery in the last 28 days, but for a different order. The earlier figure of 13 used a narrower definition. This figure is per order id.

- YunCMD (14 days) already catches 25 of the 35.
- **10 remain missed.** Their newest undelivered order is 14.6–26.6 days old.

### Hybrid rules tested (segment-expressible)

| Rule | Extra beyond X79vh2 + YunCMD | Catches of the 10 remaining misses | Delivered customers excluded for no reason |
|---|---|---|---|
| **R1: Placed Order ≥1 last 21d AND Delivered Shipment = 0 last 14d** (segment Ud32L9) | **7** | **7** | **0** |
| Placed Order last 21d AND no Delivered Shipment 10d | 8 | 7 | 1 |
| Placed Order last 21d AND no Delivered Shipment 7d | 9 | 7 | 2 |
| Placed Order last 28d AND no Delivered Shipment 14d | 25 | 8 | 17 |
| Placed Order last 28d AND no Delivered Shipment 7d | 276 | 9 | 267 |
| "Placed Order last 14d AND (no Delivered Shipment 14d OR ≥2 orders in 28d)" as a replacement for YunCMD | catches the same 25 as YunCMD, 0 unnecessary (YunCMD has 2) | — | — |
| "≥2 orders 28d AND ≤1 delivery 28d" | 15 (all needed) | — | 0 — but it misses repeat buyers whose earlier order was placed more than 28 days ago |

R1 costs only about 4 engaged subscribers (segment UuGxVp).

### Historical revenue impact (method and results)

Method: take every Placed Order since 28 Oct 2026 that has a Klaviyo attribution, split into campaign (71 orders, £2,297.13) and flow (123 orders, £5,195.09). For each one, look for an earlier order by the same profile placed more than 1 hour and no more than N days before it. Then check whether that earlier order had a Delivered Shipment event by the time of the new order. Order time is used in place of send time; the attribution window is 5 days, so this is an approximation. The sample is small, so treat these as indicative figures.

| Window N | Campaign revenue from people who had ordered within N days | …earlier order still undelivered | …earlier order already delivered (lost needlessly) | Flow revenue from same group | …undelivered | …delivered |
|---|---|---|---|---|---|---|
| 14d | £829.74 (36.1%, 20 orders) | £631.12 (12) | £198.62 (8) | £886.17 (22) | £667.54 | £218.63 |
| 21d | £1,351.94 (58.9%, 47) | £631.12 (12) | **£720.82 (35)** | £1,549.06 (41) | £667.54 | £881.52 |
| 28d | £1,579.59 (68.8%, 55) | £694.04 (13) | **£885.55 (42)** | £1,734.74 (51) | £667.54 | £1,067.20 |

Recent buyers bring in a large share of campaign revenue. Going from 14 to 21 days would have cost about £522 more campaign revenue in roughly 9 weeks. Going to 28 days would have cost about £687 more. Almost all of that extra loss comes from customers whose earlier order had already been delivered.

### Recommendation (1)

Keep **14 days** (YunCMD) plus X79vh2. Add **R1** ("ordered in last 21 days AND no delivery in last 14 days") as a third exclusion: it catches 7 of the 10 remaining repeat-buyer misses and excluded no delivered customer in this snapshot. Do **not** move to a blanket 21 or 28 days.

## 2. Cancellation, refund and fulfilment events in Klaviyo

| Metric (id) | Source | Events Oct–Dec 2026 | Useful properties (no PII) | Can it separate full refund / partial refund / cancellation? |
|---|---|---|---|---|
| Cancelled Order (RsVZY9) | Shopify | **0 ever** | — | Shopify also has **0 cancelled orders** (`status:cancelled` count = 0), so there is no data to test |
| Refunded Order (V3MLZ7) | Shopify | 145 (44/63/38) | `$value` (= order total, not the refund amount), FulfillmentStatus, Item Count, Items; `$extra.financial_status`, `$extra.refunds[].transactions`, `$extra.cancelled_at`, `$extra.cancel_reason` | All 145 events have `financial_status = refunded`. **Only full refunds reach Klaviyo.** |
| Fulfilled Order (TfmTuC) | Shopify | 5,856 | FulfillmentStatus, Item Count | n/a |
| Fulfilled Partial Order (WEMmUU) | Shopify | 37 | top-level FulfillmentStatus `partial` / `fulfilled` (the last shipment of a split order fires with `fulfilled`) | Partial fulfilment only |
| Marked Out for Delivery (RZAwuk) | Shopify | 1,068 (since Nov) | — | n/a |
| Delivered Shipment (QTUrUx) | Shopify | 6,041 | `$event_id` = order id:fulfillment id, Delivery Hours, Transit Hours, Tracking Company | Delivery per shipment |
| Ordered Product (VENPBJ) | Shopify | — | line level | n/a |

Shopify cross-check (read-only, order numbers only):

- **Fully refunded:** #SS149471, #SS142951, #SS168531, #SS164091, #SS154031. Shopify shows REFUNDED and none are cancelled; all 5 have a Refunded Order event in Klaviyo.
- **Partially refunded:** #SS175591, #SS171031, #SS171861, #SS175161, #SS179721, #SS181311. Shopify shows PARTIALLY_REFUNDED; **none of the 6 has any Klaviyo refund event**.
- Since 1 Oct, Shopify has 359 partially refunded orders and 93 fully refunded orders.

Conclusions:

- A full refund can be used as a signal: the Refunded Order event only fires on full refunds. Segments cannot filter on `$extra` fields, though, so the refund amount cannot be checked inside a segment.
- Partial refunds are invisible to Klaviyo, so they cannot trigger anything. **Partial refunds must never trigger removal from the hold list.** Even a full refund should not remove anyone automatically; it can only flag the person for review (see the hold criteria document).
- Cancellations cannot be automated: there is no event and no cancelled orders exist. If cancellations start, verify the Cancelled Order event before relying on it.
- Partial fulfilment can be detected. Segment YiXzVD ("Fulfilled Partial Order with FulfillmentStatus=partial in 60d AND no FulfillmentStatus=fulfilled event in 60d") returned **5**, which shows the top-level property filter works. Shopify shows 16 orders with partial fulfilment status (all time), so manual list entry is still needed for older or edge cases.
- Undelivered after 21 days, single-order customers: segment XtmLpx ("Placed Order 21–60 days ago AND no Delivered Shipment 60d") returned **33**. Per order, 34 orders aged 21–60 days have no delivery event (34 profiles); 5 of those are repeat buyers that a segment cannot express, so they need manual or list entry.

## 3. Validation — current vs proposed

| Item | Current | Proposed (X79vh2 + YunCMD + R1) |
|---|---|---|
| Exclusion size | X79vh2 648 + YunCMD 518 (≈667 unique, from the event snapshot) | about 674 unique (+7) |
| Delivered customers excluded needlessly | 2 (YunCMD) | 2 (R1 adds 0) |
| Repeat buyers with an undelivered order still missed | 10 | 3 |
| Engaged audience reduction | — | about 4 |
| Undelivered >21d single-order (hold candidates) | not excluded once older than 28 days | 33 (segment) + 5 repeat buyers (manual) |

Limitations:

- About 1.3% of orders aged 21–60 days never get a Delivered Shipment event. Some of these are probably delivered but untracked, so they show up as false "undelivered" and add to the misses above.
- "In the last N days" counts whole days, so the counts move day to day.
- The audience reduction figures are measured against an approximate audience (YmPEPY, SAjQHu and Ufd4YQ are not included).
- The revenue analysis uses order time instead of send time and is a small sample.
- Klaviyo cannot compare orders with deliveries per order inside a segment; R1 is a time-window heuristic.

Monitoring and rollback:

- **Weekly:** record counts for X79vh2, YunCMD, R1 and the hold list. Re-run the per-order miss check.
- **Watch:** campaign-attributed revenue from recent buyers, and complaints from customers who received an email while their order was in transit.
- **Rollback:** remove R1 from the exclusion settings. The segment is standalone and nothing depends on it.

## Measurement segments created (attached to nothing; delete after approval)

| id | name | count |
|---|---|---|
| UGsyPA | TEST — measure — Placed Order last 21d | 877 |
| Td7WAw | TEST — measure — Placed Order last 28d | 1,295 |
| Ud32L9 | TEST — measure — Repeat-buyer catch: PO last 21d AND no Delivered last 14d | 651 |
| XtmLpx | TEST — measure — Undelivered >21d: PO 21-60d ago AND no Delivered last 60d | 33 |
| UuGxVp | TEST — measure — Engaged audience reduction: repeat-buyer catch beyond X79vh2+YunCMD | 4 |
| Y3xiMQ | TEST — measure — Engaged audience reduction: blanket 21d beyond X79vh2+YunCMD | 172 |
| T82cce | TEST — measure — Engaged audience reduction: blanket 28d beyond X79vh2+YunCMD | 461 |
| YiXzVD | TEST — measure — Partial fulfilment open: partial event 60d AND no completing event | 5 |
