---
title: HBM (High Bandwidth Memory: HBM3, HBM3E, HBM4)
layer: L16
also_layers: []
role: hardware
operated_by: hybrid
license: proprietary (JEDEC standard; memory products are made by SK hynix, Samsung, Micron)
maturity: HBM3 and HBM3E in volume use; HBM4 standard published 2025-04-16 (JEDEC via Business Wire, SECONDARY), production reported from Feb 2026 (SECONDARY); accessed 2026-12-08
vendor: JEDEC
---
# HBM (High Bandwidth Memory: HBM3, HBM3E, HBM4)

HBM is stacked DRAM that sits on the same package as an accelerator die and talks to it over a very wide interface. It is an industry standard defined by JEDEC (the standards body), and manufactured by SK hynix, Samsung and Micron. It is a component inside accelerators, not a product you buy alone or a system memory type like DDR. "HBM3E" is an enhanced HBM3 generation sold by the makers; the JEDEC document for HBM3 is JESD238, and HBM4 is JESD270-4.

## Where it sits
- Layer: [L16 Silicon and hardware](../layers/l16-silicon-hardware.md)
- Used by: [NVIDIA H100/H200](nvidia-h100.md), [NVIDIA Blackwell](nvidia-blackwell.md), [AMD Instinct](amd-instinct.md), [Google TPU](google-tpu.md), [AWS Trainium](aws-trainium.md), [Intel Gaudi](intel-gaudi.md) (which uses HBM2e)
- Software: invisible to software; the accelerator's memory size and bandwidth are what [L12](../layers/l12-gpu-runtime-compiler.md) runtimes see
- Alternatives (same layer, different memory): unified LPDDR memory, as in [Apple silicon](apple-silicon.md) (lower bandwidth, larger capacity per dollar)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| HBM3 standard | JESD238 published 2022-01-27; up to 6.4 Gb/s per pin, 819 GB/s per device; 16 independent channels; up to 16-high stacks, 64 GB | SECONDARY (JEDEC release via Business Wire/press, JEDEC site returned 403) | https://www.businesswire.com/news/home/20220127005320/en/JEDEC-Publishes-HBM3-Update-to-High-Bandwidth-Memory-HBM-Standard (search snippet, 2026-12-08) |
| HBM4 standard | JESD270-4 published 2025-04-16; up to 8 Gb/s over a 2048-bit interface, about 2 TB/s per stack; 32 channels; 4- to 16-high; up to 64 GB per cube | SECONDARY | https://businesswire.com/news/home/20250416843598/en/ (search snippet, 2026-12-08) |
| HBM3E in products | H200: 141 GB HBM3e at 4.8 TB/s; MI355X: 288 GB HBM3E at 8 TB/s; B200: 180 GB per GPU (DGX B200 8x total 1,440 GB HBM3e) | VERIFIED | https://www.nvidia.com/en-us/data-center/h200/ , https://www.amd.com/en/products/accelerators/instinct/mi350/mi355x.html (2026-12-08) |
| HBM4 in products | AMD MI455X: 432 GB (12 stacks) HBM4 at 23.3 TB/s | VERIFIED | https://www.amd.com/en/products/accelerators/instinct/mi400.html (2026-12-08) |
| HBM3 in products | H100 SXM: 80 GB HBM3 at 3.35 TB/s; MI300X: 192 GB HBM3 at 5.3 TB/s | VERIFIED | https://www.nvidia.com/en-us/data-center/h100/ (2026-12-08) |
| Makers | SK hynix, Samsung, Micron. Reported Feb 2026: Samsung said it began HBM4 mass production; Micron said high-volume HBM4 production started | SECONDARY | https://www.theregister.com/2026/02/13/samsung_and_micron_start_shipping/ (search snippet, 2026-12-08) |
| Standard doc number mix-up | One press piece calls HBM4 "JESD238"; the Business Wire release names JESD270-4 | SECONDARY | https://www.tomshardware.com/pc-components/ram/jedec-finalizes-hbm4-memory-standard-with-major-bandwidth-and-efficiency-upgrades (search snippet, 2026-12-08) |
| Packaging | HBM is placed beside the logic die on an interposer (e.g. CoWoS-L is named for MI455X); stack counts per product appear on vendor pages | VERIFIED (MI455X: 12 stacks, CoWoS-L) | https://www.amd.com/en/products/accelerators/instinct/mi400.html (2026-12-08) |

## Limits and gotchas
- JEDEC's own site blocked automated access (HTTP 403), so JEDEC figures come from press copies of its release, not the spec text. Treat them as SECONDARY.
- "Per-device" and "per-stack" bandwidth differ from accelerator totals (which multiply by stack count); see the accelerator pages.
- HBM supply is limited and shared between a few makers; actual availability per accelerator was not researched.
- HBM3E and HBM4E speeds above JEDEC baseline are vendor products, not standard fixed numbers.
- Memory a framework reports can be lower than physical capacity (Google docs show 95 of 96 GiB on v5p).

## Run it locally?
Not applicable: HBM is soldered on-package and not a user-installable part. You get it only inside an accelerator.

## Pricing
Checked 2026-12-08 · pricing page: none. HBM is a component sold by SK hynix, Samsung and Micron to accelerator makers under supply contracts: no public list price; "contact sales" in effect. The JEDEC standard is not sold per use.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| HBM contract price per GB | Capacity of on-package memory bought by an accelerator maker | no public list price. SECONDARY: HBM3E about "$17-18/GB" and HBM4 about "$31-32/GB" for NVIDIA GPUs (Fubon Research estimate cited by TrendForce); Epoch AI's B200 cost model prices 192 GB of HBM3E at "$14 to $17 per GB", centred at $15 | per GB / per stack; volume contracts, often multi-quarter | SECONDARY | https://www.trendforce.com/research/download/RP260603TD3 , https://epoch.ai/data-insights/b200-cost-breakdown (search summaries, 2026-12-08) |
| HBM per accelerator (derived) | Memory content of one accelerator | MI355X 288 GB x $17 to $18 = $4,896 to $5,184; MI455X 432 GB x $31 to $32 = $13,392 to $13,824 (HBM4 estimate, applying the Fubon per-GB figures to capacities in the table above) | n/a | CALCULATED from SECONDARY | formula shown; capacities VERIFIED on AMD pages |
| JEDEC standard (JESD238 HBM3; JESD270-4 HBM4) | Right to read the interface specification | free: JEDEC says registration is free and most published standards are free to download (selected standards are "only available to non-members for a fee"); you register once. Journalism: "with registration, one can download". Standard text itself not read today (jedec.org returned 403 to automated fetch) | one-time free registration | SECONDARY (JEDEC subdomain login pages seen only via search) | https://www.servethehome.com/jedec-publishes-jesd238-hbm3-spec-for-next-gen-accelerators/ (search summary, 2026-12-08); jedec.org UNVERIFIED |

**Modifiers:** price trend (all SECONDARY, TrendForce): HBM3E contract prices rising amid tight supply in 2026 (late-2025 outlook was for a slight rise; Samsung and SK hynix reportedly planned a 20% HBM3E price hike for 2026); HBM4 premium over HBM3E "above 30%"; HBM contract prices could rise "70-140%" in 2027; some long-term agreements signed after 2Q26 include price ceilings.
**Free tier and credits:** none; standard document is free to download with registration.
**Tier gates:** JEDEC membership is for participating in standards work (not read); making HBM requires the memory makers' licences; accelerator makers buy at contract terms.
**Limits that act like prices:** allocation: HBM supply is sold out in advance in press accounts (not verified here); the three makers' capacity limits accelerator volumes; the same memory shortage raised DGX Spark's price (see [DGX Spark](dgx-spark.md), SECONDARY).
**Idle / hidden costs:** HBM cannot be bought alone; its cost sits inside accelerator prices. Share of accelerator cost (SECONDARY): Epoch AI component model puts memory at about 52% of B200 bill-of-materials cost (range 42-62%; a Q4 2025 snapshot shows 63%); Wing VC: about 52% of B200, 58% of B300, roughly 62% for Rubin on early guidance, versus about 20% on A100. These are cost-of-build shares, not shares of the selling price.
**Scenario S1/S2:** n/a. **S3:** n/a (HBM is not a purchasable unit). **S4:** = S3 (n/a).
**Price history (last 12 months):** SECONDARY direction only: HBM3E outlook flipped from price decline (Aug 2025 TrendForce bulletin) to increases for 2026; no per-stack dated series found. Wayback not checked.

## Sources
- https://www.businesswire.com/news/home/20220127005320/en/JEDEC-Publishes-HBM3-Update-to-High-Bandwidth-Memory-HBM-Standard (search snippet, SECONDARY)
- https://www.trendforce.com/research/download/RP260603TD3 and https://epoch.ai/data-insights/b200-cost-breakdown and https://epoch.ai/data-insights/ai-chip-component-cost-shares (search summaries 2026-12-08, SECONDARY, pricing and cost shares)
- https://www.servethehome.com/jedec-publishes-jesd238-hbm3-spec-for-next-gen-accelerators/ (search summary 2026-12-08, SECONDARY, free download with registration)
- https://businesswire.com/news/home/20250416843598/en/ (JEDEC HBM4 release, search snippet, SECONDARY)
- https://www.theregister.com/2026/02/13/samsung_and_micron_start_shipping/ (search snippet, SECONDARY)
- https://www.amd.com/en/products/accelerators/instinct/mi400.html (read, VERIFIED)
- https://www.nvidia.com/en-us/data-center/h200/ (read, VERIFIED)
- https://www.jedec.org/ (HTTP 403 on automated fetch, UNVERIFIED)
