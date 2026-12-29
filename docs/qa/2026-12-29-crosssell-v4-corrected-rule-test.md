# Cross-sell v4 XS1: test of the corrected exchange rule (29 Dec 2026)

Account **QWzdRr / TheSculpStore**. I ran `get_account_details` before every write and every delete.
**Read-only on everything live.** No flow, flow action, campaign, template or list was changed. XS1 (action 129040594, flow YyJFb4) **stays Manual**. Winback v2/v3 and Shopify were not touched.
This document contains no personal data: only counts, anonymised case descriptions and Klaviyo object ids.
**Status: ready for Cheryl's approval. Not applied.**

## 1. The rule tested
The current XS1 groups X and Y filter on each order's value (`$value`). The 28 Dec tests found that such filters match nothing, so X and Y exclude nobody (see `2026-12-28-total-discounts-and-cutover-tests.md`, section 2). The corrected rule replaces X and Y with **one OR group** and keeps the AfterSell hold group Z.

> Send XS1 only if, in the last 45 days, the profile has **no** Placed Order with Total Discounts ≥ £20, **or** the total value (`sum` measurement) of those discounted orders is **more than £30**.
> In other words, exclude the profile when its orders with a discount of £20 or more in the last 45 days add up to £30 or less.

**The ≤ £5 exchange case (old rule X).** The 28 Dec doc does not give X its own replacement. It relies on the fact that exchange orders carry a large discount, and the data confirms this:
- 202 of 203 historical £0/£3.99 exchange orders (subtotal 0) have Total Discounts ≥ £20.
- The one exception (discount £14.95) never reached an XS1 send.
- All 85 discounted top-ups have discounts of £24.95 or more.

I also tested a sum-based X group: "no order in 45 days OR all orders in 45 days total > £5". **It removes nothing extra** (identical results in every run), because the original genuine order is almost always inside the same window. It is not recommended: it adds complexity and no benefit.

### Proposed `additional_filters` (full replacement for XS1; group Z SJPazY kept unchanged)
File: `docs/qa/2026-12-28-crosssell-v4-evidence/proposed_corrected_additional_filters.json`
```json
{"condition_groups":[
 {"conditions":[
  {"type":"profile-metric","metric_id":"XteH8d","measurement":"count",
   "measurement_filter":{"type":"numeric","operator":"equals","value":0},
   "timeframe_filter":{"type":"date","operator":"in-the-last","unit":"day","quantity":45},
   "metric_filters":[{"property":"Total Discounts","filter":{"type":"numeric","operator":"greater-than-or-equal","value":20}}]},
  {"type":"profile-metric","metric_id":"XteH8d","measurement":"sum",
   "measurement_filter":{"type":"numeric","operator":"greater-than","value":30},
   "timeframe_filter":{"type":"date","operator":"in-the-last","unit":"day","quantity":45},
   "metric_filters":[{"property":"Total Discounts","filter":{"type":"numeric","operator":"greater-than-or-equal","value":20}}]}]},
 {"conditions":[{"type":"profile-group-membership","is_member":false,"group_ids":["SJPazY"]}]}
]}
```
How to apply it, after approval only:
1. Run `get_account_details` and confirm QWzdRr.
2. Call `update_flow_action` 129040594 with the full definition from `docs/klaviyo-backups/2026-12-28/YyJFb4_129040594_after_manual.json`, changing only `additional_filters`. **Keep `status` = `manual`.**
3. Re-read the action and diff it against the backup.
4. Reactivation is a separate decision for Cheryl.

## 2. Method
- **Evaluator.** `evidence/evalfilt2.py` extends `evalfilt.py` with the `sum` measurement: the sum of `$value` over the window's events that match the metric filters, or 0 if there are none.
  - Groups are ANDed, and conditions inside a group are ORed.
  - The send time S is delivery + 14 days. The window is [S − 45 days, S].
  - The live flow filter "no Placed Order since flow start" is applied first, then the 30-day re-entry rule.
  - `$value` metric filters are modelled as never matching (28 Dec evidence). The `--value-filters-work` switch reproduces the earlier assumption.
- **Data** (session scratchpad, personal data, not committed):
  - 7,154 Delivered Shipment events, 31 Jul – 29 Dec. These are the earlier 7,000 plus 154 fetched today with `get_events`; 42 of the 24 Dec events had been missing from the earlier file.
  - 7,915 Placed Order events, 13 Jul – 28 Dec 22:38 UTC. These are the earlier 7,888 plus 27 fetched today. There were no orders after that time when fetched at 00:13 UTC on 29 Dec.
- **Classification** of each delivery, by the order it ships (as in the earlier analysis):
  - **exchange (ex0):** subtotal £0 (value £0 or £3.99 shipping).
  - **top-up:** fixed-amount single-use discount code covering ≥ 50% of the order.
  - **genuine:** everything else.
  - New 28 Dec orders: subtotal 0 counts as an exchange. None looked like a top-up.
- **Wrongful exclusion:** a removal triggered only by genuine orders.
- **Repeat buyer:** a genuine delivery to a customer with at least 2 genuine orders by delivery.
- **Same population as the earlier 6,367-send simulation:** deliveries to 24 Dec 21:45. This now gives 6,366 sends, because one extra order from 28 Dec removes one send through the live flow filter.

## 3. Results on historical journeys

| Population | XS1 sends (baseline) | Removed by corrected rule | Exchange / top-up deliveries | Genuine delivery, customer had an exchange/top-up in window | Hold list SJPazY | **Genuine wrongly excluded** |
|---|---|---|---|---|---|---|
| Deliveries 31 Jul – 24 Dec (earlier population) | 6,366 | **51** | 43 (27 ex0, 16 top-up) | 2 | 6 | **0** |
| Steady-state history, 31 Jul – 15 Dec | 5,880 | 44 | 36 | 2 | 6 | **0** |

- **Genuine repeat buyers wrongly excluded: 0.**
  - None of the 117 sends to repeat buyers is removed.
  - There are 524 genuine sends where the customer had a discounted (≥ £20) genuine order in the window. All 524 pass via the sum branch (> £30), which is exactly the case the sum condition exists for.
  - No genuine order in the whole history combines a discount ≥ £20 with a value ≤ £30. The cheapest such genuine order is £53.89, so the margin is £23.89.
- **The 2 genuine-delivery removals are the intended case.** In both, the same customer placed a discounted top-up exchange (value £10.00 on delivery day; £21.96 twelve days earlier). They are identical to the 2 cases in the earlier design that Cheryl approved.
- **Exchange customers the rule misses: 1** of 44 exchange/top-up deliveries that reached a send. It is a top-up worth £38.94 with a £64.90 discount, so above the £30 limit, and the old rule Y would have missed it too. Known residual: top-ups over £30, or with discounts under £20.
- **Equivalence check:** the corrected rule gives exactly the same removals (51 = 43 + 2 + 6) as the saved X/Y/Z would give *if* `$value` filters worked. The intended design is therefore delivered without the `$value` property.
- **The live configuration as Klaviyo evaluates it today** removes only the 6 hold-list sends. **All 44 exchange/top-up deliveries would get XS1** (27 ex0, 17 top-up). This confirms why the hold was needed.
- **Window sensitivity:**
  - With a 44-day window: the history results are identical.
  - With a 46-day window: also identical. For pending journeys, one exchange fewer is caught (23 instead of 24), because a wider window picks up a genuine discounted order.

Monthly breakdown (steady state, by delivery month):

| Month | XS1 sends | Exchange/top-up removed | Other removed |
|---|---|---|---|
| Aug | 109 | 1 | 0 |
| Sep | 958 | 1 | 1 hold |
| Oct | 2,255 | 13 | 2 intended + 3 hold |
| Nov | 1,744 | 15 | 2 hold |
| 1–15 Dec | 811 | 6 | 0 |

## 4. Klaviyo validation (TEST segments, 29 Dec 00:23 UTC)
I created three segments named "TEST — XS1 corrected rule check (delete)". They use the corrected rule's exact conditions: Placed Order XteH8d, Total Discounts ≥ 20, in the last 45 days, `count` and `sum` measurements. None of them references UcpjR4.

| Segment | Definition | Klaviyo | Local prediction | Result |
|---|---|---|---|---|
| YvsJM8 | count(TD ≥ 20) ≥ 1 **AND** sum(value, TD ≥ 20) ≤ 30, i.e. the profiles the rule would exclude today | **87** | 87 | **exact; same 87 profiles, compared by id** |
| TMNp5b | sum(value, TD ≥ 20) > 30 | **201** | 201 (200 if the window is time-precise) | exact |
| UMWHgf | count(TD ≥ 20) ≥ 1 (control) | **288** | 288 | exact (87 + 201 = 288) |

- **`sum` with a Total Discounts metric filter is evaluated correctly by Klaviyo**, profile for profile.
- The 87 profiles excluded today are 65 exchange-only and 22 top-up-only customers. **There are 0 genuine customers among them.**
- In segments, "in the last 45 days" starts at **London midnight** 45 days ago (14 Nov 00:00), not 45 × 24 h before now. This is day-granular, consistent with the 28 Dec `after` finding.
- **All 3 TEST segments were deleted** (account check before each delete), and `get_segment` now returns 404 for each.

## 5. Expected audience impact
- **Steady state:** about 1,750–2,250 XS1 sends a month (Oct 2,255, Nov 1,744). The rule removes about **14 exchange/top-up sends a month** (Oct 13, Nov 15), about 0.7%. It occasionally removes a genuine delivery whose customer did a top-up in the window (2 in 4.5 months). Group Z removes hold-list members only while they stay on the list.
- **Journeys currently in the 14-day delay** (v4 went live 16 Dec 04:07, so there is no earlier v4 re-entry protection and a first-month effect applies):
  - 670 deliveries since go-live. Your counts were 53, 78, 27, 29, 35, 61, 54, 37, 184, 2, 0, 0, 109; I also count 1 on 29 Dec. That gives 659 entries after the 30-day re-entry rule and the live flow filter (orders to 28 Dec).
  - The corrected rule would remove **24 of them: 19 £0/£3.99 exchanges and 5 top-ups. There are 0 genuine customers among them and 0 hold-list removals.** No exchange/top-up entry would still be sent.
  - Their due dates: 30 Dec 3, 31 Dec 3, 1 Jan 1, 3 Jan 2, 4 Jan 1, 5 Jan 2, 6 Jan 2, 7 Jan 7, 11 Jan 3.
  - The earlier per-order design was estimated to remove 20 of the 16–24 Dec entries. The difference is the additional deliveries (24 and 28 Dec) and orders.
  - The final number will be lower: anyone who orders before their send date leaves via the live flow filter anyway.

## 6. Remaining limitations
1. **Flow evaluation of `sum` cannot be proven through the API.** Segments evaluate it exactly (section 4). Flows use the same condition schema, but whether flow message filters support `sum` with a metric filter has no flow history to confirm. If it fails, it is likely to fail either by being rejected on save (detectable) or, like `$value`, by silently passing everyone. **Check after applying:**
   - (a) The save is accepted and the read-back shows `"measurement":"sum"`.
   - (b) The XS1 filter in the UI shows "Placed Order … sum of value is greater than 30, where Total Discounts is at least 20, in the last 45 days".
   - (c) After the first sends, check the skipped recipients in the flow's analytics against the 24 predicted exclusions.
2. **Window granularity in flows is unknown** (segments: from midnight). The sensitivity test showed ±1 day changes at most 1 pending case.
3. **Manual status and the queue.** While XS1 is Manual, profiles that reach it are held in Klaviyo's manual queue and not sent. Reactivating does **not** send the held messages automatically. Cheryl must decide whether to send or discard the queue. If she sends it, the filters should be re-evaluated at send time, but that is not verifiable through the API: review the queue first. The first profiles reach XS1 on 30 Dec.
4. **Local data completeness.** The 28 Dec control segment showed Klaviyo holding about 2 more profiles than the local order data. Today's three segments matched exactly. The delivery-to-order link is missing for very few deliveries ('unk' class; none among the removals). Top-up classification uses discount-code shape. Orders from 28 Dec were classified by subtotal only.
5. **The live flow filter group referencing segment UcpjR4 is not modelled.** It affects both the baseline and the rule equally.
6. **Known residual misses:** paid top-ups above £30 or with discounts under £20 (1 in 4.5 months historically), and exchanges in a window that also contains a genuine discounted order (0 observed). Both are safe misses: no genuine customer is excluded.
7. **Any future genuine order with a discount of £20 or more and a value of £30 or less would be excluded.** None exists today (the cheapest is £53.89). Re-check if a deep promotion is planned (for example, a £20-off code on a £40 item).
8. **The SJPazY hold list** is applied with its 28 Dec members.

## 7. Evidence (`docs/qa/2026-12-28-crosssell-v4-evidence/`, no personal data)
- `evalfilt2.py`: extended evaluator (`sum`, `$value` never-match switch, window shift).
- `proposed_corrected_additional_filters.json`: the proposal.
- `corrected_rule_evaluation.txt`: full output for the corrected rule, plus summaries for the saved config (as evaluated, and if `$value` worked), the X′ variant, and the 44/46-day windows.
- `segment_predict.py`: local prediction of the TEST segment counts.
- Raw inputs are in the session scratchpad (`d29x/`, `day28/dsx/`, `exch/`, `wb3qa/`) and contain personal data, so they are not committed.

## 8. Applied 29 Dec (approved by Cheryl): queued-customer verification
**Change (made by the coordinator session, not in this check).** XS1 action 129040594 `additional_filters` were replaced with `proposed_corrected_additional_filters.json`. Status stays **manual**, and the SJPazY hold group is kept.
- Read-back: the saved filters match the proposal exactly.
- Backups: `docs/klaviyo-backups/2026-12-28/YyJFb4_129040594_before_corrected_rule.json` and `..._after_corrected_rule.json`.
- The action's `updated` timestamp stayed at **2026-12-29T00:08:26Z** (from the Manual change), even though the filters changed. The read-back, not the timestamp, confirms the save.

This verification was read-only on flows, actions and campaigns. No status change, no filter edit, no queued email released, and Winback v2/v3 and Shopify were not touched.

**Data refresh (00:40 UTC).**
- 26 Delivered Shipment events since 28 Dec 23:00, of which **22 are new** (all on 29 Dec, 00:05–00:37 UTC): 20 genuine, 1 exchange, 1 top-up.
- **0 new Placed Orders** since 28 Dec 22:38 UTC.
- All 22 new deliveries link to known orders. They were ordered 12–23 days before delivery because of Christmas shipping.

**Queued population** (deliveries since go-live 16 Dec 04:07, after 30-day re-entry and the live flow filter):

| | Earlier check | Now |
|---|---|---|
| Deliveries | 670 | 692 |
| Entries queued for XS1 | 659 | 681 |
| Excluded by the applied rule | 24 (19 exchange, 5 top-up) | **24 (19 exchange, 5 top-up), the same profiles** |
| Genuine customers excluded | 0 | **0** |
| Left via a new order since the earlier check | – | 0 (no new orders) |
| Exchange/top-up entries that will still be sent | 0 | **2 (new 29 Dec deliveries, due 12 Jan)** |

The 2 new misses are both expected residual types, and both are safe (no genuine customer affected):
- A top-up order worth £38.94 with a discount of £69.90: above the £30 limit.
- A £3.99 exchange whose customer also has a genuine order in the window (£95.88, discount £23.97). The discounted orders therefore total more than £30. This is the first real instance of the "exchange plus discounted genuine order in the same 45 days" miss.

**One boundary case.** One of the 24 is a £3.99 exchange due on 5 Jan at 23:19. The customer's original genuine order (£69.90, discount ≥ £20) was placed on 21 Nov at 14:16, about 9 hours before the window starts (21 Nov 23:19).
- If flows measure the 45 days to the second, it is excluded, as predicted.
- If flows count from midnight, as segments do, the original order falls inside the window and the email is sent.

So expect **23 certain and 1 boundary-dependent exclusion**.

**Klaviyo cross-check.** I ran an account check (QWzdRr), then created TEST segment XacD56 "TEST — XS1 applied rule check (delete)" with the would-be-excluded logic: count(TD ≥ 20, 45 d) ≥ 1 AND sum(value, TD ≥ 20, 45 d) ≤ 30.
- **87 members, identical by profile id to the local prediction (87/87).**
- **22 of the 24 predicted queued exclusions are members.** The other 2 are not members *today* but are expected to be excluded *at send time*, which is consistent. Their original discounted genuine order is still inside today's window (from 14 Nov) but falls outside the send-time window. One of these 2 is the boundary case above; the other is a £28.94 top-up due 11 Jan.
- **0 of the 657 queued customers who pass the rule are members.** No unexpected exclusions.
- The segment was deleted after an account check, and `get_segment` returns 404.

**Still open.**
- Flow-side evaluation of `sum` can only be confirmed after sends. Compare XS1's skipped recipients against these 24 (23 + 1 boundary) when the queue is reviewed.
- The queued messages are **not released**. Whether to send or discard them is Cheryl's separate decision.
