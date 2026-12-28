# Winback v3 (V8dQMa): re-test against the saved Klaviyo configuration

Date: 28 Dec 2026. Account checked first: QWzdRr / TheSculpStore (`get_account_details`).
Mode: **read-only**. Nothing was written to Klaviyo or Shopify. Winback v3 V8dQMa is still **Draft**. Live Winback v2 Rm28YB was read but not changed.
This file holds no personal data. Order numbers appear only as examples. Profile IDs and emails are not shown.

## Why this re-test was needed
The earlier branch-accuracy figure of 99.7% is **invalid**. That simulation tested the logic we meant to build, not the rules Klaviyo actually saved. In Klaviyo, condition groups are joined with AND, and conditions inside one group are joined with OR. Splits 130265042 (Bras) and 130265044 (Shapewear) were then re-saved with every condition in its own group. Every result below comes from the saved JSON.

## Evidence files
- Raw saved config: `docs/klaviyo-backups/2026-12-28/V8dQMa_current.json`. It holds the `get_flow` response (definition included) and `get_flow_action` for all 6 actions. Each action definition is identical to its entry in the flow definition. The splits were last updated 05:59:35 and 05:59:38 UTC.
- Read snapshot of live v2: `docs/klaviyo-backups/2026-12-28/Rm28YB_read_snapshot.json`.
- Evaluator, tests and scripts: `docs/qa/2026-12-28-winback-v3-retest/`. This includes `klv_eval.py`, `test_klv_eval.py`, `branch_acc.py`, `v3filter.py`, `cutover.py`, `alt.py` and `cutover_rules_proposed.json`.
- Input data: 7,888 Placed Order and 12,252 Ordered Product events (13 Jul to 28 Dec 2026), matched to Shopify orders. The working copies are in the session scratchpad.

## Saved configuration (as read)
- Trigger: Placed Order (XteH8d), trigger filter `$value > 5`.
- Flow filter has three groups, all joined with AND:
  1. Not in segment UcpjR4 (Sunset).
  2. Email marketing consent is "subscribed".
  3. Placed Order with `$value > 5`, count = 0 since flow start.
- Path: 60-day delay, then split 130265042. True goes to WB3-B Bras. False goes to split 130265044. That split sends True to WB3-A Shapewear and False to WB3-C Mixed.
- Split 130265042 (Bras) has three groups joined with AND, each using Ordered Product events (VENPBJ) in the last 61 days:
  - At least 1 event that is not the laundry bag.
  - 0 events outside the collections Bras, Full Bust Bras (D+) and Curve Bras, apart from 5 exempt product IDs and the laundry bag.
  - 0 events of product 10763254235475 (the activewear cami that is also in the Bras collection).
- Split 130265044 (Shapewear) has four groups joined with AND:
  - At least 1 event that is not the laundry bag.
  - 0 events outside the 8 shapewear collections, apart from 7 exempt products and the laundry bag.
  - 0 events of 10815623397715 (leggings).
  - 0 events of 10861122027859 (activewear set).
- All three emails are Draft, with smart sending on.

## Evaluator (`klv_eval.py`)
The evaluator is generic. It reads any saved `profile_filter`, `trigger_filter` or flow `definition` and has no hard-coded branch logic.
- **Groups:** groups are joined with AND, and conditions inside a group with OR.
- **`profile-metric` conditions:** the evaluator counts the profile's events of the given metric that fall in the timeframe and pass **all** of the condition's `metric_filters` on the same event. It then compares that count with `measurement_filter`.
- **Timeframes:**
  - `in-the-last N day|week|hour` is treated as a rolling window.
  - `flow-start` covers events strictly after entering the flow, so the trigger event itself does not count.
  - `after` and `before` take a static date. `between-static` takes a start and an end.
  - Every timeframe is capped at "now", the moment the check runs.
- **Operators:**
  - Numeric: equals, not-equals, greater-than, greater-than-or-equal, less-than, less-than-or-equal.
  - List: contains-any, not-contains-any, contains-all and the related forms. These run on the event's own `Collections` list.
  - String: equals, contains and similar.
- **Other conditions:** `profile-group-membership`, `profile-marketing-consent` (email) and `metric-property` (trigger filter).
- **Flow walker (`run_flow`):**
  - Applies the trigger filter, then the flow filter at entry, after each delay and before each send. A failed flow filter means the profile exits.
  - Follows splits through `next_if_true` and `next_if_false` exactly as saved.
  - Applies a message's `additional_filters`. A failure skips that email, and the profile carries on down the flow.
- Any unknown condition or operator raises an error, so it can never be silently treated as true.
- **Unit tests: 29/29 pass.** They include an OR-within-one-group case: with the same two conditions in one group, an empty profile evaluates True, where AND would give False. They also cover exclusion lists ANDed on one event, every numeric operator, timeframe edges (exactly at T versus T+1s), flow-start excluding the trigger, consent and sunset, and message filters skipping a send while the flow continues.

## Results: branch accuracy on the saved splits
Method: for each order over £5, the profile's Ordered Product events in the 61 days ending at order + 60 days are built. That includes any other orders in the window. Split 1, then split 2, are run exactly as linked. The result is compared with the product-type truth from `sim.py`: bras only, shapewear only, or anything else counts as mixed.

Two truths are reported:
- **Window truth:** the same events the rule sees. This tests whether the rule is correct.
- **Trigger-order truth:** the order that started the journey. This tests the business outcome.

| Orders over £5 with order lines | N | Window truth | Trigger-order truth |
|---|---|---|---|
| All (13 Jul to 28 Dec) | 7,667 | **94.34%** | 93.05% |
| Since 1 Oct | 5,594 | **99.27%** | 98.02% |
| Since 1 Nov | 3,191 | **99.69%** | 98.46% |
| Since 2 Dec | 1,222 | **100.00%** | 99.84% |

Confusion matrix, window truth (rows) against saved split (columns):

| | BRAS | SHAPEWEAR | MIXED |
|---|---|---|---|
| BRAS | 1,809 | **0** | 56 |
| SHAPEWEAR | **0** | 4,007 | 378 |
| MIXED | **0** | **0** | 1,417 |

- **No order went to the wrong single category** (no bras order to Shapewear, no shapewear order to Bras). Every error falls back to the generic Mixed email.
- **Cause of the mismatches:**
  - 412 of 434 mismatches have Ordered Product events recorded **with empty or incomplete `Collections`**. The products were added to their collections later. Examples:
    - #SS110061 and #SS110091 (shapewear to Mixed: Bodysuits with empty Collections).
    - #SS110121 and #SS157531 (bras to Mixed: product 10725151146323 with empty Collections).
  - The rest come from 2026-08 to 2026-10 events with other collection gaps.
  - The last mis-tagged event was on 1 Dec 2026. Since 2 Dec, window accuracy is 100%.
  - Journeys that start after the planned cutover look back from late February, so their windows contain no mis-tagged events.
- **Trigger-order mismatches beyond the rule:** 65 shapewear and 34 bras orders became Mixed because the customer bought other categories within the 61-day window. This is by design: the window includes other purchases.
- **Camisole orders:**
  - #SS132211: false at split 1, false at split 2, so **Mixed**.
  - #SS147251: same path, **Mixed**.
  - Both pass.
- **Mutual exclusivity:**
  - The flow has 3 structural paths, and each ends at exactly one email.
  - All 7,669 simulated journeys reached exactly 1 email (filters off). That includes the 2 orders that have no Ordered Product events: those go to Shapewear and Mixed through the split-2 false path.
  - **Pass.**

## Results: saved flow filter and trigger filter on real history
Journeys from orders over £5 whose day 60 falls on or before 28 Dec. Consent and sunset status are assumed true and not-sunset, because historical values aren't available.

| What happens within 60 days of the order | Journeys | Saved-config outcome | Expected? |
|---|---|---|---|
| No other order | 4,003 | email sent | yes |
| Only exchanges or replacements of £5 or less | 142 | email sent | yes |
| Genuine repeat over £5 | 118 | exits at the day-60 check (and the new order starts a new journey) | yes |
| Paid top-up exchange over £5 only | 50 | exits | **known limit**: £5 is a proxy; the exchange starts a new v3 journey, so the email moves to 60 days after the exchange |

- Orders of £5 or less never enter (219 of 219).
- The evaluator agrees with the expected outcome in every case: 0 disagreements.
- Synthetic checks: a sunset member doesn't enter, and neither does a profile without consent. Consented, non-sunset profiles are sent the email.

## Cutover rules (proposed, NOT applied), T = 2026-12-29T03:00:00Z
Each rule is a new group added to the flow `profile_filter`, so it is ANDed with the existing groups:
```json
// v2 Rm28YB: Placed Order (any value) zero times after T
{"conditions":[{"type":"profile-metric","metric_id":"XteH8d","measurement":"count",
  "measurement_filter":{"type":"numeric","operator":"equals","value":0},
  "timeframe_filter":{"type":"date","operator":"after","date":"2026-12-29T03:00:00+00:00"},
  "metric_filters":null}]}
// v3 V8dQMa: Placed Order with $value > 5 at least once after T
{"conditions":[{"type":"profile-metric","metric_id":"XteH8d","measurement":"count",
  "measurement_filter":{"type":"numeric","operator":"greater-than-or-equal","value":1},
  "timeframe_filter":{"type":"date","operator":"after","date":"2026-12-29T03:00:00+00:00"},
  "metric_filters":[{"property":"$value","filter":{"type":"numeric","operator":"greater-than","value":5}}]}]}
```
The full "after" filters and an alternative v2 group (over £5 only) are in `cutover_rules_proposed.json`. The exact API shape of the static `after` timeframe is **not yet confirmed by Klaviyo**. See Limitations.

### Synthetic scenarios at the real T
The current baseline is v2 live with v3 off. The cutover adds both groups, with v3 on.

| Case | Baseline (v2 today) | With cutover |
|---|---|---|
| Pre-T only (order T−30d) | v2 WB1 T+30d, WB2 T+60d | **unchanged** |
| Pre-T only, WB2 after T (order T−75d) | WB1 T−15d, WB2 T+15d | **unchanged** |
| Post-T only, over £5 | v2 WB1 T+65d, WB2 T+95d | v3 at T+65d only |
| Pre-T, then post-T over £5 | v2 WB1/WB2 restarted from new order | v3 at new order + 60d; v2 exits |
| Pre-T, then post-T exchange of £3.99 | v2 WB1/WB2 at exchange + 60/90d | **nothing** |
| Pre-T, then post-T top-up exchange of £9 | v2 at exchange + 60/90d | v3 at exchange + 60d (£5 proxy limit) |
| Post-T £3.99 only | v2 at exchange + 60/90d | **nothing** |
| Order exactly at T | v2 | v2 (the `after` timeframe excludes T itself) |
| Order at T−1s | v2 | v2 |
| Order at T+1s | v2 | v3 |
| Post-T over £5, then post-T exchange of £5 or less | v2 restarted from exchange | v3 at first order + 60d (the exchange doesn't exit) |
| Post-T over £5, then genuine repeat | v2 restarted | v3 at repeat + 60d |

### Historical-shifted simulation
Real order history is replayed with a pretend T. The pretend T is 15 Nov 03:00Z. Journeys come from orders on 15 Sep to 28 Dec 2026, which covers 6,504 profiles. A second run starts from T−90d so that day-90 (WB2) journeys are included. A third run uses T = 1 Oct, where more outcomes have already happened. Sends after 28 Dec are simulated with no further orders.

| Case (shift A) | Profiles | Baseline v2 WB1 / WB2 | Cutover v2 WB1 / WB2 | Cutover v3 | Lose all winback |
|---|---|---|---|---|---|
| Pre-T only | 4,129 | 4,129 / 4,129 | 4,129 / 4,129 | 0 | 0 |
| Post-T only (has an order over £5) | 2,276 | 2,276 / 2,276 | 0 / 0 | 2,276 | 0 |
| Pre-T, then post-T over £5 (genuine) | 51 | 58 / 52 | 7 / 1 (sent before the new order) | 51 | 0 |
| Pre-T, then post-T top-up exchange over £5 | 8 | 9 / 8 | 1 / 0 | 8 | 0 |
| Pre-T, then post-T £5 or less only | 35 | 38 / 35 | 3 / 0 | 0 | **32** |
| Post-T £5 or less only | 5 | 5 / 5 | 0 / 0 | 0 | **5** |

The A90 and B runs show the same pattern:
- A90: 0 overlaps, 0 wrongly removed, 32 + 4 lose all winback.
- B: 0 overlaps, 0 wrongly removed, 34 + 11 lose all winback.

Real single-order profiles moved to sit at T−1s, T and T+1s (300 profiles):
- T−1s and T: all 300 get v2 WB1 and WB2.
- T+1s: all 300 get exactly one v3 email (45 Shapewear, 66 Bras, 189 Mixed).
- There is no gap and no overlap at the boundary.

### Consistency of the £5 rule, and what it costs
- v3 uses the over-£5 rule everywhere: in the trigger, the exit filter and the new cutover group. That is consistent.
- v2's cutover group deliberately uses **any value**, so that every v2 journey closes within 90 days of T.
- **Consequence:** a pre-T customer who places an exchange of £5 or less after T leaves v2 and does not enter v3.
  - In shift A, that was 32 of 35 such customers, plus 5 who placed only a small post-T order. That's about **25 a month, only during the 90 days after T**. The rate falls to 0 once every pre-T journey has finished.
  - What they lose is the v2 email that today's v2 would send 60/90 days **after the exchange**. Live v2 has no trigger filter, so exchanges start new journeys.
  - They don't lose an email from their original genuine order. v2's existing message filter ("0 orders since flow start, any value") already skips it once an exchange is placed, in both the baseline and the cutover.
- Before T, small orders placed while a v2 journey was open ran at 65 to 70 a month (Oct and Nov), almost all with no later order over £5. That is the upper bound.
- **Alternative v2 group: "Placed Order with `$value > 5` zero times after T"** (`alt.py`).
  - Results: 0 losses, 0 overlaps, 0 duplicates.
  - Cost: v2 keeps being triggered by post-T small exchanges, about 80 extra v2 emails in shift A. v2 then never drains on its own.
  - Fix for that cost: also add the already-prepared v2 trigger filter `$value > 5`.
- **Decision needed:** choose any value (v2 closes cleanly within 90 days; about 25 a month lose an exchange-timed winback during that period) or over £5 (no losses; v2 needs the extra trigger filter before it can be retired).

## Pass/fail
| Check | Result |
|---|---|
| Account QWzdRr / TheSculpStore confirmed | PASS |
| Saved config backed up; each split condition in its own group (AND) | PASS (split 1: 3 groups, split 2: 4 groups) |
| Evaluator unit tests, including OR within a group | PASS, 29/29 |
| No category-to-category misrouting (Bras ↔ Shapewear) | PASS (0) |
| Branch accuracy, all history (window truth) | 94.34%: FAIL on old data; every error falls back to Mixed |
| Branch accuracy since 1 Nov / since 2 Dec (window truth) | 99.69% / 100%: PASS |
| Camisole orders (#SS132211, #SS147251) go to Mixed | PASS |
| Mutual exclusivity (exactly one email per journey) | PASS (7,669/7,669; 3 structural paths) |
| Trigger filter over £5; exchanges of £5 or less don't enter or exit | PASS |
| Genuine repeat purchases exit | PASS (118/118) |
| Top-up exchanges over £5 | KNOWN LIMIT (50 exit; the email moves to exchange + 60d) |
| Consent and sunset filters | PASS (synthetic only) |
| Cutover: no v2 WB1 and v3 email within 60 days of each other | PASS (0 in all 3 shifts) |
| Cutover: at most 1 day-60 winback email per 60 days | PASS (0 duplicates) |
| Cutover: pre-T customers with no post-T order wrongly removed from v2 | PASS (0) |
| Boundary at T, T±1s | PASS (T goes to v2, T+1s goes to v3; no gap and no overlap) |
| £5 rule applied consistently in both flows | NOT CONSISTENT BY DESIGN: about 25 a month lose winback during the 90-day transition; decision needed |

## Limitations
1. **The static `after` timeframe JSON is unconfirmed.** Its shape (`operator: "after", date: ...`) and its precision (second, or calendar day in the account timezone) haven't been checked in Klaviyo. Save it first in an isolated Draft test flow and read it back. If Klaviyo only works to the day, move T to a day boundary and repeat the T±1s test.
2. **Window approximations.** `in-the-last 61 day` is treated as a rolling window, and day delays (profile timezone) as exact 24-hour days. Smart sending and quiet hours aren't modelled.
3. **Consent and sunset status are unknown for historical profiles.** They're tested only on synthetic profiles.
4. **Product truth.** "Truth" uses each product's current Shopify product type (the `sim.py` mapping). The rule uses the `Collections` recorded on each event when it happened, as Klaviyo does.
5. **Censored data.** Data ends on 28 Dec 2026. Simulated sends after that date assume no further orders.
6. **Exchange classification is approximate.** Top-up exchanges are identified by fixed-amount, non-shared discount codes covering at least 50% of the order.
7. **Missing properties.** The evaluator treats a missing numeric property as satisfying only `not-equals`. Missing properties don't arise in the tested rules.
8. **Status unchanged.** V8dQMa stays in Draft and Rm28YB is unchanged. Activation and both cutover edits need separate approval.
