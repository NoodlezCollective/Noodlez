# Cross-sell v4: exchange exclusion and AfterSell hold. QA record (28 Dec 2026)

Account: **QWzdRr / TheSculpStore**. The account was confirmed with `get_account_details` before each of the two writes.
Scope: only the two approved writes. Nothing else changed: flow status, trigger, flow filters, delays, templates, subjects, smart sending and re-entry are as they were. Neither flow was paused or deactivated.
This document contains no personal data.

## 1. Backups (raw API JSON, captured before any change)

| File | Contents |
|---|---|
| `docs/klaviyo-backups/2026-12-28/YyJFb4_before.json` | get_flow(YyJFb4, definition), get_flow_action 129040593 (14-day delay), 129040594 (XS1) |
| `docs/klaviyo-backups/2026-12-28/SL2sGn_before.json` | get_flow(SL2sGn, definition), get_flow_action 116526561 (21-day delay), 116526562 (PP2, live), 124162586 (PP2 Second colour TEST, **draft**) |
| `docs/klaviyo-backups/2026-12-28/YyJFb4_after.json`, `SL2sGn_after.json` | The same reads after the change |

Before the change, `additional_filters` was `null` on every send-email action in both flows.

## 2. Changes applied (update_flow_action only; update_flow was not used)

### 2a. Cross-sell v4 `YyJFb4`, action `129040594`, message `SyrY2Y` (XS1, live)
`additional_filters` saved, as read back from the API:
```json
{"condition_groups":[
 {"conditions":[{"type":"profile-metric","metric_id":"XteH8d","measurement":"count",
   "measurement_filter":{"type":"numeric","operator":"equals","value":0},
   "timeframe_filter":{"type":"date","operator":"in-the-last","unit":"day","quantity":45},
   "metric_filters":[{"property":"$value","filter":{"type":"numeric","operator":"less-than-or-equal","value":5}}]}]},
 {"conditions":[{"type":"profile-metric","metric_id":"XteH8d","measurement":"count",
   "measurement_filter":{"type":"numeric","operator":"equals","value":0},
   "timeframe_filter":{"type":"date","operator":"in-the-last","unit":"day","quantity":45},
   "metric_filters":[{"property":"Total Discounts","filter":{"type":"numeric","operator":"greater-than-or-equal","value":20}},
                     {"property":"$value","filter":{"type":"numeric","operator":"less-than-or-equal","value":30}}]}]},
 {"conditions":[{"type":"profile-group-membership","is_member":false,"group_ids":["SJPazY"]}]}
]}
```
- **X**: no Placed Order of £5 or less in the last 45 days. This catches £0 and very small exchange orders.
- **Y**: no Placed Order in the last 45 days with Total Discounts of at least £20 *and* a value of £30 or less. This catches discounted top-up exchanges. The two metric filters sit inside one condition, so both must hold on the same event.
- **Z**: the profile is not in list SJPazY ("TEMP — AfterSell unshipped upsell hold", 6 profiles).
- **Logic:** there are 3 condition groups with 1 condition each. Klaviyo joins condition groups with AND, so a profile receives XS1 only if X, Y and Z all pass. This was verified on the saved JSON.
- These are message-level filters, so Klaviyo checks them **when XS1 is due to send** (delivery + 14 days), not when a profile enters the flow. Entry and the 30-day re-entry rule are unchanged.

### 2b. Older Cross-sell v2, "Complete the Set" `SL2sGn`, action `116526562`, message `UyskcR` (PP2, live)
`additional_filters` = `{"condition_groups":[{"conditions":[{"type":"profile-group-membership","is_member":false,"group_ids":["SJPazY"]}]}]}`. Before the change it was `null`, so there were no existing filters to preserve.
Action `124162586` ("PP2 — Second colour — TEST.") is in **draft** status. It was left untouched and its `additional_filters` is still null. If it is ever set live, add the same exclusion to it.

## 3. Verification of the saved configuration
- I re-read the configuration with get_flow and get_flow_action after the writes. I compared before and after, ignoring `updated` and `additional_filters`, and found **no differences** in any action or flow definition: status live, delays 14 and 21 days, triggers, flow profile filters, templates W9hK3W and UtWCtb, subjects, preview text, UTM parameters, smart sending on, transactional off, re-entry 30 days on v4. Evidence: `docs/qa/2026-12-28-crosssell-v4-evidence/verification_diff.txt`.
- Group structure as saved: v4 XS1 has 3 groups of 1 condition each (AND). SL2sGn PP2 has 1 group of 1 condition.
- The API did not bump the action `updated` timestamps. They still read 2026-12-16 and 2026-09-06, but the read-back confirms the filters are stored.

## 4. Test of the SAVED configuration against historical data
The evaluator `evidence/evalfilt.py` loads the **saved** `additional_filters` JSON from the after-backup, not my intended rules. It interprets each condition and then evaluates the rules:
- Groups are ANDed and conditions within a group are ORed.
- Count and in-the-last windows are measured from the send time (delivery + 14 days).
- Metric filters are applied per event.
- Group membership uses the current list members.

It also models the live flow filter (no Placed Order between entry and send) and the 30-day re-entry rule.
Data: 7,000 Delivered Shipment events (31 Jul – 24 Dec 2026) and 7,888 Placed Orders (13 Jul – 28 Dec 2026), with exchange classification from the exchange analysis. Evaluating the saved JSON gave **results identical** to the pre-apply simulation of the proposal. Output: `evidence/saved_config_evaluation.txt`.

**Steady state** (30-day re-entry, whole history): 6,367 baseline XS1 sends, of which **51 are removed**:
| Category | Removed | Triggered by |
|---|---|---|
| £0 exchanges (ex0) | 27 | X and Y |
| Discounted top-up exchanges | 16 | Y |
| Genuine delivery, but the same customer placed a top-up exchange in the window | 2 | Y (intended) |
| Genuine delivery, customer in AfterSell hold list | 6 | Z (intended, temporary) |
| **Genuine repeat purchasers wrongly excluded** | **0** | |

- No genuine (non-exchange) order anywhere in the history matches rule X or rule Y. Customers who make a later genuine purchase are excluded only by the existing live rule "no Placed Order since flow start", which was unchanged.
- Rule Z applies today's six list members to historical sends. Going forward it affects only those six while they stay on the list.

Monthly removals (exchange and top-up only, by delivery month): Aug 1, Sep 1, Oct 13, Nov 15, Dec 13. That is about **15 per month**.

## 5. Reconciliations

**(i) "70–105 exchange customers get XS1 in the first month" vs "about 15 excluded emails a month"**
- Both numbers are right; they describe different periods.
- **70–105** is the first month after a flow goes live, when the 30-day re-entry rule protects nobody. Most exchange deliveries come about two weeks after the original delivery. In steady state the re-entry rule blocks them because the customer entered on the original delivery. A new flow has no earlier entries, so every exchange delivery enters.
  - The earlier figure modelled a whole calendar month with no re-entry protection: Oct = 47 ex0 + 24 top-up = 71; Nov = 80 + 24 = 104.
  - Today's re-run uses a rolling first 30 days after a start date, where re-entry protection builds up within the window. It gives **56–61** exchange or top-up recipients without the filter (start 16 Oct: 56; start 16 Nov: 61), against 14–16 in steady state.
- **About 15 a month** is steady state: 14–20 removals a month once re-entry protection is established.
- **v4 itself** went live on 16 Dec. With order data to 28 Dec, the 511 entries from 16–24 Dec that pass the flow filter would lose **20** XS1 sends to the new filters: 17 £0 exchanges and 3 top-ups. The first XS1 sends are due on **30 Dec**, so the filter is in place before any XS1 email goes out.
- With the filter, exchange or top-up deliveries that still get XS1 are 0–2 a month. These are paid exchanges that rules X and Y cannot detect, such as top-ups over £30 or with discounts under £20. This is the known residual.

**(ii) 180 genuine deliveries vs 178 already excluded vs 1 net additional**
- **180** genuine deliveries had a £5-or-less order on the profile within 45 days of the XS1 send time (181 using the older delivery-45d → send window).
- **178** of them placed that exchange order *after* the delivery and before the send. The live flow filter "Placed Order zero times since flow start" counts any order, including £0 ones, so it already excludes them.
- **2** remain under the send-time window (3 under the old window). In steady state the 30-day re-entry rule already blocks those deliveries, so rule X removes **0** additional genuine deliveries.
- The earlier "1 net additional" came from the flow-level version. Moving to message level removed the re-entry side effect.
- The only genuine-delivery removals that are not caused by the hold list are the 2 rule-Y cases, where the same customer placed a discounted top-up exchange. That is intended.

**(iii) Genuine repeat purchasers wrongly excluded: 0.**

## 6. Unresolved risk: data type of "Total Discounts"
On Placed Order events, `Total Discounts` is stored as a **string** (for example "37.40"). No numeric discount property exists at the top level. Klaviyo accepted and saved the numeric `>= 20` filter, but I cannot confirm through the API how Klaviyo evaluates a numeric comparison on a property it may have typed as text.
- **Failure mode is safe.** If the comparison never matches, rule Y simply excludes nobody. Rule X ($value is numeric) still removes the £0 exchanges: 27 of 43 in steady state. Up to about 16 top-up removals in steady state would be lost. Genuine customers can never be wrongly excluded by this failure.
- **Check:** open flow YyJFb4 → XS1 → Additional filters in the Klaviyo UI and confirm that the Total Discounts condition shows as numeric "is at least 20". After the first sends on 30 Dec, compare recipients against known top-up exchanges.

## 7. "Complete the Set" (Cross-sell v2, SL2sGn) investigation
- **Status:** live. Created 5 Sep 2026; flow last updated 11 Nov 2026.
- **Trigger:** Delivered Shipment (QTUrUx), the same trigger as v4.
- **Flow filters:**
  - (1) Placed Order zero times since flow start, **AND**
  - (2) Delivered Shipment zero times **after 13 Nov 2026**. The triggering delivery itself counts, so every delivery since 13 Nov fails this filter. The flow has been **soft-retired by date gate since 13 Nov**.
- **No re-entry criteria** are set.
- **Path:**
  - 21-day delay.
  - PP2 "Complete the set" (UyskcR, template UtWCtb, **live**, smart sending on).
  - PP2 "Second colour — TEST." (V4Kbby, template WRb4G3, **draft**).
- **Sends**, from Received Email by day:

  | Period | Sends |
  |---|---|
  | 20 Nov – 3 Dec | 452 in total; 0 on 22 and 29 Nov |
  | Last send | **3 Dec 2026** |
  | 4–28 Dec | **0** |

  The 3 Dec end matches the gate: last eligible delivery 12 Nov + 21 days.
- **Performance:**

  | Window | Recipients | Conversions | Revenue | Unsubscribes |
  |---|---|---|---|---|
  | Last 30 days | 124 | 0 | £0 | 2 |
  | Last 90 days | 3,374 | 5 | £147.81 | 84 (2.5%) |

  In the last 90 days the click rate was 0.95%.
- **Overlap with v4 as configured now: 0.** None of the deliveries since 16 Dec passes the SL2sGn gate. No one is queued in SL2sGn, because entries made before 13 Nov had all sent by 3 Dec. **No duplicate emails will occur before 30 Dec or after it while the gate stays in place.**
- **Latent risk if the 13-Nov gate is edited or removed:**
  - Every v4 XS1 recipient would also get PP2 7 days later: XS1 at delivery + 14 days, PP2 at delivery + 21 days.
  - That is up to **491** of the 16–24 Dec deliveries (upper bound; order data only to 28 Dec), about 58 deliveries a day.
  - First duplicates: XS1 on 30 Dec (51), 31 Dec (75), 1 Jan (25), then PP2 on **6 Jan (51), 7 Jan (75), 8 Jan (25)**.
  - Smart Sending (default 16-hour window) would **not** block a 7-day gap.
  - Evidence: `evidence/complete_the_set_overlap.txt`.
- **Options (need approval; none applied):**
  - (a) Leave as is and document that the 13-Nov gate is what retires the flow. Never edit it without first adding an exclusion.
  - (b) Recommended: set SL2sGn to Manual or Draft. It has produced nothing since 3 Dec, and in 90 days it earned £0.04 per recipient against a 2.5% unsubscribe rate.
  - (c) If it must stay live, add a PP2 additional filter such as "has not received email in the last 7 days", or a flow-level "not in flow YyJFb4" condition, or rename it "RETIRED via 13-Nov gate".

## 8. AfterSell hold list SJPazY
- The list was created 28 Dec 06:02 UTC and has 6 members. The exclusion now applies to v4 XS1 and SL2sGn PP2 only; other automations need their own changes.
- This is not a suppression or unsubscribe. Order and service emails are unaffected.
- **Removal:** when a customer's fulfilment issue is resolved, remove that profile from list SJPazY with remove_profiles_from_list. The flow filters then let them through automatically. No flow edit is needed.
- When the list is empty, the filters can stay as no-ops or be removed using the rollback below.

## 9. Rollback
To restore the pre-change state, call `update_flow_action` on each action with the same full message definition and `"additional_filters": null`. Run get_account_details (QWzdRr) first and send the full definitions from the before-backups:
- 129040594 (YyJFb4 XS1): definition from `YyJFb4_before.json` → get_flow_action(129040594).
- 116526562 (SL2sGn PP2): definition from `SL2sGn_before.json` → get_flow_action(116526562).

Do **not** use update_flow on these live flows, because it can rebuild actions and drop queued profiles. Re-read the actions afterwards and diff them against the before-files.
To roll back only the exchange rules and keep the hold list, set XS1 `additional_filters` to group Z only.

## 10. Evidence index (`docs/qa/2026-12-28-crosssell-v4-evidence/`)
- `evalfilt.py`: evaluator that reads saved filter JSON. Inputs are the session scratchpad datasets and are not committed because they contain personal data.
- `proposed_additional_filters.json`: the proposal, which is identical to what was saved.
- `saved_config_evaluation.txt`: output of the evaluator on the saved JSON.
- `overlap.py`, `complete_the_set_overlap.txt`: v4 and SL2sGn overlap analysis.
- `verification_diff.txt`: before/after diff, excluding filters and timestamps.

## 11. Update (28 Dec, later): is rule Y verified? **No. Rules X and Y are NOT verified and probably do not work.**
Full evidence: `docs/qa/2026-12-28-total-discounts-and-cutover-tests.md`.
- **Total Discounts is evaluated numerically.** The section 6 risk is closed. TEST segments on real December orders matched the numeric predictions (TD ≥ 20: 159 vs 158; TD < 20: 1,158 vs 1,157; TD ≥ 50: 29 vs 29 with an identical profile set). The string-comparison predictions (397 / 916 / 215) were clearly rejected.
- **But per-event `$value` metric filters match nothing in Klaviyo segments.**
  - The full rule Y (TD ≥ 20 AND `$value` ≤ 30) returned 0 against 53 expected.
  - `$value` ≤ 30 alone returned 0 against 105.
  - The `sum` measurement and Total Discounts filters work.
- If flows behave like segments (same condition schema; not provable through the API), the count is always 0. **Rule X and rule Y would then pass every profile, and XS1 exchange protection excludes nobody.**
  - The failure is safe: no genuine customer is wrongly excluded.
  - But the "~15 removals a month" and the "20 of the 16–24 Dec entries" in sections 4–5 will **not** happen.
  - Group Z (AfterSell hold list SJPazY) is unaffected.
- The statement in section 6 that "Rule X ($value is numeric) still removes the £0 exchanges" is **withdrawn**.
- Exchange protection must **not** be described as verified.
- Prepared alternative (not applied; needs a flow-level simulation and approval): replace groups X and Y with one OR group. The JSON is in the new doc, section 2:
  - [Placed Order with TD ≥ 20, count = 0 in the last 45 days] **OR** [sum of value of Placed Orders with TD ≥ 20 in the last 45 days > £30].
  - Verified as a segment on real data (53 = 53 expected).
- Cross-sell v4 `YyJFb4` was **not** modified.
- Complete the Set `SL2sGn`: PP2 (116526562) was set to **Manual** after confirming 0 pending recipients (0 sends 4–28 Dec). The flow now reads `manual`, and the draft TEST action and the 13-Nov gate are preserved. Backups: `docs/klaviyo-backups/2026-12-28/SL2sGn_before_manual.json` and `SL2sGn_after_manual.json`. The section 7 duplicate risk is removed even if the gate is ever edited, as long as PP2 stays Manual.

## 12. Temporary hold: XS1 set to Manual (29 Dec 2026, 00:08 UTC)

**Approved by Cheryl.** Account QWzdRr / TheSculpStore confirmed before and after the change.

**What changed:** only the status of XS1 "Make it a set of three" (action 129040594, message SyrY2Y, flow YyJFb4) changed. It went from `live` to `manual`, and the flow status now reads `manual`.

**Unchanged** (the before and after configs match field for field):
- trigger (Delivered Shipment)
- 14-day delay
- message filters (rules X, Y and the SJPazY exclusion)
- template W9hK3W
- subject and preview text
- sender
- smart sending
- UTM parameters

**Backups:** `docs/klaviyo-backups/2026-12-28/YyJFb4_129040594_before_manual.json` and `..._after_manual.json`.

**Why it's on hold:**
- Rules X and Y filter on each order's value (`$value`). Tests on 28 Dec showed that Klaviyo matches nothing with per-order value filters, so both rules exclude nobody.
- With the email live, exchange and top-up customers would have received XS1 from about 30 Dec, so the exchange protection was not working.
- The hold stays until a corrected rule based on total order value has been tested against historical orders and Cheryl approves turning it back on.

**Customers waiting:**
- No customer had reached XS1 when it was set to Manual. There have been 0 sends since the flow went live on 16 Dec, and the first customers were due to reach it around 30 Dec.
- Customers with deliveries since 16 Dec are still waiting in the 14-day delay. If they reach XS1 while it is Manual, Klaviyo holds them in its manual queue and does not send.
- Turning the email back on does not send held messages automatically. Before reactivating, Cheryl decides whether to send or discard the queue.

**Rollback:** run the same `update_flow_action` call with status `live`. Do this only with Cheryl's approval.
