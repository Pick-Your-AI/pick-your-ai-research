---
title: Intel Gaudi (Gaudi 2, Gaudi 3)
layer: L16
also_layers: []
role: hardware
operated_by: hybrid
license: proprietary
maturity: Gaudi 3 on sale and Gaudi 2 supported (Jon Peddie, SECONDARY, via search snippet); Intel Gaudi software docs at v1.24 (docs.habana.ai, accessed 2026-12-08); successors Jaguar Shores and Crescent Island not yet shipping per reports
vendor: Intel
---
# Intel Gaudi (Gaudi 2, Gaudi 3)

Gaudi is Intel's line of AI training and inference accelerators, originally from Habana Labs, which Intel acquired. Each chip has matrix engines (MME), programmable tensor cores (TPC), HBM, and on-chip Ethernet ports for networking between accelerators. It is sold as OAM modules and servers and rented in a few clouds (the docs have quick-start guides for Intel Tiber AI Cloud and IBM Cloud). It is not a GPU in the NVIDIA sense: it does not run CUDA, and its Intel Gaudi software stack is separate from Intel's GPU line.

## Where it sits
- Layer: [L16 Silicon and hardware](../layers/l16-silicon-hardware.md)
- Needs (L12): Intel Gaudi Software Suite (formerly SynapseAI; drivers, graph compiler and runtime, PyTorch integration; per docs); runs in Docker, Kubernetes and bare metal per the docs install guides
- Memory: [HBM](hbm.md) (HBM2e on Gaudi 2 and 3)
- Get it: buy servers from OEMs, or rent from Intel Tiber AI Cloud and IBM Cloud (docs quick-start guides)
- Alternatives (same layer): [NVIDIA H100/H200](nvidia-h100.md), [AMD Instinct](amd-instinct.md), [AWS Trainium](aws-trainium.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Gaudi 3 | Two compute dies; 8 MME, 64 TPC; 8 HBM2e chips = 128 GB at 3.7 TB/s; 1.8 PFlops FP8 and BF16; 24 x 200 Gbps RDMA NIC ports | VERIFIED | https://docs.habana.ai/en/latest/Gaudi_Overview/Gaudi_Architecture.html (2026-12-08) |
| Gaudi 2 | 96 GB HBM2E at 2.45 TB/s; 48 MB local SRAM; 24 x 100 Gbps RoCE v2 NICs (2.4 Tb/s) on chip | VERIFIED | https://docs.habana.ai/en/latest/Gaudi_Overview/Gaudi_Architecture.html (2026-12-08) |
| Networking | Integrated RoCE v2 engines, usable directly between chips or through standard Ethernet switches, for scale-up and scale-out | VERIFIED | https://docs.habana.ai/en/latest/Gaudi_Overview/Gaudi_Architecture.html (2026-12-08) |
| Software | Gaudi docs v1.24: PyTorch training and inference, FP8 via Gaudi Transformer Engine, GPU Migration Toolkit, HPU Graphs, Kubernetes operator | VERIFIED | https://docs.habana.ai/en/latest/Gaudi_Overview/Intel_Gaudi_Software_Suite.html (2026-12-08) |
| TDP, process node | Not stated on pages read: unknown (intel.com product page returned 403) | UNVERIFIED | https://www.intel.com/content/www/us/en/products/details/processors/ai-accelerators/gaudi.html (HTTP 403) |
| Roadmap: Jaguar Shores | Reported as Gaudi-branded rack-scale successor with SK hynix HBM4; HBM4 vs HBM4E and launch date unresolved in sources; no launch date found | SECONDARY | https://www.tomshardware.com/tech-industry/artificial-intelligence/intel-jumps-to-hbm4-with-jaguar-shores-2nd-gen-mrdimms-with-diamond-rapids-sk-hynix (search snippet, 2026-12-08) |
| Roadmap: Crescent Island | Inference GPU (Xe3P), 350 W air-cooled PCIe card, up to 480 GB LPDDR5X; customer sampling projected for H2 2026 | SECONDARY | https://www.storagereview.com/news/intel-targets-ai-inference-at-ocp-2025-with-crescent-island-gpu-and-gaudi-3-racks (search snippet, 2026-12-08) |

## Limits and gotchas
- Intel's own product page blocked automated fetch; TDP, process and availability numbers are missing here.
- Software ecosystem is smaller than CUDA's; models run through Gaudi's PyTorch integration (HPU device), and custom kernels use TPC programming.
- Gaudi 3 missed Intel's 2024 sales target per press (SECONDARY); Intel's roadmap has been reset more than once (Falcon Shores cancelled as a product, per press), so check current status before committing hardware.
- Crescent Island is a GPU, not a Gaudi, and uses LPDDR5X rather than HBM per reports.
- Gaudi 3's HBM2e is a generation behind [Blackwell](nvidia-blackwell.md) and [MI355X](amd-instinct.md) HBM3E.

## Run it locally?
Only with server hardware: OAM modules or 8-accelerator servers from OEMs. Gaudi cannot be put in an ordinary desktop. Cloud access is via Intel Tiber AI Cloud or IBM Cloud per the docs.

## Pricing
Checked 2026-12-08 · pricing page: none found on an Intel page today (intel.com product page returned HTTP 403 to automated fetch); the 2024 list price is known only from press
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Purchase: Gaudi 3 8-accelerator OAM universal baseboard kit | Owning accelerators (no tokens/hours metered) | "$125,000" for an eight-accelerator kit on a baseboard (about $15,625 per chip, CALCULATED 125,000 / 8); one outlet gave $128,000 (about $15,650 per chip). Launch-era list price (Q2 2024); no source found confirming it is current. Intel also quoted Gaudi 2 8x OAM baseboard at $65,000 (STH headline). | minimum = 8-accelerator baseboard kit (per-GPU price is a split) ; large buyers "could likely get further per-unit discounts" | SECONDARY (launch-era) | https://www.tomshardware.com/tech-industry/artificial-intelligence/intel-launches-gaudi-3-accelerator-for-ai-slower-than-h100-but-also-cheaper , https://servethehome.com/?p=78238 (search snippets, 2026-12-08) |
| Cloud: Intel Tiber AI Cloud / IBM Cloud | Renting Gaudi instances | rate not read | n/a | UNVERIFIED | n/a |
| Electricity | Running cost | Gaudi 3 TDP not stated on pages read, so W x 720 x $0.10 cannot be computed | n/a | UNVERIFIED | n/a |

**Modifiers:** none published. Intel's own site was not readable; check for a current kit price there.
**Free tier and credits:** none found for hardware; cloud trial credits not checked.
**Tier gates:** none for hardware; baseboard kit is the buyable unit through OEMs.
**Limits that act like prices:** availability: press (wiki note above) says Gaudi 3 missed Intel's 2024 sales target, and the roadmap was reset (SECONDARY); export controls not researched for Gaudi: UNVERIFIED.
**Idle / hidden costs:** host server and cooling not included in the kit price; HBM2e 128 GB per chip.
**Cloud-hour equivalents and break-even:** no VERIFIED Gaudi cloud rate. Against an unrelated comparator, Lambda H100 SXM 8x "$4.59" per GPU-hour (VERIFIED, https://lambda.ai/pricing , 2026-12-08): $15,625 / $4.59 = 3,404 h (CALCULATED from SECONDARY; different chip, indicative only).
**Scenario S1/S2:** n/a. **S3 (one accelerator, 720 h):** (a) cloud: UNVERIFIED (no Gaudi rate read). (b) owned: $15,625 / 36 = $434.03 per month plus electricity (TDP UNVERIFIED, so excluded) (CALCULATED from SECONDARY). **S4:** = S3.
**Price history (last 12 months):** not checked; list price dates from 2024.

## Sources
- https://docs.habana.ai/en/latest/Gaudi_Overview/Gaudi_Architecture.html (read 2026-12-08, VERIFIED)
- https://www.tomshardware.com/tech-industry/artificial-intelligence/intel-launches-gaudi-3-accelerator-for-ai-slower-than-h100-but-also-cheaper (search snippet 2026-12-08, SECONDARY, kit price)
- https://servethehome.com/?p=78238 (search snippet 2026-12-08, SECONDARY)
- https://docs.habana.ai/en/latest/Gaudi_Overview/Intel_Gaudi_Software_Suite.html (read 2026-12-08, VERIFIED)
- https://www.intel.com/content/www/us/en/products/details/processors/ai-accelerators/gaudi.html (HTTP 403, UNVERIFIED)
- https://www.jonpeddie.com/techwatch/intel-resets-its-ai-accelerator-roadmap/ (search snippet, SECONDARY)
- https://www.storagereview.com/news/intel-targets-ai-inference-at-ocp-2025-with-crescent-island-gpu-and-gaudi-3-racks (search snippet, SECONDARY)
