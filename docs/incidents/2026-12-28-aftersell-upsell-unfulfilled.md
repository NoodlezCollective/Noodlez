# Incident: AfterSell post-purchase upsell items charged but never shipped

- **Store:** TheSculpStore (Shopify, GBP). Klaviyo account QWzdRr.
- **Report date:** 28 Dec 2026
- **Status:** OPEN. 6 customers are still owed an item they paid for. Nothing has been changed, refunded or sent.
- **Severity:** High for the customer (paid and not shipped for 61 to 113 days). Low in money (£167.07 outstanding).
- **Data sources:** Shopify Admin API (read-only): orders, sales agreements, fulfillment orders, order timeline events. Klaviyo (read-only): Received Email events. The report holds no customer names, emails or addresses. Orders are named by order number only.

## 1. Summary

AfterSell adds a post-purchase upsell by **editing the order** about 30 to 100 seconds after checkout. In 12 orders placed between 6 Sep and 10 Nov 2026, the ERP (MabangErp3) shipped the original items and never shipped the upsell item that was added by the edit. The customer was still charged for it.

- 6 of the 12 were later fixed with a refund of the upsell item.
- **6 are still open**: paid in full, not refunded and not shipped. That is **£167.07** owed to customers, with a median wait of **81 days** and a maximum of **113 days** as of 28 Dec.
- **The pattern has not happened since 10 Nov 2026.** None of the 164 AfterSell orders placed from 11 Nov has an unshipped upsell next to shipped original items. In the last 30 days, 85 of 87 AfterSell orders are fully fulfilled, and the other 2 were placed on 26 and 27 Dec and are still waiting for their first shipment as normal.
- The affected customers got Shopify, ParcelPanel and Klaviyo emails that suggested the order was complete: shipping confirmation, "shipment delivered", review requests, a "Complete the set" cross-sell and winback emails.

## 2. Timeline (UTC)

| Date | Event |
|---|---|
| 6 Sep 2026 | First affected order (#SS115411). The upsell was added by an AfterSell edit at +37 s, and the ERP shipped only the original item on 7 Sep. |
| 7 Sep – 4 Oct | About 111 AfterSell orders, none affected. |
| 5 Oct – 10 Nov | 11 more affected orders (#SS135081 to #SS161471), most of them in the weeks of 5 Oct and 12 Oct. |
| 12 Oct – 9 Dec | 6 affected orders are refunded for the upsell, apparently after the customers complained. The other 6 are never picked up. |
| 10 Nov 2026 | Last affected order (#SS161471, refunded 27 Nov). |
| 11 Nov – 27 Dec | 164 AfterSell orders, none affected. What changed (an ERP sync setting or an AfterSell setting) is **not known** and needs to be confirmed by the owner. |
| 28 Dec 2026 | Incident documented. 6 orders still open. |

## 3. Affected orders still open (paid, not refunded, upsell not shipped)

"Days waiting" counts from the order date to 28 Dec 2026. The upsell amount is the line total after the AfterSell discount, which was charged as a second payment about 2 to 4 s after the edit.

| Order | Order date | Upsell item (variant) | Qty | Upsell paid | Days waiting | Original items | Shopify status | Refunded |
|---|---|---|---|---|---|---|---|---|
| #SS115411 | 6 Sep 2026 | Sculp Backless Shapewear Bodysuit (Apricot / M) | 1 | £26.22 | 113 | 1 item shipped 7 Sep, delivered 16 Sep | PAID / PARTIALLY_FULFILLED | £0.00 |
| #SS135081 | 5 Oct 2026 | Sculp Tummy Control Shapewear Bodysuit – Cross Waist (Nude / XL, SKU DUND3-CK906010) | 1 | £28.47 | 84 | 1 item shipped 6 Oct, delivered 19 Oct | PAID / PARTIALLY_FULFILLED | £0.00 |
| #SS136771 | 7 Oct 2026 | SculpStore Seamless Comfort Jelly Support Bra (Black / S) | 1 | £22.47 | 82 | 1 item shipped 8 Oct, delivered 20 Oct | PAID / PARTIALLY_FULFILLED | £0.00 |
| #SS138031 | 9 Oct 2026 | Sculp Strapless Shapewear Bodysuit (Nude / L, SKU DUND3-CK748003) | 1 | £26.22 | 80 | 1 item shipped 10 Oct, delivered 23 Oct | PAID / PARTIALLY_FULFILLED | £0.00 |
| #SS150311 | 24 Oct 2026 | Sculp Luxury Waist Trainer Vest (Nude / L) | 1 | £33.72 | 65 | 2 items shipped 26 Oct, delivered 6 Nov | PAID / PARTIALLY_FULFILLED | £0.00 |
| #SS153711 | 28 Oct 2026 | Sculp Butt Lift Gym Leggings (Navy / S) | 1 | £29.97 | 61 | 1 item shipped 29 Oct, marked delivered 9 Nov | PAID / PARTIALLY_FULFILLED | £0.00 |

**Totals for the open orders:** 6 orders, 6 units, **£167.07** paid and not shipped. Median wait 81 days (mean 80.8), maximum 113 days. Products: 2 strapless or backless shapewear bodysuits, 1 cross-waist bodysuit, 1 waist trainer vest, 1 jelly support bra, 1 pair of gym leggings. In 5 of the 6 orders the upsell is a second unit of the item the customer had just bought.

**Fulfillment-order state (the same in all 6 orders):** the original fulfillment order is `IN_PROGRESS` (request status `UNSUBMITTED`). The original line has 0 remaining and the upsell line has 1 remaining. A second fulfillment order was created at the time of the AfterSell edit and is `CLOSED` with no line items. Only one fulfillment record exists, created by MabangErp3, and it covers the original line or lines only.

### Affected orders already fixed by a refund (for completeness)

| Order | Order date | Upsell paid | Refund(s) | Total refunded |
|---|---|---|---|---|
| #SS141521 | 13 Oct | £24.72 | 17 Oct, 1 Dec | £57.67 |
| #SS142231 | 14 Oct | £22.47 | 18 Oct | £22.47 |
| #SS153171 | 27 Oct | £29.97 | 24 Nov, 9 Dec | £49.94 |
| #SS157391 | 3 Nov | £26.22 | 12 Nov | £26.22 |
| #SS158501 | 5 Nov | £26.22 | 12 Nov, 25 Nov | £46.19 |
| #SS161471 | 10 Nov | £44.97 (3-pack) | 27 Nov (whole order) | £104.87 |

**Related edge cases (not counted above, all refunded):** In #SS139731, #SS142101 and #SS172141 the opposite happened: an edit-added line was shipped and an original line was not. In #SS144841, #SS144891 and #SS154981 the whole order was unshipped and then refunded. These cases show that ERP handling of edited orders was unreliable during Oct and Nov.

## 4. Is it still happening?

AfterSell-tagged orders by week. Counts come from Shopify order-count queries and may be off by about one at week boundaries. Affected counts come from a line-level review of every partially fulfilled or unshipped AfterSell order.

| Week starting | AfterSell orders | Fully fulfilled | Upsell unshipped, still open | Upsell unshipped, refunded |
|---|---|---|---|---|
| 31 Aug | 19 | 18 | 1 | 0 |
| 7 Sep – 28 Sep (4 weeks) | 111 | 110 | 0 | 0 |
| 5 Oct | 42 | 38 | 3 | 0 (+1 mixed, refunded) |
| 12 Oct | 43 | 38 | 0 | 2 |
| 19 Oct | 37 | 36 | 1 | 0 |
| 26 Oct | 24 | 21 | 1 | 1 |
| 2 Nov | 27 | 25 | 0 | 2 |
| 9 Nov | 35 | 34 | 0 | 1 |
| 16 Nov – 27 Dec (6 weeks) | 163 | 160 (+1 reverse case refunded, +2 placed 26–27 Dec still waiting) | 0 | 0 |

- First affected order: #SS115411 (6 Sep). Last affected order: #SS161471 (10 Nov).
- From 11 Nov: 164 AfterSell orders, **0 affected**.
- Last 30 days (from 28 Nov): 87 AfterSell orders. 85 are fully fulfilled, and 2 (#SS188451 and #SS188731, placed 26 and 27 Dec) are fully unshipped and waiting for their first shipment, which is normal for their age. These 2 should be checked after the ERP's next shipping run to make sure both lines ship.
- The rate between 6 Sep and 10 Nov was 12 of about 280 AfterSell orders (≈4.3%).

## 5. Root cause (hypothesis, not confirmed)

**Hypothesis:** MabangErp3 imports the order when checkout completes. AfterSell then adds the upsell line by editing the order 30 to 100 seconds later. In the affected orders the ERP did not import the edit-added line (or dropped it), so the warehouse shipped only the original line or lines. Shopify kept the upsell line open on the original fulfillment order, and nothing alerted anyone.

Supporting evidence: in every open case the order timeline shows "Aftersell edited this order", then the second payment, then "MabangErp3 marked N item(s) as fulfilled", where N is exactly the number of original items. The empty `CLOSED` fulfillment order created at the edit suggests the edit moved the new line into the original fulfillment order, which the ERP had probably already pulled.

Not confirmed: why it stopped after 10 Nov. Possible reasons are an ERP re-sync or setting change, an AfterSell setting such as a delay before the order is released, or a change in how the warehouse handles these orders. The owner needs to check this in the ERP and in AfterSell.

## 6. Customer communications found

### Shopify order timeline (all 6 open orders)
- An "Order edited" email confirmed the upsell had been added to the order.
- MabangErp3 sent a **shipping confirmation** listing only the shipped item(s), followed by a shipping update.
- ParcelPanel sent a **"shipment delivered"** email for 5 of the 6 orders (#SS153711 got "out for delivery"). A customer could reasonably read this as the whole order being delivered.

### Klaviyo emails received after the order (open orders)

| Order | Review Request (VJWpHq) | Cross-sell v2 "PP2 — Complete the set" (SL2sGn) | Winback v2 (YrrSuu) | Sunset (VZcEFt) | Campaigns |
|---|---|---|---|---|---|
| #SS115411 | R1 20 Sep, R2B 25 Sep | 7 Oct | WB1 5 Nov, WB2 5 Dec | SUN2 27 Sep | none |
| #SS135081 | R1 23 Oct, R2B 28 Oct | 9 Nov | WB1 4 Dec | none | 17 (18 Nov – 26 Dec) |
| #SS136771 | R1 24 Oct, R2B 29 Oct | 10 Nov | WB1 6 Dec | SUN2 31 Oct | none |
| #SS138031 | R1 27 Oct, R2B 1 Nov | 13 Nov | none yet | none | 17 (18 Nov – 26 Dec) |
| #SS150311 | R1 10 Nov, R2B 15 Nov | 27 Nov | WB1 23 Dec | SUN2 17 Nov | 1 (18 Nov) |
| #SS153711 | R1 13 Nov | none | none | none | 9 (18 – 30 Nov) |

Emails sent to the refunded orders before their refund: #SS153171 got R1 on 13 Nov and 4 campaigns. #SS161471 got 1 campaign and SUN2. #SS141521, #SS142231, #SS157391 and #SS158501 got none.

**Flagged as inappropriate** (sent while a paid item was still unshipped): 11 review-request emails, 5 "Complete the set" cross-sell emails, 5 winback emails ("It's been a little while" / "Anything we can help with?") and 3 sunset emails. That is **24 lifecycle emails across the 6 open orders**, plus promotional campaigns. The Review Request and Sunset flows are now `manual`. Winback v2 is still live, so further winback emails to #SS135081, #SS136771 and #SS150311 are possible. Cross-sell v4 (YyJFb4) will not pick these customers up, because it triggers on new Delivered Shipment events only.

## 7. Recommended operational resolution (for the owner; nothing has been actioned)

1. **Decide ship or refund for each open order**, in order of age: #SS115411 (113 days), #SS135081, #SS136771, #SS138031, #SS150311, #SS153711.
   - Default recommendation: **contact each customer and offer the choice**, with shipping as the default if the variant is in stock. Refund the upsell line (£22.47 to £33.72) if they prefer, if the variant is unavailable, or if there is no reply within a set time. After this long, a short apology plus a small goodwill gesture is reasonable.
   - Check stock for each variant before offering to ship.
2. **ERP check:** confirm in MabangErp3 whether these 6 upsell lines exist on the ERP side at all, and whether they can be pushed as a supplementary shipment.
3. **Find what fixed it:** confirm what changed around 10 and 11 Nov (an ERP order-sync or edit-import setting, or an AfterSell setting such as a delay or hold before fulfillment). Write the setting down so it is not reverted.
4. **Ongoing monitoring (weekly):** run a Shopify search for `tag:'AfterSell Upsell' fulfillment_status:partial financial_status:paid created_at:>=<7 days ago>`. Also look at any AfterSell order older than 5 days that is still unshipped. Any hit means a line-level check is needed.
5. **Stop misleading emails while resolving:** once approved, suppress these 6 profiles from Winback and Cross-sell flows until each case is closed, for example with a temporary list excluded by the flow filters. Pausing review requests for partially fulfilled orders is already effectively done, because the Review Request flow is `manual`.
6. **Process fix:** consider a Shopify Flow or ERP rule that alerts when an order has an edit-added line still unfulfilled 3 days after the original items ship.

## 8. Actions NOT taken

- No orders, fulfillments, inventory, refunds, tags or Shopify settings were changed (read-only GraphQL queries only).
- No customer, store owner, fulfilment team or ERP vendor was contacted.
- No Klaviyo flows, lists, profiles or campaigns were changed.
- No customer personal data is recorded in this report.
