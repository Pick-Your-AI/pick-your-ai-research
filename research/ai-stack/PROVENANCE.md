# Provenance: AI stack snapshot

**What:** a map of the AI stack as it stood on **2026-12-08**. It has 17 layers (L0 end-user surface down to L16 silicon), 219 product pages, 28 same-layer comparison pages (including 6 pricing comparisons), 14 vendor pages, a pricing hub and a meters glossary. The 282 Markdown files are brought over from https://wiki.verdantbloom.bar/ai-stack/.

**Who:** machine-assisted research commissioned and reviewed by @3x3xX3N0N. AI agents read the sources and wrote the pages; [about.md](about.md) records the agent chain and method.

**Licence:** contributed under **0BSD** by the author, @3x3xX3N0N. That is compatible with this repository's MIT licence. Full text: [LICENSE](LICENSE). The rights record is published on the original wiki: https://wiki.verdantbloom.bar/ai-stack/about.html#licence and https://wiki.verdantbloom.bar/ai-stack/LICENSE.txt. Quoted third-party passages are not covered; see [INHERITED_QUOTES.md](INHERITED_QUOTES.md).

## How to read the evidence
Every capability row gives a source URL, an access date and one of these levels:

| level | meaning |
|---|---|
| VERIFIED | An AI agent read the claim in a primary source (vendor docs, repository, spec, paper, datasheet) on the access date. **Not a human check.** |
| SECONDARY | News, a blog or another third party. |
| MARKETING | A vendor claim with no technical document behind it. |
| UNVERIFIED | The source failed to load (404, block, timeout) or none was found. It never means "not supported". |

**Grade mapping:** VERIFIED here means "source read by an agent". Under `docs/RESEARCH_WORKFLOW.md` and `GLOSSARY.md` it maps to `unverified`, so no row may be carried into a catalog or pricebook proposal at a higher grade without a human check.

**Dates:** the snapshot is dated 2026-12-08. Rows dated 2026-12-14 are the seven rows re-checked in the re-verification below; every other row keeps its 2026-12-08 access date.

Products in this field are renamed, merged and retired often. Read the date on each claim, and re-check a citation before relying on it.

## Rules the pages follow
- **One primary layer per product.** Other layers where it ships a separate component are listed in `also_layers`.
- **Compare only within a layer.** A protocol (L4), a framework (L3) and a model API (L7) stack on each other; they are not alternatives.
- **A vendor is a group of products, never a row in a comparison.**
- **L6 managed agent platform is a tested label.** It applies the three-test definition in pick-your-ai-cloud-agents `docs/platform-comparison-scope.md` (cloud-agents#19). Missing evidence gives "unresolved", not "failed".

## Re-verification (2026-12-14)
Seven rows were labelled VERIFIED on the strength of search snippets: Arize Phoenix (2), LangSmith (1), Braintrust (3) and PTX (1). Each cited page was fetched again and re-checked. Supported facts stay VERIFIED with the new date and the current URL where the page had moved. Unsupported parts were removed, marked unknown, or split into an UNVERIFIED row. Corrections: OpenInference's licence is Apache-2.0 (was "unknown"), and LangSmith's docs no longer conflict on v0.15/v0.16. Two summary lines that depended on these rows were updated.

## Changes from the live wiki
- `[[wiki links]]` were converted to relative Markdown links (4,478 links, all resolve). `index.md` is renamed `README.md` so GitHub shows it.
- No content changes. Slugs keep old product names and titles show current ones.
- Not included: raw pricing pulls, agent run logs and drafts.

## What's next
- **Round 2** will come in a separate follow-up PR after this snapshot merges. It adds the missing pages: consumer GPUs (L16), AMD GPU ISA (L15), Slurm/Kata/GPU Operator (L13), more L14 providers, and vendor pages for Cognition, IBM, Alibaba, ClickHouse and the Linux Foundation/AAIF. It also fills out 8 thin pages and re-checks blocked low-layer sources in a real browser.
- How the stack layers (L0–L16) map to the contract tiers (T0–T6) is proposed in [Knowledge-Base#60](https://github.com/Pick-Your-AI/Knowledge-Base/pull/60). Adding a `stack_layer` field to the component registry is proposed in [#582](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/582).
