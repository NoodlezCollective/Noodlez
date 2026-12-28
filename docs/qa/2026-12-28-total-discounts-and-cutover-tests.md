# Total Discounts numeric test, `$value` filter finding, static-date boundary test, Complete the Set to Manual (28 Dec 2026)

Account **QWzdRr / TheSculpStore**, confirmed with `get_account_details` before every write.
No personal data in this document: counts, order-free test descriptions and Klaviyo object ids only.
Live Winback v2 `Rm28YB`, Winback v3 `V8dQMa` (Draft) and Cross-sell v4 `YyJFb4` were **not modified**.

## Method
Temporary TEST segments were created on Placed Order (`XteH8d`) with `create_or_update_segment`, so that Klaviyo itself evaluates a condition on real data. Each count was compared with what the local copy of all 7,888 Placed Order events (13 Jul – 28 Dec 2026, `exch/p0*.json`) predicts under each hypothesis. Window for the discount tests: `between-static` 2026-12-01T00:00Z – 2026-12-28T00:00Z (Europe/London = UTC in December).
Local data completeness: the control segment (any order in the window) returned **1,310** against **1,308** predicted, so Klaviyo has 2 profiles whose window orders are missing locally. Expected error on every count: +0 to +2.

`Total Discounts` is stored on **every** Placed Order event as a **string** (for example "37.40"). The only numeric order property at top level is `$value`.

## 1. Total Discounts: numeric or lexicographic?

| Segment | Id | Klaviyo count | Numeric prediction | Lexicographic (string) prediction | Verdict |
|---|---|---|---|---|---|
| Control: any order in window | TpgtdJ | 1,310 | 1,308 | 1,308 | data check (+2) |
| TD ≥ 20 | Ujg38i | **159** | 158 | 397 | numeric |
| TD < 20 | R5wxxg | **1,158** | 1,157 | 916 | numeric |
| TD = 20 | TbCWmw | **0** | 0 | 0 | consistent (no order has exactly 20.00) |
| TD ≥ 50 | ThsGMC | **29** | 29 | 215 | numeric; **profile set identical** (29/29; lexicographic set would share only 27) |
| TD ≥ 20 AND TD < 50 (two filters, one condition) | SXSVtj | **130** | 129 | – | numeric; multiple metric filters are ANDed per event |

- No Placed Order in the whole history has Total Discounts of exactly 20.00 (nearest values in the window: 19.47, 19.97, 20.22, 20.97), so the boundary itself could not be tested on a real order. The equality test returned 0, as both hypotheses predict.
- **Conclusion: Klaviyo coerces the string `Total Discounts` and compares it numerically.** The "string compare" risk recorded in the Cross-sell v4 QA doc is closed.

## 2. NEW FINDING: `$value` metric filters match nothing in segments

| Segment | Id | Klaviyo count | Prediction | |
|---|---|---|---|---|
| Rule Y as saved in v4 (TD ≥ 20 AND `$value` ≤ 30) | XGB3gw | **0** | 53 | fails |
| `$value` ≤ 30 only | TVqZtw | **0** | 105 | fails |
| `value` (no `$`) ≤ 30 | YhHPJ6 | **0** | 105 | fails |
| `$value` in (314.75, 314.77), all time | X7mJLX | **0** | 1 | fails |
| **sum** of order value ≤ 5 (with count ≥ 1) | YsK6pr | **38** | 38 | works |
| count(TD ≥ 20) ≥ 1 AND **sum**(value of TD ≥ 20 orders) ≤ 30 | Sb2n53 | **53** | 53 | works (exact) |

- Every per-event filter on `$value` (or `value`) returned 0 after several minutes, while filters on Total Discounts and the `sum` measurement (which reads the same value) worked exactly.
- Reading: in the segment engine, order value is reachable only through `measurement: "sum"`, not as a `metric_filters` property. Klaviyo accepts and saves a `$value` metric filter without error.
- **Not verified in flows.** Flow profile filters and message additional filters use the same condition schema, so the same behaviour is likely, but no live flow with a `$value` metric filter has history to confirm it. Treat every saved `$value` metric filter as **unverified, probably never matching**.
- Where `$value` metric filters are saved today (from the backups):
  - **Cross-sell v4 `YyJFb4`, XS1 additional filters.** Rule X (`$value` ≤ 5, count = 0) and rule Y (TD ≥ 20 AND `$value` ≤ 30, count = 0) are both "count = 0". If the filter never matches, the count is always 0 and **both rules pass everyone: the exchange protection would exclude nobody.** This fails safe (nobody is wrongly excluded), but the protection is not working. About 20 exchange/top-up recipients of the 16–24 Dec entries are due XS1 from 30 Dec. Group Z (AfterSell hold list) is unaffected.
  - **Winback v3 `V8dQMa` (Draft).** The exit filter "Placed Order with `$value` > 5, count = 0 since flow start" would always pass, so genuine repeat buyers would **not** exit. The proposed cutover group "`$value` > 5 at least once after T" would never pass, so **v3 would receive nobody**. The v3 trigger filter (`metric-property` on the trigger event) is a different mechanism and was not tested.
  - Winback v2 `Rm28YB` has no `$value` metric filter.

### Alternative exchange rule for Cross-sell v4 (prepared, NOT applied)
No top-level property other than `$value` separates exchanges from genuine orders: all classes use Royal Mail, item counts overlap, and Total Discounts ≥ 20 also matches 638 genuine orders. Delivered Shipment carries only `$value`, `$event_id` and `Item Count`, and only 3 of 7,000 deliveries have a value of 0. The `sum` measurement does work, so one condition group can replace X and Y:

```json
{"conditions":[
 {"type":"profile-metric","metric_id":"XteH8d","measurement":"count",
  "measurement_filter":{"type":"numeric","operator":"equals","value":0},
  "timeframe_filter":{"type":"date","operator":"in-the-last","unit":"day","quantity":45},
  "metric_filters":[{"property":"Total Discounts","filter":{"type":"numeric","operator":"greater-than-or-equal","value":20}}]},
 {"type":"profile-metric","metric_id":"XteH8d","measurement":"sum",
  "measurement_filter":{"type":"numeric","operator":"greater-than","value":30},
  "timeframe_filter":{"type":"date","operator":"in-the-last","unit":"day","quantity":45},
  "metric_filters":[{"property":"Total Discounts","filter":{"type":"numeric","operator":"greater-than-or-equal","value":20}}]}
]}
```
- Meaning: send XS1 only if, in the last 45 days, the profile has **no** order with a discount of £20 or more, **or** those discounted orders add up to more than £30. Equivalently, exclude when the discounted orders in the window total £30 or less.
- It catches £0 exchanges (202 of 203 have Total Discounts ≥ 20) and top-ups of £30 or less. It misses an exchange when the same 45 days also hold a discounted genuine order (the sum then exceeds £30). That is a safe miss.
- Like rule Y, it would also exclude a genuine order of £30 or less with a discount of £20 or more. In the Dec window the segment form matches **53** profiles, the same number rule Y was designed to match.
- The segment equivalent (Sb2n53) was verified on real data (53 = 53). Its effect in the flow over the delivery history has **not** been simulated yet: the saved-config evaluator (`evalfilt.py`) needs a `sum` measurement first. Apply only after that simulation and Cheryl's approval.
- Option B: remove X and Y and rely on the live "no order since flow start" filter and the 30-day re-entry rule (about 15 exchange emails a month in steady state).

## 3. Static date `after` / `before`: boundary semantics

All segments isolate one real order (2026-12-22 01:21:37 UTC, the only order with Total Discounts 104.84) using TD > 104.83 AND TD < 104.85.

| Segment | Id | Timeframe | Count |
|---|---|---|---|
| C0 | RWERaZ | all time | 1 |
| C10 | XLZhxW | after 2026-12-21T20:00:00Z | 1 |
| C7 | Us3hza | after 2026-12-21T23:59:59Z | 1 |
| C6 | RNWQzQ | after 2026-12-22T00:00:00Z | **0** |
| C1 | SCTq2R | after 2026-12-22T01:21:36Z (order − 1 s) | **0** |
| C2 | SQLaUw | after 2026-12-22T01:21:37Z (exact) | 0 |
| C3 | QNswmR | after 2026-12-22T01:21:38Z | 0 |
| C5 | XkivHm | after 2026-12-22T01:21:59Z | 0 |
| C11 | Rsbz2i | before 2026-12-22T00:00:00Z | 0 |
| C8 | WZyeik | before 2026-12-22T01:21:37Z (exact) | **1** |
| C9 | UamLpU | before 2026-12-22T01:21:38Z | 1 |

- **Segments: `after` is calendar-day granular.** "after D hh:mm:ss" matches events from 00:00 on the **following day** (account timezone). The time part is ignored, so the named day itself is excluded.
- **Segments: `before` is time-aware and inclusive** at the second ("before 01:21:37" includes an event at 01:21:37; "before 00:00" excludes it).
- **Flows appear to differ.** Complete the Set `SL2sGn` gates on "Delivered Shipment zero times after 2026-11-13T00:00:00". There were 126 deliveries on 13 Nov and 34 on 12 Nov. PP2 sends (21-day delay) were 29 on 3 Dec and **0** on 4 Dec. So in the flow, deliveries made on 13 Nov counted as "after 13 Nov 00:00". The flow engine is either day-inclusive or time-precise. It is not the segment behaviour.
- Side note: segment UMimVA ("BFCM26 Exclusion — Placed Order since 27 Nov 00:00 UK") uses "after 2026-11-27T00:00", which by the segment behaviour **excludes orders placed on 27 Nov itself**. Not changed; for Cheryl's review.

**Recommended T format for the Winback cutover:** a London midnight, `YYYY-MM-DDT00:00:00+00:00` (London = UTC until 29 Mar). Use the **identical** T string in the v2 and v3 groups. Both are flow conditions with the same operator, so whatever granularity Klaviyo applies is the same in both, and there is no gap or overlap between them. The remaining uncertainty is whether orders on day T itself count as post-T: probably yes in flows (SL2sGn evidence), no in segments. Plan monitoring for orders placed on day T. Do not rely on second-level precision. The earlier T±1 s simulation, which assumed it, is superseded.

## 4. Cutover rule: any value (v2) quantified, variant compared

Proposed v2 group: Placed Order (any value) count = 0 after T. Measured over the real history with a pretend T and the 30 days after it. Base: profiles with a genuine (> £5) order in the 90 days before T, so they have an open v2 journey.

| Pretend T | Preserved: no post-T order, v2 journey intact | Exit v2 → enter v3 (post-T order > £5) | Exit v2, no v3 (only post-T orders ≤ £5) |
|---|---|---|---|
| 29 Sep | 1,809 | 38 | 29 |
| 29 Oct | 4,079 | 55 | 49 |
| 28 Nov | 5,556 | 54 | 39 |

- About **30–50 a month**, only during the 90 days after T, lose the **exchange-triggered** v2 journey. Their original genuine journey is already skipped once they place the exchange, by v2's existing "0 orders since flow start" message filter (any value). That is the same in the baseline and with the cutover. Genuine journeys are preserved: 0 pre-T customers without a post-T order are removed (as in the earlier shifted simulation).
- v2 empties at T + 90 days: the last pre-T WB2.

| | A: v2 any value (recommended) | B: v2 counts only `$value` > 5 after T, plus v2 trigger filter `$value` > 5 |
|---|---|---|
| Genuine journeys preserved | yes | yes, **if** `$value` filters work in flows |
| Exchange-timed v2 emails | lost for 30–50/month during the 90 days | kept |
| Duplicates (v2 + v3) | 0 | **every post-T genuine buyer** gets v2 and v3 if the `$value` metric filter never matches (segment evidence says it does not) |
| v2 emptying date | T + 90 days, guaranteed | T + 90 days only if both `$value` filters work; otherwise v2 never empties |
| Depends on `$value` metric filter | no | yes |

**Recommendation: A (any value).** It is the only variant whose behaviour doesn't depend on the `$value` metric filter, which segments show does not match. It follows Cheryl's priority: genuine journeys over exchange-timed winbacks.
- The v3 cutover group must also avoid `$value`. Use "Placed Order (any value) count ≥ 1 after T". v3's trigger filter (`$value` > 5 on the trigger event) already guarantees that the triggering order is a genuine one after T, so this is equivalent to the old proposal, provided the trigger filter works. That also needs verification (see blockers).
- Separately, v3's exit filter "`$value` > 5 count = 0 since flow start" needs replacing: for example "Placed Order (any value) count = 0 since flow start", or a `sum`-based condition. This must happen before activation.

## 5. Complete the Set (Cross-sell v2, `SL2sGn`): PP2 set to Manual (DONE)
Pre-checks (all passed):
- The flow filter contains "Delivered Shipment zero times after 2026-11-13T00:00:00" (verified in the definition), plus "Placed Order zero times since flow start".
- 21-day delay. Received Email for message UyskcR, by day: 54/56/37/22/0/36/18/19/**29 (3 Dec)**, then **0 every day 4–28 Dec**. get_flow_report (4–28 Dec): no rows (0 recipients).
- The last eligible deliveries (12 Nov) sent on 3 Dec. 13 Nov deliveries were already blocked (0 sends on 4 Dec). No pre-13-Nov delivery can still be inside a 21-day delay on 28 Dec. **No pending recipients.**

Change: `update_flow_action` 116526562 with the full current definition and only `status` changed from `live` to `manual`.
- Backup: `docs/klaviyo-backups/2026-12-28/SL2sGn_before_manual.json`. Re-read: `SL2sGn_after_manual.json`.
- Diff (only): action 116526562 `status` live → manual; action and flow `updated` timestamps.
- Flow `status` now reads **manual**. Klaviyo derives this from the action statuses; the flow itself was not edited.
- Preserved: trigger, both flow filters (including the 13-Nov gate), 21-day delay, template UtWCtb, subject, preview text, UTM settings, smart sending, the AfterSell hold additional filter, and the draft action 124162586 (status **draft**, untouched).
- Rollback: the same call with `"status":"live"`, after an account check.

## 6. Order-value property name in metric filters (follow-up test)
- No tool lists metric property names. The local raw Placed Order events contain only two numeric top-level properties: `$value` (float) and `Item Count` (int). Everything else is a string (Total Discounts, ShippingRate, and `$extra.total_price` / `subtotal_price` are strings).
- In the same Dec window (prediction: value > 5 = 1,270 profiles):

| Property tried (> 5) | Segment | Count |
|---|---|---|
| `$value` | (earlier, catch-up agent and TVqZtw) | 0 |
| `value` | YhHPJ6 | 0 |
| `Value` | VGy8NM | **0** |
| `$extra.total_price` | QUgwKs | **0** |
| `Item Count` > 0 (control, catch-up agent) | – | all |
| `measurement: "sum"` (value) | YsK6pr / Sb2n53 / catch-up agent | works |

- **Conclusion: no per-event property name exposes order value to segment metric filters.** Order value can only be filtered via `measurement: "sum"`.

### Corrected JSON shapes (for approval; none applied)
**(a) Cross-sell v4 XS1:** replace additional-filter groups X and Y with the single OR group in section 2. Rationale: live X and Y are "count = 0" with a `$value` filter, so they probably pass everyone (fail-safe: they exclude nobody).

**(b) Winback v3 exit / profile filter.** Replace "Placed Order with `$value` > 5, count = 0 since flow start" with one OR group:
```json
{"conditions":[
 {"type":"profile-metric","metric_id":"XteH8d","measurement":"count","measurement_filter":{"type":"numeric","operator":"equals","value":0},"timeframe_filter":{"type":"date","operator":"flow-start"},"metric_filters":null},
 {"type":"profile-metric","metric_id":"XteH8d","measurement":"sum","measurement_filter":{"type":"numeric","operator":"less-than-or-equal","value":5},"timeframe_filter":{"type":"date","operator":"flow-start"},"metric_filters":null}
]}
```
- Meaning: stay in v3 if there is no order since flow start, or the orders since flow start total £5 or less.
- Known edge: several small exchanges totalling more than £5 make the profile exit, i.e. fewer emails (safe).
- Unverified: whether `sum` is accepted together with `flow-start`. The flow API should reject or accept it on save, and a Draft flow should be checked first.

**(b2) v3 trigger filter** (`metric-property $value > 5` on the trigger event): a different mechanism (event-property filter on the triggering event), not testable with segments. Status: **unverified**.
- If it behaves like segment metric filters, v3 would trigger for nobody (fail-safe, no wrong sends).
- It can only be verified after activation, by watching whether trigger entries are > 0 within 24 h of genuine orders.

**(c) Cutover groups**, T = London midnight, identical string in both:
- v2 (no value filter, unaffected):
```json
{"conditions":[{"type":"profile-metric","metric_id":"XteH8d","measurement":"count","measurement_filter":{"type":"numeric","operator":"equals","value":0},"timeframe_filter":{"type":"date","operator":"after","date":"T"},"metric_filters":null}]}
```
- v3:
```json
{"conditions":[{"type":"profile-metric","metric_id":"XteH8d","measurement":"sum","measurement_filter":{"type":"numeric","operator":"greater-than","value":5},"timeframe_filter":{"type":"date","operator":"after","date":"T"},"metric_filters":null}]}
```
  This replaces the never-matching "`$value` > 5 count ≥ 1 after T". The v2 "any value" variant A remains recommended; variant B (v2 `$value` > 5 filter) is **not viable**.

## 7. Test segments
All named "TEST — … (delete after QA)": Ujg38i, R5wxxg, TbCWmw, XGB3gw, ThsGMC, TpgtdJ, X7mJLX, TVqZtw, SXSVtj, YhHPJ6, YsK6pr, Sb2n53, RWERaZ, SCTq2R, SQLaUw, QNswmR, XkivHm, RNWQzQ, UamLpU, WZyeik, Us3hza, XLZhxW, Rsbz2i, VGy8NM, QUgwKs.
**All 25 deleted** with `delete_segment`, after an account check (QWzdRr) before each delete.
