# Welcome v5 – implementation spec (prepared 30 Dec 2026, NOT applied)

- **Account:** Klaviyo QWzdRr / TheSculpStore (verified 30 Dec, about 01:00 UTC).
- **Flow:** Rv2Rsn "Welcome Series". It is **LIVE**, trigger "Added to List" RLVCD5.
- **Status: nothing in this document has been applied.** Rv2Rsn was not touched.
- Every step below needs Cheryl's approval before it is made in the Klaviyo UI.

## 1. Current structure (read from the API, 30 Dec)

| # | Action ID | Type | Message / template | Setting today |
|---|---|---|---|---|
| 1 | 116525657 | Email WEL1 | ThsJWR / Ug6muu | no filter |
| 2 | 116525658 | Time delay | – | **2 days** |
| 3 | 116525659 | Email WEL2 | SErGke / UwbQBf | filter: Placed Order = 0 since flow start |
| 4 | 116525660 | Time delay | – | **3 days** (WEL3 lands on day 5) |
| 5 | 116525661 | Email WEL3 | Wfhtmc / T2fYjP | filter: Placed Order = 0 since flow start |

- Smart Sending is off on all three emails.
- No email has an SJPazY (promotional hold) exclusion.

### Last 90 days (flow report, Placed Order conversions)

| Email | Recipients | Unique opens | Unique clicks | Converters |
|---|---|---|---|---|
| WEL1 | 416 | 208 | 68 | 42 |
| WEL2 | 269 | 118 | 4 | 1 |
| WEL3 | 275 | 106 | 2 | 0 |

## 2. Target structure (testing)

```
Trigger: Added to List RLVCD5
  WEL1 (day 0)                       [+ SJPazY exclusion]
  Delay 1 day                        (was 2 days)
  WEL2 v5 (day 1)                    [Placed Order = 0 since flow start] [+ SJPazY exclusion]
  Delay 3 days                       (unchanged, so WEL3 lands on day 4)
  Conditional split "Engaged since flow start?"
    YES → WEL3 v5 (day 4)            [Placed Order = 0 since flow start] [+ SJPazY exclusion]
    NO  → end (no WEL3)
```

- **Day 4 arithmetic.** 1 + 3 = day 4. The second delay stays at 3 days. Only the first delay changes.
- **Templates for testing.**
  - WEL2 v5 uses USPAjn.
  - WEL3 v5 uses StnEcg.
  - Both are draft CODE templates and are not attached to any flow.
  - Mobile previews are in `docs/previews/2026-12-30/`.

## 3. Conditional split (engagement signal: no opens)

- **Rule:** Clicked Email since flow start, OR Viewed Product since flow start, OR Added to Cart since flow start, OR Active on Site since flow start.
- **Opened Email (Ytp3jh) is deliberately not used.** Apple Mail Privacy Protection inflates opens.
- **"Since starting this flow" ≈ since signup.** That window covers WEL1 and WEL2 clicks and any site visit after signup.

### Split JSON (flow-definition `profile_filter`)

The syntax mirrors the existing Rv2Rsn filters, read back from action 116525661 (`timeframe_filter {type:date, operator:flow-start}`).

```json
{
  "type": "conditional-split",
  "data": {
    "profile_filter": {
      "condition_groups": [
        {
          "conditions": [
            {"type": "profile-metric", "metric_id": "TaJD9e", "measurement": "count",
             "measurement_filter": {"type": "numeric", "operator": "greater-than", "value": 0},
             "timeframe_filter": {"type": "date", "operator": "flow-start"}, "metric_filters": null},
            {"type": "profile-metric", "metric_id": "UXawDH", "measurement": "count",
             "measurement_filter": {"type": "numeric", "operator": "greater-than", "value": 0},
             "timeframe_filter": {"type": "date", "operator": "flow-start"}, "metric_filters": null},
            {"type": "profile-metric", "metric_id": "WBLUbL", "measurement": "count",
             "measurement_filter": {"type": "numeric", "operator": "greater-than", "value": 0},
             "timeframe_filter": {"type": "date", "operator": "flow-start"}, "metric_filters": null},
            {"type": "profile-metric", "metric_id": "RniKCK", "measurement": "count",
             "measurement_filter": {"type": "numeric", "operator": "greater-than", "value": 0},
             "timeframe_filter": {"type": "date", "operator": "flow-start"}, "metric_filters": null}
          ]
        }
      ]
    }
  }
}
```

### Metric IDs

| Metric | ID |
|---|---|
| Clicked Email | TaJD9e |
| Viewed Product | UXawDH |
| Added to Cart | WBLUbL |
| Active on Site | RniKCK |
| Placed Order | XteH8d |

### AND/OR caveat

- The four conditions must be **OR**.
- In Klaviyo filter definitions, conditions inside one `condition_group` are OR'd and separate groups are AND'd. That is why all four sit in **one** group above.
- This has not been tested by API on this account. Confirm it in the UI: after building the split, the block must read "… **OR** …" between the four rows.
- If the UI shows AND, rebuild it as one block with four OR rows. Do not use four separate blocks.

## 4. SJPazY exclusion (all Welcome emails)

### Filter JSON (`data.message.additional_filters`)

For WEL2 and WEL3, append the hold-list condition to the existing Placed Order filter. They are separate groups, so they are AND'd.

```json
{
  "condition_groups": [
    {"conditions": [
      {"type": "profile-metric", "metric_id": "XteH8d", "measurement": "count",
       "measurement_filter": {"type": "numeric", "operator": "equals", "value": 0},
       "timeframe_filter": {"type": "date", "operator": "flow-start"}, "metric_filters": null}
    ]},
    {"conditions": [
      {"type": "profile-group-membership", "is_member": false, "group_ids": ["SJPazY"]}
    ]}
  ]
}
```

- For WEL1, use only the second group.
- WEL1 has no filter today.

### API capability note

- `update_flow_action` accepts a full send-email definition that includes `data.message.additional_filters.condition_groups`. Technically, the API can add an SJPazY group to an action.
- It sends the **whole** action definition, not a patch.
- On a live action, that risks overwriting other message settings. Rv2Rsn is live, so **do not use it on Rv2Rsn**.
- It is acceptable only on a draft copy of the flow, then reviewed in the UI.
- Recommended route: the UI steps below.

## 5. Klaviyo UI steps (after approval)

1. Klaviyo → Flows → "Welcome Series" (Rv2Rsn). Take a screenshot of each block's settings as the before-backup.
2. **Do not set the flow to Manual.** Edits to delays and filters apply to profiles who reach that step after saving.
3. Delay after WEL1 (action 116525658):
   - change **2 days → 1 day**;
   - Save.
4. WEL1 (116525657): Settings → Additional filters → Add:
   - "If someone is or is not in a list";
   - **is not in** "promotional hold list" (SJPazY);
   - Save.
5. WEL2 (116525659): Additional filters:
   - keep "Placed Order zero times since starting this flow";
   - **AND** "is not in list SJPazY";
   - Save.
6. Drag a **Conditional split** between the 3-day delay (116525660) and WEL3 (116525661).
   - Condition: "What someone has done":
     - Clicked Email at least once since starting this flow, **OR**
     - Viewed Product at least once since starting this flow, **OR**
     - Added to Cart at least once since starting this flow, **OR**
     - Active on Site at least once since starting this flow.
   - Put WEL3 on the **YES** branch. Leave the NO branch empty.
7. WEL3 (116525661): Additional filters:
   - keep Placed Order = 0 since flow start;
   - **AND** not in SJPazY.
8. Template swap: this is a separate approval, after Cheryl has reviewed the mobile previews.
   - WEL2 → USPAjn, WEL3 → StnEcg.
   - Use "Change template" in each email, or paste the HTML. Keep the subject and preview text unless new ones are approved.
9. Save each block. Confirm the flow status still reads **Live**.

### Rollback

1. Delay back to 2 days.
2. Delete the conditional split, which reconnects WEL3 directly.
3. Remove the SJPazY rows.
4. Restore the templates UwbQBf / T2fYjP.

## 6. Estimated split pass rate (last 90 days of WEL3 recipients)

- The tools do not allow a profile-level intersection, so this is a bounded estimate.
- **WEL3 recipients: 275.** All of them are non-purchasers at WEL3 time, because of the filter.
- **Email-click signal.**
  - WEL1 had 68 unique clickers and 42 converters. At least 26 clickers did not buy, and at most 68.
  - WEL2 added 4 clickers.
  - So roughly **26–72** WEL3 recipients had a click since flow start. Most likely about 30–40, since many WEL1 clickers are the buyers.
- **Site signal** (Viewed Product / Active on Site / Added to Cart since signup):
  - it only counts identified browsers (Klaviyo cookie after a click or form submit);
  - most popup signups are already identified on that device, so it adds some;
  - the overlap with clickers is high.
- **Estimate: about 15–30 % of WEL3 recipients would pass.** That is roughly **40–80 of 275** over 90 days, or about 3–6 a week.
- **Measure it properly before launch.**
  1. Create a draft segment with the same four conditions, "in the last 30 days" AND "in list RLVCD5" AND "Placed Order zero times".
  2. Compare its size with 30-day RLVCD5 signups.
- The non-passing group (about 200–235 per 90 days) would no longer get a third email that historically produced 2 clicks and 0 orders.

## 7. Open points for approval

1. Approve the delay change, the split and the SJPazY exclusions (steps 3–7).
2. Approve the WEL2/WEL3 v5 templates after the mobile previews.
3. Code-validity interaction: WEL2 and WEL3 each issue a new SCULPFREE code with its own expiry. See the Phase 3 report.
