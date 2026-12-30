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
- **If the queue is released on 31 Dec (or any day up to 5 Jan), nothing in it is stale.** "Send All" already meets the rule, so no age filtering is needed.

Expected Needs Review queue at 31 Dec 09:00 UTC (from Delivered Shipment and Placed Order data up to 29 Dec 23:40):

| Group | Count | What happens |
|---|---|---|
| Genuine, can receive marketing | 83 | send |
| Genuine, unsubscribed | 4 | Klaviyo suppresses them automatically |
| Held by the corrected exchange rule (C) | 3 | skipped by the message filter (may not appear in the queue at all) |
| Ordered again since delivery (A) | 2 | skipped by the flow filter when sent |
| Missed exchanges (D) | 0 on 31 Dec | due 12 Jan, now blocked by SYGsqL |

- **Sanity check before Send All:** Needs Review should show about 85–92 recipients.
  - If it shows many more, stop and check before sending.
- **If the release slips to 6 Jan or later**, choose one of these:
  - **(a) Per-recipient:** Cancel anyone whose message has been queued for more than 7 days, then Send All. Only practical while the queue is small.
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
  - **3** queued genuine customers placed another genuine order after the delivered order but before it was delivered. They get XS1 while a second parcel may still be in transit. Low risk: they are genuine buyers and the offer applies.
  - **Exchange requested but not yet placed as an order:** this is invisible to Klaviyo and cannot be counted.
  - **Orders placed in the minutes before a send:** Shopify→Klaviyo sync lag. Negligible.
  - **21** queued deliveries are a customer's second or later order. This is not inappropriate and is noted for information only.

## 5. Activation checklist for Cheryl (31 Dec)
1. Confirm the Shopify "Buy 2, get 1 free!" automatic discount (Bras) is still Active. It was on 30 Dec.
2. In Klaviyo, open Cross-sell v4 → XS1. Check that the email filters show three groups: the exchange rule, not in "AfterSell hold" (SJPazY), and not in "TEMP — XS1 exchange exclusion (manual)".
3. Switch XS1 from **Manual → Live**. Messages that become due from then on send automatically.
4. Open XS1 → **Recipient activity → Needs Review**. Check the count is about 85–92, then click **Send All**.
5. After 1 hour, check Received Email for SyrY2Y. Expect about 83, minus anyone suppressed by smart sending (16 h, New Year campaigns).
6. Diary note for 12–13 Jan: confirm the two list members were skipped, then remove group 3 and delete SYGsqL.
