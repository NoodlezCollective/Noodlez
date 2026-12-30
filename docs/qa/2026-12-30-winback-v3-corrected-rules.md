# Winback v3 (V8dQMa): corrected exit rules — 30 Dec 2026

Account checked before every write: QWzdRr / TheSculpStore. The flow is still **draft**. Nothing was activated, sent or scheduled. Winback v2 Rm28YB (live, last updated 16 Dec) was not touched. Cross-sell v4 XS1 129040594 is still **manual**, unchanged since 29 Dec 00:08.

## 1. Inventory (before)
Backups are in `docs/klaviyo-backups/2026-12-30/`:
- `V8dQMa_<action>_before.json` for all 6 actions;
- `V8dQMa_flow_level_before.json` for the trigger filter and the flow filter.

**Where `$value` is used.** Both places are at flow level and cannot be edited through actions:
1. **Trigger filter:** Placed Order `$value` > 5. This is a metric-property filter on the trigger event.
2. **Flow filter, group 3:** Placed Order count = 0 since flow start, with `metric_filters` `$value` > 5.
   - On 28 Dec, `$value` metric filters matched nothing in segments.
   - If flows behave the same way, this group is always true. Genuine repeat buyers would then **not** exit.

**Date "after" boundaries:** none in V8dQMa (no cutover has been applied).

**Splits** 130265042 and 130265044 use ProductID/Collections only. They contain no `$value` and were left unchanged (byte-identical to 28 Dec).

## 2. Change made (draft actions only, via update_flow_action, full definitions)
One condition group was added to `additional_filters` on each of the 3 send-email actions:
- 130265043 (WB3-B Bras, message QUm39z)
- 130265045 (WB3-A Shapewear, Y64zbv)
- 130265046 (WB3-C Mixed, RsJPqN)

The group added:

```
OR group: Placed Order count = 0 since flow start
          OR Placed Order sum <= 5 since flow start   (metric_filters null)
```

The existing "not in SJPazY" group was kept. Groups are ANDed.

The effect: at the single send point, anyone who has spent more than £5 since entering the flow is skipped. Because there are no other steps after the email, this has the same effect as an exit.

**Results of the save:**
- Klaviyo accepted `sum` with the `flow-start` timeframe.
- Independent read-backs show both groups, and status stays `draft`.
- The diff touches only `additional_filters/condition_groups[1]` (18 paths per action).
- After-backups are saved as `V8dQMa_<action>_after.json`.
- The API's `updated` timestamp did not change after the saves, so check the Klaviyo UI once.

## 3. Segment tests (3 TEST segments, all deleted, 404 confirmed)
Window: Placed Order between 1 Dec and 28 Dec. No segment referenced UcpjR4.

| Segment | Rule | Local prediction | Klaviyo |
|---|---|---|---|
| U6Tx7U | ≥1 order AND (count=0 OR sum≤5) | 38 | **38** ✔ |
| WgsGcQ | ≥1 order AND sum>5 | 1,270 (end at 00:00) / **1,295** (end through 28 Dec London day) | **1,295** ✔ |
| RgijfQ | sum≤5 alone | — | 7,808 |

What the tests show:
- **`sum` adds `$value` correctly.** £5 boundary orders are classified exactly as predicted.
- **The end date includes the whole London day**, which matches the 28 Dec finding.
- **`sum ≤ 5` also matches profiles with no orders in the window.** RgijfQ includes zero-sum profiles, so "sum ≤ 5" already implies "count = 0 OR …". Keeping the count condition is harmless and makes the intent clear.

## 4. Simulation (`docs/qa/2026-12-28-winback-v3-retest/sim30_sum_rules.py`, evaluator extended for `sum`)
The simulation was run twice: once with `$value` metric filters working as written, and once matching nothing. **Both runs give identical results.** The new message filter catches what the flow filter group may miss.

| Case (60-day horizon) | Result |
|---|---|
| Genuine repeat >£5 within 60 d | 118/118 no email |
| Top-up exchange >£5 only | 50/50 no email |
| Only ≤£5 follow-up orders | 142 sent (intended) |
| No other order | 4,003 sent |
| Trigger ≤£5 (exchange/replacement) | 219/219 never enter |
| Trigger is a top-up exchange >£5 | 69 enter (known limitation; there is no API-safe property to exclude them) |
| Emails per journey | Never more than 1 (7,405 get 1; 264 get 0 because they reordered >£5) |
| Disagreements with expected outcome | 0 |

Bras/Shapewear/Mixed routing is unchanged, because the splits are identical. The 28 Dec accuracy figures still hold:
- 94.34% all;
- 99.69% since 1 Nov;
- 100% since 2 Dec;
- 0 Bras↔Shapewear misroutes.

## 5. UI-only items (not done: `update_flow` is forbidden)
1. **Trigger filter `$value` > 5.** Confirm in the UI that it shows as "Value greater than 5" and works. If metric-property filters behave like segment metric filters, **every** order would be blocked from entering. This is low risk to sales but would make v3 silent.
2. **Flow filter group 3.** Replace it with the sum-based OR group in `cutover_groups_PROPOSED_not_applied.json`, or delete it. It is now redundant with the message filters.

## 6. Cutover decision for Cheryl (prepared, NOT applied)
The proposed groups are in `docs/klaviyo-backups/2026-12-30/cutover_groups_PROPOSED_not_applied.json`. T is a placeholder for a London midnight.
- **v2 Rm28YB:** add the group "Placed Order (any value) count = 0 after T". This is Variant A (recommended). Applying it is a change to a live flow, so it needs Cheryl's approval and the UI.
- **v3 V8dQMa:** add the group "Placed Order sum > 5 after T", so that only post-cutover buyers enter.
- Decision needed: pick T, and approve the v2 edit.
