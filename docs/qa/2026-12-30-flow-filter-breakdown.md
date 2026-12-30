# Flow filter breakdown — 20 email actions changed 30 Dec 2026 (~05:30–05:50 UTC)

Account QWzdRr (TheSculpStore). These changes were applied after Cheryl's message "address all outstanding items, including … the identified flow protections" was read as approval for Phases 2 and 3. Cheryl has clarified that they were still pending review. No further live filter changes until she reviews this.

Flow status and email content were unchanged on all 20 (read back: same status, template, subject).

Key:
- **AfterSell hold** = list SJPazY (6).
- **Order issue hold** = list S9ZS6C (23 confirmed order issues).
- **Order not yet delivered** = segment X79vh2 (665). It holds anyone who ordered in the last 28 days with no delivery event, plus everyone on SJPazY, Yg46rB and S9ZS6C.

Filter groups are combined with AND. Every filter is checked when the email is due to send.

| Flow (status) | Action | Filters before | Added |
|---|---|---|---|
| Abandoned Checkout v3 (live) | AC1 124529836 | not in AfterSell hold | not in Order not yet delivered; not in Order issue hold |
| Abandoned Checkout v3 (live) | AC2 124529838 | not in AfterSell hold | same |
| Abandoned Checkout v3 (live) | AC3 124529840 | not in AfterSell hold | same |
| Browse Abandonment v2 (live) | AB1 116526557 | not in AfterSell hold | same |
| Browse Abandonment v2 (live) | AB2 116526559 | not in AfterSell hold | same |
| Added to Cart (live) | ATC1 116525689 | not in AfterSell hold | same |
| Added to Cart (live) | ATC2 116525692 | not in AfterSell hold | same |
| Welcome (live) | WEL1 116525657 | none | not in AfterSell hold; not in Order not yet delivered; not in Order issue hold |
| Welcome (live) | WEL2 116525659 | Placed Order = 0 since flow start | same three |
| Welcome (live) | WEL3 116525661 | Placed Order = 0 since flow start | same three |
| Winback v2 (live) | WB1 129040607 | Placed Order = 0 since flow start | same three |
| Winback v2 (live) | WB2 129040613 | Placed Order = 0 since flow start | same three |
| Review Request v2 (live) | R1 129040600 | not in AfterSell hold | not in Order issue hold |
| Review Request v2 (live) | R2B 129040603 | not in AfterSell hold | not in Order issue hold |
| Cross-sell v4 (manual) | XS1 129040594 | exchange rule (45d); not in AfterSell hold; not in XS1 exchange excl.; not in XS1 in-transit hold | not in Order issue hold |
| Cross-sell v2 (manual) | PP2 116526562 | not in AfterSell hold | not in Order issue hold |
| Cross-sell v2 (draft) | test 124162586 | none | not in AfterSell hold; not in Order issue hold |
| Winback v3 (draft) | 130265043 | AfterSell hold; exit and entry value rules | not in Order not yet delivered; not in Order issue hold |
| Winback v3 (draft) | 130265045 | same | same |
| Winback v3 (draft) | 130265046 | same | same |

## Browse, Cart and Checkout
At present these 7 live emails skip **everyone who ordered in the last 28 days and has no delivery event yet**, about 640 people beyond the confirmed cases. They are blocked even when they come back to shop.

**Option B (matches Cheryl's stated preference):** on these 7 emails, remove only the "Order not yet delivered" condition. Keep "AfterSell hold" and "Order issue hold".
- Customers with confirmed order issues stay excluded.
- Recent buyers who are shopping again receive the reminder.

The prepared definitions are in `docs/klaviyo-backups/2026-12-30/phase2_option_B_PROPOSED_not_applied/`. They are not applied.

## Rollback
Each `phase2/<flow>_<action>_before.json` is the exact pre-change definition. It can be restored per email with update_flow_action, after re-reading the live action. Nothing has been rolled back yet, pending Cheryl's review.
