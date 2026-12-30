# W2–W7 catch-up segments: corrected London-midnight definitions (proposed, NOT saved)

Checked on 30 Dec 2026 at about 01:10 UTC in Klaviyo QWzdRr.

No W2–W7 segments or campaigns exist in Klaviyo:
- The only segments created since 26 Dec are the three W1 segments (UjJM8F, U8tghn, TTaKhy) and two TEST boundary segments. The TEST segments were not made by this task; they are WQSev3 and TUe2bq.
- The only campaigns with "catch" in the name are the three W1 drafts and the cross-sell catch-up sent on 10 Dec.

W2–W7 exist only as the plan in `docs/winback/2026-12-28-catchup-campaigns.md` section 2, which still uses the 02:55:53Z boundaries.

So there was nothing to correct. Creating 18 new segments was not part of the approval, so no segment was created.

The 18 files here are the W1 definitions as currently saved. Only the dates are swapped. Every other condition group is identical to W1:
- order sum > £5 in the week;
- no order after the week end;
- subscribed;
- Sunset Suppressed false or not set;
- not in SJPazY;
- never received a "Winback v3 catch-up" email (all time);
- no email in the last day;
- the Bras/Shapewear product splits on VENPBJ over the same window.

| Week | Placed Order and Ordered Product window (London = UTC) | "No order after" | Planned send |
|---|---|---|---|
| W1 (live) | 29 Oct 00:00:00 → 5 Nov 23:59:59 | after 5 Nov 23:59:59 | Mon 4 Jan |
| W2 | 6 Nov 00:00:00 → 12 Nov 23:59:59 | after 12 Nov 23:59:59 | Mon 11 Jan |
| W3 | 13 Nov 00:00:00 → 19 Nov 23:59:59 | after 19 Nov 23:59:59 | Mon 18 Jan (clashes with Blue Monday) |
| W4 | 20 Nov 00:00:00 → 26 Nov 23:59:59 | after 26 Nov 23:59:59 | Mon 25 Jan |
| W5 | 27 Nov 00:00:00 → 3 Dec 23:59:59 | after 3 Dec 23:59:59 | Mon 1 Feb |
| W6 | 4 Dec 00:00:00 → 10 Dec 23:59:59 | after 10 Dec 23:59:59 | Mon 8 Feb |
| W7 | 11 Dec 00:00:00 → 16 Dec 04:07:59 | after 16 Dec 04:07:59 | Mon 15 Feb |

The weeks are contiguous, with no gap and no overlap: each starts the second after the previous one ends. W2 starts 6 Nov 00:00.

**W7 end needs a decision.** The plan ended W7 at 16 Dec 04:08:00. That looks like a cutover boundary, not a midnight, so I kept it. Because the "after" filter matches from the next London day, W7's "no order after" condition would only exclude orders from 17 Dec. A customer who ordered on 16 Dec after 04:08 would stay in W7. If W7 should end at a midnight, use 16 Dec 23:59:59 or 15 Dec 23:59:59.

**Duplicate protection** is still group 5 in every file: Received Email (St6kbd) where Campaign Name contains "Winback v3 catch-up" = 0, all time. Any profile already sent a catch-up email cannot qualify again.

**Not yet measured** (needs the segments to exist):
- counts before and after;
- overlap between consecutive weeks and with W1;
- the effect of campaign-level exclusions.

The design keeps weeks mutually exclusive because of the "no order after week end" group: a profile qualifies only for the week of its latest qualifying order.
