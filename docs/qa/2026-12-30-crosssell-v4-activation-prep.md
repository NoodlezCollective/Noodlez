# Cross-sell v4 (YyJFb4) XS1: activation prep for 31 Dec — 30 Dec 2026

Account QWzdRr / TheSculpStore was checked before every write. XS1 (action 129040594, message SyrY2Y) is **still Manual**. Nothing has been released, discarded or sent.

## 1. Done: the 2 missed exchanges are excluded
- **New static list** SYGsqL "TEMP — XS1 exchange exclusion (manual)".
  - It contains 2 profiles: the £38.94 top-up and the £3.99 exchange, both delivered 29 Dec and due 12 Jan. Their profile IDs are kept in the scratchpad only.
  - The list triggers no flows.
  - Adding the profiles did not change their consent: one has been unsubscribed since 19 Dec, the other is subscribed.
  - Neither profile was added to SJPazY.
- **XS1 `additional_filters`:** added group 3, "not in list SYGsqL".
  - Groups 1 and 2 (the corrected exchange rule and "not in SJPazY") are byte-identical to before.
  - All other message fields are unchanged and the status is still `manual`.
  - Backups: `klaviyo-backups/2026-12-30/XS1_129040594_before.json` / `_after.json`.
- **Remove later:** delete group 3 and the list after 12 Jan, once both messages have been discarded or skipped.

## 2. How Klaviyo handles the Manual queue (Klaviyo help, "How to manage messages within a flow")
Source: search summary of help.klaviyo.com. The page itself could not be fetched because the host is not on this session's network allowlist.
- **While Manual,** recipients are queued under **Recipient activity → Needs Review**. There you can **Send All**, **Cancel All**, or **Send Now / Cancel** one recipient at a time.
- **Switching Manual → Live does NOT send the queue.** Queued messages stay in Needs Review until someone handles them. Only profiles that reach XS1 after the switch send automatically.
- **When a message is sent from Needs Review,** a profile who no longer meets the **flow** filters is skipped. That covers the live filter "no order since flow start".
  - It is **not confirmed** whether message-level `additional_filters` are re-checked at that point, or are only applied before queueing.
- **I found no way to filter the Needs Review list by age.** Per-recipient Send/Cancel is the only fine-grained option.

## 3. The 7-day / 21-day freshness rule on a 31 Dec release
- The oldest queued delivery is 16 Dec 12:41 UTC. That message only becomes older than 21 days after delivery on **6 Jan**.
- **If the queue is released on 31 Dec (or any day up to 5 Jan), nothing in it is stale.** Releasing the queue then meets the rule without age filtering. Release still needs Cheryl's approval of the verified queue (section 6).

Expected Needs Review queue at 31 Dec 09:00 UTC (from Delivered Shipment and Placed Order data up to 29 Dec 23:40):

| Group | Count | What happens |
|---|---|---|
| Genuine, can receive marketing | 83 | send |
| Genuine, unsubscribed | 4 | Klaviyo suppresses them automatically |
| Held by the corrected exchange rule (C) | 3 | skipped by the message filter (may not appear in the queue at all) |
| Ordered again since delivery (A) | 2 | skipped by the flow filter when sent |
| Missed exchanges (D) | 0 on 31 Dec | due 12 Jan, now blocked by SYGsqL |

- **Sanity check:** superseded by section 6 (expected Needs Review count is 83, ±5).
  - If it shows many more, stop and check before sending.
- **If the release slips to 6 Jan or later**, choose one of these:
  - **(a) Per-recipient:** Cancel anyone whose message has been queued for more than 7 days, then release (with approval). Only practical while the queue is small.
  - **(b) Add a temporary freshness filter** before releasing: append the group in `klaviyo-backups/2026-12-30/XS1_freshness_group_PROPOSED_not_applied.json` (Delivered Shipment at least once in the last 21 days) to XS1. Not applied.
    - This only works if message filters are re-checked when Needs Review messages are sent. That is unconfirmed, so use option (a) to spot-check.
    - Consequence: a customer with an old queued message but a newer delivery still passes. That is acceptable, because the email is still relevant to them.
  - Recompute the counts on the day: on 8 Jan there would be about 129 stale messages; on 12 Jan about 282.

## 4. Genuine repeat buyers
- **Reorders between delivery and send:** the live flow filter "Placed Order (any value) zero times since starting this flow" removes them at send time, including when sent from Needs Review.
  - 2 such profiles in the 31 Dec queue; 10 across the whole projected queue.
- **Mid-exchange:** if the exchange or top-up order is placed after the delivery, it counts as a Placed Order, so the same flow filter removes the profile.
  - If the delivery itself is the exchange shipment, the corrected rule (C) or SYGsqL (D) holds it back.
- **Remaining edge cases (not blocked):**
  - **3** queued genuine customers placed another genuine order after the delivered order but before it was delivered. Shopify check (30 Dec): one of those parcels is already delivered; the other **2 are still in transit** and are now held (see section 6).
  - **Exchange requested but not yet placed as an order:** this is invisible to Klaviyo and cannot be counted.
  - **Orders placed in the minutes before a send:** Shopify→Klaviyo sync lag. Negligible.
  - **21** queued deliveries are a customer's second or later order. This is not inappropriate and is noted for information only.

## 5. In-transit hold (added 30 Dec ~01:00 UTC, Cheryl's approval)
- New static list **Yg46rB "TEMP — XS1 in-transit hold (until delivered)"** with 2 profiles (IDs in the scratchpad only).
- XS1 (129040594) now has a **4th filter group: not in Yg46rB**. Everything else is identical. Status is still **manual**.
  - Read back via the API. Backups: `klaviyo-backups/2026-12-30/XS1_129040594_before_phase3.json` and `XS1_129040594_after_phase3.json`.
- Shopify read-only check of the pending (second) orders on 30 Dec:

| Pending order | Shopify status 30 Dec | XS1 due (UTC) | Action |
|---|---|---|---|
| #SS176561 | Fulfilled, **Delivered 17 Dec** | 31 Dec 10:51 | **Not held**: delivery already confirmed |
| #SS176881 | Fulfilled, **Out for delivery** (in transit since 11 Dec) | 3 Jan 02:51 | Held in Yg46rB |
| #SS182351 | Fulfilled, **In transit** (since 24 Dec) | 11 Jan 17:56 | Held in Yg46rB |

- Phase 3 asked for 3 customers. Only 2 were added, because Shopify already showed the third second parcel as delivered.
  - If Cheryl wants that customer held anyway, add the profile before 31 Dec 10:51 UTC.
- **Removal needs Cheryl's approval** once Shopify shows Delivered.
- **Timing matters.** The filter is checked when the profile reaches XS1.
  - If a customer is still in the list at their due time, they are **skipped for good**. Re-entry is 30 days, so they don't come back.
  - To let them receive XS1, remove them **before** their due time: 3 Jan 02:51 for #SS176881, 11 Jan 17:56 for #SS182351.
  - If delivery is not confirmed by then, the skip is the safe outcome.

## 6. Queue verification before activation
**What the API can and cannot show**
- The **real Needs Review list is visible only in the Klaviyo UI**: XS1 → Recipient activity → Needs Review.
- There is no "Flow Message Queued" metric in this account. Only Received/Skipped/Dropped email metrics exist.
- The flow report only shows sends. So the expected queue below is reconstructed from Delivered Shipment (trigger) events.
  - Inputs: send = delivery + 14 days; the 30-day re-entry rule; went live 16 Dec 04:07.
- Placed Orders were refreshed to 30 Dec 00:32. The 2 new orders since the last pull are not from anyone in the queue.

**Key fact: the queue is empty right now.**
- The first XS1 is due **30 Dec 12:41 UTC**: the first delivery after go-live was 16 Dec 12:41, plus 14 days.
- Every filter group, including SYGsqL and Yg46rB, was in place before anyone reached XS1.
- So excluded profiles should be **skipped on arrival**, not sit in Needs Review.

Expected state at **31 Dec 09:00 UTC**: 92 profiles reach XS1.

| Check | Count | Expected handling |
|---|---|---|
| Eligible: subscribed, not in SJPazY/SYGsqL/Yg46rB, passes the corrected exchange rule, no order since delivery, Delivered Shipment present, delivered 16–17 Dec (14–15 days, within 21) | **83** | in Needs Review, to send |
| Unsubscribed (otherwise eligible) | 4 | skipped or suppressed. May show in Needs Review and then not send |
| Fails the corrected exchange rule (C) | 3 | skipped on arrival (message filter) |
| Ordered since delivery (A) | 2 | skipped on arrival (flow filter) |
| In SJPazY / SYGsqL / Yg46rB | 0 / 0 / 0 | due dates fall later (3 Jan, 11 Jan, 12 Jan) |
| Delivered more than 21 days before 31 Dec | 0 | oldest delivery is 16 Dec |

- **Expected Needs Review count at 31 Dec 09:00: 83** (up to 87 if Klaviyo also lists unsubscribed profiles).
- Projection for 1 Jan 09:00: 137 reach XS1, 122 eligible.

**Procedure before Cheryl approves (compare against the UI)**
1. At the time of review, ask for the expected count to be recomputed for that exact time. The figures above are for 31 Dec 09:00.
2. Open XS1 → Recipient activity → Needs Review and note the count.
3. If the UI count is within **±5 of 83** (or of the recomputed figure), the queue is consistent. Spot-check 5 recipients:
   - none is in SJPazY, SYGsqL or Yg46rB;
   - none has a Placed Order after their delivery.
4. If it is **more than 5 off**, stop and investigate before any release:
   - **Far higher:** filters were not applied on arrival, or there are extra triggers (re-entry or a duplicate Delivered Shipment). Compare the oldest and newest queued dates with 16 Dec 12:41 and the review time minus 14 days.
   - **Far lower:** smart sending or consent changes, or a trigger gap. Check the Skipped metric (Wr5nLC) for SyrY2Y.
5. Record the UI count, the expected count and the outcome. Send them to Cheryl for approval of the verified queue.

## 7. Activation checklist for Cheryl (only after she approves the verified queue)
1. Confirm the Shopify "Buy 2, get 1 free!" automatic discount (Bras) is still Active. It was on 30 Dec.
2. In XS1, check the email filters show **four groups**:
   - the exchange rule;
   - not in SJPazY;
   - not in SYGsqL;
   - not in Yg46rB.
3. Run the section 6 comparison. **Do not use Send All, Cancel All, or any per-recipient action until Cheryl has approved the verified queue.**
4. With approval, release the verified queue as Cheryl directs. Switching Manual → Live does not send queued messages.
5. Switch XS1 Manual → Live only on Cheryl's explicit approval.
6. After 1 hour, check Received Email for SyrY2Y against the approved count, minus any smart-sending suppressions (16 h, New Year campaigns).
7. Diary:
   - **3 Jan and 11 Jan:** check delivery of the held orders before their due times. Removal needs Cheryl's approval.
   - **12–13 Jan:** confirm the SYGsqL members were skipped, then remove group 3 and delete SYGsqL.
   - **After 11 Jan:** remove group 4 and delete Yg46rB.
