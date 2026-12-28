# Winback v3 weekly catch-up campaigns: Week 1 draft preparation

Date: 28 Dec 2026 (UTC) · Klaviyo account QWzdRr (TheSculpStore), confirmed before the only write attempt.
Status: **BLOCKED at step 1 (segment creation).** No segments, templates or campaigns were created. Nothing is scheduled or sent. No personal data in this file.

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
