# Live email audit: 28–29 Dec 2026 (Klaviyo VXSrV6)

This was a one-pass audit of all 17 live emails across 6 live flows. Each live email was checked for:
- products, prices and links
- unsupported claims
- the footer
- dynamic variables
- mobile layout at 375 and 600 px

Every change described below followed the same process:
- The account was confirmed immediately before each write.
- A byte-exact backup was taken first.
- Only the HTML was changed.
- The read-back was byte-identical to the approved file.
- Flow settings (trigger, filters, delays, subject, preview, sender, status) were unchanged before and after.

## Changes made

| Template | Flow / message | Change |
|---|---|---|
| UHghRf | Order journey, Packed (R8qwQh) | Discontinued Sequin Beaded Halter Mini Dress (404) replaced with Sequin Long Sleeve Mini Dress, £44.95, in stock, in all 5 locales |
| U6ffeC | Order journey, Nearly there (ShPmJ9) | Discontinued Tailored Straight Leg Trousers (404) replaced with Velvet-Look Flared Trousers, £39.95, in stock, in all 5 locales |
| Y2Auq7, Rwpvcd, Y63eEM | Post-purchase | "Buy any 2, save 10%…" row removed. Y2Auq7 hero rebuilt from original product photos (Cable Knit Roll Neck replaces the discontinued Snowflake jumper). "Most-loved", "winter favourites" and "Real people read every message" neutralised |
| R2vUzW | Abandoned cart (UipbtF) | "Ready to ship" and "on their way" removed. Free delivery line now matches the policy wording. "Why customers choose" became "Why shop with". "Real help" line neutralised |
| V37dne | Abandoned cart (Rkyt5k) | "A real person will help" became "Reply to this email and we'll help you choose" |
| TvBDCE | Welcome 3 (TSRDeP) | "Customer favourites" became "Pieces to explore" |
| TuUdZs | Browse 2 (XaYTsR) | "Winter favourites" in the preheader and body became neutral wording |

During the edits, two intermediate saves were briefly wrong. Both were caught by the read-back and corrected within minutes:
- UHghRf: special space characters were flattened for about 3 minutes.
- U6ffeC: one Slovak typo for about 16 minutes.

## Verified OK

- All products shown are available and every hard-coded price matches the live GBP price.
- All links and images return 200.
- The dynamic fields match the four trigger event types.
- `first_name` has a default.
- There are no mobile overflow, broken-image or tile-alignment issues.

## Footer finding

- The previews showed a footer of just ", " because `render_email_template` leaves `organization.*` empty. The account address on file is complete.
- Three templates have no organisation name or address tags and no Preferences link: TJMZ3C, TNPZkE and Wn7G4p.
- The Order journey templates (UHghRf, U6ffeC) also have no address.

## Awaiting approval

1. **Footer.** Add `{{ organization.name }}, {{ organization.full_address }}` and `{% manage_preferences_link %}` to TJMZ3C, TNPZkE, Wn7G4p, UHghRf and U6ffeC. No hard-coded address and no account change.
2. **XaYTsR preview text.** "…Explore our winter favourites." would become "…Explore our winter pieces."
3. **Order journey promotional content.** Packed and Nearly there contain:
   - a multi-buy block (Buy 2 / 3 / 4 / 5+ at 10/15/20/25%)
   - a free-delivery banner
   - an "Add to your order" button
   - the headings "Most often bought together" and "Pairs with what you ordered", which are unsupported because the products are static
4. **Order journey price lines.** These check `event.extra.presentment_currency`, while the rest of the template uses `event|lookup:'$extra'`. Confirm against a real event.
5. **Optional.**
   - The TSRDeP subject "Your 10% off is still waiting" has a mildly urgent tone.
   - In the cart templates, the variant appears twice in product names.
   - Internal message names should be tidied.
6. **Draft messages inside live flows.** These were not audited as live and must be reviewed before activation:
   - VyqwJ3: TZaEbp and TBN8zv. Neither has the bot filter.
   - RXzvFX: SXHPT3, YkZuqu, RHFJDM and ST6zxD.

## Related findings, same day

- **International orders.** Orders are recorded in GBP, so a count by currency shows zero international orders. Counted by shipping country, there were 331 non-UK orders in 60 days (15.7%).
  - Non-GBP checkouts convert at 52%, against 74% for GBP.
  - The causes are only suspected; they need Shopify, Lasso and Whop data to confirm.
- **WELCOME10.** It gives 10% off in every market tested. Nothing observed contradicts the email wording.
  - Expiry, the usage limits and the "first order only" rule need Shopify admin to confirm.
  - On 27 orders it stacked with Bundle & Save, although the cart page marks it as not applicable. The owner needs to decide whether stacking is intended.
- **Checkout bot filter.** Bounces fell to 2.2% (1/45) for 21–28 Dec, against 5.3% before the filter.
