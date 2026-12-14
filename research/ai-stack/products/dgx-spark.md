---
title: NVIDIA DGX Spark (GB10)
layer: L16
also_layers: []
role: hardware
operated_by: local
license: proprietary
maturity: GA, on sale ("Buy Now" on NVIDIA product page, accessed 2026-12-08); first-ship date not read: unknown
vendor: NVIDIA
---
# NVIDIA DGX Spark (GB10)

DGX Spark is a small desktop computer from NVIDIA built around the GB10 Grace Blackwell Superchip: an Arm Grace CPU and a Blackwell GPU sharing one coherent pool of LPDDR5X memory. NVIDIA positions it for running local AI agents and for developing models that later run on larger systems. It is a personal machine, not a rack server and not a cloud service; the memory is unified LPDDR5X, not HBM.

## Where it sits
- Layer: [L16 Silicon and hardware](../layers/l16-silicon-hardware.md)
- Needs (L12): [CUDA](cuda.md) and the NVIDIA AI software stack; ships with DGX OS (Ubuntu-based Linux)
- ISA: [arm64](arm64.md) host CPU
- Get it: buy from NVIDIA Marketplace and partners
- Alternatives (same layer, local class): [Apple silicon](apple-silicon.md) Macs; for data centre see [NVIDIA Blackwell](nvidia-blackwell.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Chip | NVIDIA GB10 Grace Blackwell Superchip; up to 20-core Grace CPU | VERIFIED | https://www.nvidia.com/en-us/products/workstations/dgx-spark/ (2026-12-08) |
| Memory | 64 GB or 128 GB LPDDR5X, coherent unified system memory; 273 GB/s bandwidth listed in specs | VERIFIED | same page (2026-12-08) |
| AI compute | "Up to 1 petaFLOP" at FP4 (vendor figure; sparsity not stated in the text read) | MARKETING | same page (2026-12-08) |
| Power | 240 W listed in the specification section | VERIFIED | same page (2026-12-08) |
| Clustering | ConnectX networking lets up to four DGX Spark systems work together | VERIFIED | same page (2026-12-08) |
| Software | DGX OS, a Ubuntu-based Linux matching other DGX platforms; NVIDIA NIM and tools; NVIDIA Sync for remote connection | VERIFIED | same page (2026-12-08) |
| Process node, price | Not read: unknown | UNVERIFIED | n/a |

## Limits and gotchas
- 273 GB/s memory bandwidth (as listed) is far below HBM accelerators ([HBM](hbm.md)), so large-model decode speed is bandwidth-limited; capacity (128 GB) is the draw.
- Arm host: binaries and containers must be arm64.
- The "1 petaFLOP FP4" figure is a peak number from the vendor.
- A page banner mentions "RTX Spark" for Windows PCs; that is a separate product not researched here.

## Run it locally?
This is the local option: a desktop box you own, running models with CUDA-based frameworks.

## Pricing
Checked 2026-12-08 · pricing page: https://marketplace.nvidia.com/en-us/enterprise/personal-ai-supercomputers/?superchip=GB10 (did not load by curl: connection error / timeout; the NVIDIA product page links to it via "Buy Now")
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| One machine, 128 GB / 4 TB configuration (one-off purchase) | Owning local inference/dev compute (no tokens, no hours metered) | "$6950-ish tier, with various OEMs charging different amounts" (ServeTheHome, 2026-10-03; NVIDIA marketplace price reported at $6,950 by hwbusters) | 1 unit; also sold as 2-packs by resellers (Staples 2-pack listing "$9,799.99", seen via search snippet) | SECONDARY (live NVIDIA marketplace price NOT read) | https://www.servethehome.com/nvidia-dgx-spark-64gb-launched-and-big-128gb-gb10-price-increases/ (read 2026-12-08) |
| One machine, 64 GB configuration | same | "starting at $4,999" via Acer, ASUS, Dell, Gigabyte, HP, MSI (from 2026-10-23) | 1 unit | SECONDARY | same page (2026-12-08) |
| One machine, Founders Edition (NVIDIA marketplace list price, Nov 2025) | same | "$3,999.00" (page also says: "Enjoy a free, DLI hands-on AI course included with your NVIDIA DGX Spark purchase ($90 value)") | 1 unit | VERIFIED-ARCHIVE (Wayback snapshot 2025-11-13; the live page timed out today, newer snapshots are redirects) | https://web.archive.org/web/20251113102729/https://marketplace.nvidia.com/en-us/developer/dgx-spark/ (read 2026-12-08) |
| Electricity at 240 W | Running cost of ownership | 0.240 kW x 720 h x $0.10/kWh = $17.28 per month at 24x7 | per kWh from your utility | CALCULATED (240 W is VERIFIED on the NVIDIA page) | https://www.nvidia.com/en-us/products/workstations/dgx-spark/ (2026-12-08) |

**Modifiers:** none metered. Vendor/partner variants (Acer, ASUS, Dell, Gigabyte, HP, MSI) differ in storage and price (SECONDARY). Price has moved: $3,999 at launch (Engadget headline, "NVIDIA starts selling its $3,999 DGX Spark"), then reported $4,699 (Tom's Hardware headline), then $6,950 for 128 GB (STH, 2026-10-03), all SECONDARY; memory-price pressure is the stated cause.
**Free tier and credits:** none (hardware). 
**Tier gates:** none for hardware; NVIDIA AI Enterprise/NIM licence terms not checked: UNVERIFIED.
**Limits that act like prices:** memory is fixed at purchase (64 or 128 GB LPDDR5X, 273 GB/s); clustering up to 4 units needs more units (each at the price above).
**Idle / hidden costs:** none metered; idles at wall power you pay for; sales tax, shipping, UPS not included. Liquid cooling not required (desktop). Export controls: not researched for this part: UNVERIFIED.
**Cloud-hour equivalents (VERIFIED, Lambda on-demand, per GPU-hour, https://lambda.ai/pricing, 2026-12-08):** A6000 $1.09, A10 $1.29, GH200 (Grace+Hopper, 96 GB) $2.59. None is the same chip; use as rough comparators only.
**Break-even (CALCULATED from SECONDARY price):** $6,950 / $1.09 = 6,376 h (about 8.9 months of 24x7); $6,950 / $2.59 = 2,683 h (about 3.7 months). Electricity ignored.
**Scenario S1/S2:** n/a. **S3 (one accelerator, 720 h):** cloud A6000 $1.09 x 720 = $784.80; owned $6,950 / 36 = $193.06 + $17.28 = $210.34 per month (CALCULATED from SECONDARY). **S4:** = S3.
**Price history (last 12 months):** $3,999 (launch, Oct 2025) to $4,699 to $6,950 (128 GB, Oct 2026) per secondary news. Wayback (CDX from 20251001, marketplace.nvidia.com/en-us/developer/dgx-spark/): 2025-11-13 | "$3,999.00" | https://web.archive.org/web/20251113102729/https://marketplace.nvidia.com/en-us/developer/dgx-spark/ ; the last snapshot (2025-12-19) is a 301 redirect, so the later rises are not confirmed on an NVIDIA page.

## Sources
- https://www.nvidia.com/en-us/products/workstations/dgx-spark/ (read 2026-12-08, VERIFIED)
- https://www.servethehome.com/nvidia-dgx-spark-64gb-launched-and-big-128gb-gb10-price-increases/ (read 2026-12-08, SECONDARY, price)
- https://lambda.ai/pricing (read 2026-12-08, VERIFIED, cloud comparators)
- https://web.archive.org/web/20251113102729/https://marketplace.nvidia.com/en-us/developer/dgx-spark/ (read 2026-12-08, VERIFIED-ARCHIVE, $3,999.00 list price)
