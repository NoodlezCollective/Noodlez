# Crawleigh email QA standard (mandatory)

Applies to every Crawleigh (Klaviyo account VXSrV6) email before it goes live or is sent:
- flow templates
- campaign templates
- any edit to a live template

An email that fails any check below does not go live. Record each check's result in that change's entry in the edit log.

Adopted 28 December 2026 after the flow audit (see [flow-audit-2026-12-28.md](flow-audit-2026-12-28.md)). That audit found these problems in live emails:
- dead product links
- "no. 1" and customer-count claims
- "first order" wording on a code that isn't limited to first orders
- £ prices shown to non-GBP shoppers
- men's viewers sent to women's collections
- a browse email reaching people who had already bought the product

## 0. Before any change

1. Confirm the Klaviyo account is VXSrV6 (Craw-leigh, craw-leigh.com) immediately before every write.
2. Save a byte-exact backup of the live template, and record the flow-message settings:
   - subject, preview text, sender
   - tracking, status, delay
   - flow trigger and filters
3. Edit template HTML only. Triggers, delays, filters, subject lines, sender and tracking change only with separate, explicit approval.

## 1. Unsupported marketing claims

Every claim must be backed by evidence available today.

| Claim type | Rule |
|---|---|
| "Best-selling", "most popular", "favourite" | Only if order data (units **and** revenue, last 90 days) shows it. Otherwise use neutral wording. Never "No. 1" or "#1". |
| Customer counts, ratings, reviews | Not allowed unless verifiable from a current, citable source. |
| Discounts | Must match the actual code conditions. WELCOME10: 10% off, one use per customer, no expiry, **not** "first order". No 15% offers, no 50%-off claims, no strike-through prices. |
| Multi-buy / Bundle & Save | Only where it is verified to apply at checkout for the recipient's market. If unverified, leave it out. |
| Delivery times | No promises or last-order dates. Use the published shipping page wording or link to it. |
| Stock ("in stock", "ready to ship", "selling fast") | Not allowed unless the email reads live stock for that exact item. |
| Urgency ("limited time", "ends soon") | Only with a real, stated end date. |
| Returns and exchanges | Must match the refund policy: 30 days, unworn, tags on; contact first for exchanges. |
| Channels | No Instagram links or blocks. |
| Service promises ("real people read every message", "a real person will help") | Not allowed unless staffing is verified. Use "Reply to this email and we'll help." |
| "Bought together", "pairs with what you ordered" | Only when the products are generated from order data for that recipient. Static picks use neutral headings. |
| "Favourites", "most-loved", "customer favourites" (incl. preheaders and headings) | Same rule as "best-selling": evidence required, otherwise neutral ("pieces to explore", "more for winter"). |

Also check text inside images, such as hero banners, not just the HTML copy.

## 2. Product availability and broken links

- Every link and image returns HTTP 200 with no redirect to a 404 or a fallback collection. Fetch with `Cookie: localization=GB; cart_currency=GBP` and at least 3 seconds between requests.
- Every product shown is available, checked via `/products/<handle>.js`.
- Every price shown equals the live price.
- Every photo shows the linked product, using the brand's own original photography: no other brand's assets, no AI-altered garments.
- Re-run this check monthly on all live flow templates. Products get retired. On 28 Dec 2026 five had gone dead (404), and two more were found in the Order journey emails the same day.
- Replacement products: match the old item's category and price where possible, and update every reference (link, image, alt, name, description) in every locale branch.

## 3. Currency accuracy

- Read real event data (KSQL) to learn the type and format of every price field and the share of non-GBP events before writing price markup.
- Never put a hard-coded £ in front of a price unless the event is verifiably GBP.
- Non-GBP recipients see their own currency correctly formatted, or no price at all. They never see a wrong symbol.
- Fixed list prices in a template are £ prices: show them only to GBP recipients.
- Render tests must include GBP, at least two non-GBP currencies, and a missing price.

## 4. Recent purchaser targeting

- Every browse, cart or checkout recovery flow must define how it treats people who have recently ordered. The window is chosen from data (7, 14 or 30 days), not by default.
- Check whether recipients can be shown a product they have already bought. Exclude them or suppress that block where feasible.
- Track per send: the share of recipients who ordered in the prior 30 days, unsubscribe rate and spam complaints. Investigate any message with unsubscribes over 1.5% or any spam complaint.
- Campaign audiences follow [AUDIENCE_QUALIFICATION_STANDARD.md](AUDIENCE_QUALIFICATION_STANDARD.md).

## 5. Gender-specific product recommendations

- Branch on product categories (e.g. "All Menswear" and its localised equivalents), not on the product name. Names vary: curly and straight apostrophes, translations.
- Measure branch coverage with a KSQL count before going live. The target is 100% of men's views reaching the men's branch.
- Men's viewers must never be sent only women's products or collections, and vice versa.
- Neutral or unknown viewers get a neutral or mixed edit.

## 6. Actual saved Klaviyo configuration

- After every write, read the template back from Klaviyo. It must be byte-identical to the approved file; watch the invisible preheader characters (U+200B, U+00A0).
- After every write, re-read the flow message, action and flow. Trigger, filters, delays, subject, preview, sender, tracking and status must equal the pre-change record.
- QA the saved version (render from Klaviyo), not a local file.
- Never report a change as done until the read-back confirms it.

## 7. Mobile design consistency

- Render through Klaviyo with realistic contexts. Screenshot at 375px and 600px.
- No horizontal overflow (scrollWidth at most the viewport width). No broken images (naturalWidth greater than 0).
- Cards in the same row have identical image dimensions and aligned captions. Replacement tiles match the size, crop and overlay treatment of their neighbours.
- Check long product names and button labels for awkward wrapping.
- Send a Gmail test to the approved test inbox only, after approval.

## 8. After going live

- Monitor the changed message at 7, 14, 30 and 60 days against its pre-change baseline:
  - recipients
  - click rate
  - order rate
  - revenue per recipient
  - unsubscribe rate
  - spam complaints
- Roll back from the backup if unsubscribes or spam complaints rise materially.

## 9. Footer and compliance

- Every marketing email footer contains:
  - `{% unsubscribe_link %}` or `[unsubscribe_tag]`
  - `{% manage_preferences_link %}`
  - `{{ organization.name }}, {{ organization.full_address }}`
- Never hard-code the address. It comes from the Klaviyo account settings (VXSrV6: Hong Kong address on file). Changing the account address needs explicit approval.
- `render_email_template` leaves `organization.*` empty, so a footer that shows only ", " in an API preview is expected. Confirm the real footer from a Gmail test.

## 10. Dynamic variables

- Every variable must exist on the flow's trigger event. Check this against a sample of real events (property keys only, no PII).
- Use one consistent access path per template (e.g. `event.extra` vs `event|lookup:'$extra'`). Verify it resolves on a real event before relying on it to show or hide content.
- `first_name` always has a default.
- Product names from cart events may already include the variant ("Name - Black / M"). Don't append the variant again.

## 11. Transactional and order emails

- Order, shipping and delivery emails carry order information first. Add no new promotional content (discount blocks, multi-buy tiers, urgency) without explicit approval.
- Existing promotional blocks in these emails are listed for review in each audit; they stay until the owner decides.

## 12. Audit cadence

- Run a full one-pass audit of every live email (checks 1–11) monthly and after any product range change. Latest: [live-email-audit-2026-12-29.md](live-email-audit-2026-12-29.md).
