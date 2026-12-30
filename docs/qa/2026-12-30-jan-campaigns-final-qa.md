# Final QA: "New year, new routine" (2 Jan) and Winback v3 catch-up W1 ×3 (4 Jan)

Date: 30 Dec 2026, about 01:00–01:10 UTC (London = UTC).

Accounts checked:
- Klaviyo QWzdRr / TheSculpStore. This was checked before every write.
- Shopify TheSculpStore (thesculpstore.com, GBP, Europe/London). Shopify was read-only.

Nothing was scheduled, sent or test-sent, and nothing in Shopify was changed. This file contains no customer data.

## Verdict

| Campaign | Current content | Verdict | What changes it to GO |
|---|---|---|---|
| New year, new routine (Sat 2 Jan 10:00) | Template TzVLcf | **HOLD** | It features the Posture Support Sports Bra (Black M −20, Black L −52). Assign the cloned template **UQNQ8k**, which now uses the Full Coverage Minimiser Bra (v2, 30 Dec). Everything else passes. |
| W1 – Bras (Mon 4 Jan 10:00) | Template XeJfgb | **HOLD** | The hero image and the first product card are the Posture bra. Assign clone **XNDywF**. Everything else passes. |
| W1 – Mixed (Mon 4 Jan 10:00) | Template XmXKNs | **HOLD** | It has a Posture bra card; clone **RbjNKY** fixes that. It also features the Strapless Shapewear Bodysuit, which has oversold variants (Nude M −4, Nude L −26). Decision needed, see the open decisions. |
| W1 – Shapewear (Mon 4 Jan 10:00) | Template WUddSB | **CONDITIONAL GO** | The whole email is the Strapless Shapewear Bodysuit. It has no Posture bra, but Nude M and L are oversold and the inventory policy is CONTINUE, so these sizes can still be ordered. Black is in stock in every size. Cheryl must accept this or ask for a change. |

## Settings (read live)

| | Routine | W1 Bras | W1 Shapewear | W1 Mixed |
|---|---|---|---|---|
| Campaign | 01MA35J5YJX9T19V8D3KYEYD2D | 01MAXPQNY08SV6DQH79SVBE45E | 01MAXPQXDXZ9QQHB56VH0ZDNZA | 01MAXPR5BQ9Z16W4X7NHRCA5FF |
| Message status | draft | draft | draft | draft |
| Saved send time | 2027-01-02T10:00Z (static, London) | 2027-01-04T10:00Z | same | same |
| Subject | Your new routine: buy 2, save 10% | One on. One in the wash. One spare. | Wear what you want. | Complete what you started. |
| Preview text | Mix bras, leggings and one-pieces: buy 2, save 10%, up to 25% off 5 or more. | Buy 2 selected bras, get the third free. | The dress. The fitted top. The neckline you love. | Add the pieces that go with your SCULP favourites. |
| Sender | TheSculpStore, info@thesculpstore.com (reply-to the same) | same | same | same |
| Tracking | Auto-UTM on, utm_campaign=new-year-routine-2jan | Auto-UTM off; manual UTMs in the links (winback_v3_catchup) | same | same |
| Included | Ufd4YQ (Activewear interest 30d, 740 now; rolling window) | U8tghn (62) | TTaKhy (135) | UjJM8F (237) |
| Excluded | SJPazY, UcpjR4, YunCMD, VZvsiP, U8tghn, TTaKhy, UjJM8F | SJPazY, UcpjR4 | SJPazY, UcpjR4, U8tghn | SJPazY, UcpjR4, U8tghn, TTaKhy |

Notes on the settings:
- Every preview text matches the hidden preheader in its template.
- The Routine template TzVLcf is unchanged since this morning's edit (updated 00:50:16Z; still 13,783 characters).

## Content checks

**Delivery promises.** There are none in any of the four templates. A scan for free delivery, £50, £3.99, Royal Mail, dispatch, next/working/business day, "bestseller", hurry and "ends" found nothing. The only delivery wording left is the "Delivery" policy link.

**Links.** All of them are on thesculpstore.com, plus mailto and Klaviyo tags. Every distinct path returned HTTP 200 today:
- `/`
- `/collections/activewear`, `/collections/bras`, `/collections/all`
- `/pages/contact-us`
- `/policies/refund-policy`, `/policies/shipping-policy`
- the 7 product pages

**Images.** Every Shopify CDN image returned 200. The Klaviyo-hosted logo in Routine could not be fetched from this sandbox (the host is blocked by the proxy). It is the same logo used in earlier sends.

**Live prices.**
- Max Control £34.95
- Posture £34.95
- Seamless Push-Up £29.95
- Underwire £29.95
- Strapless bodysuit £34.95
- Butt Lift leggings £39.95
- Backless unitard £39.95

**Worked prices in Routine.** The template's figures are £34.95, £39.95, £67.42 and £97.63.
- £67.42 = bra £34.95 + leggings £39.95 at 10% off: 31.46 + 35.96 (Shopify rounds each line).
- £97.63 = bra + leggings + unitard at 15% off: 29.71 + 33.96 + 33.96.
- Both match the automatic discount configuration below.
- draftOrderCalculate was not attempted, as instructed. The figures were checked against the live discount configuration and the morning's verification.

**Live automatic discounts.** All are active, have no end date, and combine with nothing:

| Discount | Rule | Applies to |
|---|---|---|
| SALE 2 ITEMS | 10% when you buy 2 or more | collection `staffelkorting-geldig` |
| SALE 3 ITEMS | 15% when you buy 3 or more | same |
| SALE 4 ITEMS | 20% when you buy 4 or more | same |
| SALE 5 ITEMS | 25% when you buy 5 or more | same |
| Buy 2, get 1 free! (BXGY) | 1 free when you buy 2 | collection `bras` |

The BFCM26 tiers have expired.

**Product eligibility.**
- Every featured product, including the Seamless Push-Up, is in the multi-buy collection.
- All bras shown are in `bras`.
- The bodysuit, leggings and unitard are not in `bras`. This matches the copy ("unitard and leggings not included in that offer").

**Stock.** Variants with stock ≤ 0, checked across all variants of each product:
- **posture-support-sports-bra:** Black M −20, Black L −52 (as expected).
- **strapless-shaping-bodysuit:** Nude M −4, Nude L −26. **This is a new finding.**
- max-control-sports-bra, underwire-support-seamless-unlined-balconette-bra, seamless-sports-bra, leggings and unitard: none.

All products are ACTIVE and published on 5–6 publications.

## Posture Support Sports Bra: where it appears and the replacements prepared

Each fix is a **cloned draft template**. None is assigned to a campaign, and the originals are unchanged. Every clone was read back and matches the intended HTML byte for byte. Diffs are saved in `docs/klaviyo-backups/2026-12-30/template_<clone>_vs_<orig>_diff.txt`.

| Campaign | Original | Clone (draft, not assigned) | Changes |
|---|---|---|---|
| Routine | TzVLcf | **UQNQ8k** | The Posture card becomes a **Full Coverage Minimiser Bra** card (vanilla image, £29.95, /products/the-mesh-minimizer-bra, "Underwire support with side smoothing.", keeps the "Bras: buy 2, get 1 free" badge). The small print says "including the Max Control Sports Bra and Full Coverage Minimiser Bra". The line "Max Control Sports Bra, leggings and unitard: £97.63" is unchanged and still adds up (34.95+39.95+39.95 at 15% = 29.71+33.96+33.96). |
| W1 Bras | XeJfgb | **XNDywF** | The hero image is now the **Full Coverage Minimiser in Iconic Black** (Sculp_Full_Coverage_Minimizer_Bra2.png); it still links to /collections/bras. The first card is "Full Coverage Minimiser: Underwire support, smooth at the sides" (vanilla image), linking to /products/the-mesh-minimizer-bra with the bras UTMs. No price, as in the original. |
| W1 Mixed | XmXKNs | **RbjNKY** | The "Pair it with" card is now **Max Control Sports Bra**, "High-impact support for gym days." (black image sculpstore-max-control-high-impact-sports-bra6.png), linking to /products/max-control-sports-bra with the mixed UTMs. No price. The Strapless Shapewear Bodysuit card is unchanged and **still flagged as oversold** (Nude M −4, Nude L −26). |

**v2 (30 Dec, ~01:27Z):** The Seamless Push-Up Sports Bra used in v1 was removed from all three clones. Its only image is an AI-generated file (ChatGPTImage…). Backups and diffs are in `docs/klaviyo-backups/2026-12-30/template_<clone>_phase4_{before,after}.*` and `..._phase4_diff.txt`. Mobile previews are in `docs/previews/2026-12-30/v2/`.

Choice of replacement (Shopify, last 60 days, net items / net sales): Max Control 90 / £2,513.87; Full Coverage Minimiser 85 / £1,973.67; Seamless Underwire 46 / £888.01; Seamless Push-Up 21 / £504.69.
- **Routine and W1 Bras** already feature Max Control, so they use the Minimiser.
- **W1 Mixed** has no Max Control, so it uses Max Control (the top seller, and relevant to "gym days").

Stock and eligibility: both products are ACTIVE with no variants at 0 or below (Max Control 100 variants, Minimiser 60 variants). Both are in the bras collection (Buy 2 get 1 free) and in staffelkorting-geldig (multi-buy). Each has a single price: Max Control £34.95, Minimiser £29.95.

Images: none of the filenames carry an AI marker, and no OpenAI or C2PA strings were found in the files. The Max Control images use SCULP photoshoot naming (sculpstore-…). The Minimiser images are named Sculp_Full_Coverage_Minimizer_Bra*.png. Their Shopify alt text wrongly says "2 Pack", so the emails use their own alt text. Three other Minimiser images are ChatGPT files and were not used.

**To swap a clone in (approval needed):** assign the clone's template ID to the campaign variation while the campaign is still a draft.

| Campaign | Variation | Clone to assign |
|---|---|---|
| Routine | 01MA35J6MBR93J58BA9G89DEWM | UQNQ8k |
| W1 Bras | 01MAXPQP2M291C3G9Y74Q5VCQ8 | XNDywF |
| W1 Mixed | 01MAXPR5GGNY02XZHE97YY0YQY | RbjNKY |

Then re-check the preview on mobile.

## Frequency

The frequency guard applied this morning still holds: no profile can get three promotions in six days.
- Routine excludes all three W1 segments and VZvsiP (anyone who received New fit).
- W1 sits 2 days after Routine and 5 days after New fit (30 Dec). A W1 profile can receive at most New fit and W1.

## Morning-of checks (for the scheduled checks you will set up)

**Run at 08:00 London on 2 Jan (Routine) and on 4 Jan (W1), and finish before scheduling at 10:00.**

1. Klaviyo account = QWzdRr / TheSculpStore. Shopify store = TheSculpStore.
2. Each message is `draft` (or `scheduled` only if approved), with send time 10:00Z on the right day. The template ID is the one approved (a UQNQ8k/XNDywF/RbjNKY swap, or the original).
3. Stock: for every product handle in the template, no variant ≤ 0. Watch particularly for posture-support-sports-bra and strapless-shaping-bodysuit. If a featured product has a newly oversold core size (S–L), HOLD.
4. Prices: each featured product is still at its listed price (£34.95, £29.95, £39.95, £34.95). In Routine, recompute £67.42 and £97.63 if any price changed.
5. Discounts: SALE 2/3/4/5 ITEMS and "Buy 2, get 1 free!" are still ACTIVE with no end date. Featured products are still in `staffelkorting-geldig`, and the bras are still in `bras`.
6. Links: every href returns 200 (the product pages, the collections activewear, bras and all, and the policy pages).
7. Audiences:
   - Routine: include Ufd4YQ; exclude SJPazY, UcpjR4, YunCMD, VZvsiP, U8tghn, TTaKhy, UjJM8F.
   - W1: as in the table above.
   - SJPazY (AfterSell hold) contains the current hold profiles.
8. Segment counts:
   - On 4 Jan, W1 Base/Bras/Shapewear should be about 237 / 62 / 135. Investigate any move above ±10%.
   - On 2 Jan, record the Ufd4YQ count (740 today; it uses a rolling 30-day window).
9. Frequency (4 Jan only): spot-check that no W1 profile received Routine (Received Email, Campaign Name contains "New year, new routine" = 0).
10. Calendar: no other campaign scheduled within ±1 day for the same audience. The catch-up doc noted adjacency with 3 Jan (Sun 18:00) and 5 Jan (Tue 10:00) for W1.

## Decisions for Cheryl

1. Swap in UQNQ8k for Routine, XNDywF for W1 Bras and RbjNKY for W1 Mixed (assign the template to the draft only; no scheduling).
2. Strapless Shapewear Bodysuit, Nude M −4 / Nude L −26, oversold with CONTINUE. This affects W1 Shapewear (the hero product) and W1 Mixed (one card). Choose one:
   - (a) accept and send as is;
   - (b) point the CTAs to /collections/shapewear-bodysuits, as done for New fit;
   - (c) wait for a restock.
3. Scheduling approval for Routine (2 Jan 10:00) and W1 ×3 (4 Jan 10:00), after steps 1–2 and the morning checks.
