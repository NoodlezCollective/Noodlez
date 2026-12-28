# AfterSell incident: temporary marketing exclusion and resolution checklist

- **Related incident:** `docs/incidents/2026-12-28-aftersell-upsell-unfulfilled.md`
- **Date:** 28 Dec 2026 (UTC)
- **Klaviyo account:** QWzdRr / TheSculpStore (checked before every write)
- **Shopify store:** TheSculpStore (read-only checks only)
- **Status:** Exclusion ACTIVE. All 6 orders still OPEN (re-checked 28 Dec: all PAID / PARTIALLY_FULFILLED, £0 refunded).
- **Backups and diffs:** `docs/klaviyo-backups/2026-12-28/` (files named `<flow>_<action>_before.json` / `_after.json`, `campaign_<id>_before.json` / `_after.json`, `flow-actions_diff.txt`, `campaigns_diff.txt`). The backups hold no personal data.
- This document holds no customer names, emails, phone numbers or addresses. Customers are named by order number and Klaviyo profile ID only.

**Not done (on purpose):** no refunds, no order edits, no fulfilment changes, no customer contact and no Shopify settings changes. No one was subscribed, unsubscribed or suppressed.

## 1. Temporary list

List **SJPazY**, "TEMP — AfterSell unshipped upsell hold (exclude from promos; remove when resolved)". It has **6 profiles** and no flow is triggered by this list (checked: no flow triggers).

Each profile was found from the order's Placed Order event (metric XteH8d), and the order number in the event (`$extra.name`) was checked against the order.

| Order | Klaviyo profile ID | Email marketing consent before | After |
|---|---|---|---|
| #SS115411 | (profile ID withheld — look up via the order's Placed Order event or the TEMP list) | never subscribed | unchanged |
| #SS135081 | (profile ID withheld — look up via the order's Placed Order event or the TEMP list) | subscribed | unchanged |
| #SS136771 | (profile ID withheld — look up via the order's Placed Order event or the TEMP list) | never subscribed | unchanged |
| #SS138031 | (profile ID withheld — look up via the order's Placed Order event or the TEMP list) | subscribed | unchanged |
| #SS150311 | (profile ID withheld — look up via the order's Placed Order event or the TEMP list) | subscribed | unchanged |
| #SS153711 | (profile ID withheld — look up via the order's Placed Order event or the TEMP list) | unsubscribed (customer unsubscribed on 30 Nov, before this work) | unchanged |

Consent counts: 3 subscribed, 2 never subscribed, 1 unsubscribed, both before and after. Adding a profile to a list does not change consent, and nothing was suppressed.

## 2. Where the exclusion is applied

The flow exclusion is a message-level **additional filter**: "profile is not in list SJPazY" (`profile-group-membership`, `is_member: false`, `group_ids: ["SJPazY"]`). It is in its own condition group, so it is ANDed with any other filter. Before this change every edited action had `additional_filters: null`, so nothing else had to be kept. Only `additional_filters` changed. The status, timing, templates, subjects, smart sending and UTM settings are the same as before (checked by reading every action again and by the diffs).

| Flow | Status (unchanged) | Send-email actions edited |
|---|---|---|
| RATU2M Review Request v2 | live | 129040600 (R1), 129040603 (R2B) |
| V8dQMa Winback v3 | **draft (kept draft)** | 130265043 (WB3-B Bras), 130265045 (WB3-A Shapewear), 130265046 (WB3-C Mixed) |
| QVLK3y Abandoned Checkout v3 | live | 124529836 (AC1), 124529838 (AC2), 124529840 (AC3) |
| U24xVC Browse Abandonment v2 | live | 116526557 (AB1), 116526559 (AB2) |
| Wbft4a Added to Cart | live | 116525689 (ATC1), 116525692 (ATC2) |

| Draft campaign | Audience ID | Change | Status / send time (unchanged) |
|---|---|---|---|
| 01MA35J4RF3MZ2MKKPF97FDXPH "New year, new fit" | 01MA35J4SQP8PB07QTRZQHZ9WH | SJPazY added to excluded. Included RSFTCV and YmPEPY kept. Excluded UcpjR4, Ufd4YQ and YunCMD kept. | draft, 29 Dec 10:00 UTC, NOT scheduled |
| 01MA35J5YJX9T19V8D3KYEYD2D "New year, new routine" | 01MA35J602Y6CF772JW7QG5Z3M | SJPazY added to excluded. Included Ufd4YQ kept. Excluded UcpjR4, VZvsiP and YunCMD kept. | draft, 30 Dec 10:00 UTC, NOT scheduled |

**Not edited:**
- **Cross-sell v4 (YyJFb4)** and **Cross-sell v2 "Complete the set" (SL2sGn):** another workstream owns these. SL2sGn is still live **without** this exclusion, so the owner of that workstream should add it.
- **Winback v2 (Rm28YB):** live and must not be modified. It triggers on Placed Order (from 16 Dec 04:08 UTC). **None of the 6 profiles has placed an order since 2026-12-16T04:08Z, so none of them is in its journey now.** If one of them places a new order before their case is closed, they will enter Winback v2 with no exclusion.
- **Welcome Series (Rv2Rsn):** live and promotional, but it triggers only when someone joins the newsletter list RLVCD5. WEL2 and WEL3 already filter out buyers, and WEL3 is on hold. It was left unchanged so that WEL3 stays untouched. The risk is low.
- **Review Request (VJWpHq)** and **Sunset / Re-engagement (VZcEFt):** both are `manual`, so they send nothing and were not edited.

## 3. Essential communications (must continue)

- **Shopify-sent notifications** (order confirmation, order edited, shipping confirmation and update, ParcelPanel tracking emails) are sent by Shopify and its apps, not Klaviyo. A Klaviyo list cannot affect them, and they continue.
- **Klaviyo "Order journey" (XsRdFz, live)** is classed as **service/transactional**: "Packed and on its way" and "Your SCULP order update" carry the tracking link and trigger on a shipment metric. It was deliberately **not** excluded. When a missing upsell item is finally shipped, these customers should get the tracking email. The emails do include some product suggestions. If Cheryl wants those hidden for the 6, that is a separate decision.
- No Klaviyo flow is marked `transactional: true` in this account.

## 4. Removing a customer when their case is resolved

Do this the same day the order is shipped or refunded and the outcome is recorded.

- **Klaviyo UI:** Audience → Lists & segments → "TEMP — AfterSell unshipped upsell hold" → find the profile by profile ID (see table above) → tick it → **Remove from list**. Do **not** use "Unsubscribe" or "Suppress".
- **API:** `remove_profiles_from_list` with list `SJPazY` and the profile ID. Afterwards check that `profile_count` has gone down by 1 and that the profile's consent is unchanged.
- Removal takes effect at once: the profile becomes eligible again for every flow and campaign above, under their normal rules.

## 5. When all 6 are resolved (clean-up)

1. Confirm list SJPazY has 0 profiles.
2. Remove the exclusion group from each flow action in section 2. Use `update_flow_action` with `additional_filters` set back to the value in the matching `_before.json` (all were `null`), and include the action's current status in the payload so that live stays live and draft stays draft. Never use `update_flow` on a live flow. Read each action again afterwards.
3. Remove SJPazY from the two campaign audiences if they are still drafts. Once they have been sent, leave them as they are.
4. Delete list SJPazY. Note in the incident report that the exclusion has been retired.

If any flow has been edited by someone else since 28 Dec, do **not** paste the whole `_before.json` over it. Remove only the SJPazY group.

## 6. Operational resolution checklist (per order)

Work oldest first. Owner: store operations or customer service. Nothing below has been done.

| Step | #SS115411 | #SS135081 | #SS136771 | #SS138031 | #SS150311 | #SS153711 |
|---|---|---|---|---|---|---|
| Upsell item | Backless bodysuit Apricot/M | Cross-waist bodysuit Nude/XL | Jelly bra Black/S | Strapless bodysuit Nude/L | Waist trainer vest Nude/L | Gym leggings Navy/S |
| Paid, not shipped | £26.22 | £28.47 | £22.47 | £26.22 | £33.72 | £29.97 |
| Days waiting (28 Dec) | 113 | 84 | 82 | 80 | 65 | 61 |

For **each** order:

1. ☐ **ERP check (MabangErp3):** does the upsell line exist in the ERP? Can it be sent as a supplementary shipment?
2. ☐ **Stock:** check the available stock for the exact variant in Shopify and in the ERP.
3. ☐ **Customer choice (ship or refund):** customer service contacts the customer with an apology and offers to ship (the default if in stock) or refund the upsell line. Set a deadline, for example 7 days without a reply means refund. Cheryl or the owner approves the wording and any goodwill gesture first.
4. ☐ **Shopify action (store operations, not marketing):**
   - Ship: create the supplementary shipment through the ERP, or fulfil the remaining line so the customer gets a tracking email.
   - Refund: refund the upsell line only (amount in the table) and restock as appropriate.
5. ☐ **Record the outcome** in the incident report: date, ship or refund, amount, tracking number or refund ID, and who did it.
6. ☐ **Remove the profile from list SJPazY** (section 4).
7. ☐ When all 6 are done, follow section 5 and **mark the incident CLOSED**.

## 7. Weekly recurrence check

Run every Monday in Shopify Admin → Orders search (or Admin GraphQL `orders(query: ...)`):

```
tag:'AfterSell Upsell' fulfillment_status:partial financial_status:paid created_at:>=<date 7 days ago>
```

Also look at any AfterSell order older than 5 days that is still completely unshipped. For every hit, check each line: is the edit-added line still open while the original lines have shipped? If yes, add the order to the incident, add the profile to SJPazY (after approval) and follow section 6. On 28 Dec the most recent AfterSell orders #SS188451 and #SS188731 (placed 26 and 27 Dec) were waiting for their first shipment, which is normal for their age. Check them after the next ERP shipping run.

## 8. Decisions still needed from Cheryl

1. Add the same exclusion to **Cross-sell v2 SL2sGn** (live, "Complete the set"), which another workstream is editing, so it needs to be coordinated.
2. Choose what to do if one of the 6 places a new order and enters **live Winback v2 Rm28YB** (none is in it today). Options: accept the risk or add the exclusion to Rm28YB's emails.
3. Decide whether the product suggestions in **Order journey XsRdFz** are acceptable for these 6. The current recommendation is to keep it, because it carries tracking.
4. Approve the customer-contact wording, any goodwill gesture, and the ship-or-refund default (section 6, step 3).
