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

## 5. Step 2 (approved 30 Dec): entry rule

**Placed Order properties checked.** I reviewed property types across 7,888 stored Placed Order events:
- `$value` (float);
- `Total Discounts` (string, but filters as a number: proven 28 Dec);
- `Item Count` (int);
- `Source Name`, `tags`, `Discount Codes`;
- the nested `$extra.subtotal_price`, `$extra.total_price` and others.

**Test segments** (2, both deleted, 404 confirmed):

| Segment | Rule | Klaviyo | Prediction |
|---|---|---|---|
| V4UB5X | ≥1 order 1–28 Dec where `$extra.subtotal_price` > 5 | **0** | 1,268 |
| RAH6yU | Placed Order **sum in the last 61 days > 5** | **3,244** | 3,243 (window from London midnight) |

- **Nested `$extra.*` properties do not work** as metric filters.
- **`sum in the last 61 days` works**, and its window starts at London midnight.

**No per-event value property is reliable:**
- `$value` and `$extra.*` match nothing as metric filters in segments.
- A "Total Discounts < 20" trigger filter would block **638 genuine (> £5) orders** (8%), because of the Bx Gy promotion. Rejected.
- If the trigger filter `$value > 5` behaves like the segment filters, **nobody would ever enter v3**. This cannot be tested without activating.

**Decision: remove the trigger filter.** Low-value and exchange triggers are handled at send time instead.

**Change applied** (draft actions only; status draft; read back via `get_flow`): a 3rd message-filter group, "Placed Order **sum in the last 61 days > 5**", added to 130265043, 130265045 and 130265046.
- At the send point (trigger + 60 days), a £0–£5 exchange trigger has a 61-day sum of £5 or less, so it is skipped.
- A genuine trigger always has a sum over £5, so it passes.
- Backups:
  - before this step: `V8dQMa_<id>_before_step2.json`;
  - after: `V8dQMa_<id>_after.json`.

**Simulation** (`2026-12-28-winback-v3-retest/sim30_trigger_options.py`). Journeys with a full 60-day horizon. The results are identical whether `$value` metric filters work or not:

| Trigger / what happened next | Current saved config (if the trigger filter works) | **Recommended config** (trigger filter removed, flow group 3 deleted) |
|---|---|---|
| Genuine > £5, no other order | 3,963 sent | 3,963 sent |
| Genuine > £5, only ≤ £5 follow-ups | 142 sent | 142 sent |
| Genuine > £5, genuine repeat | 118 no send | 118 no send |
| Genuine > £5, top-up only | 50 no send | 50 no send |
| ≤ £5 exchange trigger | 94 never enter | 93 skipped, **1 sent** |
| Top-up > £5 trigger (known limit) | 40 sent | 40 sent |

- If the current trigger filter fails like segment filters, the current config sends **0**. The recommended config does not depend on it.
- **Residual case.** It shows up as 1 here and 1–2 per quarter in the cutover simulation: a genuine order followed **within a day** by a £3.99 exchange gives two v3 emails 12–20 hours apart.
  - 16-hour smart sending suppresses the second when the gap is under 16 hours.
  - Accept this.

## 6. UI instructions for Cheryl (the API cannot change these: `update_flow` is not used)
Open **Flows → "Winback v3 — bras / shapewear / mixed, 60d (DRAFT — not for activation)" → Edit**, then click the **Trigger** card at the top.

1. **Trigger filters:** delete "Value is greater than 5" with the bin icon. Leave the trigger as Placed Order with no trigger filter. Save.
2. **Flow filters:** delete the third condition, "Placed Order zero times since starting this flow where Value is greater than 5".
   - **Keep** "Is not in Sunset (UcpjR4)".
   - **Keep** "Can receive email marketing".
   - Deleting it is recommended over replacing it: the message filters already do the job, as verified via the API, and it avoids the unreliable `$value` filter.
3. **Cutover (section 7):** in Flow filters, click **AND** and add:
   - What someone has done: **Placed Order — at least once — after 12 Jan 2027 00:00** (any value, no "where" filter).
4. Click Save. **Keep the flow in Draft** until the activation is approved.

> **Correction (30 Dec, phase 3 boundary test):** In Klaviyo, a condition "after <date>" works at **day granularity** and starts at the **next** London midnight.
> - In the UI, enter **"after 11 Jan 2027"** (`2027-01-11T00:00:00+00:00`) to get a cutover at 12 Jan 00:00.
> - Anywhere below that says "after 12 Jan 2027" means the **effective** boundary. Do **not** enter 12 Jan.
> - Details are in `2026-12-30-winback-v3-implementation-checklist.md`.

## 7. Cutover v2 (Rm28YB, live) → v3: recommended T = **12 Jan 2027 00:00 London (GMT, `2027-01-12T00:00:00+00:00`)**

**Rules.** These are identical "after T" conditions on both flows. JSON is in `klaviyo-backups/2026-12-30/cutover_groups_PROPOSED_not_applied.json` (not applied):
- **v2 flow filter, new AND group:** Placed Order (any value) **zero times after T**.
  - UI: Flows → Winback v2 → Trigger card → Flow filters → AND → "Placed Order zero times after 12 Jan 2027".
  - This is a change to a live flow and needs Cheryl's approval.
- **v3 flow filter, new AND group:** Placed Order (any value) **at least once after T**.
  - Because every v3 email also requires a 61-day sum over £5, exchange-only post-T customers are skipped. No `sum` option is needed in the UI.

**Why this gives no duplicates and no gaps:**
- Every order before T is handled by v2:
  - its existing "zero orders since flow start" email filter already drops anyone who reorders;
  - the new group only stops v2 journeys triggered by orders after T.
- Every order after T is handled by v3:
  - the new group blocks v3 for orders placed between v3 activation and T.
- Using the same T string and operator in both flows means any day-boundary rounding is identical on both sides.

**Historical simulation** (`sim30_cutover.py`): T = 1 Oct and T = 27 Oct, v3 switched on 7 days before T.
- **v2+v3 duplicates: 0.**
- **Gaps: 0.** Every genuine > £5 order with no follow-up order gets WB1 (if before T) or a v3 email (if after T).
- The only remaining case is the v3+v3 exchange-within-a-day case above (2 and 1).

**Why 12 Jan:**
- Steps 1–3 above, the v2 group, and the v3 activation approval must all be in place **before** T. Orders between T and v3 activation would otherwise get neither flow.
- 12 Jan leaves time after the New Year campaigns.
- Any later London midnight is equally safe, provided the same T is used in both flows. If anything is not ready by 11 Jan, move T in **both** flows.

**Timeline:**
- v2 serves orders from 16 Dec to 11 Jan: WB1 from 14 Feb to 12 Mar, WB2 until about 11 Apr. It empties at T + 90 days.
- v3's first emails go out from about 13 Mar.

**Old Winback YrrSuu (Draft since 28 Dec):**
- The catch-up campaigns W1–W7 (to 15 Feb) cover orders up to 16 Dec 04:08. v2 covers orders from 16 Dec. The cutover does not affect either.
- At the **11 Feb** reminder, also check:
  - YrrSuu is still Draft (and can be archived);
  - both cutover groups are saved with the identical T;
  - v3 is Live;
  - v3 has had trigger entries since T.

## 8. Decisions for Cheryl
1. Approve the UI edits to v3 (section 6, steps 1–3). The flow stays Draft.
2. Approve **T = 12 Jan 2027** and the v2 flow-filter group (a change to a live flow).
3. Approve v3 activation before T.
4. Accept the residual cases:
   - top-up > £5 triggers still enter (about 40 in the history);
   - about 1 duplicate per quarter for a genuine order plus an exchange within a day.
