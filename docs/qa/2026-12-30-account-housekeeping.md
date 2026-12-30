# SCULP Klaviyo account housekeeping — naming vs. actual status

- Account: Klaviyo QWzdRr / TheSculpStore (verified with get_account_details, 2026-12-30 00:43 UTC)
- Method: get_flows (all flows, status + archived), get_flows with flow-actions included for every **live** flow (message status, message name, template_id), and get_email_template (name) for every template used by a live flow message.
- Scope (Phase 2): documentation only.
- **Update, Phase 3 (30 Dec, about 01:09 UTC):** Cheryl approved name-only renames. Templates 3–8 in table 1 **have been renamed** (see section 7). Flows 1–2 were **not** renamed, because the API cannot change a flow's name alone. UI steps are in section 7.
- Checked at: 2026-12-30 ~00:55 UTC

## 1. Live, or used by a live message, but labelled DRAFT / "awaiting approval"

These are the items that matter: they are sending to customers today, but their names say they are not.

| # | Object | ID | Current name | Verified status | Proposed name |
|---|---|---|---|---|---|
| 1 | Flow | RATU2M | Review Request v2 — R2B to openers only (DRAFT — awaiting approval) | **live**. Both messages are live: R1 TpjMxg and R2B SLiJUD. | Review Request v2 — R2B to openers only — LIVE |
| 2 | Flow | Rm28YB | Winback v2 — Posture Support + check-in (DRAFT — awaiting approval) | **live**. Both messages are live: WB1 WJhMw4 and WB2 RgnSDd. | Winback v2 — Posture Support + check-in — LIVE (to be replaced by v3) |
| 3 | Template | UiQRnW | Flow DRAFT — Winback v2 — WB1 Posture Support | Used by live message WB1 WJhMw4 in Rm28YB | Winback v2 — WB1 Our bestselling everyday bra (live) |
| 4 | Template | T4NL9G | Flow DRAFT — Winback v2 — WB2 Anything we can help with | Used by live message WB2 RgnSDd in Rm28YB | Winback v2 — WB2 Anything we can help with (live) |
| 5 | Template | RRUJTp | DRAFT — AC2 v5 — Your checkout is saved (awaiting approval) | Used by live message AC2 Y7uh5u in QVLK3y | AC2 v5 — Your checkout is saved (live) |
| 6 | Template | WUFn3g | DRAFT — ATC2 v2 — Still in your bag (awaiting approval) | Used by live message ATC2 UVdmNU in Wbft4a | ATC2 v2 — Still in your bag (live) |
| 7 | Template | RviKh3 | DRAFT — TRK0 Packed and on its way v2 (awaiting approval) | Used by live message TRK0 Rsywxv in XsRdFz | TRK0 v2 — Packed and on its way (live) |
| 8 | Template | WBp8JD | DRAFT — TRK2 v2 — On its way + pairs well (awaiting approval) | Used by live message TRK2 QPxtUS in XsRdFz | TRK2 v2 — On its way + pairs well (live) |

Note on the Klaviyo UI: in Klaviyo, a flow email's template is a copy owned by that message. Renaming a template therefore changes only the label. It does not change any content that is sending.

## 2. Labelled DRAFT but in Manual status (not live, and not sending automatically)

| Object | ID | Current name | Verified status | Proposal |
|---|---|---|---|---|
| Flow | YyJFb4 | Cross-sell v4 — Make it a set of three (DRAFT — awaiting approval) | manual | Keep the name until it is activated. At activation, rename it to "Cross-sell v4 — Make it a set of three — LIVE". |

## 3. The reverse case: a name that implies live or approved, but the item is not live

There is no flow or template whose name says LIVE while it is not live. The only flow named "LIVE" is QVLK3y "Abandoned Checkout v3 — LIVE (AC3 £5 off SCULP5)", and it is live.

Some non-live flows carry no status label at all. This is not wrong, but they are easy to confuse with live flows:

| Object | ID | Current name | Verified status | Proposed name |
|---|---|---|---|---|
| Flow | V4JAHZ | Abandoned Checkout v2 | draft | Abandoned Checkout v2 (DRAFT — superseded by v3) |
| Flow | YrrSuu | Winback | draft | Winback v1 (DRAFT — superseded) |
| Flow | SL2sGn | Cross-sell v2 | manual | Cross-sell v2 (MANUAL — superseded by v4) |
| Flow | VJWpHq | Review Request | manual | Review Request v1 (MANUAL — superseded by v2) |
| Flow | VZcEFt | Sunset / Re-engagement | manual | Sunset / Re-engagement (MANUAL) |

Flows that are already labelled correctly as draft are left as they are:

- SW8a9s
- UJQfVH
- UscutS
- V8dQMa
- VkNmKa
- WjaYUD
- Wm5pHw

## 4. Live flows whose names are already correct

- QVLK3y Abandoned Checkout v3 — LIVE. Its messages AC1 and AC3 have correct names. Its AC2 template is listed in table 1.
- Rv2Rsn Welcome Series. Its templates Ug6muu "WEL1 — Welcome", UwbQBf "WEL2 v3 — Fit rules + code up front" and T2fYjP "WEL3 v4 — Last reminder" are correct.
- U24xVC Browse Abandonment v2. Its templates V2kqJq and RkRpn4 are correct.
- Wbft4a Added to Cart. Its ATC1 template QT7mmb is correct. Its ATC2 template is listed in table 1.
- XsRdFz Order journey. Both its templates are listed in table 1.

## 5. Things found while checking (not naming issues, for Cheryl's attention)

1. **The live Winback v2 (Rm28YB) WB1 features the Posture Support Sports Bra**, judging by its template name and subject. That product has oversold variants: Black / M is at −20 and Black / L at −52. TRK0 has the same exposure, and so does the live WEL2 (UwbQBf), whose "Where most people start" block contains posture-support-sports-bra.
2. **The Welcome Series (all 3 messages) and Winback v2 do not exclude the promotional hold list SJPazY.** AC, AB, ATC, Review v2 and TRK all exclude it. If a customer on hold re-subscribes, or reaches 60 days for winback, they would still be emailed.
3. The TRK0 message-level preview text says "plus three bestselling bras". This is set on the message, not in the template. If the v3 draft is approved, change the preview text too (see the main report).

## 6. New drafts created today (named correctly, not attached to any flow)

| Template | ID | Purpose |
|---|---|---|
| DRAFT — TRK0 v3 (posture bra replaced, awaiting approval) | YuYmt3 | TRK0 replacement |
| DRAFT — WEL2 v5 multi-buy (awaiting approval) | USPAjn | WEL2 redesign |
| DRAFT — WEL3 v5 multi-buy (awaiting approval) | StnEcg | WEL3 redesign |

## 7. Phase 3 renames: applied 30 Dec 2026, about 01:09 UTC (name only)

### Pre-checks

- Account QWzdRr / TheSculpStore verified with get_account_details. It was checked at about 01:03 UTC before the writes and re-checked after them.
- Live status re-confirmed. get_flows with status=live, at about 01:07 UTC, shows each template below still attached to a live message in a live flow.

### Method

- Each template was renamed with update_email_template. The request body contained `name` and nothing else.
- The tool was first tested on my own draft clone UTM6k8. It was renamed, read back (HTML byte-identical), then restored.
- Afterwards, each template's HTML was read back and compared with the before copy.

### Backups

- Folder: `docs/klaviyo-backups/2026-12-30/renames/`
- Before: `<id>_before.json`, containing the name, `updated`, the HTML and its sha256.
- After: `<id>_after.json`.

### Results

| Template | Old name | New name | HTML sha256 (first 16) | Before = after |
|---|---|---|---|---|
| UiQRnW | Flow DRAFT — Winback v2 — WB1 Posture Support | Winback v2 — WB1 Our bestselling everyday bra (live) | 930325250eb281a2 | identical |
| T4NL9G | Flow DRAFT — Winback v2 — WB2 Anything we can help with | Winback v2 — WB2 Anything we can help with (live) | 6d5c39f324d493fe | identical |
| RRUJTp | DRAFT — AC2 v5 — Your checkout is saved (awaiting approval) | AC2 v5 — Your checkout is saved (live) | 2f94f453cfda8973 | identical |
| WUFn3g | DRAFT — ATC2 v2 — Still in your bag (awaiting approval) | ATC2 v2 — Still in your bag (live) | 72e6cb4da728d622 | identical |
| RviKh3 | DRAFT — TRK0 Packed and on its way v2 (awaiting approval) | TRK0 v2 — Packed and on its way (live) | 392b9fe61ec4e255 | identical |
| WBp8JD | DRAFT — TRK2 v2 — On its way + pairs well (awaiting approval) | TRK2 v2 — On its way + pairs well (live) | 6beea5223b349756 | identical |

- No flow, message, subject, preview text, filter or status was touched.

### Flows RATU2M and Rm28YB: not renamed (UI steps for Cheryl)

The API offers no safe name-only route:

- update_flow accepts only `status`;
- update_flow_action sends a full action definition.

Neither was used. UI steps:

1. Klaviyo → Flows → open "Review Request v2 — R2B to openers only (DRAFT — awaiting approval)" (RATU2M).
2. Click the flow name at the top left and type: `Review Request v2 — R2B to openers only — LIVE`.
3. Press Enter or Save. **Do not** change the status drop-down. It must still read Live.
4. Repeat for Rm28YB ("Winback v2 — Posture Support + check-in (DRAFT — awaiting approval)"). New name: `Winback v2 — Posture Support + check-in — LIVE (to be replaced by v3)`.

### Notes

- The UiQRnW name still contains "bestselling", because it mirrors the live content. If the WB1 swap to UTM6k8 is approved, consider renaming it at that time.
- The live WB1 message itself (WJhMw4) is still named "WB1 — Our bestselling everyday bra", with the preview text "Our bestselling everyday bra, plus buy 2, get 1 free". Change both in the UI if the swap is approved.
