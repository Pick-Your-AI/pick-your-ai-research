---
title: Pricing compared - L15 ISAs and L16 silicon/hardware
---
# Pricing compared: L15 ISAs and L16 silicon and hardware

Checked 2026-12-08. Prices are in USD and use US list prices or US regions unless the text says otherwise. At [L15](../layers/l15-isa-machine-code.md) the
"price" of an instruction set is its **licence**. At [L16](../layers/l16-silicon-hardware.md) it is a
**purchase price**, where the vendor publishes one, or a **cloud hour**. Most data-centre accelerators have
**no public list price**, so every purchase figure for them below is SECONDARY and anything computed from it is
"CALCULATED from SECONDARY". The full evidence is in each product page's "## Pricing" section.
Hubs: [Pricing hub](../pricing.md) · [Meters glossary](../meters-glossary.md).

## Meters
| product | meter (vendor's name) | function it measures | headline rate | evidence |
|---|---|---|---|---|
| [x86-64](../products/x86-64.md) | patent cross-licence (Intel-AMD, 2009) | right to build x86 CPUs | no public price; only Intel and AMD hold the public licence | VERIFIED (agreement exists; no price) |
| [Arm64](../products/arm64.md) | Arm Flexible Access / Total Access licence; architecture licence; royalty | right to use Arm cores / implement the ISA; per chip shipped | no amounts published; Flexible Access has "license fees due only when you tape-out" | VERIFIED (terms) / UNVERIFIED (amounts) |
| [RISC-V](../products/risc-v.md) | ISA licence; RISC-V International membership | right to implement (free); voting/participation | ISA $0 (CC-BY-4.0); membership $0 to "$250,000 (USD)" | VERIFIED |
| [PTX](../products/ptx.md) | CUDA Toolkit EULA | right to use the SDK, NVIDIA GPUs only | no fee term (free download) | VERIFIED (scope); $0 inferred |
| [SASS](../products/sass.md) | CUDA Toolkit EULA | same | no fee term | VERIFIED (scope); $0 inferred |
| [SPIR-V](../products/spir-v.md) | spec licence; Khronos membership; Adopter fee | use of the spec (free); participation; trademark conformance | spec "without fee or royalty"; membership $1,000 to "$90,000 per year" | VERIFIED |
| [NVIDIA H100/H200](../products/nvidia-h100.md) | GPU-hour ("PRICE/GPU/HR" Lambda; per-second RunPod; node-hour CoreWeave); purchase | renting / owning one GPU | RunPod H100 SXM Community "$2.69/hr"; purchase no public list price (SECONDARY $25k to $40k) | VERIFIED / SECONDARY |
| [NVIDIA Blackwell](../products/nvidia-blackwell.md) | GPU-hour; node-hour; rack purchase | same | RunPod B200 Community "$5.98/hr"; purchase SECONDARY $30k to $50k per GPU | VERIFIED / SECONDARY |
| [NVIDIA Vera Rubin](../products/nvidia-rubin.md) | rack purchase (NVL72) | owning 72 GPUs | no public price; SECONDARY $5M to $7M per rack; no cloud rate found | SECONDARY |
| [AMD Instinct](../products/amd-instinct.md) | purchase; GPU-hour (third-party clouds) | owning / renting | no public list price; MI300X cloud from $2.59 per GPU-hour (aggregator) | SECONDARY |
| [Intel Gaudi](../products/intel-gaudi.md) | 8-accelerator baseboard kit | owning 8 accelerators | "$125,000" per kit (2024 launch, press) | SECONDARY |
| [Google TPU](../products/google-tpu.md) | "per chip-hour" | renting one TPU chip | v5e "$1.20" per chip-hour (us-central1) | VERIFIED |
| [AWS Trainium](../products/aws-trainium.md) | EC2 instance-hour | renting an instance (trn1.2xlarge = 1 chip) | trn1.2xlarge "$1.34" per hour | VERIFIED |
| [Apple silicon](../products/apple-silicon.md) | one-off purchase (Mac Studio) | owning local compute | M5 Max "$2,499.00"; M5 Ultra 36/80 "$6,799.00" | VERIFIED |
| [DGX Spark](../products/dgx-spark.md) | one-off purchase | owning a GB10 desktop | "$3,999.00" (NVIDIA marketplace, Nov 2025 snapshot); SECONDARY $6,950 for 128 GB (Oct 2026) | VERIFIED-ARCHIVE / SECONDARY |
| [HBM](../products/hbm.md) | contract price per GB | memory inside an accelerator | no public list price; HBM3E about $17-18/GB, HBM4 about $31-32/GB | SECONDARY |

## Scenarios S1-S4
There are no tokens or sessions at this layer, so S1 and S2 are n/a for every product. S3 = one accelerator for 720
hours, priced two ways: (a) the cheapest cloud hour × 720; (b) owning it, with the purchase price spread over 36
months plus electricity at USD 0.10/kWh. S4 = S3, because this layer has no seats. ISAs and HBM: n/a in every column.

| product | S1 | S2 | S3 (a) cloud, 720 h | S3 (b) owned, per month | S4 | label |
|---|---|---|---|---|---|---|
| NVIDIA H100 SXM | n/a | n/a | $1,936.80 | $744.84 to $1,161.51 | = S3 | (a) CALCULATED; (b) CALCULATED from SECONDARY |
| NVIDIA B200 | n/a | n/a | $4,305.60 | $962.03 to $1,517.59 | = S3 | (a) CALCULATED; (b) CALCULATED from SECONDARY |
| NVIDIA Vera Rubin | n/a | n/a | n/a (no cloud rate found) | $2,314.81 + power (UNVERIFIED W) | = S3 | CALCULATED from SECONDARY |
| AMD MI300X | n/a | n/a | $1,864.80 | $331.78 to $470.67 | = S3 | CALCULATED from SECONDARY |
| AMD MI355X | n/a | n/a | $4,140.00 | $795.24 to $934.13 | = S3 | CALCULATED from SECONDARY |
| Intel Gaudi 3 | n/a | n/a | UNVERIFIED | $434.03 + power (UNVERIFIED W) | = S3 | CALCULATED from SECONDARY |
| Google TPU v5e | n/a | n/a | $864.00 (1-yr CUD $604.80) | n/a (cloud only) | = S3 | CALCULATED |
| AWS Trainium (Trn1) | n/a | n/a | $964.80 (1-yr RI $568.80) | n/a (cloud only) | = S3 | CALCULATED |
| Apple Mac Studio M5 Max | n/a | n/a | n/a (no M5 cloud) | $83.82 | = S3 | CALCULATED |
| Apple Mac Studio M5 Ultra 36/80 | n/a | n/a | n/a | $216.58 (512 GB config: $647.14) | = S3 | CALCULATED (512 GB: from SECONDARY) |
| DGX Spark | n/a | n/a | n/a (no GB10 cloud; Lambda A6000 is only a rough comparator: $784.80) | $128.36 at $3,999.00; $210.34 at $6,950 | = S3 | CALCULATED from VERIFIED-ARCHIVE / from SECONDARY |
| ISAs (x86-64, Arm64, RISC-V, PTX, SASS, SPIR-V), HBM | n/a | n/a | n/a | n/a | n/a | - |

### Workings
Electricity = watts / 1000 × 720 h × $0.10/kWh.
- **H100 SXM.** (a) RunPod Community "$2.69/hr" (VERIFIED, runpod.io/pricing): 2.69 × 720 = $1,936.80. Lambda's 1x H100 SXM rate, "$4.89", gives $3,520.80. (b) 700 W: 0.7 × 720 × 0.10 = $50.40. Price $25,000 to $40,000 (SECONDARY): 25,000 / 36 + 50.40 = $744.84; 40,000 / 36 + 50.40 = $1,161.51. Break-even: 25,000 / 2.69 = 9,294 h; 40,000 / 2.69 = 14,870 h.
- **B200.** (a) RunPod Community "$5.98/hr": 5.98 × 720 = $4,305.60. Lambda 1x "$7.99" gives $5,752.80. (b) Power is a per-GPU share of a DGX B200 at about 14.3 kW (VERIFIED, NVIDIA): 14.3 / 8 = 1.79 kW; 1.79 × 720 × 0.10 = $128.70, which includes the host. Price $30,000 to $50,000 (SECONDARY): 833.33 + 128.70 = $962.03; 1,388.89 + 128.70 = $1,517.59. Break-even: 30,000 / 5.98 = 5,017 h.
- **Vera Rubin.** BofA estimate of $6M per NVL72 rack (SECONDARY): 6,000,000 / 72 = $83,333 per GPU; 83,333 / 36 = $2,314.81. Power was not read.
- **MI300X.** (a) Aggregator low "$2.59" per GPU-hour (SECONDARY): 2.59 × 720 = $1,864.80. (b) 750 W gives $54.00; $10,000 to $15,000 (SECONDARY): 277.78 + 54 = $331.78; 416.67 + 54 = $470.67.
- **MI355X.** (a) Aggregator low $5.75 (SECONDARY): 5.75 × 720 = $4,140.00. (b) 1,400 W gives $100.80; $25,000 to $30,000: 694.44 + 100.80 = $795.24; 833.33 + 100.80 = $934.13.
- **Gaudi 3.** $125,000 / 8 = $15,625 per chip (SECONDARY, 2024); 15,625 / 36 = $434.03. TDP was not read, so power is excluded.
- **TPU v5e.** "$1.20" per chip-hour on demand, us-central1 (VERIFIED, cloud.google.com/tpu/pricing): 1.20 × 720 = $864.00. 1-year commitment "$0.84": 0.84 × 720 = $604.80. Other chips: Trillium 2.70 × 720 = $1,944.00; v5p 4.20 × 720 = $3,024.00; Ironwood 12.00 × 720 = $8,640.00. DWS Flex-start ($0.60 for v5e) is a capacity mode for short jobs, so it is not used for a 24/7 month.
- **Trainium.** trn1.2xlarge "$1.34" (1 chip, us-east-1, VERIFIED, trn1 instance page): 1.34 × 720 = $964.80. 1-year RI "$0.79": $568.80. 3-year RI "$0.4744": $341.57.
- **Apple.** M5 Max "$2,499.00", max 200 W: 2,499 / 36 = 69.42 + 14.40 = $83.82. M5 Ultra 36/80 "$6,799.00", max 385 W: 188.86 + 27.72 = $216.58. The 512 GB configuration at $22,299 (SECONDARY): 619.42 + 27.72 = $647.14.
- **DGX Spark.** 240 W: 0.24 × 720 × 0.10 = $17.28. At $3,999.00 (VERIFIED-ARCHIVE): 111.08 + 17.28 = $128.36. At $6,950 (SECONDARY): 193.06 + 17.28 = $210.34.

These owned figures cover the card or machine and its power only. They leave out the host server (for
accelerator cards), networking, cooling, space, staff and resale value, so they understate the real cost of
owning data-centre parts.

## What the pricing pages don't tell you
- **Idle billing on cloud chips.** "Charges for Cloud TPU accrue while a TPU node is in a READY state." (cloud.google.com/tpu/pricing, 2026-12-08). A TPU you are not using still bills until you delete it.
- **Spot prices that move.** "Spot prices are dynamic and can change up to once every 30 days" (same page). No Spot number is printed.
- **Minimums on rented Apple silicon.** "Billing for EC2 Mac instances is per second with a 24-hour minimum allocation period to comply with the Apple macOS Software License Agreement." (aws.amazon.com/ec2/instance-types/mac/, 2026-12-08)
- **Reservations paid upfront.** AWS Capacity Blocks for ML charge the whole reserved window upfront (the page's example lists "Instance-hours reserved: 192 instance-hours ... Charge for reservation"), used or not (aws.amazon.com/ec2/capacityblocks/pricing/, 2026-12-08).
- **Per-GPU rates that need a whole server.** Lambda's lowest H100 rate ("$4.59") applies only to the 8-GPU instance; one GPU costs "$4.89". CoreWeave prices the node: "NVIDIA HGX H100 On-Demand Price: $64.56 / Hour" for 8 GPUs (coreweave.com/pricing, 2026-12-08). H100/B200 SXM modules are only sold inside 8-GPU servers, and GB200/Vera Rubin only as NVL72 racks.
- **Same GPU, different cloud tier.** RunPod H100 SXM "Community Cloud $2.69/hr, Secure Cloud $4.39/hr" (runpod.io/pricing, 2026-12-08). The secure tier costs 63% more.
- **Tax not included.** Lambda: "* plus applicable sales tax/VAT/GST" (lambda.ai/pricing, 2026-12-08).
- **A free toolchain tied to one vendor's hardware.** CUDA EULA: "The SDK is licensed for you to develop applications only for use in systems with NVIDIA GPUs." (docs.nvidia.com/cuda/eula, 2026-12-08). This covers PTX and SASS.
- **An Arm licence you pay later.** Arm Flexible Access: "Low-cost access to Arm IP, tools, & support, with license fees due only when you tape-out" (arm.com, 2026-12-08). The fee amounts and per-chip royalties are not published.
- **A free spec, a paid logo.** SPIR-V is usable "without fee or royalty" (Khronos spec), but using a Khronos API trademark on a product needs the Adopter fee, e.g. Vulkan "$95,000" for members and "$120,000" for non-members (khronos.org/adopters, 2026-12-08).
- **Membership is optional.** RISC-V is free to implement under CC-BY-4.0. Membership runs from "$0 (USD)" for academic and non-profit members to "$250,000 (USD) for seats on both the Board + TSC" (riscv.org/membership, 2026-12-08).
- **Memory upgrades priced at purchase.** On Apple silicon, memory cannot be added later. The 512 GB Mac Studio step is reported at +$15,500 (SECONDARY, MacRumors). DGX Spark went from "$3,999.00" (NVIDIA marketplace, Nov 2025) to a reported $6,950 for 128 GB (SECONDARY, ServeTheHome 2026-10-03), with memory prices given as the cause. HBM is estimated at about 52% of a B200's bill-of-materials cost (SECONDARY, Epoch AI).
- **Cloud GPU hours cost more than a year ago.** Lambda's H100 SXM 1x rate went from "$3.29" (Wayback 2025-12-04) to "$4.89" (2026-12-08), and its B200 8x rate from "$4.99" to "$7.69". CoreWeave's HGX H100 node went from "$49.24 / Hour" (Wayback 2025-12-16) to "$64.56 / Hour" (VERIFIED-ARCHIVE vs VERIFIED; CALCULATED rises of +49%, +54% and +31%). So a break-even computed from today's rates comes out sooner than it would have a year ago. Google TPU per-chip rates did not change over the same period.
- **Credits that disappeared.** In December 2025 the TPU pricing page said "New customers get $300 in free credits"; that line is gone from the 2026-12-08 page (Wayback 20251209123417).
- **Export controls.** A BIS rule effective 2026-01-15 moved H200 and MI325X-class exports to China/Macau to case-by-case review (SECONDARY; Federal Register 2026-00789 not read in full).

## Sources
Every rate and quote comes from the "## Pricing" section of the linked product page, with its URL and access date
there. Researcher reports: pricing/reports/price-hardware-s1.md, price-hardware-s2.md; lead review: price-hardware.md.
