# Retail accelerator price recheck: 2026-12-13

Status: source-checked observation, `unverified` retained. This note re-reads the
14 rates in the [T2 retail accelerator pricebook](../../pricing/proposals/t2-accelerator-retail-2026-12-03.json)
ten days after their capture on 2026-12-03. It records what the retailer pages showed
on 2026-12-13 UTC. It does not edit the pricebook, change any `verification_status`,
or propose a freshness policy.

Related: [#64](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/64) established the
freshness-recheck protocol for published rates in the
[MR-07 record](../market/pricing-validation.md). This note applies that protocol to the
retail accelerator rates, which that protocol was not written against.

## Question

Do the 14 retail accelerator rates still match their cited retailer pages, and did
anything material change in the ten days since capture?

## Method

Each `provenance.source_uri` was fetched with caching disabled and read for two
independent price signals:

1. the visible body price rendered under the product heading;
2. the page's structured price metadata (`product:price:amount`,
   `product:price:currency`), where the retailer publishes it.

A rate is reported as MATCH only when both signals agree with each other and with
the recorded `unit_price.amount`. Where no structured price field exists (CDW), the
main product price element was located directly and cross-checked against the
manufacturer part number and the retailer item number on the same page. The model
number or page title was compared against the rate's `catalog_item_id` on every page,
so a redirected or re-slugged URL could not silently price a different SKU.

No account, API key, paid call or search snippet was used. Every value below was read
from the retailer's own page on the access date.

## Result

Access date for all rows: 2026-12-13 UTC.

| # | Catalog item | Recorded USD | Observed USD | Price read from | Verdict |
|---|---|---|---|---|---|
| 0 | `nvidia-geforce-rtx-5090` | 6999.99 | 6,999.99 | body + meta | MATCH |
| 1 | `nvidia-geforce-rtx-5080` | 1999.99 | 1,999.99 | body + meta | MATCH |
| 2 | `nvidia-geforce-rtx-5070-ti` | 1299.99 | 1,299.99 | body + meta | MATCH |
| 3 | `nvidia-geforce-rtx-5070` | 899.99 | 899.99 | body + meta | MATCH |
| 4 | `nvidia-geforce-rtx-5060-ti-16gb` | 789.99 | 789.99 | body + meta | MATCH |
| 5 | `nvidia-geforce-rtx-5060-ti-8gb` | 519.99 | 519.99 | body + meta | MATCH |
| 6 | `nvidia-geforce-rtx-5060` | 489.99 | 489.99 | body + meta | MATCH |
| 7 | `nvidia-rtx-pro-2000-blackwell` | 1499.99 | 1,549.99 | body + meta | **CHANGED** +50.00 (+3.33%) |
| 8 | `nvidia-rtx-pro-4000-blackwell` | 2999.99 | 2,999.99 | body + meta | MATCH |
| 9 | `nvidia-rtx-pro-4000-blackwell-sff` | 2999.99 | 2,999.99 | body + meta | MATCH (identity note below) |
| 10 | `nvidia-rtx-pro-5000-blackwell-48gb` | 7999.99 | 7,999.99 | body + meta | MATCH |
| 11 | `nvidia-rtx-pro-5000-blackwell-72gb` | 8999.99 | 8,999.99 | body + meta | MATCH |
| 12 | `nvidia-rtx-pro-6000-blackwell-workstation` | 14999.99 | 15,999.99 | body + meta | **CHANGED** +1,000.00 (+6.67%) |
| 13 | `nvidia-l40s` | 10497.99 | 10,497.99 | body only (CDW publishes no structured price) | MATCH |

Totals: **12 match, 2 changed, 0 unreachable, 0 ambiguous.** No rate was deleted,
re-slugged into a different product, or unreadable at the access date.

Both changed rates sit in the RTX PRO line. Rows 0 to 6 (the consumer GeForce line),
rows 10 and 11, and row 13 are unchanged, so this is not a retailer-wide repricing.

## Availability and identity observations

These change no `amount`. They are reported because a rate is only meaningful
alongside the availability and the exact SKU it was observed on.

- **Row 1 contradicts itself between signals.** The page body reads
  "Unavailable Online" with store-only inventory, while its `product:availability`
  metadata reads "in stock". Nothing in this repository consumes that field today,
  so no artifact is wrong; a future consumer that trusted the metadata would be.
- **Row 12 also carries conflicting availability signals.** An "Unavailable Online"
  line sits alongside a compliance-approval note. The three price signals on that
  page (body, meta, structured offer data) agree on 15,999.99 USD, so the price is
  unambiguous and the availability string is not.
- **Row 9's URL slug is stale about the product it serves.** The URL slug describes a
  16GB / 175W board; the recorded `conditions` name only part `900-5G195-2501-000`, which
  matches the page now titled 24GB / 70W. The price reads 2,999.99 USD in both signals,
  matching the recorded amount, so only the slug is stale, not the record. That is a
  contract-identity question for #40-style review, not a price change, so it is reported
  and not corrected here.
- **Row 13 has no structured price field at all.** CDW publishes no
  `product:price:amount`; the amount was read from the main product price element,
  which appears three times on the page, and cross-checked against Mfg #
  `NVL40STCGPU-KIT` and CDW # `7582191`. Its `source_uri` also redirects to
  `/product/pny-nvidia-quadro-l40s-graphic-card-48-gb-gddr6/7582191`, the same CDW item
  under a different slug. That page also carries a $267.99 protection plan and two
  four-figure cross-sell accelerators; none of those is this rate. Any check requiring
  a structured price field could never strengthen this row.
- **Six rows were not online-buyable at the access date.** Their list prices are real;
  they are not available-to-purchase observations. Each with the string the page
  rendered on 2026-12-13: row 0 "Unavailable Online"; row 1 "Unavailable Online"
  (store-only inventory listed); row 2 "Unavailable Online" with the badge
  "Special Order (Out of Stock)"; row 4 "Special Order (Out of Stock)"; row 9
  "Unavailable Online" with "Special Order (Out of Stock)"; row 12 "Unavailable Online".
  Row 13 is separately orderable but not in stock: CDW renders "Expected to Ship in
  9-11 Days" with Add to Cart enabled.
- **None of the 13 Central Computer prices depends on a logged-in state.** Every one
  rendered a public body price, so the recheck needed no account or key.

## What this does not establish

- Not independent verification. A retailer's own page is one source, so the frozen
  `verification_status` values stay `unverified`, consistent with the published
  convention that a publisher source check alone retains `unverified`.
- Not a purchase, invoice, entitlement, quota or regional availability check.
- Not a freshness policy, a TTL, or a recommendation on how often these rates should
  be re-read. The [T0 catalog data sources and freshness decision](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/41)
  remains the owning decision.
- Not a pricebook revision. Editing `unit_price` and `valid_from` for rows 7 and 12
  would be a separate reviewable change with its own acceptance.
- Not itself a tracking record for the two changed rates. The follow-up route for them is
  the MR-07 drift path already established in
  [the pricing-validation record, section 5](../market/pricing-validation.md), whose owning
  scopes are [T6: Cost Estimate #39](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/39)
  and [T0: Catalog Data Sources & Freshness #41](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/41).
  This note supplies the dated evidence those owners need; it does not open a second
  tracking surface.

## Reproduction

Rows 7 and 12 returned a cached page whose values were identical to the 2026-12-03
capture when the fetch was allowed to use a cache; their live values appeared only
with caching disabled. A recheck that does not disable caching can therefore report a
clean sweep and be wrong. This is the most important method note here: the two
CHANGED verdicts are also the evidence that the cache was actually bypassed.
