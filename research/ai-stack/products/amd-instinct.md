---
title: AMD Instinct (MI300X, MI350/MI355X, MI400)
layer: L16
also_layers: []
role: hardware
operated_by: hybrid
license: proprietary
maturity: MI300X and MI355X GA (launch dates 2023-12-06 and 2025-06-12 per AMD spec pages, accessed 2026-12-08); MI455X launched 2026-07-23 per AMD product page via search, volume ramp reported later (SECONDARY)
vendor: AMD
---
# AMD Instinct (MI300X, MI350/MI355X, MI400)

Instinct is AMD's data-centre GPU accelerator line, built on the CDNA architecture. AMD sells accelerators and server platforms; clouds such as RunPod rent MI300X. This page covers the chips, not the [ROCm](rocm.md) software (L12) and not the clouds. Consumer Radeon and Ryzen AI parts are not covered.

## Where it sits
- Layer: [L16 Silicon and hardware](../layers/l16-silicon-hardware.md)
- Needs (L12): [ROCm](rocm.md) (AMD's page says ROCm is the software foundation for MI400 and Helios)
- Memory: [HBM](hbm.md) (HBM3, HBM3E, HBM4)
- Rented from: [RunPod](runpod.md) (MI300X listed); AMD also lists "Instinct Cloud Options" (unread)
- Alternatives (same layer): [NVIDIA H100/H200](nvidia-h100.md), [NVIDIA Blackwell](nvidia-blackwell.md), [Intel Gaudi](intel-gaudi.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| MI300X | CDNA 3, TSMC 5nm and 6nm FinFET; 192 GB HBM3; 5.3 TB/s; 304 compute units; FP8 2.61 PFLOPs (5.22 with sparsity); TBP 750 W peak; launched 2023-12-06 | VERIFIED | https://www.amd.com/en/products/accelerators/instinct/mi300/mi300x.html (2026-12-08) |
| MI355X | CDNA 4, TSMC 3nm and 6nm; 288 GB HBM3E; 8 TB/s; 256 compute units; MXFP4/MXFP6 10.1 PFLOPs peak; TBP 1400 W; launched 2025-06-12 (MI350 series) | VERIFIED | https://www.amd.com/en/products/accelerators/instinct/mi350/mi355x.html (2026-12-08) |
| Datatypes | MI350 adds MXFP6 and MXFP4 support | VERIFIED | https://www.amd.com/en/products/accelerators/instinct/mi350/mi355x.html (2026-12-08) |
| MI400 series | CDNA 5; MI455X has 432 GB (12 stacks) HBM4 at 23.3 TB/s, 3D hybrid-bonded compute dies, CoWoS-L package; MI450X also named; MI430X for sovereign AI/HPC | VERIFIED | https://www.amd.com/en/products/accelerators/instinct/mi400.html (2026-12-08) |
| Helios rack | 72-GPU rack design with EPYC and Pensando; AMD states up to 2.9 exaFLOPS MXFP4, 31 TB HBM4, 1.67 PB/s | MARKETING (vendor peak figures) | https://www.amd.com/en/products/accelerators/instinct/mi400.html (2026-12-08) |
| MI455X status | AMD product page lists launch 7/23/2026; press disagree on volume timing (late Q3 2026 vs mass production Q2 2027) | SECONDARY | https://www.networkworld.com/article/4204533/amd-unveils-ai-gpu-to-challenge-nvidias-rubin.html (search snippet, 2026-12-08) |
| Roadmap | MI500 reported for 2027, MI600 for 2028 | SECONDARY | https://www.phoronix.com/news/AMD-Instinct-MI455X-Helios (search snippet, 2026-12-08) |
| MI325X | Not read; unknown here | UNVERIFIED | n/a |

## Limits and gotchas
- Vendor peak figures are marked "with structured sparsity" for some rows; compare dense numbers.
- Software maturity versus [CUDA](cuda.md) was not assessed here. Code needs ROCm builds of frameworks.
- MI355X 1400 W TBP implies liquid cooling in some systems (cooling options not read).
- MI400 availability is disputed between AMD and press; treat shipping dates as unconfirmed.
- Packaging detail (CoWoS-L stated for MI455X) only; MI300X/MI355X packaging not read.

## Run it locally?
Not realistically: OAM accelerator modules sit in 8-GPU servers; MI300X is 750 W per GPU. Rent where offered, or buy via AMD server partners.

## Pricing
Checked 2026-12-08 · pricing page: none (AMD publishes no list price for Instinct; sold through OEM/server partners: no public list price)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Purchase: MI300X OAM module | Owning the accelerator | no public list price. SECONDARY: "$10,000 to $15,000" (reporting traced to Citi projections from the 2023 launch period; "other customers have to pay around $15,000") | OAM modules normally inside 8-GPU servers; per-GPU figure is an estimate | SECONDARY (dated) | https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidias-h100-ai-gpus-cost-up-to-four-times-more-than-amds-competing-mi300x-amds-chips-cost-dollar10-to-dollar15k-apiece-nvidias-h100-has-peaked-beyond-dollar40000 (search snippet, 2026-12-08) |
| Purchase: MI355X | Owning the accelerator | no public list price. SECONDARY: analyst street-price estimate "~$25k to $30k per card" (Silicon Analysts; single-site estimate); some commentary cites $30k to $40k | per card/OAM; 8-GPU server minimum in practice | SECONDARY | https://siliconanalysts.com/analysis/mi355x-cost-economics (search snippet, 2026-12-08) |
| Cloud on-demand MI300X, per GPU-hour | Renting one GPU | getdeploying.com: median "$2.87 /GPU/hr from $2.59"; reserved as low as $1.64 (12-month) | per GPU-hour; provider-dependent | SECONDARY (aggregator) | https://getdeploying.com/gpus/amd-mi300x-vs-amd-mi355x (search snippet, 2026-12-08) |
| Cloud on-demand MI355X, per GPU-hour | Renting one GPU | getdeploying.com: median $7.28 across 4 providers (Nov 2026), lowest $5.75 | per GPU-hour | SECONDARY | https://getdeploying.com/gpus/amd-mi355x (search snippet, 2026-12-08) |
| Electricity | Running cost | MI300X 750 W: 0.750 x 720 x $0.10 = $54.00/month; MI355X 1400 W: 1.4 x 720 x $0.10 = $100.80/month | per kWh | CALCULATED (TBP VERIFIED on AMD pages above) | AMD product pages (2026-12-08) |

**Modifiers:** reserved/12-month terms cheaper (MI300X as low as $1.64 per GPU-hour, SECONDARY). RunPod's pricing page text read today did not list MI300X or MI355X (no match found): UNVERIFIED for RunPod; Azure ND MI300X v5 and other hyperscaler rates not read: UNVERIFIED.
**Free tier and credits:** none from AMD (hardware). AMD Developer Cloud credits not checked.
**Tier gates:** MI455X/Helios (72-GPU rack) is rack-scale; pricing not published ("contact sales" type). 
**Limits that act like prices:** Export controls: the Jan 2026 BIS final rule moved MI325X-class (and H200) chips to China/Macau from "presumption of denial" to case-by-case review, thresholds TPP below 21,000 and total DRAM bandwidth below 6,500 GB/s (SECONDARY via search summary; https://www.govinfo.gov/content/pkg/FR-2026-01-15/html/2026-00789.htm not read in full). Lead times not researched. MI355X at 1400 W is liquid-cooled in some systems (wiki capability note; The Register headline calls it "1.4 kW liquid-cooled").
**Idle / hidden costs:** host server, cooling, ROCm software porting effort; cloud egress/storage not read.
**Break-even (CALCULATED from SECONDARY):** MI300X $10,000 / $2.59 = 3,861 h; $15,000 / $2.59 = 5,792 h. MI355X $25,000 / $5.75 = 4,348 h; $30,000 / $5.75 = 5,217 h.
**Scenario S1/S2:** n/a. **S3 (one accelerator, 720 h):** MI300X cloud $2.59 x 720 = $1,864.80; owned $10,000 / 36 + $54.00 = $331.78 to $15,000 / 36 + $54.00 = $470.67 per month. MI355X cloud $5.75 x 720 = $4,140.00; owned $25,000 / 36 + $100.80 = $795.24 to $30,000 / 36 + $100.80 = $934.13 per month (all CALCULATED from SECONDARY; excludes host, cooling, staff). **S4:** = S3.
**Price history (last 12 months):** not checked.

## Sources
- https://www.amd.com/en/products/accelerators/instinct/mi300/mi300x.html (read 2026-12-08, VERIFIED)
- https://getdeploying.com/gpus/amd-mi300x-vs-amd-mi355x , https://siliconanalysts.com/analysis/mi355x-cost-economics (search snippets 2026-12-08, SECONDARY, pricing)
- https://www.amd.com/en/products/accelerators/instinct/mi350/mi355x.html (read 2026-12-08, VERIFIED)
- https://www.amd.com/en/products/accelerators/instinct/mi400.html (read 2026-12-08, VERIFIED)
- https://www.networkworld.com/article/4204533/amd-unveils-ai-gpu-to-challenge-nvidias-rubin.html (search snippet, SECONDARY)
- https://www.phoronix.com/news/AMD-Instinct-MI455X-Helios (search snippet, SECONDARY)
