---
title: About the AI Stack section
---
# About this section: method, evidence, who wrote it

Back to the hub: [AI Stack](README.md)

## What this is
A map of the AI stack as it stood on **2026-12-08**, from the surface an end user touches down to instruction
sets and silicon. The stack is cut into 17 layers (L0-L16). Every product has one page, sits on one primary layer
(plus `also_layers` where it ships a distinct component elsewhere) and carries the same flavor tags. The layer
list, the placement rules and the change log are summarised on the [hub page](README.md).

## Licence
Content © 2026 3x3xX3N0N, released under the **0BSD** licence (BSD Zero Clause): anyone may use, copy, modify and distribute it, with or without fee, without attribution. Full text: [LICENSE](LICENSE). The same statement is published at https://wiki.verdantbloom.bar/ai-stack/about.html#licence (text: https://wiki.verdantbloom.bar/ai-stack/LICENSE.txt).

The pages are original writing that cites facts with source links. Product names, API identifiers, version strings and quoted passages belong to their owners and are not covered by this grant. Quoted passages of 25 words or more are listed in [INHERITED_QUOTES.md](INHERITED_QUOTES.md).

## Rules the pages follow
- **Same-layer comparison only.** A vector database is never compared with a sandbox, an SDK never with a
  platform. Compare pages and the tables on layer pages hold one layer (or one sub-kind) each.
- **A vendor is not a product.** Vendors are groups of products; they have their own pages under
  `vendors/`, which only list and link. Capability claims live on product pages.
- **Nothing invented.** A missing fact is written as "unknown". A source that failed to load makes a claim
  UNVERIFIED; it never turns into "not supported".
- **Managed agent platform (L6) is a tested label.** A product is L6 only with primary-document evidence for three
  tests (agent-specific execution service; deploy/invoke/operate lifecycle of agents as service resources; at least
  one agent-ops facility beyond inference). Missing evidence gives "unresolved", not "failed". See
  [L6](layers/l6-managed-agent-platform.md).

## Evidence levels
| level | meaning |
|---|---|
| VERIFIED | The writing agent read the claim in a primary source (vendor docs, repository, spec, paper, datasheet) on the access date given. |
| SECONDARY | The claim comes from news, a blog or another third party. |
| MARKETING | A vendor claim with no technical document behind it. |
| UNVERIFIED | The source could not be loaded (404, block, timeout) or no source was found. |

Every capability row names its source URL and access date. "VERIFIED" means an AI agent read the page on that
day; it does not mean a human checked it. Products in this field are renamed, merged and deprecated often: read the
date on each claim.

## How it was produced (agent chain)
| step | who | what |
|---|---|---|
| 1 | Lead (Claude Fable 5.2) | Refined the taxonomy, fixed the slug registry, wrote the briefs, hub, vendor pages, integration checks, citation spot-checks. |
| 2 | 6 area leads (Claude Opus 5.5) | One per layer group (L0-L2, L3, L4-L5, L6, L7-L9, L10-L16). Wrote layer pages and compare pages, split product lists into slices, reviewed the researchers' pages. |
| 3 | Researchers (Claude Sonnet 5.5), 4-5 per area | Wrote the product pages from primary sources. |
| 4 | URL checkers (Claude Haiku 5.5), 1 per area | Fetched every cited URL and listed non-200 answers. |
| 5 | Lead | Broken-link check, frontmatter check, duplicate check, 15+ citation spot-checks. |

All agents ran on 2026-12-08 with web access. No human edited the pages before publication. Known weak spots and
open questions are listed at the end of the [hub page](README.md).

## How to correct a page
Each claim has a source and a date. If a claim is wrong or stale, replace the row with the new fact, a primary
source URL and the new access date, and keep the evidence level honest.
