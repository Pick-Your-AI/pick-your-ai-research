---
title: AWS Trainium (Trn1, Trn2, Trainium3)
layer: L16
also_layers: []
role: hardware
operated_by: provider-managed
license: proprietary
maturity: Trainium2 GA; Trainium3 (Trn3 UltraServers) announced generally available 2025-12-02 (AWS What's New, SECONDARY via search snippet); Neuron docs at release 2.34.0, accessed 2026-12-08
vendor: AWS
---
# AWS Trainium (Trn1, Trn2, Trainium3)

Trainium is Amazon's in-house AI accelerator family, designed by AWS (Annapurna Labs) and available only as EC2 instances and UltraServers. Inferentia is the sibling inference line (Inf1/Inf2, plain text). You cannot buy a Trainium card. This page covers the chips; the software is the AWS Neuron SDK (L12), and the rental service is [AWS EC2](aws-ec2.md).

## Where it sits
- Layer: [L16 Silicon and hardware](../layers/l16-silicon-hardware.md)
- Needs (L12): AWS Neuron SDK (compiler, runtime, NKI kernel language, PyTorch and JAX integrations, per Neuron docs nav); [PyTorch](pytorch.md), [JAX](jax.md) on top
- Memory: [HBM](hbm.md) (Trainium3: HBM3e per AWS page)
- Get it: [AWS EC2](aws-ec2.md) only (Trn1, Trn2, Trn3 instance families)
- Alternatives (same layer): [Google TPU](google-tpu.md), [NVIDIA Blackwell](nvidia-blackwell.md), [Intel Gaudi](intel-gaudi.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Trainium2 | 96 GiB HBM, 2.9 TB/s; BF16/FP16/TF32 667 TFLOPS; FP8 1299 TFLOPS; inter-chip 1280 GB/s per chip; 224 MiB on-chip SBUF | VERIFIED | https://awsdocs-neuron.readthedocs-hosted.com/en/latest/about-neuron/arch/neuron-hardware/trainium3.html (comparison table, 2026-12-08) |
| Trainium3 | 144 GiB HBM, 4.9 TB/s; BF16 671 TFLOPS; FP8 2517 TFLOPS; inter-chip 2560 GB/s per chip; 256 MiB SBUF | VERIFIED | https://awsdocs-neuron.readthedocs-hosted.com/en/latest/about-neuron/arch/neuron-hardware/trainium3.html (2026-12-08) |
| Memory type | AWS product page: Trainium3 has "144GB of HBM3e"; Trainium2 HBM generation not stated on the page read | VERIFIED (T3) / unknown (T2) | https://aws.amazon.com/ai/machine-learning/trainium/ (2026-12-08) |
| Packaging as systems | "Trainium is available as Amazon EC2 UltraServers"; Trn3 UltraServer up to 144 chips (AWS announcement) | VERIFIED (page) / SECONDARY (144) | https://aws.amazon.com/ai/machine-learning/trainium/ (2026-12-08) |
| Trainium3 status | Trn3 UltraServers announced generally available at re:Invent 2025-12-02; 3nm process claimed on the instance page | SECONDARY | https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-ec2-trn3-ultraservers (search snippet, 2026-12-08) |
| Trainium4 | AWS product page claims 10x MXFP4, 5x MXFP8, 2x memory capacity vs Trainium3; no availability date read | MARKETING | https://aws.amazon.com/ai/machine-learning/trainium/ (2026-12-08) |
| Software | Neuron SDK 2.34.0 current in the docs banner; includes NKI, NxD Inference, vLLM Neuron, JAX NeuronX, PyTorch support | VERIFIED | https://awsdocs-neuron.readthedocs-hosted.com/en/latest/ (2026-12-08) |
| TDP | Not stated on pages read: unknown | UNVERIFIED | n/a |

## Limits and gotchas
- Cloud-only and tied to the Neuron compiler: models must be compiled for Neuron; CUDA code does not run.
- Trn1 specs were not read (only the Trn2/Trn3 comparison); Inferentia not covered beyond the name.
- Trn3 and Trainium4 claims (4.4x vs Trn2, 3.9x bandwidth) come from AWS pages and have no independent benchmark here.
- Regional availability per instance family was not checked.
- Trainium2 FP8 1299 vs BF16 667 TFLOPS: peak numbers, check whether they assume sparsity (not stated in the table read).

## Run it locally?
No. Only on EC2. Neuron SDK components (including NKI and some libraries) are available as software, but they need a Trainium or Inferentia device to run; the compiler can be installed separately (not verified here).

## Pricing
Checked 2026-12-08 · pricing page: https://aws.amazon.com/ec2/instance-types/trn1/ (on-demand Trn1) and https://aws.amazon.com/ec2/capacityblocks/pricing/ (Capacity Blocks for Trn1/Trn2/Trn3). The generic https://aws.amazon.com/ec2/pricing/on-demand/ page is JS-rendered and returned no Trn rows to curl.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| instance-hour, trn1.2xlarge (1 Trainium chip, 32 GB accelerator memory), on demand | accelerator rental | $1.34 per hour = $1.34 per chip-hour (CALCULATED: $1.34 / 1 chip) | hourly instance price (per-second billing for Linux is AWS general policy; not read on these pages) | VERIFIED | https://aws.amazon.com/ec2/instance-types/trn1/ (2026-12-08): "trn1.2xlarge 1 32 8 32 0.5 Up to 12.5 No Up to 20 $1.34 $0.79 $0.4744" |
| instance-hour, trn1.32xlarge (16 chips), on demand | same | $21.50 per hour; $1.34375 per chip-hour (CALCULATED: 21.50 / 16) | same | VERIFIED | same page: "trn1.32xlarge 16 512 128 512 8 800 Yes 80 $21.50 $12.60 $7.59" |
| instance-hour, trn1n.32xlarge (16 chips, 1600 Gbps) | same | $24.78 per hour; $1.54875 per chip-hour (CALCULATED: 24.78 / 16) | same | VERIFIED | same page: "trn1n.32xlarge 16 512 128 512 8 1600 Yes 80 $24.78 $14.52 $8.59" |
| instance-hour, trn2.48xlarge (16 Trainium2 chips), on demand | same | $103.157 per hour; $6.447 per chip-hour (CALCULATED: 103.157 / 16) | hourly | SECONDARY (region not stated there, AWS page not rendered) | https://instances.vantage.sh/aws/ec2/trn2.48xlarge (2026-12-08): "starting at $103.157 per hour" |
| trn2.3xlarge (1 Trainium2 chip, 96 GB) on-demand | same | not found on AWS pages read | n/a | UNVERIFIED | https://aws.amazon.com/ec2/instance-types/trn2/ lists sizes but no prices |

**Modifiers:** Trn1 1-year Reserved Instance effective hourly: trn1.2xlarge $0.79, trn1.32xlarge $12.60, trn1n.32xlarge $14.52; 3-year: $0.4744, $7.59, $8.59 (VERIFIED, trn1 page, 2026-12-08; asterisked "effective hourly"). Capacity Blocks for ML (reserve for a fixed window, upfront charge; VERIFIED https://aws.amazon.com/ec2/capacityblocks/pricing/, 2026-12-08), "Effective Hourly Rate PER INSTANCE (PER ACCELERATOR)": "trn1.32xlarge US East (N. Virginia) $9.532 USD ($0.596 USD) 16 x AWS Trainium"; "trn2.48xlarge US East (Ohio) $35.7608 USD ($2.235 USD) 16 x AWS Trainium2"; "trn2.3xlarge Asia Pacific (Hyderabad) $2.235 USD ($2.235 USD) 1 x AWS Trainium2" (also Melbourne, Sao Paulo; no US row for trn2.3xlarge on that page); "u-trn3x64 US East (Ohio) $286.08 ($4.47 USD) 64 x AWS Trainium3". Capacity Block OS charge: "Linux ... billed at per-second granularity" and Linux OS price is $0.000 for Trn-class instance examples shown (p5 rows read; Trn row not read separately). Capacity Block example from the page: "Instance-hours reserved: 192 instance-hours ... Charge for reservation" is paid upfront. Savings Plans: not checked on a page (UNVERIFIED). Spot: not read.
**Free tier and credits:** none for Trainium found; AWS Free Tier does not cover these instances (not verified on a page; UNVERIFIED).
**Tier gates:** vCPU / service quota for accelerated instance families must be requested; Trn2 UltraServers (trn2u.48xlarge) and Trn3 UltraServers (u-trn3x64) are separate instance types.
**Limits that act like prices:** Capacity Blocks are fixed-window reservations priced upfront; account quotas gate launch (quota values not read).
**Idle / hidden costs:** on-demand instances bill while running whether or not the chip is busy (standard EC2 behaviour, not quoted from these pages); Capacity Block reservation is charged upfront for all reserved instance-hours even if unused; EBS, data transfer and OS licences extra.
**Price history (last 12 months):** no change found for Trn1 on-demand and RI rates (Wayback 20251202231922 vs 20261205010501, identical dollar lines; clerk price-hardware-h1). Capacity Blocks page: dollar figures changed between 20251224105824 and 20261202215625 (https://web.archive.org/web/20251224105824/https://aws.amazon.com/ec2/capacityblocks/pricing/), not yet mapped to instance types. Trn2 page: no price text in snapshots.
**Scenarios (CALCULATED, one chip x 720 h; S1, S2 = n/a; S4 = S3):** S3 on demand trn1.2xlarge $1.34 x 720 = $964.80 (cheapest verified); trn1.32xlarge per chip $1.34375 x 720 = $967.50; Trn1 1-year RI $0.79 x 720 = $568.80; 3-year $0.4744 x 720 = $341.57; Trainium2 on demand (SECONDARY) $6.447 x 720 = $4,641.84; Trainium2 Capacity Block per chip $2.235 x 720 = $1,609.20 (illustrative: Capacity Block max duration not read, so a 720 h block may not be bookable).

## Sources
- https://aws.amazon.com/ec2/instance-types/trn1/ (read 2026-12-08, VERIFIED pricing table)
- https://aws.amazon.com/ec2/instance-types/trn2/ (read 2026-12-08, sizes only, no prices)
- https://aws.amazon.com/ec2/capacityblocks/pricing/ (read 2026-12-08, VERIFIED)
- https://instances.vantage.sh/aws/ec2/trn2.48xlarge (read 2026-12-08, SECONDARY)
- https://awsdocs-neuron.readthedocs-hosted.com/en/latest/about-neuron/arch/neuron-hardware/trainium3.html (read 2026-12-08, VERIFIED)
- https://awsdocs-neuron.readthedocs-hosted.com/en/latest/about-neuron/arch/neuron-hardware/trainium2.html (fetched; same nav, tables not separately read)
- https://aws.amazon.com/ai/machine-learning/trainium/ (read 2026-12-08, VERIFIED/MARKETING)
- https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-ec2-trn3-ultraservers (search snippet, SECONDARY)
- https://web.archive.org/web/20251224105824/https://aws.amazon.com/ec2/capacityblocks/pricing/ (read 2026-12-08, VERIFIED-ARCHIVE, price history)
