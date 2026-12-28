# Crawleigh campaign audience qualification standard (mandatory)

Adopted 28 Dec 2026. This standard applies to every Crawleigh (Klaviyo account VXSrV6) marketing campaign from now on.
To depart from it, the account owner must approve it explicitly for that campaign.

## 1. Principle

Send campaigns only to people who show **current purchase intent**. Do not treat the following as current intent:

| Signal | Why it is not current intent |
|---|---|
| **Completed purchase** | A cart, checkout, product view or click that came *before* the person's latest order is a finished shopping journey. |
| **Transactional engagement** | Clicks in order, shipping and post-purchase emails show interest in an existing order, not in a new purchase. Transactional flows: XKJgAY, UV7yht, Vbit8r, TGrCSn. |
| **Checkout subscription** | A marketing opt-in ticked within 60 minutes of any order is part of that purchase, not a new subscriber. |
| **Opens** | Apple Mail Privacy Protection and bot opens make them unreliable. Never use opens as a qualifying signal. |

## 2. Who qualifies

A person qualifies when **all** of the base conditions hold and **at least one** intent signal is true.

**Base conditions:**
- Email consent status is "subscribed", and the profile can receive marketing.
- No order in the last 7 days.
- Not in the standing exclusions (section 3).

**Intent signals.** Every signal must fall in the last 30 days **and after the person's latest order**:

| # | Signal | Definition |
|---|---|---|
| 1 | **Marketing click** | Non-bot click on a campaign email. Clicks on marketing flows also count: Welcome WVjBYy, Abandoned cart RXzvFX, Abandoned checkout VyqwJ3, Browse abandonment XMZW5u. |
| 2 | **Unresolved cart or checkout** | Added to Cart, or Checkout Started (including Lasso), with no order since. |
| 3 | **Genuine new subscription** | Subscribed to the Email list UP4R5A with **no order within ±60 minutes of that sign-up** (compare against every order, not just the latest). |
| 4 | **Recent browsing** | Viewed Product on **at least 2 different days within the last 14 days**. Browsing 15–30 days ago does **not** qualify, and neither does browsing on a single day, when it is the person's only signal. Signals 1–3 qualify on their own, whatever the browsing. |

### Genuine shopping vs. checking an existing order

Product views right after a purchase are often the customer checking what they bought. They may open the product from an order or shipping email, or from their account. Treat browsing as **order-checking, not shopping intent** when the browsing is the person's only signal and all of these are true:
- they ordered in the last 90 days;
- they clicked a transactional email (order or shipping updates) in the same period;
- they have no campaign click in the last 90 days.

Evidence from 28 Dec, among people whose only signal was browsing:
- One-day browsers: 115 of 120 had ordered in the last 90 days and 109 had clicked a transactional email. Their campaign click rate was 0.23%.
- The 49 removed under the single-day rule had **zero** campaign clicks in 90 days.

Report people who browsed on several days but match this pattern as a separate group before every send. On 28 Dec there were 55 still in the list for campaign 09. Remove them only with the account owner's approval.

## 3. Standing exclusions (always applied as dynamic segments)

| Segment | ID |
|---|---|
| Inactive Hotmail/Outlook/Yahoo, 60 days | XkRVCd |
| Bounced email, 30 days | TcR6Bf |
| Placed order, last 7 days (rolling) | RbTymS |
| Transactional-click-only, 30 days | WzqGSf |

WzqGSf must keep its separate "no campaign click" group. A `$flow not-in [...]` filter skips campaign clicks, which have no `$flow`. That would let campaign clickers into the exclusion.

## 4. How to build it

1. Klaviyo segments cannot compare events to a person's latest order. Compute the audience with KSQL instead, then load it into a **static list** used only for that campaign.
   - Adding people to a list does not change their consent.
   - Check that no flow is triggered by the list.
2. Keep the four dynamic exclusions on the campaign as well. They then catch anyone who orders, bounces or similar after the list is built.
3. **Regenerate the list on the send day**, before final approval. Report everyone removed and added, with the reason:
   - Remove anyone who has since ordered, unsubscribed, bounced or been suppressed, or who no longer qualifies.
   - Add newly qualified people only if they meet this standard.
4. Before attaching the list, back up the existing audience settings. Log every change with IDs.
5. Before asking for approval, report for each qualifying group:
   - the number of people and how the groups overlap
   - click rate per received email
   - unsubscribe rate per received email
6. Never schedule or send without explicit approval. A Gmail test and a website QA must both pass first.

### KSQL notes

- Join events to profiles on `klaviyo.profiles.id` = `profile_internal_id`. The public profile ID is `object_id`.
- Results are capped at 1,000 rows. Split the query, for example on `object_id < '01M8M'`.
- Each event table read inside a CTE needs its own lower `datetime` bound.

## 5. Website trust gate

Do not send a promotional campaign while the landing pages carry unverified or misleading claims. These include:
- an unverified compare-at price or "Save X%"
- a permanent "Ends today"
- false scarcity
- hardcoded review counts
- delivery promises that contradict the shipping policy

If such claims are present, the recommendation is **HOLD**.
