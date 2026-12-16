---
title: NVIDIA Blackwell (B200, GB200, B300/GB300)
layer: L16
also_layers: []
role: hardware
operated_by: hybrid
license: proprietary
maturity: GA, shipping (B200 offered by Lambda, RunPod and Modal; GB300 NVL72 sold via NVIDIA sales; vendor pages accessed 2026-12-08)
vendor: NVIDIA
---
# NVIDIA Blackwell (B200, GB200, B300/GB300)

Blackwell is NVIDIA's data-centre GPU generation after Hopper. Parts: B200 (GPU in HGX/DGX B200 systems), GB200 (a Grace CPU plus two Blackwell GPUs on one board; 72 GPUs form the GB200 NVL72 rack), and Blackwell Ultra (B300, GB300). Sold as systems by NVIDIA and partners and rented by clouds. This page covers chips and rack systems only; the instruction set ([L15](../layers/l15-isa-machine-code.md)) and software are separate, and a cloud that rents it is a different product.

## Where it sits
- Layer: [L16 Silicon and hardware](../layers/l16-silicon-hardware.md)
- Needs (L12): [CUDA](cuda.md) (Modal's docs say B300 needs CUDA 13.1+)
- Memory: [HBM](hbm.md) (HBM3E)
- Rented from: [Lambda Cloud](lambda-cloud.md) (B200), [RunPod](runpod.md) (B200, B300), [Modal](modal.md) (B200, B300), [CoreWeave](coreweave.md)
- Alternatives (same layer): [AMD Instinct](amd-instinct.md) MI350 series, [Google TPU](google-tpu.md), [AWS Trainium](aws-trainium.md); previous generation [H100/H200](nvidia-h100.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Silicon | 208 billion transistors, custom TSMC 4NP process; two reticle-limited dies joined by a 10 TB/s chip-to-chip link | VERIFIED | https://www.nvidia.com/en-us/data-center/technologies/blackwell-architecture/ (2026-12-08) |
| B200 memory | DGX B200: 8 GPUs, 1,440 GB total HBM3e (so 180 GB per GPU), 64 TB/s aggregate bandwidth; NVLink 14.4 TB/s aggregate; system max ~14.3 kW | VERIFIED | https://www.nvidia.com/en-us/data-center/dgx-b200/ (2026-12-08) |
| GB200 NVL72 | 36 Grace CPUs + 72 Blackwell GPUs; 13.4 TB HBM3E at 576 TB/s; NVLink 130 TB/s; 17 TB LPDDR5X; per-superchip 372 GB HBM3E | VERIFIED | https://www.nvidia.com/en-us/data-center/gb200-nvl72/ (2026-12-08) |
| Low-precision formats | NVFP4 Tensor Core: 1,440 PFLOPS sparse / 720 dense per NVL72; FP8/FP6 720 PFLOPS sparse (dense is half of sparse) | VERIFIED | https://www.nvidia.com/en-us/data-center/gb200-nvl72/ (2026-12-08) |
| Blackwell Ultra (GB300 NVL72) | 72 Blackwell Ultra GPUs + 36 Grace CPUs, 20 TB GPU memory (about 288 GB per GPU by division), up to 576 TB/s, NVLink 130 TB/s, liquid cooled | VERIFIED | https://www.nvidia.com/en-us/data-center/gb300-nvl72/ (2026-12-08) |
| B300 in clouds | RunPod lists B300 as 288 GB, B200 as 180 GB | VERIFIED | https://docs.runpod.io/references/gpu-types (2026-12-08) |
| Per-GPU TDP | Not stated on the pages read: unknown | UNVERIFIED | n/a |
| Interconnect gen. | NVLink 5 named in the research plan; the 130 TB/s rack figure is stated, the generation label was not found on pages read | UNVERIFIED | https://www.nvidia.com/en-us/data-center/gb200-nvl72/ (2026-12-08) |

## Limits and gotchas
- Vendor figures are labelled "sparse | dense"; use the dense value (half) for realistic comparison.
- GB200/GB300 NVL72 are rack-scale, liquid-cooled systems (GB300 page says "fully liquid-cooled"); they are bought through sales, not as single cards.
- B200 "192 GB" appears in some press; NVIDIA's DGX B200 page implies 180 GB per GPU, which matches cloud listings.
- Needs recent CUDA (13.x for B300 per Modal docs), so older container images may not run.
- Arm CPU in GB200/GB300 (Neoverse V2, see [arm64](arm64.md)) means binaries must be arm64 on those systems.

## Run it locally?
Not practically. B200 needs an HGX/DGX server (~14 kW for DGX B200); NVL72 is a liquid-cooled rack. Rent from a GPU cloud, or look at smaller NVIDIA parts for desks.

## Pricing
Checked 2026-12-08 · pricing page: no public list price (NVIDIA: "contact sales" via partners/OEMs). Cloud rates read on https://lambda.ai/pricing , https://www.runpod.io/pricing , https://www.coreweave.com/pricing
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Purchase: B200 GPU (per-GPU estimate) | Owning the accelerator | no public list price. SECONDARY: "$30,000 to $50,000 per GPU" in most press (a stricter source says no reputable source quotes a US price for a single B200/B300 module; the band traces to a 2024 Jensen Huang remark of "between $30,000 and $40,000 per unit") | HGX B200 module sold inside 8-GPU servers | SECONDARY | search summary of intuitionlabs.ai/tomtunguz.com pages, 2026-12-08 |
| Purchase: 8x B200 server (per-GPU) | Owning a whole server | Lenovo 8x B200 system about $68,809 per GPU; DGX B200 quote from Broadberry about $70,269 per GPU (includes host, CPUs, networking, storage) | minimum purchasable = 8-GPU server | SECONDARY (search summary; quote pages not read) | search result 2026-12-08 |
| Purchase: GB200 NVL72 rack | Owning a 72-GPU liquid-cooled rack | BofA estimate: Blackwell rack "around $3 million per rack" (as reported by Tom's Hardware); 3,000,000 / 72 = $41,667 per GPU (CALCULATED from SECONDARY) | minimum = one rack, sold via sales | SECONDARY | https://www.tomshardware.com/tech-industry/artificial-intelligence/price-of-nvidias-vera-rubin-nvl72-racks-skyrockets-to-as-much-as-usd8-8-million-apiece-but-server-makers-margins-will-be-tight-nvidia-is-moving-closer-to-shipping-entire-full-scale-systems (search summary, 2026-12-08) |
| Lambda on-demand B200 SXM6, per GPU-hour | Renting one GPU | "$7.99" (smallest) down to "$7.69" (8x HGX B200); 1-Click Clusters (16+ GPUs): "$9.86", "$9.36", "$8.87" per GPU-hour on the cluster table, longer commits "Talk to our team" | per GPU-hour | VERIFIED | https://lambda.ai/pricing (2026-12-08) |
| RunPod on-demand B200, per GPU-hour | Renting one GPU | "Community Cloud $5.98/hr, Secure Cloud $8.99/hr"; "billed per second" | per second | VERIFIED | https://www.runpod.io/pricing (2026-12-08) |
| CoreWeave on-demand, per node-hour | Renting 8 GPUs (HGX) or a rack | HGX B200 "On-Demand Price: $115.04 / Hour" = $14.38 per GPU (CALCULATED /8); HGX B300 $150.40 = $18.80 per GPU; GB200 NVL72 "$55.08" (listed 4-GPU unit = $13.77 per GPU, CALCULATED); GB300 NVL72 "Contact sales" | per node hour | VERIFIED / CALCULATED | https://www.coreweave.com/pricing (2026-12-08) |
| Electricity | Running cost | DGX B200 system max about 14.3 kW (VERIFIED on NVIDIA page); per GPU share 14.3 / 8 = 1.79 kW incl. host; 1.79 x 720 x $0.10 = $128.70/month (CALCULATED) | per kWh | CALCULATED | https://www.nvidia.com/en-us/data-center/dgx-b200/ (2026-12-08) |

**Modifiers:** CoreWeave spot: HGX B200 "Spot Price: $40.08 / Hour" per node = $5.01 per GPU; HGX B300 spot $43.20 per node = $5.40 per GPU (CALCULATED). Spot not offered for GB200/GB300 ("N/A"). RunPod Community vs Secure: $5.98 vs $8.99. AWS/Google/Azure Blackwell rates not read: UNVERIFIED.
**Free tier and credits:** none from NVIDIA.
**Tier gates:** GB200/GB300 NVL72 are rack-scale and sold via sales only; fully liquid-cooled (GB300 page, per this wiki's capability table).
**Limits that act like prices:** allocation: Tom's Hardware (search summary) reports NVIDIA warning big customers of 15% price hikes on AI servers for Grace Blackwell and Vera Rubin systems (SECONDARY). Export controls: Blackwell parts above the BIS thresholds remain restricted for China; only H200 / MI325X-class chips were moved to case-by-case review in the Jan 2026 rule (SECONDARY, see [H100 page](nvidia-h100.md)).
**Idle / hidden costs:** liquid cooling, 14.3 kW per DGX B200 server, host servers and networking; cloud egress: Lambda states "No egress fees".
**Break-even (CALCULATED from SECONDARY):** $30,000 / $5.98 (RunPod Community) = 5,017 h; $50,000 / $5.98 = 8,361 h; DGX-class $70,269 / $5.98 = 11,751 h (about 16 months 24x7).
**Scenario S1/S2:** n/a. **S3 (one B200, 720 h):** (a) cloud RunPod Community $5.98 x 720 = $4,305.60; Lambda 1x B200 $7.99 x 720 = $5,752.80 (the $7.69 rate needs an 8-GPU instance - lead review fix 2026-12-08). (b) owned: $30,000 / 36 + $128.70 = $962.03 to $50,000 / 36 + $128.70 = $1,517.59; server-priced $70,269 / 36 + $128.70 = $2,080.62 per month (CALCULATED from SECONDARY; per-GPU price is an estimate because B200 is sold in 8-GPU servers; excludes cooling/staff). **S4:** = S3.
**Price history (last 12 months):** 2025-12-04 -> 2026-12-08 | Lambda on-demand B200 8x "$4.99" -> "$7.69" per GPU-hour (+54 percent, CALCULATED 7.69/4.99) | https://web.archive.org/web/20251204180046/https://lambda.ai/pricing (VERIFIED-ARCHIVE). 2025-12-16 -> 2026-12-08 | CoreWeave GB200 NVL72 (4-GPU unit) "$42.00 / Hour" -> "$55.08" | https://web.archive.org/web/20251216064621/https://www.coreweave.com/pricing (VERIFIED-ARCHIVE). Purchase price: no vendor page to check.

## Sources
- https://www.nvidia.com/en-us/data-center/gb200-nvl72/ (read 2026-12-08, VERIFIED)
- https://lambda.ai/pricing , https://www.runpod.io/pricing , https://www.coreweave.com/pricing (read 2026-12-08, VERIFIED, cloud rates)
- Purchase estimates: search summaries of intuitionlabs.ai, tomtunguz.com, Tom's Hardware (2026-12-08, SECONDARY)
- https://www.nvidia.com/en-us/data-center/gb300-nvl72/ (read 2026-12-08, VERIFIED)
- https://www.nvidia.com/en-us/data-center/dgx-b200/ (read 2026-12-08, VERIFIED)
- https://www.nvidia.com/en-us/data-center/technologies/blackwell-architecture/ (read 2026-12-08, VERIFIED)
- https://docs.runpod.io/references/gpu-types (read 2026-12-08, VERIFIED)
- https://web.archive.org/web/20251204180046/https://lambda.ai/pricing (read 2026-12-08, VERIFIED-ARCHIVE, price history)
- https://web.archive.org/web/20251216064621/https://www.coreweave.com/pricing (read 2026-12-08, VERIFIED-ARCHIVE, price history)
