# W1 oversold-product swap and TRK0/TRK2 service-only drafts — 30 Dec 2026

Account checked before every write: Klaviyo **QWzdRr / TheSculpStore**. Shopify was read-only (store TheSculpStore, GBP). Nothing below is live. No campaign was scheduled, sent, re-audienced or given a new template. No flow, flow action, filter or live template was changed. No test emails were sent.

## Drafts created (all unassigned)

| Draft | Template ID | Source | Status |
|---|---|---|---|
| W1 Mixed — Strapless swap (DRAFT, not assigned) | **Xd2faU** | clone of RbjNKY | draft only |
| W1 Shapewear — in-stock alternative (DRAFT, not assigned) | **UNKP8w** | clone of WUddSB | draft only |
| TRK0 — service only (DRAFT) | **V5Q6fq** | rebuilt from live RviKh3 | draft only |
| TRK2 — service only (DRAFT) | **VZma76** | rebuilt from live WBp8JD | draft only |

Checked afterwards: W1 Mixed (01MAXPR5BQ9Z16W4X7NHRCA5FF) and W1 Shapewear (01MAXPQXDXZ9QQHB56VH0ZDNZA) are both still **draft** (send time 4 Jan 10:00Z, not scheduled). W1 Mixed variation 01MAXPR5GGNY02XZHE97YY0YQY still uses **XmXKNs**.

Local copies of the draft HTML are in `docs/klaviyo-backups/2026-12-30/w1_trk_service_prep/`.

## Replacement product: Strapless Shapewear Bodysuit with Shorts

Product: "Sculp Strapless Shapewear Bodysuit with Shorts – Built-In Underwire Bra & Tummy Control", handle `strapless-sculpting-shapewear-bodysuit`, ACTIVE, published.

- **Why this one:** it fits the same use case as the oversold product (strapless dresses, a built-in bra, tummy control) and comes in the same two colours (black and nude). That means the existing "Two colours / black and nude" copy is still accurate. Over the last 60 days it was the #3 shapewear bodysuit with 91 net items sold (£3,321.92 net sales). Only the oversold Strapless bodysuit (265) and the Sculp Shapewear Bodysuit (194) sold more.
- **Stock (all 12 variants ≥ 0, all availableForSale = true, policy CONTINUE):** Nude S 84, M 56, L 47, XL 69, 2XL 86, 3XL 89. Black S 94, M 82, L 91, XL 85, 2XL 93, 3XL 97.
- **Price:** £39.95 on every variant. The emails show no prices and no crossed-out prices.
- **Collections:** shapewear-bodysuits, strapless, bestsellers, staffelkorting-geldig (eligible for the multi-buy discount).
- **Image:** `SculpStore_Strapless_Sculpt_Bodysuit_-_Lift_Full_Body_Shaping1.png` (cdn.shopify.com). This is the official SCULP product photo of the nude version, front view. It is not AI-named (no ChatGPT, ChatGPTImage or hf_ prefix).
- **Caveat:** every official photo of this product shows it **with the detachable straps attached**. The copy was adjusted so it does not claim the photo is strapless (see W1 Shapewear below).
- **Alternatives considered (all in stock):**
  - Sculp Shapewear Bodysuit (£39.95, bestseller, 194 sold). It has straps, so it suits the "strapless" message less well.
  - Open-Back Shaping Bodysuit with built-in bra (£34.95, 42 sold). Several of its images have descriptive names that look generated.
  - Strapless Shapewear Bodysuit with Detachable Straps, `strapless-sculpting-shapewear-bodysuit-underwire-convertible` (£44.95, about 10 sold in 60 days).
  - Backless Comfort Bodysuit (£39.95). It is not strapless and has no bra.
  - Full-length front-zip shaper (£39.95). It is a different use case.
- **Oversold product, re-confirmed:** Strapless Shaping Bodysuit Nude M −4, Nude L −26 (CONTINUE).

## Multi-buy (verified ACTIVE, no end date, collection `staffelkorting-geldig`)

SALE 2/3/4/5 ITEMS give 10% / 15% / 20% / 25% off. Totals for the replacement at £39.95 each:

| Qty | Full price | Discount | Total |
|---|---|---|---|
| 2 | £79.90 | 10% | **£71.91** |
| 3 | £119.85 | 15% | **£101.87** (exact figure £101.8725; Shopify may round per line, ±1p) |
| 4 | £159.80 | 20% | **£127.84** |
| 5 | £199.75 | 25% | **£149.81** (exact figure £149.8125, ±1p) |

The emails keep the existing wording: "Buy 2, save 10%" and the 2/3/4/5+ footnote. They show no totals. "Buy 2, get 1 free" is not used in either W1 draft.

## 1. W1 Mixed — Xd2faU (clone of RbjNKY)

Only the second "Pair it with" card changed. Everything else is identical to RbjNKY, including the Max Control card, hero, multi-buy block, footer and UTMs.

- Link (image and button): `/products/strapless-shaping-bodysuit` → `/products/strapless-sculpting-shapewear-bodysuit` (same `utm_content=mixed` UTMs).
- Image: Front-Closure bodysuit photo → `..._Lift_Full_Body_Shaping1.png` (same 520×640 centre crop).
- Alt: "SCULP Strapless Shapewear Bodysuit with Shorts in nude".
- Name: "Strapless Shapewear Bodysuit" → "Strapless Shapewear Bodysuit with Shorts".
- Line: "For dresses and open necklines." → "For strapless dresses and open necklines."

## 2. W1 Shapewear — UNKP8w (clone of WUddSB)

The layout, branding, headline ("Wear What You Want."), preheader, section structure and CTAs are unchanged. Changes:

- All 4 product links now point to `strapless-sculpting-shapewear-bodysuit` (same `utm_content=shapewear`).
- Hero image is now `..._Shaping1.png`. Alt: "SCULP Strapless Shapewear Bodysuit with Shorts in nude, shown with its detachable straps".
- Body copy: "…the Strapless Shapewear Bodysuit gives you support without visible straps getting in the way." → "…the Strapless Shapewear Bodysuit with Shorts gives you built-in support, with detachable straps for when you want them." (The photo shows straps.)
- Bullet 1: "No separate bra needed." → "Built-in underwire bra and detachable straps. No separate bra needed."
- Bullet 3: "Easy front closure. Simple to put on and take off." → "Mid-thigh shorts. Smooths thighs and helps prevent chafing." The new product has a back hook-and-eye closure, so the front-closure claim would be wrong. The chafing claim comes from the product description.
- Unchanged and still accurate: "Two Colours… Choose black and nude", "Buy 2, save 10%", the closing line "Your next outfit, without the straps." (the straps are detachable) and the footer.
- **Subject and preview text:** the campaign message was not edited. The preheader in the template ("The dress. The fitted top. The neckline you love.") is product-neutral. If the campaign subject names the Strapless bodysuit, check it when the template is assigned.

## 3. TRK0 / TRK2 service-only drafts

The live flow actions were read only and not changed.

- TRK0, action 118643698 (Order journey XsRdFz): template **RviKh3**, live. Subject "Packed and on its way". Preview "Your tracking link is inside, plus three bestselling bras." transactional = false, Smart Sending = **on**.
- TRK2, action 118643700: template **WBp8JD**, live. Subject "Your SCULP order update". Preview "Track your order, plus a few pieces that pair well with it." transactional = false, Smart Sending = **on**.

**Kept exactly as live:**
- View-in-browser link.
- Logo header.
- Yellow "Your order" panel with the same H1 and sub-line.
- Mailer-bag image, linked to tracking.
- Greeting with the first_name fallback.
- Status paragraph.
- **Track my order** button.
- The ParcelPanel tracking URL logic (`event|lookup:'$extra'|lookup:'fulfillments'|first|lookup:'tracking_number'`, falling back to `/apps/parcelpanel`).
- Questions/email and opening hours.
- Company address.
- Unsubscribe and Manage preferences links.

The rendered TRK0 draft with a test tracking number produced `https://thesculpstore.com/apps/parcelpanel?nums=TEST%20123` on both links.

**Added:** a "Need help with your order?" line. It links to the support email, the contact page, the Delivery policy and Returns and exchanges.

**Removed:**
- All product tiles: Posture Support Sports Bra, Max Control and Minimiser in TRK0; Posture, Shapewear Bodysuit and Strapless Shaping Bodysuit in TRK2.
- Prices.
- "Buy 2, get 1 free" headings, copy and disclaimers.
- "Shop bras" and "Shop bestsellers" CTAs.
- "SHOP ALL" in the footer.
- Promotional preview text.

| | Proposed subject | Proposed preview text |
|---|---|---|
| TRK0 service | Your SCULP order is packed | Your order has been packed. Your tracking link is inside. |
| TRK2 service | Your SCULP order update | The latest tracking for your SCULP order is inside. |

The preview texts above are already in the drafts' hidden preheaders.

**What a later go-live would require (documentation only, nothing done):**
1. Cheryl approves the draft copy.
2. Replace the live message content in the flow. Assigning a template to a flow is a separate, approved step and was not done here.
3. To send regardless of marketing consent, the message must be marked **transactional**. That needs Klaviyo's transactional review and approval, which can take time; the flow email cannot be edited while it is under review. Until approved, the message stays a marketing email and only reaches consenting profiles.
4. Turn **Smart Sending off** for these messages. It is currently on for both, so a recent marketing send could suppress a tracking email.
5. Transactional emails **must not contain promotional content**: no products, offers, discount lines or shop CTAs. Keep them service-only permanently. Any later promotional addition would break the transactional status.
6. Review any flow or action filters so that service emails are not blocked by promotional-eligibility rules. Filters were not touched in this task.
7. Klaviyo support was not contacted.

**Found while reading the live templates, not changed:**
- Live **TRK0 (RviKh3)** still features the **Posture Support Sports Bra**.
- Live **TRK2 (WBp8JD)** still features the **Posture Support Sports Bra** and the **oversold Strapless Shaping Bodysuit** (£34.95 card).

Both are live in the Order journey now. The service-only drafts remove them.

## 4. Previews

390px-wide mobile screenshots at 2× (Playwright, Chromium), in `docs/previews/2026-12-30/v3/`:
- `W1_Mixed_v2.png`
- `W1_Shapewear_alt.png`
- `TRK0_service.png`
- `TRK2_service.png`

All images loaded from cdn.shopify.com and cdn.klaviyomail.com. No blocked-host images were used, so nothing was swapped. Local previews show Klaviyo link tags as "#".

The TRK previews were resolved locally as "Hi there," with the fallback ParcelPanel URL. The tracking logic itself was checked with Klaviyo's render (`render_email_template`) on V5Q6fq. The stored HTML of UNKP8w was read back and matches the intended draft.

## Open items for Cheryl
- Approve or reject the replacement product, then decide whether to assign Xd2faU to W1 Mixed and UNKP8w to W1 Shapewear. Both campaigns stay unscheduled.
- The official photos of the replacement product show the straps attached. Confirm this is acceptable for a "strapless" email, or pick the Sculp Shapewear Bodysuit instead.
- Check the W1 Shapewear campaign subject line once a template is chosen.
- Approve the TRK0/TRK2 service-only copy, subjects and preview texts, then decide on the transactional-review and Smart Sending steps.
