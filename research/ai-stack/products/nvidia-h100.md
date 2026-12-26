---
title: NVIDIA H100 / H200 (Hopper)
layer: L16
also_layers: []
role: hardware
operated_by: hybrid
license: proprietary
maturity: GA, shipping; successors are Blackwell and Vera Rubin (NVIDIA product pages, accessed 2026-12-08)
vendor: NVIDIA
---
# NVIDIA H100 / H200 (Hopper)

H100 and H200 are NVIDIA's Hopper-generation data-centre GPUs. H200 is the same Hopper compute die with larger and faster memory. NVIDIA sells them as SXM modules (HGX/DGX systems), PCIe cards and NVL variants; cloud providers rent them. This page covers the chip and cards, not the instruction set ([L15](../layers/l15-isa-machine-code.md), see [PTX](ptx.md)), not the software, and not any cloud that rents them.

## Where it sits
- Layer: [L16 Silicon and hardware](../layers/l16-silicon-hardware.md)
- Needs (L12): [CUDA](cuda.md) (driver at [L13](../layers/l13-driver-os-container.md))
- Memory: [HBM](hbm.md) (H100 HBM3, H200 HBM3e)
- Rented from: [Lambda Cloud](lambda-cloud.md), [RunPod](runpod.md), [Modal](modal.md), [AWS EC2](aws-ec2.md), [Google Compute Engine](google-compute-engine.md), [Azure VMs](azure-vms.md), [CoreWeave](coreweave.md); bought via NVIDIA partner systems
- Alternatives (same layer): [AMD Instinct](amd-instinct.md), [Intel Gaudi](intel-gaudi.md), [NVIDIA Blackwell](nvidia-blackwell.md) (newer generation)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Process | "over 80 billion transistors using a cutting edge TSMC 4N process" (Hopper) | VERIFIED | https://www.nvidia.com/en-us/data-center/technologies/hopper-architecture/ (2026-12-08) |
| H100 SXM | 80 GB, 3.35 TB/s, TDP up to 700 W (configurable), NVLink 900 GB/s, FP8 Tensor Core 3,958 TFLOPS (with sparsity) | VERIFIED | https://www.nvidia.com/en-us/data-center/h100/ (2026-12-08) |
| H100 NVL (PCIe) | 94 GB, 3.9 TB/s, TDP 350-400 W (configurable), NVLink 600 GB/s, PCIe Gen5 128 GB/s; page notes "188GB HBM3" for an NVLink-bridged pair | VERIFIED | https://www.nvidia.com/en-us/data-center/h100/ (2026-12-08) |
| H200 SXM | 141 GB HBM3e, 4.8 TB/s, TDP up to 700 W; "first GPU to offer" HBM3e per NVIDIA | VERIFIED (spec); MARKETING ("first") | https://www.nvidia.com/en-us/data-center/h200/ (2026-12-08) |
| H200 NVL (PCIe) | 141 GB, 4.8 TB/s, TDP up to 600 W; 2- or 4-way NVLink bridge 900 GB/s per GPU | VERIFIED | https://www.nvidia.com/en-us/data-center/h200/ (2026-12-08) |
| Precisions | BF16/FP16 1,979 TFLOPS, FP8 and INT8 3,958 (SXM, with sparsity); Transformer Engine mixes FP8 and 16-bit | VERIFIED | https://www.nvidia.com/en-us/data-center/h100/ (2026-12-08) |
| Partitioning | Multi-Instance GPU: up to 7 MIGs (10 GB each on H100 SXM; 18 GB on H200 SXM) | VERIFIED | https://www.nvidia.com/en-us/data-center/h100/ , /h200/ (2026-12-08) |
| Confidential computing | Listed as supported on H200 | VERIFIED | https://www.nvidia.com/en-us/data-center/h200/ (2026-12-08) |

## Limits and gotchas
- NVIDIA's headline TFLOPS figures are "with sparsity"; dense throughput is about half (the page's footnote marks sparsity).
- Same name, different parts: SXM, PCIe and NVL variants differ in memory (80/94/141 GB), bandwidth and TDP, so always check which one a cloud gives you.
- Packaging detail beyond "TSMC 4N" (CoWoS, HBM stack count) was not stated on the pages read: unknown here.
- Export restrictions and availability not researched.
- Software is NVIDIA's [CUDA](cuda.md) stack; code written to it does not run unchanged on AMD or TPU.

## Run it locally?
Buyable, but not a desktop part: SXM modules ship in HGX/DGX servers, and PCIe cards (H100 NVL, H200 NVL) go into servers with enough power and cooling (350-700 W per GPU). Most people rent them from a GPU cloud instead.

## Pricing
Checked 2026-12-08 · pricing page: no public list price (NVIDIA publishes none; sold via OEM/partner systems: "contact sales"). Cloud rates read on https://lambda.ai/pricing , https://www.runpod.io/pricing , https://www.coreweave.com/pricing
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Purchase: one H100 80 GB card/module | Owning the accelerator | no public list price; SECONDARY estimates: about $25,000 to $35,000 per GPU (secondary market guide), SXM $32,000 to $40,000 and PCIe $28,000 to $34,000 (another guide), new 80 GB about $31,000 (Aug 2026 guide). Pages seen only as search snippets. | SXM modules ship only in 8-GPU HGX/DGX servers; PCIe/NVL cards can be bought singly; per-GPU number is a split estimate | SECONDARY | https://intuitionlabs.ai/articles/data-center-gpu-prices , https://www.cloudzero.com/blog/h100-gpu-cost/ (2026-12-08) |
| Lambda on-demand, H100 SXM, per GPU-hour | Renting one GPU | "$4.89" (1x) down to "$4.59" (8x HGX H100); H100 PCIe "$3.79" | per GPU-hour; row labels GPU count by instance size (count mapping to price is by table order, not re-checked) | VERIFIED | https://lambda.ai/pricing (2026-12-08) |
| RunPod on-demand, per GPU-hour | Renting one GPU | H100 SXM "Community Cloud $2.69/hr, Secure Cloud $4.39/hr"; H100 PCIe "Community Cloud $1.99/hr, Secure Cloud $2.89/hr"; H200 "Community Cloud $3.59/hr, Secure Cloud $5.29/hr"; "billed per second with no commitment" | per second | VERIFIED | https://www.runpod.io/pricing (2026-12-08) |
| CoreWeave on-demand, HGX H100 8-GPU node, per hour | Renting 8 GPUs | "On-Demand Price: $64.56 / Hour"; per GPU 64.56 / 8 = $8.07 (CALCULATED; page shows $8.07 as another price tile); HGX H200 $65.12 per node = $8.14 per GPU | per node hour | VERIFIED (node), CALCULATED (per GPU) | https://www.coreweave.com/pricing (2026-12-08) |
| Electricity | Running cost | H100 SXM 700 W: 0.700 x 720 x $0.10 = $50.40/month; NVL 350-400 W: $25.20 to $28.80/month | per kWh | CALCULATED (TDP VERIFIED on the NVIDIA page) | https://www.nvidia.com/en-us/data-center/h100/ (2026-12-08) |

**Modifiers:** CoreWeave spot: "Spot Price: $22.24 / Hour" per 8-GPU HGX H100 node = $2.78 per GPU (CALCULATED), H200 spot $23.68 per node = $2.96 per GPU. RunPod Community vs Secure Cloud differ by up to 63 percent (H100 SXM $2.69 vs $4.39). AWS p5 (8x H100) and Google/Azure rates not read: UNVERIFIED.
**Free tier and credits:** none from NVIDIA (hardware). Cloud credits not checked.
**Tier gates:** SXM only in HGX/DGX systems (8 GPUs, minimum 8-GPU server); NVLink/NVSwitch scale needs those systems; Confidential computing listed on H200 only per this page's capabilities.
**Limits that act like prices:** Export controls: BIS final rule effective 2026-01-15 changed license review for H200 and AMD MI325X-class chips to China and Macau from "presumption of denial" to case-by-case (summaries from Mayer Brown and BIS press release via search, SECONDARY; https://www.govinfo.gov/content/pkg/FR-2026-01-15/html/2026-00789.htm , not read in full); a companion proclamation imposes a 25% tariff on covered advanced chip imports for customers outside the US (SECONDARY). Allocation/lead times: not researched.
**Idle / hidden costs:** the card needs a host server (not in the card price), 350-700 W power, rack space, and cooling (air for PCIe/NVL; SXM HGX servers usually air or liquid by OEM design; not stated on the page read). Cloud: Lambda page states "No egress fees"; RunPod storage billed separately (not checked).
**Break-even (CALCULATED from SECONDARY purchase price; host server and power ignored):** $25,000 / $2.69 (RunPod Community) = 9,294 h (12.9 months 24x7); $40,000 / $2.69 = 14,870 h; $25,000 / $4.59 (Lambda 8x) = 5,447 h; $40,000 / $4.59 = 8,715 h.
**Scenario S1/S2:** n/a. **S3 (one H100, 720 h):** (a) cloud: RunPod Community $2.69 x 720 = $1,936.80; Lambda 1x H100 SXM $4.89 x 720 = $3,520.80 (CALCULATED from VERIFIED; the $4.59 rate needs an 8-GPU instance, so it is not a one-accelerator price - lead review fix 2026-12-08). (b) owned: ($25,000 / 36) + $50.40 = $744.84 to ($40,000 / 36) + $50.40 = $1,161.51 per month (CALCULATED from SECONDARY; per-GPU price is an estimate because SXM is sold in 8-GPU servers; excludes host, networking, cooling, staff). **S4:** = S3.
**Price history (last 12 months):** 2025-12-04 -> 2026-12-08 | Lambda on-demand H100 SXM 1x "$3.29" -> "$4.89" per GPU-hour, 8x "$2.99" -> "$4.59", H100 PCIe "$2.49" -> "$3.79" | https://web.archive.org/web/20251204180046/https://lambda.ai/pricing (VERIFIED-ARCHIVE, read by lead 2026-12-08). 2025-12-16 -> 2026-12-08 | CoreWeave HGX H100 node "$49.24 / Hour" -> "$64.56 / Hour"; HGX H200 "$50.44" -> "$65.12" | https://web.archive.org/web/20251216064621/https://www.coreweave.com/pricing (VERIFIED-ARCHIVE). Cloud H100 rental rose about 31 to 53 percent in 12 months (CALCULATED: 4.89/3.29 = 1.49; 4.59/2.99 = 1.54; 64.56/49.24 = 1.31). Purchase price: no vendor page to check.

## Sources
- https://www.nvidia.com/en-us/data-center/h100/ (read 2026-12-08, VERIFIED)
- https://lambda.ai/pricing , https://www.runpod.io/pricing , https://www.coreweave.com/pricing (read 2026-12-08, VERIFIED, cloud rates)
- https://intuitionlabs.ai/articles/data-center-gpu-prices , https://www.cloudzero.com/blog/h100-gpu-cost/ (2026-12-08, SECONDARY, purchase estimates; search snippets only)
- https://www.govinfo.gov/content/pkg/FR-2026-01-15/html/2026-00789.htm and https://www.mayerbrown.com/insights/publications/2026/01/administration-policies-on-advanced-ai-chips-codified (2026-12-08, SECONDARY via search summary)
- https://www.nvidia.com/en-us/data-center/h200/ (read 2026-12-08, VERIFIED)
- https://www.nvidia.com/en-us/data-center/technologies/hopper-architecture/ (read 2026-12-08, VERIFIED)
- https://web.archive.org/web/20251204180046/https://lambda.ai/pricing (read 2026-12-08, VERIFIED-ARCHIVE, price history)
- https://web.archive.org/web/20251216064621/https://www.coreweave.com/pricing (read 2026-12-08, VERIFIED-ARCHIVE, price history)
