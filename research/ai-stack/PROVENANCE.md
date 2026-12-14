# Provenance: AI stack snapshot

**What:** a map of the AI stack as it stood on **2026-12-08**. It has 17 layers (L0 end-user surface down to L16 silicon), 220 product pages, 28 same-layer comparison pages (including 6 pricing comparisons), 14 vendor pages, a pricing hub and a meters glossary. The 283 Markdown files are brought over from https://wiki.verdantbloom.bar/ai-stack/.

**Who:** machine-assisted research commissioned and reviewed by @3x3xX3N0N. AI agents read the sources and wrote the pages; [about.md](about.md) records the agent chain and method.

**Licence:** contributed under **0BSD**. That is compatible with this repository's MIT licence, so the files can be reused, changed or relicensed without attribution.

## How to read the evidence
Every capability row gives a source URL, an access date and one of these levels:

| level | meaning |
|---|---|
| VERIFIED | An AI agent read the claim in a primary source (vendor docs, repository, spec, paper, datasheet) on the access date. **Not a human check.** |
| SECONDARY | News, a blog or another third party. |
| MARKETING | A vendor claim with no technical document behind it. |
| UNVERIFIED | The source failed to load (404, block, timeout) or none was found. It never means "not supported". |

Products in this field are renamed, merged and retired often. Read the date on each claim, and re-check a citation before relying on it.

## Rules the pages follow
- **One primary layer per product.** Other layers where it ships a separate component are listed in `also_layers`.
- **Compare only within a layer.** A protocol (L4), a framework (L3) and a model API (L7) stack on each other; they are not alternatives.
- **A vendor is a group of products, never a row in a comparison.**
- **L6 managed agent platform is a tested label.** It applies the three-test definition in pick-your-ai-cloud-agents `docs/platform-comparison-scope.md` (cloud-agents#19). Missing evidence gives "unresolved", not "failed".

## Changes from the live wiki
- `[[wiki links]]` were converted to relative Markdown links (4,509 links, all resolve). `index.md` is renamed `README.md` so GitHub shows it.
- No content changes. Slugs keep old product names and titles show current ones.
- Not included: raw pricing pulls, agent run logs and drafts.

## What's next
- **Round 2** (planned for the week of 2026-12-14) adds this PR's missing pages: consumer GPUs (L16), AMD GPU ISA (L15), Slurm/Kata/GPU Operator (L13), more L14 providers, and vendor pages for Cognition, IBM, Alibaba, ClickHouse and the Linux Foundation/AAIF. It also fills out 8 thin pages and re-checks blocked low-layer sources in a real browser.
- How the stack layers (L0–L16) map to the contract tiers (T0–T6) is proposed in [Knowledge-Base#60](https://github.com/Pick-Your-AI/Knowledge-Base/pull/60). Adding a `stack_layer` field to the component registry is proposed in [#582](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/582).
