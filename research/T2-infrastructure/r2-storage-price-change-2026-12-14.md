# R2 Standard storage: a published rate change with no valid_until

Status: source-checked observation, `unverified` retained. This note records a
forward-dated price change published by Cloudflare and compares it with the rate
recorded in the [T2 hosting pricebook](../../pricing/proposals/t2-hosting-2026-10-16.json).
It edits no rate and proposes no contract change.

Related: the [2026-12-13 retail recheck](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/594)
applied the recheck protocol from the [MR-07 record](../market/pricing-validation.md). This
note is a different failure class: not a rate that has drifted, but a rate whose record omits
any expiry for a price the publisher has already announced will change. The schema can
express that expiry today (see "What the contract already permits"); the record simply does
not carry it.

## Finding

Cloudflare publishes two R2 Standard storage prices on one page, and states which applies
when:

- "R2 Standard storage pricing is changing from $0.015 / GB-month to $0.0185 / GB-month"
- "If you subscribe or re-subscribe on or after January 1, 2027, you pay $0.0185 / GB-month
  from the start"
- Existing pay-as-you-go subscriptions keep `$0.015` until March 15, 2027, then pay
  `$0.0185`. Contract customers stay on contract rates until renewal.

The recorded rate says:

| Field | Recorded |
|---|---|
| `id` | `r2-standard-storage` |
| `meter` | `storage_gb_month` |
| `unit_price` | 0.015 USD |
| `valid_from` | 2026-10-16T12:39:46Z |
| `valid_until` | **absent** |
| `verification_status` | `unverified` |

So the pricebook currently asserts an open-ended `$0.015` for a meter whose publisher has
already announced it stops being the new-subscription price on 2027-01-01, and stops being
the existing-subscription price on 2027-03-15. Anyone building a cost estimate from this
rate gets a number that goes silently wrong, with no field in the record that could have
warned them.

The `conditions` text does not mention the change, so a consumer that reads conditions
instead of the table would also miss it.

## Why this is not a drift report

This is deliberately separate from the retail recheck, and should not be folded into it:

- The retail recheck compares a recorded amount against a page that shows **one** current
  price. Verdicts there are MATCH / CHANGED.
- Here the publisher documents **two** applicable prices plus a boundary date. A naive
  recheck that scrapes the first `$` in the table would read `$0.0185`, compare it to
  `0.015`, and report CHANGED today. That verdict would be wrong: `$0.015` is still correct
  for an existing subscription until 2027-03-15, and `$0.0185` is not yet the applicable
  price for anyone at the access date.

Classifying this correctly requires reading the effective-date condition, not just the
amount. The two other R2 rates on the same page (`$4.50` / million Class A, `$0.36` /
million Class B) are unchanged and do not move; only Standard storage does.

## What the contract already permits

`valid_until` exists in the frozen Pricebook schema and resolves to the same timestamp type
as `valid_from`, so a dated expiry is expressible today with no schema change. The intake
validator already orders `valid_until` against `valid_from` and rejects a `valid_until`
that does not follow its start.

Across all five pricebooks, however, **0 of 30 rates** supply `valid_until`. Every rate is
recorded as open-ended. That is the observation this note is really reporting: the field is
available, validated, and unused, on a corpus that includes at least one rate with an
announced expiry.

Whether to add `valid_until` to this rate, add a second rate for the later period, or leave
both to a freshness policy is a decision for the owning review, not for this note. Two
options are worth naming because they are not equivalent under the current schema:

- **A single rate with `valid_until: 2027-03-15`.** Expresses "this price stops being
  applicable". It cannot express the split between new subscriptions (2027-01-01) and
  existing ones (2027-03-15) without picking one boundary and losing the other.
- **A second rate starting 2027-01-01.** Expresses both prices. Intake would accept it:
  the one-version-per-catalog-ID rule in
  [the research workflow](../../docs/RESEARCH_WORKFLOW.md#formats-and-unknowns) is keyed on catalog
  proposal IDs, not pricebook rates, and
  `t2-hosting-2026-10-16.json` already carries three rates against the single
  `cloudflare-r2-standard` item. The real open question is not whether intake permits it but
  whether a later-dated rate belongs in this pricebook or in a new dated pricebook, which
  is the pricing owner's call.

I am not choosing between them here.

## What this does not establish

- Not a verification upgrade. The `unverified` grade stays appropriate: this is a publisher
  page read, not an invoice or an entitlement check, and it does not prove what any
  particular account is billed.
- Not a recommendation to change the rate. The amount is correct today for existing
  subscriptions; the defect is the absent expiry, not the number.
- Not a consumer of the change. No cost model, website page or API in this repository is
  asserted to be affected; that would need its own check of which consumers read
  `storage_gb_month`.
- Not a claim about contract customers, whose rates follow their own agreements.

## Reproduction

Read `https://developers.cloudflare.com/r2/pricing/` with caching disabled. The page also
serves a Markdown twin at `/r2/pricing/index.md`, which is the easier target for a parser:
it carries the same table plus the explicit effective-date bullets. The change is also
announced in the page's changelog reference to the 2026-12-08 R2 pricing update. Both quoted
sentences above are verbatim from that Markdown twin on 2026-12-14 UTC.
