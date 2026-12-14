---
title: NVIDIA Vera Rubin (Rubin GPU, Vera CPU, NVL72)
layer: L16
also_layers: []
role: hardware
operated_by: hybrid
license: proprietary
maturity: ramping into production per NVIDIA (vendor page, "preliminary" specs, accessed 2026-12-08); volume timing H2 2026 per Tom's Hardware (SECONDARY); cloud availability dates unknown
vendor: NVIDIA
---
# NVIDIA Vera Rubin (Rubin GPU, Vera CPU, NVL72)

Vera Rubin is NVIDIA's data-centre platform after Blackwell: Rubin GPUs, Vera Arm CPUs (custom "Olympus" cores) and a sixth-generation NVLink fabric, sold first as the rack-scale Vera Rubin NVL72 (72 Rubin GPUs and 36 Vera CPUs). It is sold through NVIDIA and system partners; it is not a cloud service. NVIDIA labels its specification table preliminary, so every figure on this page may change.

## Where it sits
- Layer: [L16 Silicon and hardware](../layers/l16-silicon-hardware.md)
- Needs (L12): [CUDA](cuda.md) (version requirement not read: unknown)
- Memory: [HBM](hbm.md) (HBM4)
- Get it: NVIDIA sales and partners; cloud offerings not confirmed in sources read
- Alternatives (same layer): [AMD Instinct](amd-instinct.md) MI400 and Helios, [Google TPU](google-tpu.md) Ironwood; predecessor [NVIDIA Blackwell](nvidia-blackwell.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Rubin GPU memory | 288 GB HBM4 per GPU at 19.2 TB/s (this regional page); other NVIDIA regional pages and press cite 22 TB/s | VERIFIED (page) with regional discrepancy | https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/ (2026-12-08) |
| NVL72 rack | 72 Rubin GPUs, 36 Vera CPUs; 20.7 TB HBM4; 1,400 TB/s on the page read (1,580 TB/s on other regional pages per search summary); NVLink 216 TB/s (260 TB/s elsewhere) | VERIFIED (page) with discrepancy | https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/ (2026-12-08) |
| Per-GPU compute | NVFP4 inference 50 PFLOPS (sparse); NVFP4 training 35 PFLOPS, FP8/FP6 17.5, BF16 4 PFLOPS (dense, as footnoted) | VERIFIED | https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/ (2026-12-08) |
| Superchip | 2 Rubin GPUs + 1 Vera CPU; 576 GB HBM4; up to 1.5 TB LPDDR5X; NVLink-C2C 1.8 TB/s | VERIFIED | same page (2026-12-08) |
| CPU | 88 custom NVIDIA Olympus cores (176 threads) per Vera CPU | VERIFIED | same page (2026-12-08) |
| Status | NVIDIA says Vera Rubin is ramping into full production; Tom's Hardware (CES report) expected volume of NVL72 in H2 2026 | SECONDARY | https://tomshardware.com/pc-components/gpus/nvidia-launches-vera-rubin-nvl72-ai-supercomputer-at-ces-promises-up-to-5x-greater-inference-performance-and-10x-lower-cost-per-token-than-blackwell-coming-2h-2026 (search snippet, 2026-12-08) |
| HBM4 speed dispute | ServeTheHome reported NVIDIA revised Rubin HBM4 speed targets; the page's numbers differ by region | SECONDARY | https://servethehome.com/nvidia-updates-rubin-gpu-specs-as-first-production-hardware-arrives (search snippet, 2026-12-08) |
| Cost claims | "one-fourth the GPUs" for training and "one-tenth the cost per million tokens" vs Blackwell | MARKETING | https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/ (via search summary, 2026-12-08) |

## Limits and gotchas
- Specs are labelled preliminary by NVIDIA and differ between regional pages (e.g. 19.2 vs 22 TB/s per GPU); do not quote one number without the page.
- NVFP4 inference figures are sparse; training figures are dense per the page's footnotes. Do not mix them.
- Per-GPU TDP and process node were not on the page read: unknown.
- The nvidia.com navigation also lists an "LPX" inference product; not researched.
- This is a rack-scale product bought through sales; no per-GPU card is documented here.

## Run it locally?
No. It is a liquid-cooled rack system for data centres. Access will come through NVIDIA partners and clouds when offered; no cloud launch date was confirmed here.

## Pricing
Checked 2026-12-08 · pricing page: none; NVIDIA publishes no price for Vera Rubin ("not yet priced" by the vendor; sold via NVIDIA and partners, i.e. contact sales). Page: https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Purchase: Vera Rubin NVL72 rack | Owning 72 Rubin GPUs + 36 Vera CPUs (liquid-cooled rack) | no public list price. SECONDARY: "quoted at $5 million - $7 million per unit" (Tom's Hardware, many are ODM prices without a proper warranty); BofA estimate about "$6 million per rack" (Blackwell "around $3 million"); the same Tom's Hardware headline says "as much as USD 8.8 million apiece"; Wccftech: memory bill over $2 million of $7.8 million total | minimum purchasable = one NVL72 rack | SECONDARY | https://www.tomshardware.com/tech-industry/artificial-intelligence/price-of-nvidias-vera-rubin-nvl72-racks-skyrockets-to-as-much-as-usd8-8-million-apiece-but-server-makers-margins-will-be-tight-nvidia-is-moving-closer-to-shipping-entire-full-scale-systems (search summary, 2026-12-08) |
| Per-GPU equivalent | Owning one Rubin GPU's share of a rack | $5,000,000 / 72 = $69,444 to $7,000,000 / 72 = $97,222 (CALCULATED from SECONDARY); BofA $6,000,000 / 72 = $83,333; Wccftech separately puts the GPU-only cost near $55,000 per GPU | n/a: no single-GPU product | CALCULATED from SECONDARY | same (2026-12-08) |
| Cloud on-demand per GPU-hour | Renting | no Rubin rate on Lambda, RunPod or CoreWeave pages read today (CoreWeave lists GB200/GB300 NVL72 and HGX B200/B300 only) | n/a | VERIFIED absence on the pages read (not an exhaustive search) | https://www.coreweave.com/pricing , https://lambda.ai/pricing , https://www.runpod.io/pricing (2026-12-08) |
| Electricity | Running cost | per-GPU or rack power not on the page read: UNVERIFIED | n/a | UNVERIFIED | n/a |

**Availability (vendor statement, quoted):** page headline "NVIDIA Vera Rubin Ramps Into Full Production to Power Agentic AI Factories Worldwide" and text "The NVIDIA Vera Rubin is ramping into full production, with Taiwan's top server makers and global supply chain leaders manufacturing at scale and shipping Vera Rubin-based systems" (https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/ , 2026-12-08, VERIFIED; the page also has an "Available Now" label whose target was not checked). SECONDARY: reports of full production on 2026-07-21 and shipments to customers including OpenAI (GCN, 2026-08-04, search summary); NVIDIA reportedly warned large customers of 15% price hikes on Grace Blackwell and Vera Rubin systems (Tom's Hardware, search summary).
**Modifiers:** none published.
**Free tier and credits:** none.
**Tier gates:** rack-scale only via sales; liquid-cooled.
**Limits that act like prices:** allocation to the largest buyers (lead times not researched); export controls on Rubin not researched: UNVERIFIED.
**Idle / hidden costs:** data-centre power/cooling build-out, networking, warranty (many quotes are ODM prices without a proper warranty).
**Scenario S1/S2:** n/a. **S3 (one accelerator, 720 h):** (a) cloud: n/a (no rate found). (b) owned: $83,333 / 36 = $2,314.81 per month before electricity and facility (CALCULATED from SECONDARY, BofA-based per-GPU split; range $69,444 to $97,222 gives $1,929.01 to $2,700.62). **S4:** = S3.
**Price history (last 12 months):** not priced by vendor; secondary reports show quotes rising (rack quotes $5M to $7M, up to $8.8M).

## Sources
- https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/ (read 2026-12-08, VERIFIED)
- https://www.tomshardware.com/tech-industry/artificial-intelligence/price-of-nvidias-vera-rubin-nvl72-racks-skyrockets-to-as-much-as-usd8-8-million-apiece-but-server-makers-margins-will-be-tight-nvidia-is-moving-closer-to-shipping-entire-full-scale-systems (search summary, SECONDARY, rack price)
- https://gcn.com/nvidia-vera-rubin-chips-begin-shipping/20421/ (search summary, SECONDARY, shipping)
- https://tomshardware.com/pc-components/gpus/nvidia-launches-vera-rubin-nvl72-ai-supercomputer-at-ces-promises-up-to-5x-greater-inference-performance-and-10x-lower-cost-per-token-than-blackwell-coming-2h-2026 (search snippet, SECONDARY)
- https://servethehome.com/nvidia-updates-rubin-gpu-specs-as-first-production-hardware-arrives (search snippet, SECONDARY)
