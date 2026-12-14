---
title: Apple silicon (M-series, M5 family)
layer: L16
also_layers: []
role: hardware
operated_by: local
license: proprietary
maturity: GA; M5 Pro/Max announced 2026-03-03 (Apple newsroom); Mac Studio page lists M5 Max and M5 Ultra configurations, accessed 2026-12-08 (Mac Studio launch date not read: unknown)
vendor: Apple
---
# Apple silicon (M-series, M5 family)

Apple silicon is Apple's family of system-on-chip processors for Macs (M1 to M5 and their Pro/Max/Ultra variants). Each SoC puts CPU cores, a GPU, a Neural Engine and a unified memory controller on one package, so CPU and GPU share one pool of memory. It is sold only inside Apple devices and is not rented by GPU clouds in the usual sense. This page covers the chip; the instruction set ([arm64](arm64.md), L15) and the software ([Metal](metal.md), [MLX](mlx.md), Core ML) are separate.

## Where it sits
- Layer: [L16 Silicon and hardware](../layers/l16-silicon-hardware.md)
- Needs (L12): [Metal](metal.md) (GPU API), [MLX](mlx.md) (Apple's array framework), Core ML (plain text)
- ISA: [arm64](arm64.md)
- Get it: buy a Mac (MacBook Pro, Mac Studio and others)
- Alternatives (same layer, different class): [NVIDIA data-centre GPUs](nvidia-h100.md), [AMD Instinct](amd-instinct.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| M5 Pro / M5 Max | Fusion Architecture: two dies in one SoC; 18-core CPU (6 super cores + 12 performance cores); GPU up to 40 cores with a Neural Accelerator in each GPU core | VERIFIED | https://www.apple.com/newsroom/2026/03/apple-debuts-m5-pro-and-m5-max-to-supercharge-the-most-demanding-pro-workflows/ (2026-12-08) |
| AI compute claim | Apple states over 4x the peak GPU compute for AI vs the previous generation (Apple's measurement; footnoted) | MARKETING | same newsroom page (2026-12-08) |
| Mac Studio M5 Max | 18-core CPU, 32- or 40-core GPU, 16-core Neural Engine; 460 GB/s (32-core GPU) or 614 GB/s (40-core); unified memory 36 GB, configurable to 48, 64 or 128 GB | VERIFIED | https://www.apple.com/mac-studio/specs/ (2026-12-08) |
| Mac Studio M5 Ultra | 30- or 36-core CPU, 64- or 80-core GPU, 32-core Neural Engine; 1.2 TB/s; unified memory 96 GB, configurable to 256 or 512 GB | VERIFIED | https://www.apple.com/mac-studio/specs/ (2026-12-08) |
| M5 Pro memory | Up to 64 GB unified memory at up to 307 GB/s; M5 Max up to 128 GB at up to 614 GB/s (press summary of Apple release) | SECONDARY | https://www.macrumors.com/2026/03/03/apple-debuts-m5-pro-and-m5-max-chips/ (search snippet, 2026-12-08) |
| Memory type | Spec pages say "unified memory"; DRAM type and package details not stated on pages read | UNVERIFIED | n/a |
| TDP | Not published on the pages read: unknown | UNVERIFIED | n/a |
| M4 Max / M3 Ultra | Earlier sizes (the 512 GB question in the brief) not read this pass; the M5 Ultra 512 GB option is read above | UNVERIFIED | n/a |

## Limits and gotchas
- Memory bandwidth is far below data-centre HBM parts (460 GB/s to 1.2 TB/s on the pages read, versus several TB/s on [H100/H200](nvidia-h100.md)), so token generation for large models is bandwidth-bound. Capacity (up to 512 GB on the M5 Ultra Studio) is the advantage.
- No CUDA. Frameworks need Metal-backed builds (MLX, PyTorch MPS, llama.cpp Metal).
- Memory is soldered; the configured size at purchase is permanent.
- Neural Engine and GPU Neural Accelerators are separate blocks; which framework uses which is software-dependent (not verified here).
- Vendor "4x" AI figures are peak-compute, not application benchmarks.

## Run it locally?
Yes, this is the local option: buy a Mac, run MLX or llama.cpp with Metal. A 128 GB or 512 GB unified-memory configuration holds models that do not fit on a single consumer GPU.

## Pricing
Checked 2026-12-08 · pricing page: https://www.apple.com/shop/buy-mac/mac-studio (US list prices, USD; page is JS-heavy, prices read from the embedded configurator data)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| one-off purchase, Mac Studio M5 Max 18-core CPU / 32-core GPU, 36 GB | owning local compute (no metering) | $2,499.00 | per machine | VERIFIED | https://www.apple.com/shop/buy-mac/mac-studio (2026-12-08): `"m5max-18-32":{"amount":2499.00` |
| one-off purchase, M5 Max 18-core / 40-core GPU | same | $3,099.00 | per machine | VERIFIED | same: `"m5max-18-40":{"amount":3099.00` |
| one-off purchase, M5 Ultra 30-core CPU / 64-core GPU, 96 GB | same | $5,499.00 | per machine | VERIFIED | same: `"m5ultra-30-64":{"amount":5499.00` |
| one-off purchase, M5 Ultra 36-core / 80-core GPU (base memory 256 GB per the 256gb preconfigured URL; price key) | same | $6,799.00 | per machine | VERIFIED | same: `"m5ultra-36-80":{"amount":6799.00` |
| one-off purchase, M5 Ultra 36/80 with maximum 512 GB unified memory (1 TB SSD) | same | $22,299 (= $6,799 + $15,500 memory upgrade) | per machine | SECONDARY (the Apple configurator's per-option deltas load dynamically and were not in the page source) | https://macrumors.com/2026/10/28/mac-studio-m5-ultra-512gb-ram/ (search result, 2026-12-08); fully configured with 16 TB SSD $29,799 per https://www.tweaktown.com/news/114370/ (search result). One outlier source (guru3d) gives different numbers; a Tom's Hardware headline "apple pulls 512 mac studio upgrade option" was seen and not read (it may refer to the older M3 Ultra option). The Apple page's memory selector lists "512gb" as of 2026-12-08. |
| electricity (your meter, not Apple's) | power draw | max 200 W (M5 Max, 36 GB, 512 GB SSD); max 385 W (M5 Ultra 36/80, 512 GB, 16 TB SSD); idle 7 W / 9 W | n/a | VERIFIED | https://support.apple.com/en-us/102027 (2026-12-08): "Mac Studio (M5 Ultra) ... 512GB unified memory, 16TB SSD ... Idle Max 9 W 385 W" |
| EC2 Mac dedicated host (mac2-m2pro, M2 Pro etc.) | rented Apple silicon (older M1/M2/M4, not M5) | hourly price not found on the page read | per second, 24-hour minimum allocation | VERIFIED (terms) / UNVERIFIED (rate) | https://aws.amazon.com/ec2/instance-types/mac/ (2026-12-08): "Billing for EC2 Mac instances is per second with a 24-hour minimum allocation period to comply with the Apple macOS Software License Agreement." |

**Modifiers:** Apple financing/lease examples on the page (e.g. "14-inch MacBook Pro 16GB with a purchase price of $1,999 ... $38.99 ... for a 36-month lease term") are monthly financing, not a price change; the Mac Studio headline monthly figure is "M5 Max or M5 Ultra from only $208.25 per month". EC2 Mac: "you can save up to 44 percent off On-Demand pricing with a 3-year commitment" via Savings Plans (VERIFIED, same EC2 Mac page).
**Free tier and credits:** none.
**Tier gates:** memory is fixed at purchase (soldered); 512 GB only on the M5 Ultra 36-core/80-core GPU chip, per the secondary report.
**Limits that act like prices:** memory is capped by the configurable maximum; no per-token or usage meter.
**Idle / hidden costs:** power: idle 7-9 W, max 200 / 385 W (above). EC2 Mac hosts bill for the 24-hour minimum even if released earlier. Memory upgrade price jumps are large: $15,500 for 256 GB to 512 GB class jump per the secondary report.
**Price history (last 12 months):** not checked: Wayback snapshots of the Mac Studio store page (20251201 to 20261208) contain no Mac Studio price text in static HTML (clerk price-hardware-h1).
**Scenarios (CALCULATED; S1, S2 = n/a; S4 = S3):** S3 owned, 36-month straight-line plus power at USD 0.10/kWh, 720 h at max watts. M5 Max base: $2,499 / 36 = $69.42 per month; power 200 / 1000 x 720 x 0.10 = $14.40; total $83.82 per month. M5 Ultra 36/80 base: $6,799 / 36 = $188.86; 385 / 1000 x 720 x 0.10 = $27.72; total $216.58. M5 Ultra 512 GB (SECONDARY price): $22,299 / 36 = $619.42; + $27.72 = $647.14 per month. EC2 mac dedicated host x 720: n/a (rate UNVERIFIED).

## Sources
- https://www.apple.com/shop/buy-mac/mac-studio (read 2026-12-08, VERIFIED prices from configurator data)
- https://support.apple.com/en-us/102027 (read 2026-12-08, VERIFIED power)
- https://aws.amazon.com/ec2/instance-types/mac/ (read 2026-12-08, VERIFIED terms)
- https://macrumors.com/2026/10/28/mac-studio-m5-ultra-512gb-ram/ (search result, SECONDARY)
- https://www.apple.com/newsroom/2026/03/apple-debuts-m5-pro-and-m5-max-to-supercharge-the-most-demanding-pro-workflows/ (read 2026-12-08, VERIFIED)
- https://www.apple.com/mac-studio/specs/ (read 2026-12-08, VERIFIED)
- https://www.macrumors.com/2026/03/03/apple-debuts-m5-pro-and-m5-max-chips/ (search snippet, SECONDARY)
