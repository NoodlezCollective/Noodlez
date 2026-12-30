# SCULP — Phase 2/3 applied changes (2026-12-30)

Account: Klaviyo QWzdRr / TheSculpStore (checked before every write). Shopify: TheSculpStore, read-only queries only.
Backups: `docs/klaviyo-backups/2026-12-30/phase2/`. No flow status, consent, suppression, schedule or send was changed. No campaign was scheduled. No-one was removed from any list.

## 1. Order Issue Hold list (S9ZS6C)

Count: **15 → 23** (read-back confirmed).

The 8 partial-refund orders were checked again in Shopify (read-only). None is cancelled. Every refund is money-only: the refund has no refund line items. That means Shopify cannot show whether the refund covered the open line. Because of this, the earlier "RESOLVED, pending CS confirmation" classification has been withdrawn. All 8 customers were added to the hold list.

Tracker category: `PARTIAL_REFUND_OPEN_LINE`, "partial refund — open line, awaiting customer-service confirmation".

| Order | Financial | Fulfilment | Note |
|---|---|---|---|
| #SS139731 | PARTIALLY_REFUNDED | PARTIALLY_FULFILLED | open line ≥1 |
| #SS141521 | PARTIALLY_REFUNDED | PARTIALLY_FULFILLED | open line ≥1 |
| #SS142231 | PARTIALLY_REFUNDED | PARTIALLY_FULFILLED | open line ≥1 |
| #SS144681 | PARTIALLY_REFUNDED | UNFULFILLED | nothing fulfilled yet |
| #SS144841 | PARTIALLY_REFUNDED | UNFULFILLED | nothing fulfilled yet |
| #SS153171 | PARTIALLY_REFUNDED | PARTIALLY_FULFILLED | open line ≥1 |
| #SS157391 | PARTIALLY_REFUNDED | PARTIALLY_FULFILLED | open line ≥1 |
| #SS158501 | PARTIALLY_REFUNDED | PARTIALLY_FULFILLED | open line ≥1 |

Removal from the list needs both of these: customer service confirms the issue is resolved, and Cheryl approves. A partial refund alone does not count.

Tracker status after the change: 23 OPEN and 8 SUPERSEDED (the old RESOLVED rows). The tracker is kept outside the repository because it contains profile IDs.

## 2. Flow protections (update_flow_action, 20 email actions)

For every action:
- The live definition was read again and compared with the protection `_before.json`. No drift was found.
- The full definition was backed up.
- Only the exclusion groups listed were added.
- A separate read-back confirmed that the filters are present and that status, template, message id, name and subject are unchanged.

| Flow | Action | Email | Status (unchanged) | Groups added |
|---|---|---|---|---|
| QVLK3y | 124529836 | AC1 | live | X79vh2, S9ZS6C |
| QVLK3y | 124529838 | AC2 | live | X79vh2, S9ZS6C |
| QVLK3y | 124529840 | AC3 | live | X79vh2, S9ZS6C (name redacted in backups) |
| U24xVC | 116526557 | AB1 | live | X79vh2, S9ZS6C |
| U24xVC | 116526559 | AB2 | live | X79vh2, S9ZS6C |
| Wbft4a | 116525689 | ATC1 | live | X79vh2, S9ZS6C |
| Wbft4a | 116525692 | ATC2 | live | X79vh2, S9ZS6C |
| Rv2Rsn | 116525657 | WEL1 | live | SJPazY, X79vh2, S9ZS6C (no filters before) |
| Rv2Rsn | 116525659 | WEL2 | live | SJPazY, X79vh2, S9ZS6C |
| Rv2Rsn | 116525661 | WEL3 | live | SJPazY, X79vh2, S9ZS6C |
| Rm28YB | 129040607 | WB1 | live | SJPazY, X79vh2, S9ZS6C |
| Rm28YB | 129040613 | WB2 | live | SJPazY, X79vh2, S9ZS6C |
| RATU2M | 129040600 | R1 | live | S9ZS6C |
| RATU2M | 129040603 | R2B | live | S9ZS6C |
| YyJFb4 | 129040594 | XS1 | manual | S9ZS6C |
| SL2sGn | 116526562 | PP2 | manual | S9ZS6C |
| SL2sGn | 124162586 | PP2 test branch | draft | SJPazY, S9ZS6C (no filters before) |
| V8dQMa | 130265043 | WB3-B | draft | X79vh2, S9ZS6C |
| V8dQMa | 130265045 | WB3-A | draft | X79vh2, S9ZS6C |
| V8dQMa | 130265046 | WB3-C | draft | X79vh2, S9ZS6C |

Not touched: TRK0/TRK2 (XsRdFz), Sunset (VZcEFt), VJWpHq, transactional and order-confirmation messages, and the do-not-activate drafts.

## 3. Draft campaign audiences — YunCMD (ordered in last 14 days) added to exclusions

| Campaign | Excluded before | Excluded after |
|---|---|---|
| W1 Bras 01MAXPQNY08SV6DQH79SVBE45E | S9ZS6C, SJPazY, UcpjR4, X79vh2, Y2tNE5 | + YunCMD |
| W1 Shapewear 01MAXPQXDXZ9QQHB56VH0ZDNZA | S9ZS6C, SJPazY, U8tghn, UcpjR4, X79vh2, Y2tNE5 | + YunCMD |
| W1 Mixed 01MAXPR5BQ9Z16W4X7NHRCA5FF | S9ZS6C, SJPazY, TTaKhy, U8tghn, UcpjR4, X79vh2, Y2tNE5 | + YunCMD |
| SCULP 10 01M76YZTQNB5CDHE5YJA3SA5J7 | S9ZS6C, SJPazY, UcpjR4, X79vh2, Y2tNE5 | + YunCMD |
| SCULP 11 01M76YZVVHHKQE3FVHGGMNMWG5 | S9ZS6C, SJPazY, UcpjR4, X79vh2, Y2tNE5 | + YunCMD |

The included audiences are unchanged. All messages are still Draft.

**New fit (01MA35J4RF3MZ2MKKPF97FDXPH) was not edited.** Its audience already excluded YunCMD. A re-read shows the same lists and the same `updated` timestamp (05:11:01Z).

## 4. Product swaps (template assignment)

Pre-check in Shopify, read-only. All five products in UQNQ8k and XNDywF are ACTIVE, and no variant is negative. The lowest variant stock is 83. Products checked: Max Control Sports Bra, Full Coverage Minimiser Bra, Seamless Underwire Support Bra, Butt Lift Gym Leggings, Backless Gym Unitard.

| Variation | Template before | Assigned | Resulting copy | Subject/preview | Status |
|---|---|---|---|---|---|
| New year, new routine 01MA35J6MBR93J58BA9G89DEWM | TzVLcf | UQNQ8k | SzD9Ms | unchanged | Draft, no send time |
| W1 Bras A 01MAXPQP2M291C3G9Y74Q5VCQ8 | XeJfgb | XNDywF | T3pFHh | unchanged | Draft, no send time |

RbjNKY was not assigned. When a template is assigned, Klaviyo creates a copy used only by that variation, so later edits to UQNQ8k or XNDywF will not reach these campaigns.

## 5. Counts after

- S9ZS6C (Order Issue Hold): **23**
- X79vh2 (Order not yet delivered): **665** (not processing)
- SJPazY (AfterSell hold): unchanged, not edited

## Rollback

- **Flow action:** call `update_flow_action` with the `definition` from `phase2/<flow>_<aid>_before.json`. This removes the added groups. Do not touch status. For AC3 124529840, the unredacted name is kept only in the session scratchpad. Alternatively, rebuild the payload from the live action without the last added groups.
- **Campaign audience:** set `excluded` back to the list in `phase2/campaign_audiences_before.json`. That means removing YunCMD only.
- **Template swap:** assign TzVLcf to 01MA35J6MBR93J58BA9G89DEWM and XeJfgb to 01MAXPQP2M291C3G9Y74Q5VCQ8. This creates new copies of the original content.
- **Hold list:** remove the 8 added profiles. Their IDs are in the session scratchpad, not in the repository. Do this only with Cheryl's approval.

## Skipped / open

- No scheduled campaigns were edited, as the brief required. Campaigns are still unscheduled and need Cheryl to schedule them.
- TRK0/TRK2 promotional content: the separate recommendation is still pending. Not touched.
- The 8 partial-refund cases need customer service to confirm whether the open line was refunded, cancelled or is still to ship. Shopify's money-only refunds cannot answer this.
- #SS144681 and #SS144841 are UNFULFILLED, not partially fulfilled. They should be checked with fulfilment as well as with customer service.
- Phase 2/3 items not in this brief are still pending approval.
