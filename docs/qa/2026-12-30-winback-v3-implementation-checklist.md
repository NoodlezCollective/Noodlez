# Winback v3 (V8dQMa): implementation and rollback checklist (written 30 Dec 2026)

Status at time of writing:
- **V8dQMa: Draft.** It stays Draft until Cheryl approves step 5.
- **Rm28YB (Winback v2): live and unchanged** (last updated 16 Dec 04:38).
- **Planned cutover: 12 Jan 2027 00:00 London (GMT).** Cheryl accepted this for planning.

Every step below is a UI change. The API tools cannot edit flow-level trigger filters or flow filters without `update_flow`, and `update_flow` is not used.

**Approvals.** Steps 4 and 5 change or activate live flows, so each needs Cheryl's explicit approval on the day. Steps 1–3 only touch the Draft flow. Run them after Cheryl approves this checklist.

---

## 0. Re-verified on 30 Dec (before writing this)

### Email filters (V8dQMa, API read-back)
All three emails have the same filters and are still **draft**:
- 130265043 WB3-B Bras
- 130265045 WB3-A Shapewear
- 130265046 WB3-C Mixed

The filter groups (groups are ANDed):
1. **not in SJPazY** (AfterSell hold)
2. Placed Order count = 0 since flow start **OR** Placed Order sum ≤ 5 since flow start (exit rule)
3. **Placed Order sum > 5 in the last 61 days** (entry rule; checked at send)

### Flow-level settings (unchanged; the UI steps below fix these)
- Trigger filter: `$value > 5`.
- Flow filter groups:
  1. not in Sunset UcpjR4
  2. email subscribed
  3. Placed Order count = 0 since flow start where `$value > 5`
- No re-entry criteria. Entry action 130265041 is the 60-day delay.

### Boundary semantics test
Two TEST segments, both deleted afterwards (404 confirmed): WQSev3 and TUe2bq.

| Definition | Prediction: start of day D | Prediction: start of D+1 | Klaviyo |
|---|---|---|---|
| Placed Order ≥ 1 **after 2026-12-20T00:00:00+00:00** | 285 | 244 | **244** |
| Placed Order ≥ 1 **after 2026-12-20T12:00:00+00:00** | 274 (if time were used) | 244 | **244** |

**Result: "after <date>" is day-granular.**
- The time is ignored, and the window starts at the **next** London midnight.
- So **"after 11 Jan 2027" = orders from 12 Jan 00:00 onward.** That is the intended T.
- The earlier proposal said "after 2027-01-12". That would have moved the cutover to **13 Jan**: v2 would have kept 12 Jan orders, so there would be no gap or duplicate, but it was not the agreed date.
- Corrected proposal: `klaviyo-backups/2026-12-30/cutover_groups_PROPOSED_v2_not_applied.json`. The old file is kept unchanged.
- **Caveat:** this was tested on segments. Flow filters use the same condition type but were not tested directly. The 13 Jan check (section 3) confirms it on live data.

### Backups for rollback
All in `docs/klaviyo-backups/2026-12-30/`.
- **v3, flow level:** `V8dQMa_flow_level_before.json` (trigger filter, profile_filter, entry action)
- **v3, actions:**
  - `V8dQMa_<id>_before.json`: original state
  - `V8dQMa_<043|045|046>_after.json`: current state
- **v2, flow level:** `Rm28YB_flow_level_before.json` (taken read-only on 30 Dec). Trigger Placed Order with no trigger filter; flow filter not in UcpjR4; no re-entry.
- **v2, emails:** `Rm28YB_129040607_before.json` (WB1) and `Rm28YB_129040613_before.json` (WB2). Read-only copies; no change is planned.

---

## 1. Ordered steps

### Step 1: v3, remove the trigger filter
**When:** Fri 8 Jan (after approval of this checklist). Draft only.

**UI:** Flows → *Winback v3 — bras / shapewear / mixed* → Trigger card → Trigger filters → delete "Value is greater than 5" → Save.

**Why:** a `$value` trigger filter may match nothing. Segments ignore `$value` filters, and if flows do the same, v3 would get 0 entrants. The ≤ £5 exclusion is now enforced by email filter group 3 (sum > 5 in the last 61 days).

**Verify:**
- API: `get_flow V8dQMa` (definition). Expect `triggers[0].trigger_filter = null`, trigger metric XteH8d, and status draft.
- UI: the trigger card shows "Placed Order" with no filter line.

**Rollback:** re-add the trigger filter "Value is greater than 5". The source is `V8dQMa_flow_level_before.json` → `triggers[0].trigger_filter`. Draft only, so there is no customer impact.

### Step 2: v3, delete flow filter group 3
**When:** Fri 8 Jan, straight after step 1. Draft only.

**UI:** Trigger card → Flow filters → delete the group "Placed Order zero times since starting this flow where Value > 5". Keep "not in Sunset" and "Email subscribed".

**Why:** that group also uses a `$value` property filter, and the email filter group 2 already handles exit.

**Verify:**
- API: `profile_filter.condition_groups` has exactly 2 groups: `is_member false [UcpjR4]` and the email consent `subscribed`.
- UI: two flow filter rows.

**Rollback:** re-add the group from `V8dQMa_flow_level_before.json` → `profile_filter.condition_groups[2]`, i.e. Placed Order, count = 0, since flow start, where Value > 5.

### Step 3: v3, add the cutover entry boundary
**When:** Fri 8 Jan. Draft only.

**UI:** Flow filters → AND → "What someone has done (or not done)":
- Placed Order
- **at least once**
- **after** → date picker **11 Jan 2027**
- no "where" filter

**Exact value:** `count ≥ 1, timeframe after 2027-01-11T00:00:00+00:00`, metric XteH8d, `metric_filters` null. Copy it from `cutover_groups_PROPOSED_v2_not_applied.json` → `v3_V8dQMa_new_flow_filter_group`.

**Effect:** only orders placed from **12 Jan 00:00 London** onward enter v3. Earlier orders stay with v2.

**Verify:**
- API: a 3rd profile_filter group with operator `after` and date 2027-01-11, plus the 2 groups from step 2. Trigger filter still null; status still draft.
- Compare each email action with `V8dQMa_<id>_after.json`: no change.
- UI: the flow filter reads "Placed Order at least once after Jan 11, 2027". If the UI shows "on or after", stop and re-check before going further.

**Rollback:** delete that group. Draft only.

### Step 4: v2, add the cutover exit boundary
**When:** Mon 11 Jan, daytime.
- **This is a live-flow change and needs Cheryl's approval.**
- Do it right before step 5.

**UI:** Flows → *Winback v2* → Trigger card → Flow filters → AND → Placed Order **zero times** **after 11 Jan 2027**, no "where".

**Exact value:** `count = 0, after 2027-01-11T00:00:00+00:00`, metric XteH8d. Source: `cutover_groups_PROPOSED_v2_not_applied.json` → `v2_Rm28YB_new_flow_filter_group`.

**Effect:**
- Before 12 Jan, everyone passes, so the change has no effect on the day it is made.
- From 12 Jan 00:00, any new order puts the customer into v3 and keeps them out of v2. That includes customers already in v2 who reorder, although the existing "count = 0 since flow start" email filter would stop them anyway.
- v2 in-flight profiles (orders up to 11 Jan 23:59) still get WB1/WB2 as now. v2 must stay live until about **11 Apr 2027**: the last WB1 goes out around 12 Mar and the last WB2 around 11 Apr.

**Verify:**
- API: `get_flow Rm28YB`. Expect:
  - `profile_filter` = [not in UcpjR4] + [count XteH8d = 0 after 2027-01-11];
  - trigger XteH8d with trigger_filter null;
  - status live.
- `get_flow_action 129040607` and `129040613` should match the `Rm28YB_*_before.json` files.
- UI: one extra flow filter row, and nothing else changed.

**Rollback:** delete that flow filter group, which restores `Rm28YB_flow_level_before.json`.
- If step 5 is live, roll back step 5 first (see step 5), otherwise 12 Jan+ orders would enter both flows.
- Orders placed while the filter was on cannot be put back into v2 afterwards. They are covered by v3 unless v3 was also rolled back. See the gap note under step 5.

### Step 5: activate v3
**When:** Mon 11 Jan, about 10:00 London, straight after step 4.
- **This needs Cheryl's explicit approval.**
- Activating before 12 Jan means v3 is already live at 00:00 on 12 Jan, so there is no gap. Orders on 11 Jan fail the step 3 filter, so there are no duplicates with v2.

**UI:**
1. Set all three emails (WB3-B, WB3-A, WB3-C) to **Live**.
2. Set the flow status to Live.
3. If Klaviyo offers to add past profiles, choose **not** to.
4. Rename the flow to drop "(DRAFT — not for activation)". This is a name-only change, as approved under housekeeping.

**Verify:**
- API: `get_flow V8dQMa` shows status live. The 3 email actions show status live, with additional_filters identical to the `_after.json` files.
- Trigger filter null; flow filters exactly as in step 3.
- UI: the flow shows Live and 0 people in the flow on 11 Jan.

**Rollback:** set the v3 flow to **Manual**, not Draft. Then roll back step 4.
- Manual keeps anyone who entered from 12 Jan in the 60-day delay. Their emails then wait in Needs Review instead of being lost. The first v3 email cannot be due before **13 Mar**, so there is time to decide.
- **Gap note:** customers who ordered between 12 Jan and the rollback are not in v2. They can be released from v3 later, or written off. Each day of delay is about 34 genuine orders (14-day average).

---

## 2. Calendar summary

| Date | Action | Approval |
|---|---|---|
| Fri 8 Jan | Steps 1–3 (v3 Draft): trigger filter removed, group 3 deleted, cutover filter "after 11 Jan 2027" added. API read-back after each step. | This checklist |
| Mon 11 Jan | Step 4 (v2 exit filter), then step 5 (activate v3, about 10:00) | **Cheryl, on the day** |
| Tue 12 Jan 00:00 | Effective cutover (no action) | – |
| Wed 13 Jan | Post-cutover check 1 | – |
| Thu 14 Jan | Cross-sell temp-list clean-up (see section 4) | Cheryl (removal) |
| Fri 15 Jan | Post-cutover check 2 | – |
| 11 Feb | YrrSuu reminder (see section 4) | – |
| about 12 Mar / 11 Apr | Last v2 WB1 / WB2 sends; v2 can be retired after 11 Apr | Cheryl |
| from 13 Mar | First v3 emails (orders on 12 Jan + 60 days) | – |

## 3. Post-cutover checks

### Wed 13 Jan
1. **Definitions:** API read-back of both flows. They must match steps 3–5 exactly, and v2's actions must still match their backups.
2. **v3 entries (UI):** Winback v3 → 60-day delay step → people currently waiting.
   - Expect about 30–40 per day of genuine orders since 12 Jan 00:00, so about 30–80 by 13 Jan morning.
   - **0** means the boundary or the filters are wrong. Roll back step 5 to Manual and investigate.
   - **Several hundred** means past profiles were added, or the filter is not applied.
3. **Boundary on live data:**
   - Pick 2–3 customers with an order on **11 Jan**. They must be in v2's delay and **not** in v3.
   - Pick 2–3 customers with an order on **12 Jan**. They must be in v3's delay and v2 must show them **skipped** (flow filter).
   - If 12 Jan orders went to v2, the flow filter is not day-shifted the way segments are. Edit both filters to **after 10 Jan 2027** and re-check on 15 Jan.
4. **v2 still sending:** WB1 (WJhMw4) Received Email on 12–13 Jan is above 0. These are customers who ordered about 60 days earlier.

### Fri 15 Jan
1. Repeat checks 1–4.
2. Spot-check 5 profiles who ordered from 12 Jan. Each must be in exactly one winback flow, v3.
3. ≤ £5 orders since 12 Jan: they enter v3, because the trigger filter was removed by design. They will be skipped at the email by group 3 (sum > 5 in the last 61 days).
   - Expected: entrants include some ≤ £5 orders.
   - The simulation predicted 93 such skips and 1 send over the test window.
4. Record the counts in this doc.

## 4. Interactions to watch

### Cross-sell v4 (YyJFb4 / XS1)
- **Different triggers:** XS1 uses Delivered Shipment, sending at delivery + 14 days. v3 uses Placed Order, sending at order + 60 days.
  - Both have smart sending on (16 h), so a same-day overlap is suppressed. A real conflict is unlikely, because a customer who reorders exits both flows.
- **Temp lists:**
  - SYGsqL (2 missed exchanges, due 12 Jan): its clean-up was planned for 12–13 Jan.
  - Yg46rB (in-transit hold, due dates 3 Jan and 11 Jan).
  - **Do not** change any cross-sell filters on 11–12 Jan, the cutover days. Move the SYGsqL/Yg46rB group removals to **Thu 14 Jan**, so any change on 13 Jan can be traced to one flow.
- **SJPazY (AfterSell hold) is used by both XS1 and v3.** Do not retire it before v3's first sends on 13 Mar without reviewing v3 too.

### 11 Feb reminder (YrrSuu, old "Winback", Draft)
- Keep YrrSuu **Draft and untouched**.
- **Do not retire or archive Winback v2 on 11 Feb.** v2 still has in-flight profiles until about 11 Apr: WB1 until about 12 Mar and WB2 until about 11 Apr.
- If the 11 Feb reminder is a "retire old winback" task, limit it to YrrSuu.

### v2 content still live until April
- WB1's preview text is "Our bestselling everyday bra…" and the template is UiQRnW.
  - This is an unsupported bestseller claim.
  - The flow is named after the Posture Support bra, which is in the oversold-product audit.
- v2 keeps sending until about 12 Mar, so it should be covered by that audit. Nothing has been changed here.

### Naming
- "Winback v2 — … (DRAFT — awaiting approval)" is **live**.
- Its rename belongs to the housekeeping task. It is name-only and does not affect this cutover.
