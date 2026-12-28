# Winback v3 weekly catch-up campaigns: Week 1 draft preparation

Date: 28 Dec 2026 (UTC) · Klaviyo account QWzdRr (TheSculpStore), confirmed before the only write attempt.
Status (first attempt, superseded by section 0): **BLOCKED at step 1 (segment creation).** No segments, templates or campaigns were created. Nothing is scheduled or sent. No personal data in this file.

> **Superseded status (kept below as history):** the "BLOCKED" status in sections 1–9 below is from the first attempt. The current state is in section 0.

## 0. Second pass, 28 Dec 2026: current state (supersedes sections 1, 4, 6 and 9 where they conflict)

Status: **3 W1 segments + 3 DRAFT campaigns created and QA'd. Nothing is scheduled or sent.** Every write was preceded by `get_account_details` = QWzdRr / TheSculpStore. Winback v2 and v3 flows, the original Winback templates (SzBUvU, XeE22Y, SAdayg, flow copies SGLUE4/TSbKxU/TfaGVh, backups UkRMQD/R7HyhX/WN6u6P) and the December calendar artifact were not touched.

### 0.1 Objects created

| Object | ID | Notes |
|---|---|---|
| Segment "WB3 catch-up W1 — Base (orders 29 Oct–5 Nov)" | UjJM8F | 237 profiles (28 Dec 06:45 UTC) |
| Segment "WB3 catch-up W1 — Bras (orders 29 Oct–5 Nov)" | U8tghn | 62 |
| Segment "WB3 catch-up W1 — Shapewear (orders 29 Oct–5 Nov)" | TTaKhy | 134 |
| Template clone "WB3 catch-up — Bras" (from SGLUE4) | T9vsb2 | campaign copy XeJfgb |
| Template clone "WB3 catch-up — Shapewear" (from TSbKxU) | Ys9Qm5 | campaign copy WUddSB |
| Template clone "WB3 catch-up — Mixed" (from TfaGVh) | SgACwd | campaign copy XmXKNs |
| Campaign "Winback v3 catch-up – W1 – Bras" | 01MAXPQNY08SV6DQH79SVBE45E | msg 01MAXPQP1YX1SHBCKCTBK9AN0S, incl. U8tghn; excl. UcpjR4, SJPazY |
| Campaign "Winback v3 catch-up – W1 – Shapewear" | 01MAXPQXDXZ9QQHB56VH0ZDNZA | msg 01MAXPQXGK3DDXN9JNZ908HKVD, incl. TTaKhy; excl. U8tghn, UcpjR4, SJPazY |
| Campaign "Winback v3 catch-up – W1 – Mixed" | 01MAXPR5BQ9Z16W4X7NHRCA5FF | msg 01MAXPR5FX8M3B2ZBG28DW0SZP, incl. UjJM8F; excl. U8tghn, TTaKhy, UcpjR4, SJPazY |
| Temporary test segment Vzi8my | deleted after QA | used only for the equivalence/diagnostic counts below |

All three campaigns were re-read: status **draft**, stored static send time 2027-01-04T10:00:00Z (= 10:00 Europe/London; campaign timezone Europe/London), Smart Sending on (`throttle-for-campaigns-and-flows`, same as the regular campaigns), from/reply-to TheSculpStore &lt;info@thesculpstore.com&gt;, Klaviyo auto-UTM **off** (links carry hard-coded UTMs, `utm_campaign=winback_v3_catchup`). Subjects/previews exactly as approved.

### 0.2 Segment definitions (as saved)
Each segment = the section 3 definition with two changes:
1. **Sunset group** replaced by one OR group: `Sunset Suppressed` equals false OR not set (UcpjR4 cannot be referenced inside a segment). UcpjR4 is still excluded at campaign level.
2. **AfterSell hold list SJPazY** is accepted inside segments (group "not in SJPazY") and is also excluded at campaign level.
3. **Qualifying order condition (new finding, see 0.4):** "Placed Order in [29 Oct 02:55:53, 5 Nov 02:55:53) UTC" now uses `measurement: sum` (of order value) `> 5` instead of `count ≥ 1 where $value > 5`.

### 0.3 Sunset equivalence (counts only)
Compared actual membership of the replacement rule against UcpjR4, both directions, on the temporary segment:
- Replacement rule ("false OR not set"): 7,038 profiles. UcpjR4: 1,995 (all 1,995 IDs paged and de-duplicated).
- Intersection 0 and union 9,033 = all profiles (7,038 + 1,995).
- Result: in both 0 · only UcpjR4 1,995 · only replacement 7,038 · in neither 0. **The replacement is the exact complement of UcpjR4**, so it yields the same eligible audience as "not in UcpjR4".

### 0.4 Finding: `$value` event filter matches nothing in segment conditions
Tested on the temporary segment, same window (29 Oct–5 Nov), Placed Order (XteH8d):

| Condition | Profiles |
|---|---|
| count ≥ 1 (no event filter) | 453 |
| count ≥ 1 where `Item Count` > 0 | 453 (numeric event filters work) |
| count ≥ 1 where `$value` > 5 | **0** |
| count ≥ 1 where `$value` > 0 | **0** |
| count ≥ 1 where `value` > 5 | 0 |
| **sum (order value) > 5** | **432** (the other 21 have a window order-value total ≤ £5) |

So a `$value` filter inside a **segment** `profile-metric` condition silently matches no events. This is why the W1 segments first showed 0. Fixed for W1 by using `sum > 5`. Approximation: a customer with only several ≤ £5 orders summing over £5 in the week would qualify; exchanges are £0, so this is unlikely in practice.

**Implication outside this task (not changed, needs review):** the same `metric_filters: [{"property":"$value",…}]` pattern is used in live/draft **flow profile filters** (e.g. Cross Sell XS1 additional filter "no order ≤ £5 in last 45 days", Total Discounts/value exchange rule, and the Winback v3 profile filter "no order > £5 since flow start"). Whether flow filters evaluate `$value` differently from segments has **not** been tested. If they behave like segments, "count = 0 where $value ≤ 5" is always true, i.e. the exchange exclusion would never exclude anyone, and the Winback v3 "> £5 since start" exit would never fire. Do not describe the exchange protection as verified until this is tested against historical profiles in the flow context.

### 0.5 Branch counts vs estimate (≈231: 69/129/33)
| Branch | Segment | Effective audience after campaign exclusions |
|---|---|---|
| Bras | U8tghn 62 | 62 |
| Shapewear | TTaKhy 134 | 134 (overlap with Bras = 0, checked by ID) |
| Mixed | UjJM8F 237 | 41 (= 237 − 62 − 134) |
| **Total** | | **237** (estimate 231) |
Bras/Shapewear/Mixed are mutually exclusive by construction (campaign exclusions) and the ID check found no Bras/Shapewear overlap. Final numbers will move: sunset, AfterSell, 1-day recent-email and repeat-order conditions are dynamic. Re-check counts on send day.

### 0.6 Pricing decision
- Shopify sells in several markets and currencies (GBP, EUR, AUD, NZD). Country does not reliably determine currency (presentment currency is set per order).
- The automatic discounts (multi-buy 10/15/20/25% and "Buy 2, get 1 free" on selected bras) were found to have no market restriction. `draftOrderCalculate` confirmed: GB 3 bras £69.90, GB 2 bodysuits £62.92, GB bra+bodysuit £62.92; IE 3 bras €91.90 (BXGY applied), IE bra+bodysuit €82.72 (10% applied); AU 3 bras A$142 (BXGY applied). (An NZ check could not be run: the Shopify connector needed re-authentication mid-session.)
- Campaigns have no order event, so the flow's `{% if event.extra.shipping_address.country_code == 'GB' and event.extra.presentment_currency == 'GBP' %}` price blocks could never be shown reliably. **Decision: no-price version for everyone.** All price blocks (individual prices and "3 for £69.90" / "2 for £62.92" boxes) were removed from the three clones. Offer copy without prices ("Buy 2, Get 1 Free" on selected bras; multi-buy 10/15/20/25%) is kept because it applies in every market.
- To re-confirm on send day: both automatic discounts still active (end dates were not re-checked in this pass).

### 0.7 Template QA (clones T9vsb2 / Ys9Qm5 / SgACwd and campaign copies)
| Check | Result |
|---|---|
| `utm_campaign=winback_v3_catchup` | Bras 11, Shapewear 5, Mixed 9 (same counts as originals); 0 old `winback_v3` values left |
| Conditional/event tags | 0 left; no prices (£) in any clone |
| Render (`render_email_template`, campaign copies) | OK; unsubscribe, manage-preferences and web-view tags present |
| Links + images (23 unique URLs, curl, 2 s apart) | 23 × HTTP 200 |
| Product names | Posture Support, Max Control, Seamless Underwire, Strapless Shapewear Bodysuit, Butt Lift Gym Leggings: product pages return 200. Product status in Shopify not re-checked in this pass (connector needs sign-in). |
| Delivery promises / "new" | none |
| Mobile 375 px (Playwright, DPR 1) | no horizontal overflow (scrollWidth 375), 0 broken images. PNGs: `qa-2026-12-28/catchup_W1_bras_375.png`, `…_shapewear_375.png`, `…_mixed_375.png` |
| Visual note for Cheryl | Bras email "Max Control" card uses the image file `sculpstore-max-control-high-impact-sports-bra.png`, which in the 375 px render looks like a nude underwired-style bra rather than a sports bra. Please confirm it is the right product shot. |
| Gmail tests to Cheryl's approved test inbox (context first_name "Cheryl") | Bras XeJfgb job 8294a22dd6974d1d86d58d54b58d57a7 · Shapewear WUddSB job f9b848c9974045b395fea1c6f784b97a · Mixed XmXKNs job 32db0d77ad9143d59b5d3702081e3067 (queued). Inbox rendering to be checked by Cheryl. |

### 0.8 January calendar
A January plan already exists (artifact "SCULP January emails", 12 emails, pending approval), so no new calendar file was written and the existing artifacts were not edited. Klaviyo has no January campaigns other than these three drafts. Conflicts with the 7 catch-up Mondays (4 Jan–15 Feb, 10:00):
- **18 Jan (Mon, Blue Monday 10:00) = same day as catch-up W3. Direct conflict.**
- Adjacent days (< 1 day gap): 3 Jan (Sun 18:00) and 5 Jan (Tue 10:00) around W1 on 4 Jan; 12 Jan (Tue) after W2 on 11 Jan; 26 Jan (Tue) after W4 on 25 Jan.
Rule proposed: no other campaign on a catch-up day; ≥ 1 clear day between a catch-up and any regular campaign to the same customers (or exclude the catch-up recipients from the adjacent regular campaign).

### 0.9 Decisions needed
1. Move Blue Monday (18 Jan) or catch-up W3; handle the 3/5/12/26 Jan adjacency (move, or exclude catch-up recipients from those sends).
2. Accept `sum > 5` as the "qualifying order over £5" rule for catch-up segments.
3. Approve testing (read-only) whether the `$value` filters in live Cross Sell and draft Winback v3 flow filters work; they may be silently ineffective.
4. Confirm the Max Control image.
5. Approval to schedule W1 (not done). Before scheduling: refresh counts, confirm discounts active, check SJPazY membership is current, check no other campaign is within a day.


## 1. Outcome

| Step | Result |
|---|---|
| Account check (`get_account_details`) | QWzdRr / TheSculpStore / Europe/London: OK |
| Reference IDs checked (read-only) | St6kbd = "Received Email" (Klaviyo internal): OK. SJPazY = list "TEMP — AfterSell unshipped upsell hold…": OK. UcpjR4 = segment "Sunset — Campaign Exclusion." (definition: profile property `Sunset Suppressed` equals true): OK |
| Create "WB3 catch-up W1 — Base (orders 29 Oct–5 Nov)" | **FAILED, 400 invalid:** `Group UcpjR4 does not exist for company QWzdRr` (pointer `condition_groups/3/conditions/0/group_ids/0`). Nothing was created. Per the operating rule, there was no retry and every later write was stopped. |
| Bras and Shapewear segments | Not attempted (blocked) |
| Template clones + UTM change | Not attempted (blocked). The source templates were read and analysed (see section 6). |
| 3 draft campaigns | Not attempted (blocked) |
| Calendar check | Done (read-only, section 7) |

### Cause and proposed fix (needs approval to retry)
The segments API does not accept the sunset **segment** UcpjR4 as a `profile-group-membership` target inside a segment definition (the list SJPazY in the next group was not reached, so it is not yet known whether lists work there). Proposed replacement for condition group 4, using the same logic as UcpjR4's own definition (one group, two OR conditions):

```json
{"conditions":[
 {"type":"profile-property","property":"properties['Sunset Suppressed']","filter":{"type":"boolean","operator":"equals","value":false}},
 {"type":"profile-property","property":"properties['Sunset Suppressed']","filter":{"type":"existence","operator":"not-set"}}
]}
```
Meaning: "Sunset Suppressed is false OR not set", which is the same as "not in UcpjR4". UcpjR4 is also still excluded at **campaign** level, which the campaign audience API accepts. If the list SJPazY is rejected in the same way, the fallback is to drop it from the segment and rely only on the campaign-level SJPazY exclusion, which was approved anyway.

## 2. Week boundaries (static, half-open [S, E), UTC)

These are Placed Order (XteH8d) windows. Every week starts where the one before it ends, so there are no gaps or overlaps. They cover 2026-10-29T02:55:53Z → 2026-12-16T04:08:00Z (48 d 1 h 12 m 07 s in total). Each week's product-split window (Ordered Product VENPBJ) is [S − 1 day, E).

| Week | Start S (incl.) | End E (excl.) | Length | Product window start | Planned send (Mon) | Est. raw | Est. sendable (Bras/Shapewear/Mixed) |
|---|---|---|---|---|---|---|---|
| W1 | 2026-10-29T02:55:53Z | 2026-11-05T02:55:53Z | 7 d | 2026-10-28T02:55:53Z | 4 Jan 2027 | 343 | 231 (69/129/33) |
| W2 | 2026-11-05T02:55:53Z | 2026-11-12T02:55:53Z | 7 d | 2026-11-04T02:55:53Z | 11 Jan | 379 | 255 (61/151/43) |
| W3 | 2026-11-12T02:55:53Z | 2026-11-19T02:55:53Z | 7 d | 2026-11-11T02:55:53Z | 18 Jan | 429 | 289 (71/172/45) |
| W4 | 2026-11-19T02:55:53Z | 2026-11-26T02:55:53Z | 7 d | 2026-11-18T02:55:53Z | 25 Jan | 406 | 273 (45/188/40) |
| W5 | 2026-11-26T02:55:53Z | 2026-12-03T02:55:53Z | 7 d | 2026-11-25T02:55:53Z | 1 Feb | 468 | 315 (42/207/65) |
| W6 | 2026-12-03T02:55:53Z | 2026-12-10T02:55:53Z | 7 d | 2026-12-02T02:55:53Z | 8 Feb | 423 | 285 (63/172/50) |
| W7 | 2026-12-10T02:55:53Z | 2026-12-16T04:08:00Z | 6 d 1 h 12 m 07 s | 2026-12-09T02:55:53Z | 15 Feb | 328 | 221 (30/123/68) |
| Total | | | | | | 2,776 | ≈1,869 |

Estimates come from the cohort model (scratch `day28b/a5.py`, which is a4.py with the 02:55:53 boundaries). "Raw" counts customers whose latest genuine order over £5 falls in the week and who have no later order. "Sendable" applies (1 − 13% sunset) × 77.4% subscribed.

Note: Klaviyo's `between-static` end may be inclusive. Any order at exactly E (to the second) could be counted in two weeks. That risk is negligible, but the all-time "already received a catch-up email" condition removes any duplicate send anyway.

Note: the scratch design file `catchup_segments_W1.json` used E = 2026-11-05T00:00:00Z and had no SJPazY condition. Both are corrected in the definitions below (E = 02:55:53Z, SJPazY added as its own group).

## 3. Segment definitions as prepared (not saved: creation failed)

Condition groups are combined with AND, and each group has one condition.

**Base (Mixed audience):**
1. Placed Order (XteH8d) count ≥ 1, between-static [S, E), where `$value` > 5
2. Placed Order count = 0 after E (removes repeat purchasers and exchanges)
3. Email marketing consent = subscribed (this also removes suppressed and unsubscribed profiles)
4. Not in UcpjR4 (sunset) ← **rejected by the API; see the fix in section 1**
5. Not in list SJPazY (TEMP AfterSell hold)
6. Received Email (St6kbd) = 0 all time where Campaign Name contains "Winback v3 catch-up"
7. Received Email = 0 in the last 1 day (worked out at send time)

**Bras** = Base + (Ordered Product VENPBJ over [S−1d, E)):
8. ≥1 where ProductID ≠ 11060052361555 (not the laundry/gift item)
9. =0 where Collections not-contains-any [Bras, Full Bust Bras (D+), Curve Bras] AND ProductID ≠ 10838515450195, 11141472977235, 10873418580307, 10873685606739, 10873864520019, 11060052361555 (no non-bra items)
10. =0 where ProductID = 10763254235475 (camisole)

**Shapewear** = Base + (VENPBJ over [S−1d, E)):
8. ≥1 where ProductID ≠ 11060052361555
9. =0 where Collections not-contains-any [Shapewear Bodysuits, Bodysuits, Plus Size Bodysuits, Shorts, Underwear, Thongs, Waist Trainer, Jumpsuits] AND ProductID ≠ 10340154409299, 10725147181395, 10893848183123, 10877688512851, 11038282547539, 11141532942675, 11141542838611, 11060052361555
10. =0 where ProductID = 10815623397715
11. =0 where ProductID = 10861122027859

**Exclusivity:** this is enforced at campaign level. The Shapewear campaign excludes the Bras segment. The Mixed campaign excludes both the Bras and Shapewear segments.
Limitation: the product window covers the whole week plus one day before it. A customer with one bra-only order and one non-bra order in the same week goes to Mixed. That is the correct fallback.

Full JSON as prepared for the API (W1):
```json
{
 "WB3CU_W1_BASE_mixed": {
  "condition_groups": [
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "XteH8d",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "greater-than-or-equal",
       "value": 1
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "between-static",
       "start": "2026-10-29T02:55:53+00:00",
       "end": "2026-11-05T02:55:53+00:00"
      },
      "metric_filters": [
       {
        "property": "$value",
        "filter": {
         "type": "numeric",
         "operator": "greater-than",
         "value": 5
        }
       }
      ]
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "XteH8d",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "equals",
       "value": 0
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "after",
       "date": "2026-11-05T02:55:53+00:00"
      }
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-marketing-consent",
      "consent": {
       "channel": "email",
       "can_receive_marketing": true,
       "consent_status": {
        "subscription": "subscribed",
        "filters": null
       }
      }
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-group-membership",
      "is_member": false,
      "group_ids": [
       "UcpjR4"
      ]
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-group-membership",
      "is_member": false,
      "group_ids": [
       "SJPazY"
      ]
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "St6kbd",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "equals",
       "value": 0
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "alltime"
      },
      "metric_filters": [
       {
        "property": "Campaign Name",
        "filter": {
         "type": "string",
         "operator": "contains",
         "value": "Winback v3 catch-up"
        }
       }
      ]
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "St6kbd",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "equals",
       "value": 0
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "in-the-last",
       "unit": "day",
       "quantity": 1
      }
     }
    ]
   }
  ]
 },
 "WB3CU_W1_B_bras": {
  "condition_groups": [
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "XteH8d",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "greater-than-or-equal",
       "value": 1
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "between-static",
       "start": "2026-10-29T02:55:53+00:00",
       "end": "2026-11-05T02:55:53+00:00"
      },
      "metric_filters": [
       {
        "property": "$value",
        "filter": {
         "type": "numeric",
         "operator": "greater-than",
         "value": 5
        }
       }
      ]
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "XteH8d",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "equals",
       "value": 0
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "after",
       "date": "2026-11-05T02:55:53+00:00"
      }
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-marketing-consent",
      "consent": {
       "channel": "email",
       "can_receive_marketing": true,
       "consent_status": {
        "subscription": "subscribed",
        "filters": null
       }
      }
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-group-membership",
      "is_member": false,
      "group_ids": [
       "UcpjR4"
      ]
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-group-membership",
      "is_member": false,
      "group_ids": [
       "SJPazY"
      ]
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "St6kbd",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "equals",
       "value": 0
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "alltime"
      },
      "metric_filters": [
       {
        "property": "Campaign Name",
        "filter": {
         "type": "string",
         "operator": "contains",
         "value": "Winback v3 catch-up"
        }
       }
      ]
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "St6kbd",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "equals",
       "value": 0
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "in-the-last",
       "unit": "day",
       "quantity": 1
      }
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "VENPBJ",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "greater-than-or-equal",
       "value": 1
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "between-static",
       "start": "2026-10-28T02:55:53+00:00",
       "end": "2026-11-05T02:55:53+00:00"
      },
      "metric_filters": [
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "not-equals",
         "value": 11060052361555
        }
       }
      ]
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "VENPBJ",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "equals",
       "value": 0
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "between-static",
       "start": "2026-10-28T02:55:53+00:00",
       "end": "2026-11-05T02:55:53+00:00"
      },
      "metric_filters": [
       {
        "property": "Collections",
        "filter": {
         "type": "list",
         "operator": "not-contains-any",
         "value": [
          "Bras",
          "Full Bust Bras (D+)",
          "Curve Bras"
         ]
        }
       },
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "not-equals",
         "value": 10838515450195
        }
       },
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "not-equals",
         "value": 11141472977235
        }
       },
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "not-equals",
         "value": 10873418580307
        }
       },
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "not-equals",
         "value": 10873685606739
        }
       },
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "not-equals",
         "value": 10873864520019
        }
       },
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "not-equals",
         "value": 11060052361555
        }
       }
      ]
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "VENPBJ",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "equals",
       "value": 0
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "between-static",
       "start": "2026-10-28T02:55:53+00:00",
       "end": "2026-11-05T02:55:53+00:00"
      },
      "metric_filters": [
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "equals",
         "value": 10763254235475
        }
       }
      ]
     }
    ]
   }
  ]
 },
 "WB3CU_W1_A_shapewear": {
  "condition_groups": [
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "XteH8d",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "greater-than-or-equal",
       "value": 1
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "between-static",
       "start": "2026-10-29T02:55:53+00:00",
       "end": "2026-11-05T02:55:53+00:00"
      },
      "metric_filters": [
       {
        "property": "$value",
        "filter": {
         "type": "numeric",
         "operator": "greater-than",
         "value": 5
        }
       }
      ]
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "XteH8d",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "equals",
       "value": 0
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "after",
       "date": "2026-11-05T02:55:53+00:00"
      }
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-marketing-consent",
      "consent": {
       "channel": "email",
       "can_receive_marketing": true,
       "consent_status": {
        "subscription": "subscribed",
        "filters": null
       }
      }
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-group-membership",
      "is_member": false,
      "group_ids": [
       "UcpjR4"
      ]
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-group-membership",
      "is_member": false,
      "group_ids": [
       "SJPazY"
      ]
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "St6kbd",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "equals",
       "value": 0
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "alltime"
      },
      "metric_filters": [
       {
        "property": "Campaign Name",
        "filter": {
         "type": "string",
         "operator": "contains",
         "value": "Winback v3 catch-up"
        }
       }
      ]
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "St6kbd",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "equals",
       "value": 0
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "in-the-last",
       "unit": "day",
       "quantity": 1
      }
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "VENPBJ",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "greater-than-or-equal",
       "value": 1
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "between-static",
       "start": "2026-10-28T02:55:53+00:00",
       "end": "2026-11-05T02:55:53+00:00"
      },
      "metric_filters": [
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "not-equals",
         "value": 11060052361555
        }
       }
      ]
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "VENPBJ",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "equals",
       "value": 0
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "between-static",
       "start": "2026-10-28T02:55:53+00:00",
       "end": "2026-11-05T02:55:53+00:00"
      },
      "metric_filters": [
       {
        "property": "Collections",
        "filter": {
         "type": "list",
         "operator": "not-contains-any",
         "value": [
          "Shapewear Bodysuits",
          "Bodysuits",
          "Plus Size Bodysuits",
          "Shorts",
          "Underwear",
          "Thongs",
          "Waist Trainer",
          "Jumpsuits"
         ]
        }
       },
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "not-equals",
         "value": 10340154409299
        }
       },
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "not-equals",
         "value": 10725147181395
        }
       },
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "not-equals",
         "value": 10893848183123
        }
       },
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "not-equals",
         "value": 10877688512851
        }
       },
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "not-equals",
         "value": 11038282547539
        }
       },
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "not-equals",
         "value": 11141532942675
        }
       },
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "not-equals",
         "value": 11141542838611
        }
       },
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "not-equals",
         "value": 11060052361555
        }
       }
      ]
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "VENPBJ",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "equals",
       "value": 0
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "between-static",
       "start": "2026-10-28T02:55:53+00:00",
       "end": "2026-11-05T02:55:53+00:00"
      },
      "metric_filters": [
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "equals",
         "value": 10815623397715
        }
       }
      ]
     }
    ]
   },
   {
    "conditions": [
     {
      "type": "profile-metric",
      "metric_id": "VENPBJ",
      "measurement": "count",
      "measurement_filter": {
       "type": "numeric",
       "operator": "equals",
       "value": 0
      },
      "timeframe_filter": {
       "type": "date",
       "operator": "between-static",
       "start": "2026-10-28T02:55:53+00:00",
       "end": "2026-11-05T02:55:53+00:00"
      },
      "metric_filters": [
       {
        "property": "ProductID",
        "filter": {
         "type": "numeric",
         "operator": "equals",
         "value": 10861122027859
        }
       }
      ]
     }
    ]
   }
  ]
 }
}```

## 4. Planned object names (none created yet)
- Segments: "WB3 catch-up W1 — Base (orders 29 Oct–5 Nov)", "… — Bras (…)", "… — Shapewear (…)". IDs: none.
- Templates (clones of v3 flow templates): SGLUE4 → "WB3 catch-up — Bras", TSbKxU → "WB3 catch-up — Shapewear", TfaGVh → "WB3 catch-up — Mixed". IDs: none.
- Campaigns (DRAFT): "Winback v3 catch-up – W1 – Bras / Shapewear / Mixed". Draft send time static 2027-01-04 10:00 Europe/London, Smart Sending on, exclude SJPazY + UcpjR4, from/reply-to TheSculpStore <info@thesculpstore.com>.
  - Bras: "One on. One in the wash. One spare." / "Buy 2 selected bras, get the third free."
  - Shapewear: "Wear what you want." / "The dress. The fitted top. The neckline you love."
  - Mixed: "Complete what you started." / "Add the pieces that go with your SCULP favourites."
  IDs: none.

## 5. QA evidence (read-only)
- Account details: id QWzdRr, organisation TheSculpStore, timezone Europe/London.
- St6kbd: metric "Received Email", integration Klaviyo (internal).
- UcpjR4: "Sunset — Campaign Exclusion.", definition `properties['Sunset Suppressed'] equals true`.
- SJPazY: list "TEMP — AfterSell unshipped upsell hold (exclude from promos; remove when resolved)".
- No segment created after 20 Dec existed beforehand (no name clash). No segment was left half-created by the failed call.
- The week table was checked by script: 7 windows, consecutive, end-to-end from 29 Oct 02:55:53Z to 16 Dec 04:08:00Z.

## 6. Template check: blocker for campaign use
All three v3 templates hide prices and offer boxes inside `{% if event.extra.shipping_address.country_code == 'GB' and event.extra.presentment_currency == 'GBP' %}`. A campaign has no `event`, so Klaviyo treats the condition as false and these blocks **disappear for every recipient**:

| Template | Count of `utm_campaign=winback_v3` (to change to `winback_v3_catchup`) | Conditional blocks hidden in a campaign |
|---|---|---|
| SGLUE4 Bras | 11 | 3 product prices (£34.95, £34.95, £29.95) + the "3 for £69.90" offer box |
| TSbKxU Shapewear | 5 | the "2 for £62.92 / £31.46 each" offer box |
| TfaGVh Mixed | 9 | 2 product prices (£34.95 ×2) + the "2 for £62.92" offer box |

The offer headline copy (buy 2 get 1 free, buy 2 save 10%) is outside the conditionals and still shows, so the email still works but without prices.
**Proposed minimal change (NOT applied, needs Cheryl's approval):** in the catch-up clones only, replace the event condition with a profile-location condition, e.g. `{% if person|lookup:'$country' == 'United Kingdom' %}`. First check which country values profiles actually hold ("United Kingdom" vs "GB"). An alternative is to remove the conditional and show GBP prices to everyone, which is only acceptable if the audience is UK-only.
(Assessment made from the template source. The tool documents that variables missing from the context render as false. render_email_template was not run because the clones do not exist yet.)

## 7. Calendar coordination (read-only)
- Klaviyo campaigns updated since 1 Dec: nothing is scheduled or drafted on or near 4 Jan 2027. The only drafts are 29 Dec 10:00 "New year, new fit — Shapewear" and 30 Dec 10:00 "New year, new routine — Activewear". Both are still `draft` (unscheduled), as required.
- Plan artifact F45jAiPQuk1cb1KUYWKuMk is titled "SCULP December Emails" and covers 1–31 Dec only. It has **no January entries**, so nothing is planned for 3–5 Jan. Read only, not edited.
- **Recommended slot: Mon 4 Jan 2027, 10:00 Europe/London**. That is 5 days after the 30 Dec send, which fits the 10:00 house time and the 2–3 sends per week rhythm. W1 customers reach day 60 between 28 Dec and 4 Jan, so the send is 0–7 days late. If a January campaign is later placed on 4 or 5 Jan, move the catch-up to keep at least 1 day between them. The 1-day recent-email condition and Smart Sending would otherwise remove the overlap.

## 8. Pre-send procedure ("refresh eligibility before every send")
For each weekly send (W1–W7), in this order:
1. Confirm the account is QWzdRr / TheSculpStore.
2. **Segment re-count:** read profile_count for Base, Bras and Shapewear. Compare with the table in section 2 (W1 ≈231: 69/129/33). Investigate if any count differs by more than about ±25%.
3. **Repeat-purchase check:** confirm the "Placed Order = 0 after E" group is in place. On the day of sending, sample-check that no one who ordered after E is in the segment.
4. **Recent-email check:** the 1-day Received Email condition is worked out live. Confirm Smart Sending is ON on all three messages. Check no other campaign or flow blast is planned in the 24 h before.
5. **Exclusivity check:** Shapewear campaign excludes the Bras segment. Mixed excludes Bras and Shapewear. All three exclude SJPazY and UcpjR4. Prior catch-up recipients are excluded through condition 6 (the campaign name must contain "Winback v3 catch-up").
6. **AfterSell hold:** confirm list SJPazY is current. Remove a customer only after their fulfilment is resolved.
7. **Calendar check:** read the campaigns for the send day ±1 day and the current plan.
8. **Template check:** prices are visible (after the location fix), UTM is `winback_v3_catchup`, links work, and the unsubscribe and manage-preferences links are present.
9. **Test send** only to the approved internal test address, never to customers.
10. **Approval:** Cheryl approves in writing. Only then may anyone schedule. The agent never schedules or sends.

## 9. Open blockers / decisions for Cheryl
1. **Approve a retry of segment creation with the sunset condition swapped** for the property-based OR group in section 1, keeping the UcpjR4 exclusion at campaign level. Also approve the fallback for SJPazY in case lists are rejected in the same way.
2. **Approve the template change** for the catch-up clones: switch the price conditionals from `event.extra…` to a profile country condition (or show prices to everyone). Until then, prices and the "3 for £69.90" / "2 for £62.92" boxes are hidden in campaigns.
3. Confirm the send slot Mon 4 Jan 10:00. The January plan does not exist yet, so a conflict check against it is not possible.
4. WEL3 stays on hold, Winback v3 stays in Draft, and the 29 and 30 Dec campaigns stay unscheduled. None of these were touched.
