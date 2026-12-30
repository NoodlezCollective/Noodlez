# Order Issue Hold list and flow/campaign protection: design (PROPOSED, NOT APPLIED)

Date: 30 Dec 2026. Klaviyo account QWzdRr / TheSculpStore (GBP, Europe/London), confirmed. Shopify store TheSculpStore, confirmed.
Everything here was read-only. Nothing was created or edited in Klaviyo or Shopify, no consent was changed and nothing was sent.
This file contains no customer details. Order numbers only. The per-customer tracker with IDs is kept privately, outside the repo.

Proposed JSON files: `docs/klaviyo-backups/2026-12-30/protection_PROPOSED_not_applied/` (each `*_before.json` sits next to its `*_PROPOSED.json`, plus `INDEX.json`, `segment_X79vh2_*.json` and `campaign_audiences_PROPOSED.json`).

---

## 1. Current protection (measured today)

| Object | Type | Count | Role |
|---|---|---|---|
| SJPazY "TEMP — AfterSell unshipped upsell hold" | list | 6 | AfterSell hold (#SS115411, #SS135081, #SS136771, #SS138031, #SS150311, #SS153711) |
| Yg46rB "TEMP — XS1 in-transit hold" | list | 2 | #SS176881, #SS182351 (both still undelivered: out for delivery / in transit) |
| SYGsqL "TEMP — XS1 exchange exclusion" | list | 2 | XS1 only |
| X79vh2 "EXCL — Order not yet delivered" | segment | 648 | (Placed Order in 28d AND no Delivered Shipment in 28d) OR SJPazY OR Yg46rB |
| UcpjR4 "Sunset — Campaign Exclusion" | segment | 1,995 | sunset suppression |

---

## 2. Hold-list candidates (read-only measurement)

### 2a. Outstanding AfterSell orders: 7
- The 6 SJPazY orders are still `PARTIALLY_FULFILLED`, `PAID`. Each has one AfterSell line with remainingQuantity 1. The main item was delivered between Sep and Nov.
- **#SS188451**: the main item was fulfilled on 28 Dec (not yet delivered) and the AfterSell line is **still open**, `PAID`. It meets the approved rule for adding it to SJPazY. This was not done here, because the job is read-only.

### 2b. Partially fulfilled orders with an open line, other than the 7 above: 9
| Order | Financial | Open lines | Proposed handling |
|---|---|---|---|
| #SS139731 | PARTIALLY_REFUNDED | 2 | Hold, customer service (CS) to confirm |
| #SS141521, #SS142101, #SS142231, #SS153171, #SS157391, #SS158501 | PARTIALLY_REFUNDED | 1 each | Hold, CS to confirm. **A partial refund does not resolve the order.** |
| #SS161471, #SS172141 | REFUNDED (full) | 1 each | Resolved once someone confirms the refund covers the open line. No hold after that. |

All 9 carry the AfterSell tag. The partial refunds were money-only (`currentQuantity` is still 1 and the fulfilment order is still `IN_PROGRESS`). Shopify therefore cannot tell us whether the refund covered the unshipped line.

### 2c. Unfulfilled, paid, older than 3 days (not cancelled, not fully refunded): 4
#SS123851 (21 Sep, PAID), #SS134161 (4 Oct, PAID), #SS144681 (PARTIALLY_REFUNDED), #SS144841 (PARTIALLY_REFUNDED, AfterSell tag). They are very old, so they may be manual or offline cases: **CS must confirm before entry.** 19 other unfulfilled orders are fully REFUNDED and need no hold. #SS133341 has an EXPIRED payment and is not an issue.

### 2d. Shipped 21 or more days ago and still not delivered (Shopify `-delivery_status:delivered`)
Window: orders placed 31 Oct to 9 Dec, with the fulfilment created on or before 9 Dec.
- **28 PAID orders**: #SS157001, #SS158151, #SS158941, #SS159431, #SS159641, #SS159941, #SS161761, #SS162631, #SS164011, #SS168441, #SS169721, #SS174331, #SS174711, #SS175251, #SS175871, #SS176881 (already in Yg46rB), #SS177551, #SS177871, #SS177921, #SS178051, #SS178361, #SS178681, #SS179241, #SS179381, #SS179831, #SS180041, #SS180091, #SS180211.
  - By carrier status: 15 in transit, 7 out for delivery, 6 attempted delivery, and 4 with no tracking events at all (#SS177921, #SS179381, #SS179831, #SS180091). The attempted-delivery and no-tracking orders are the most likely real CS issues.
- 3 fully refunded undelivered orders (#SS155971, #SS158681, #SS168531) are resolved and need no hold.
- 5 orders fulfilled on 10 Dec (#SS180571, #SS180641, #SS180711, #SS180871, #SS181081) reach 21 days tomorrow. The daily check picks them up if they are still undelivered.
- **Gap in X79vh2:** 15 of the 28 were ordered more than 28 days ago (31 Oct to 1 Dec), so X79vh2 no longer covers them. These are its current **missed cases**. The other 13 are still in X79vh2's 28-day window.
- Older (Aug to Oct, 60–140 days): 24 PAID and 2 PARTIALLY_REFUNDED orders are still "in transit" or "ready for pickup". These are most likely tracking that stopped updating. **Do not add them automatically.** Enter them only if CS confirms an open case.
- Klaviyo cross-check: Placed Order between 21 and 60 days ago with no Delivered Shipment since cannot be counted without creating a segment, which is not allowed in this job. The Shopify count is the source of truth. Shopify's figure of 15 undelivered orders from 1 Nov to 1 Dec matches the 15 missed cases above.

### 2e. Customer-service signals
- No order tags exist for CS issues. The only tags found are AfterSell, Kaching Bundles and CWTRK tracking tags.
- There are no Shopify returns: `return_status` requested, in progress and complete all return 0.
- No helpdesk integration sends events to Klaviyo.
- So CS issues need a **manual entry process** (section 3).

### 2f. Multiple orders per customer
Across the 48 candidate orders there is currently **no customer with more than one outstanding issue order**. 4 of the orders have no customer ID recorded yet. The design still keys everything by order so it supports several orders per customer.

**Candidate totals:** 7 AfterSell + 7 partial-refund partial fulfilments + 4 unfulfilled-paid (CS to confirm) + 28 undelivered at 21 days = **46 orders / up to 46 customers**. About 13 of them are already inside X79vh2. 2 are resolve-after-confirm and are not counted.

---

## 3. Proposed "HOLD — Order issue (promo exclusion)" list

Use a static **list**, not a segment. Partial refunds, CS cases and AfterSell lines cannot be expressed as Klaviyo conditions.

**Entry criteria (add the profile when any one is true):**
1. AfterSell: the order has the `AfterSell Upsell` tag and an AfterSell line is still unfulfilled after the next dispatch batch.
2. Partial fulfilment: `PARTIALLY_FULFILLED`, an open line older than 3 days, and the order is not cancelled or fully refunded.
3. Undelivered: fulfilled 21 or more days ago, with no `DELIVERED` status, and not fully refunded. Statuses in transit, out for delivery, attempted delivery and no tracking events all count. For orders more than 60 days old, enter only if CS confirms.
4. CS issue: a confirmed open case (wrong or missing item, damage, exchange, complaint). CS gives the order number to the daily check.
5. Unfulfilled and paid for more than 3 days.

**Tracking table (private, outside the repo), one row per order:**
`order_no, shopify_customer_gid, klaviyo_profile_id, issue_type, source, entry_date, evidence, status (CANDIDATE / OPEN / NEEDS_CS_CONFIRM / RESOLVE_AFTER_CONFIRM / RESOLVED), resolution, resolved_date, confirmed_by`.
A customer stays on the list while **any** of their rows is not RESOLVED.

**Removal criteria:**
- Remove the profile only when **every** row for that customer is RESOLVED.
- An order counts as resolved when one of these is true:
  - Shopify shows `DELIVERED` and no CS case is open.
  - The AfterSell or open line is fulfilled **and delivered**.
  - A **full refund** or cancellation of that order is confirmed by a person checking Shopify.
  - CS closes the case.
- **A partial refund never resolves an order.** Klaviyo does not even record one (section 4).
- Delivery of a different order does not resolve an issue order.

**Migrating SJPazY without losing protection:**
1. Create the list (after approval). Add the 6 SJPazY profiles, plus #SS188451 if approved, to the hold list **first**.
2. Check that the counts match.
3. Add the hold list to X79vh2 and to the flow filters.
4. Keep SJPazY in every existing filter and campaign exclusion until a separate approval retires it. Never remove SJPazY first.
- AfterSell customers must **not** be suppressed or unsubscribed. Both lists are exclusion-only, and transactional emails are untouched.

**Daily check wording (proposal only; trig_01HNQQ6wXzbvnPibYB7BU44M is not edited):**
> "Daily AfterSell + Order Issue check (read-only Shopify):
> (1) list AfterSell orders with an open line after today's batch;
> (2) list PARTIALLY_FULFILLED orders with an open line older than 3 days;
> (3) list orders fulfilled 21 or more days ago, not delivered and not fully refunded;
> (4) add the CS-reported order numbers.
>
> Propose additions to HOLD — Order issue. For every customer on the list, re-check all their tracked orders and propose removal only if all of them are resolved. Never treat a partial refund as resolved. Report the proposals and wait for approval before changing any list. Report the X79vh2 and HOLD counts."

The weekly monitoring task stays **unchanged**.

---

## 4. Cancellation and refund events in Klaviyo

| Shopify event | Klaviyo metric | Fires? | Can it tell full from partial? |
|---|---|---|---|
| Full refund | Refunded Order (V3MLZ7) | Yes: 145 events since 1 Oct, every one `financial_status = refunded` | Full only |
| Partial refund | (none) | **No.** Shopify has 493 partially refunded orders since 1 Sep and Klaviyo has 0 events for them. Checked against the 7 partial-refund AfterSell orders: none have an event | Not visible |
| Cancellation | Cancelled Order (RsVZY9) | 0 events Sep–Dec, and Shopify also shows 0 cancelled orders. The store refunds instead of cancelling | n/a |
| Partial fulfilment | Fulfilled Partial Order (WEMmUU) | 1 / 16 / 15 / 6 events (Sep / Oct / Nov / Dec) | It does not say whether the open line was later refunded |

Conclusion: Klaviyo can confirm full refunds, but it cannot see partial refunds and cancellations are not used. The hold list therefore has to be maintained from Shopify by the daily check. Klaviyo events must never remove anyone automatically.

---

## 5. Flow audit (all 20 flows)

Legend: SJ = excludes SJPazY, X79 = excludes X79vh2, HOLD = the proposed list, UC = excludes UcpjR4.

| Flow | Status | Class | Email action (id) | Current email filters | Proposed addition |
|---|---|---|---|---|---|
| QVLK3y Abandoned Checkout v3 | live | promo | AC1 124529836, AC2 124529838, AC3 124529840 | SJ | + X79, + HOLD |
| U24xVC Browse Abandonment v2 | live | promo | AB1 116526557, AB2 116526559 | SJ | + X79, + HOLD |
| Wbft4a Added to Cart | live | promo | ATC1 116525689, ATC2 116525692 | SJ | + X79, + HOLD |
| Rv2Rsn Welcome Series | live | promo | WEL1 116525657 | **none** | + SJ, + X79, + HOLD |
| | | | WEL2 116525659, WEL3 116525661 | Placed Order = 0 since start | + SJ, + X79 (mostly redundant), + HOLD |
| Rm28YB Winback v2 | live | promo | WB1 129040607, WB2 129040613 | Placed Order = 0 since start; **no SJ** (UC at flow level) | + SJ, + X79, + HOLD |
| RATU2M Review Request v2 | live | promo-adjacent | R1 129040600, R2B 129040603 | SJ | + HOLD only (X79 redundant: the delivery trigger) |
| YyJFb4 Cross-sell v4 | manual | promo | XS1 129040594 | discount/45d, SJ, SYGsqL, Yg46rB (UC at flow level) | + HOLD only (X79 redundant: delivery + 14 days) |
| SL2sGn Cross-sell v2 | manual | promo | PP2 116526562 | SJ | + HOLD only |
| | | | PP2 test 124162586 (draft) | none | + SJ, + HOLD (optional) |
| V8dQMa Winback v3 | draft | promo | WB3-B 130265043, WB3-A 130265045, WB3-C 130265046 | SJ, Placed Order rules (UC at flow level) | + X79, + HOLD |
| VJWpHq Review Request (old) | manual | promo-adjacent | R1 116546807, R2B 116546811 | none | No change (superseded by RATU2M; do not reactivate without SJ + HOLD) |
| VZcEFt Sunset / Re-engagement | manual | list hygiene | SUN1 116547652, SUN2 116547655 | none | **No change**: filters would block the suppression path |
| **XsRdFz Order journey** | live | **transactional** | TRK0 118643698, TRK2 118643700 | not Delivered / not Out for Delivery since start | **EXCLUDED FROM CHANGES** |
| SW8a9s, V4JAHZ, Wm5pHw (Abandoned Checkout drafts) | draft | promo | AC1–AC3 variants | none | No change now; apply the AC template before any activation |
| UJQfVH Cross-sell v3 | draft | promo | PP2 dynamic 124548994 | none | Same as above |
| WjaYUD Cross-Sell V2 variant | draft | promo | 124183368, 124183369 | none | Same as above |
| UscutS Welcome coupon test | draft | test | 123564858 | none | Same as above |
| YrrSuu Winback (old) | draft | promo | 116525697, 116525699 | Placed Order = 0 | Same as above |
| VkNmKa split-limit test | draft | test | no emails | — | n/a |

Notes and flags:
- **Transactional, never change:** XsRdFz TRK0 and TRK2, Shopify order confirmations, and any service email.
  - Awareness only: TRK0 and TRK2 are not marked `transactional` and their preview text promotes products ("plus three bestselling bras"). Do not change them in this work.
- **Where X79vh2 is redundant:**
  - Review Request, XS1 and PP2 are all triggered by Delivered Shipment, so X79vh2 cannot match through its own conditions.
  - Welcome WEL2 and WEL3 already require Placed Order = 0. Brand-new subscribers rarely have orders.
- **Where X79vh2 may cost revenue:**
  - Abandoned checkout, cart and browse: a recent buyer with an undelivered order who shows new purchase intent will now be skipped. That was explicitly requested.
  - Lower-risk alternative: put HOLD only on AC, ATC and Browse, and keep X79vh2 for campaigns and winback. Decide at approval.
- **How filters are evaluated:** Email-level filters are evaluated at send time, which is what we want. Flow-level profile filters would also remove people from the flow, so they are **not** used here.
- **Gap found:** the live Winback v2 (WB1, WB2) has no SJPazY exclusion today.

### Campaigns (draft or scheduled)
| Campaign | Send | Excludes SJ / X79 / UC | Proposed |
|---|---|---|---|
| New year, new routine 01MA35J5YJX9T19V8D3KYEYD2D | draft 2 Jan 10:00 | yes / yes / yes | + HOLD |
| Winback v3 W1 Mixed / Shapewear / Bras (01MAXPR5…, 01MAXPQX…, 01MAXPQN…) | draft 4 Jan 10:00 | yes / yes / yes | + HOLD |
| New year, new fit 01MA35J4RF3MZ2MKKPF97FDXPH | draft (stored 29 Dec, now past) | yes / yes / yes | + HOLD; reschedule needed |
| DRAFT SCULP 10 01M76YZTQNB5CDHE5YJA3SA5J7 | draft, do not schedule | yes / yes / **no** | + HOLD; add UC if ever used |
| DRAFT SCULP 11 01M76YZVVHHKQE3FVHGGMNMWG5 | draft, do not schedule | yes / yes / **no** | + HOLD; add UC if ever used |
| Campaign Exclusion TEST DRAFT 01M6HB54N84T178JQZ3T7XFP9D | test | no / no / yes | no change |

**Recommended single change:** add HOLD as an extra OR option inside X79vh2 (`segment_X79vh2_PROPOSED.json`). Every campaign and flow that already excludes X79vh2 then covers the hold list at send time. The direct HOLD exclusions in flows and campaigns are a second layer, and the only layer where X79vh2 is deliberately not used.

---

## 6. Validation summary

| Item | Current | Proposed |
|---|---|---|
| X79vh2 | 648 | about 648 + up to 27 hold-only customers (15 missed undelivered + 7 partial refunds + 4 unfulfilled + #SS188451); upper bound about 675 |
| SJPazY | 6 | 6 (kept), or 7 with #SS188451 |
| HOLD | — | about 46 orders / customers at launch (7 AfterSell + 7 partial refunds + 4 CS-confirm + 28 undelivered) |

- **Missed cases fixed:**
  - 15 orders undelivered for more than 28 days.
  - 7 partially refunded AfterSell orders still open.
  - 4 old unfulfilled paid orders.
  - #SS188451.
  - The gap where Winback v2 lacked SJ.
- **Possibly wrongly excluded:**
  - Orders whose tracking simply stopped updating (in transit, but actually delivered).
  - Partial refunds that did cover the open line.
  - Both are why CS confirmation comes before entry for anything over 60 days old or partially refunded.
- **Revenue impact:** small. About 46 extra profiles out of a list of thousands, and most would not convert while a complaint is open. Not quantified per flow in this pass.
- **Limitations:**
  - Klaviyo segment counts for new definitions need the segment to be created, which this job could not do.
  - Klaviyo cannot see partial refunds.
  - There is no CS data source.
  - Shopify `delivery_status` depends on carrier scans.

---

## 7. Apply procedure (after approval only)
1. Create the HOLD list, add its members, and verify the count against the tracker.
2. Update X79vh2 per its PROPOSED file, and verify its count rises by no more than the HOLD-only members.
3. For each flow action:
   - Re-read the live action and compare it with `*_before.json`. Fields shown as `[CODE REDACTED]` are intentionally redacted, and the live value must be kept.
   - Then run update_flow_action with the live definition, replacing only `additional_filters` with the PROPOSED groups.
   - Never use update_flow on any flow.
4. Add HOLD to the excluded list of each draft campaign.
5. Do not touch XsRdFz or Sunset.

## 8. Rollback
- **Flow action:** run update_flow_action with the `*_before.json` definition, keeping the live values of any redacted fields. Alternatively, remove only the appended X79vh2 and HOLD groups.
- **X79vh2:** restore `segment_X79vh2_before.json`.
- **Campaign:** remove HOLD from `excluded`. Never remove SJPazY, X79vh2 or UcpjR4.
- **HOLD list:**
  - Leave it in place but empty, rather than deleting it, until every filter that references it has been rolled back.
  - Deleting a list that is still referenced in filters can break sends.
- SJPazY is untouched throughout, so AfterSell protection survives any rollback.

## 9. Monitoring (new daily items; the weekly task is unchanged)
- **Daily:**
  - Counts of X79vh2, HOLD and SJPazY.
  - Tracker rows opened and closed.
  - Any HOLD customer whose orders are all delivered (propose removal).
  - Any new 21-day undelivered or partial order (propose entry).
- **Flows:**
  - Klaviyo "Skipped Send" (Wr5nLC) by flow and message, daily for the first 7 days after applying.
  - A sudden rise in skips on AC, ATC or Browse means X79vh2 is excluding more people than expected. Review it, and consider the HOLD-only option for those flows.
- **Weekly spot-check:**
  - Pick 5 random HOLD customers and 5 X79vh2 customers.
  - Check them against Shopify and confirm no promotional send reached any of them.
  - Confirm TRK0 and TRK2 still sent normally to HOLD customers.
