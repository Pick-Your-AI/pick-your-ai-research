---
title: Lambda Cloud
layer: L14
also_layers: []
role: compute
operated_by: provider-managed
license: proprietary
maturity: GA (self-serve on-demand instances listed on lambda.ai/service/gpu-cloud, accessed 2026-12-08); company not yet public (see limits)
vendor: Lambda
---
# Lambda Cloud

Lambda Cloud is the GPU rental service of Lambda, a US company that sells NVIDIA GPU capacity as on-demand virtual machines, multi-node "1-Click Clusters", and larger private clusters. It is aimed at teams that train, fine-tune or serve models and want raw GPU machines with a preinstalled ML stack. It is not a serverless function platform (compare [Modal](modal.md)) and not a hyperscaler with a broad service catalogue (compare [AWS EC2](aws-ec2.md)); it gives you instances and you run your own software on them.

## Where it sits
- Layer: [L14 Compute infrastructure](../layers/l14-compute-infrastructure.md)
- Runs on: [NVIDIA H100/H200](nvidia-h100.md), [NVIDIA Blackwell](nvidia-blackwell.md) (B200), plus older A100/A10/A6000/V100 and GH200 (plain text)
- Deploys to: customer workloads using [CUDA](cuda.md) and [PyTorch](pytorch.md) (preinstalled via "Lambda Stack")
- Alternatives (same layer): [RunPod](runpod.md), [CoreWeave](coreweave.md), [Modal](modal.md), [AWS EC2](aws-ec2.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Billing unit | "Pay by the minute", no egress fees stated on the product page | VERIFIED | https://lambda.ai/service/gpu-cloud (2026-12-08) |
| GPU types (on-demand) | HGX B200 180 GB, HGX/SXM H100 80 GB, H100 PCIe 80 GB, GH200 96 GB, A100 40/80 GB, A10 24 GB, A6000 48 GB, Quadro RTX 6000, V100 16 GB; offered in 1x/2x/4x/8x GPU sizes (not every type in every size) | VERIFIED | https://lambda.ai/service/gpu-cloud (2026-12-08) |
| Listed rates (snapshot) | Per-GPU-hour on the page: B200 $7.69-$7.99, H100 SXM $4.59-$4.89, A100 40 GB $1.99 depending on instance size (8x cheapest). Rates change; re-check the page | VERIFIED | https://lambda.ai/service/gpu-cloud (2026-12-08) |
| Isolation model | Docs describe On-Demand Cloud as "Linux-based, GPU-backed virtual machine instances" (VM). Hypervisor used: unknown | VERIFIED | https://docs.lambda.ai/public-cloud/on-demand/ (2026-12-08) |
| Cluster products | 1-Click Clusters, Private Cloud, Managed Kubernetes, Managed Slurm are documented sections | VERIFIED | https://docs.lambda.ai/ (2026-12-08) |
| Software image | GPU instances ship with Lambda Stack (PyTorch, CUDA preinstalled, per the page) | VERIFIED | https://lambda.ai/service/gpu-cloud (2026-12-08) |
| Control surface | UI, Cloud API, CLI to create/stop/restart instances | VERIFIED | https://lambda.ai/service/gpu-cloud (2026-12-08) |
| Company status | Reported pre-IPO fundraising (up to $4B, planned 2027 IPO); no S-1 found in search results. Page banner says Lambda has a new address, lambda.com | SECONDARY | https://techcrunch.com/2026/10/06/ai-computing-startup-lambda-to-raise-4b-ahead-of-planned-ipo (via search snippet, 2026-12-08) |

## Limits and gotchas
- "First-come" self-serve capacity: the page says access is first-come, so a given GPU type may be unavailable in a region at a given time (availability not measured here).
- Instance sizes: some GPU types only appear in some sizes (e.g. B200 appears in 8x, 4x, 2x and 1x tables; V100 only in 8x), so check the size table.
- Rates in this page are a dated snapshot; per-GPU price varies with instance size.
- IPO status: only secondary reporting; I found no confirmation of an SEC filing. The TechCrunch article itself was not read, only the search snippet.
- Isolation depth (hypervisor, GPU passthrough vs vGPU, MIG) is not stated on the pages read; docs mention MIG in an Education section, unread.

## Run it locally?
No. It is a rented cloud service. The preinstalled stack, "Lambda Stack", is a software distribution that can be installed on your own NVIDIA machines, but that is separate from the cloud service (not verified here).

## Pricing
Checked 2026-12-08 · pricing page: https://lambda.ai/pricing (site banner: "Lambda has a new address: lambda.com"; https://lambda.com/pricing served the same content) · instance table: https://lambda.ai/service/gpu-cloud

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| GPU-hour, H100 SXM 80 GB, 1x instance (26 vCPU, 225 GiB RAM, 2.75 TiB SSD) | VM with one GPU, billed while running | $4.89 / GPU / hr | "bills in one-minute increments" | VERIFIED | https://lambda.ai/service/gpu-cloud (2026-12-08) |
| GPU-hour, H100 SXM, 2x / 4x / 8x (HGX) | same | $4.79 / $4.69 / $4.59 per GPU per hr (8x node = $36.72 / hr CALCULATED: 4.59 × 8) | one-minute increments | VERIFIED | same |
| GPU-hour, H100 PCIe 80 GB (1x) | same | $3.79 / GPU / hr | one-minute increments | VERIFIED | same |
| GPU-hour, B200 SXM6 180 GB | same | 1x $7.99, 2x $7.89, 4x $7.79, 8x HGX $7.69 per GPU per hr | one-minute increments | VERIFIED | same |
| GPU-hour, A100 | same | 8x HGX 80 GB $3.19; 40 GB (any size) $1.99 | one-minute increments | VERIFIED | same |
| GPU-hour, GH200 96 GB / A10 / A6000 / RTX 6000 / V100 | same | $2.59 / $1.29 / $1.09 / $0.69 / $0.79 (V100 8x only) | one-minute increments | VERIFIED | same |
| 1-Click Cluster GPU-hour, H100 | reserved multi-node cluster | 16 GPUs $6.16, 64 GPUs $5.85, 256 GPUs $5.54 per GPU per hr (duration "2 weeks – 1 year"); "1 year+ 16+": "—" with "Talk to our team" | "billed in weekly increments according to the terms of your reservation" | VERIFIED | https://lambda.ai/pricing + https://docs.lambda.ai/public-cloud/billing/ |
| 1-Click Cluster GPU-hour, B200 | same | 16 GPUs $9.86, 64 GPUs $9.36, 256+ GPUs $8.87 per GPU per hr; 1 year+ "—" contact sales | weekly | VERIFIED | same |
| Filesystem GiB-month | persistent regional storage | rate not published on the pages read; docs example "$0.20 per GiB per month" is stated to be "for example purposes and might not reflect current pricing" | "billed per GiB used per month in one-hour increments"; no minimum period | UNVERIFIED (rate) / VERIFIED (rule) | https://docs.lambda.ai/public-cloud/billing/ (2026-12-08) |
| Egress / ingress | data transfer | "you are not charged for ingress or egress" (filesystems); page: "no egress fees" | n/a | VERIFIED | same + https://lambda.ai/pricing |

**Modifiers:** no spot/preemptible tier found. Commitment pricing = 1-Click Clusters, which on the page cost more per GPU-hour than on-demand (H100 16 GPUs $6.16 vs $4.59-$4.89) and are sold for 2 weeks to 1 year; longer terms "Talk to our team". All prices "Plus applicable sales tax/VAT/GST". Region: price list is not region-split; availability first-come.
**Free tier and credits:** none found on pages read. Refunds are issued as service credits that "expire 12 months after they've been issued".
**Tier gates:** Private Cloud, Managed Kubernetes, Managed Slurm, 1+ year clusters are sales-led (contact sales); private networking (VPC, Security Groups) shown as a self-serve feature.
**Limits that act like prices:** instance sizes (1x/2x/4x/8x) set the per-GPU rate; "first-come" access means capacity may not be available; Texas (us-south-1) filesystems limited to 10 TB; max 24 filesystems.
**Idle / hidden costs:** "Instances are billed for as long as they're running, regardless if they're actively being used." Filesystems: "Billing continues as long as a filesystem exists, even if it's not mounted to an instance." Weekly invoices. Filesystems can't be attached after launch.
**Price history (last 12 months):** 2025-11-12 snapshot (https://web.archive.org/web/20251112025955/https://lambda.ai/service/gpu-cloud, VERIFIED-ARCHIVE) listed per GPU-hour: 8x H100 SXM $2.99, 1x H100 SXM $3.29, 1x H100 PCIe $2.49, 8x B200 $4.99, 8x A100 80 GB $1.79, 1x GH200 $1.49, A6000 $0.80, A10 $0.75. Now: 8x H100 $4.59 (+53.5% CALCULATED: 4.59 / 2.99), 1x H100 SXM $4.89 (+48.6%), 8x B200 $7.69 (+54.1%), 8x A100 80 GB $3.19 (+78.2%), 1x GH200 $2.59 (+73.8%). Intermediate steps (lead review, VERIFIED-ARCHIVE): 2025-12-09 snapshot https://web.archive.org/web/20251209205428/https://lambda.ai/pricing shows 8x H100 SXM $2.99, 8x A100 80 GB $1.79, 1x H100 SXM $3.19 per GPU-hour; the closest snapshot to 2026-06-10 (https://web.archive.org/web/20260610000000/https://lambda.ai/pricing) shows 8x H100 SXM $3.99, 8x A100 80 GB $2.79, 4x H100 SXM $4.09, 4x B200 $6.79. So 8x H100 rose $2.99 -> $3.99 between 2025-12-09 and 2026-06 and $3.99 -> $4.59 after that; exact change dates not pinned (20260308 and 20260908 snapshots not fetched).

## Sources
- https://lambda.ai/pricing (read 2026-12-08, VERIFIED)
- https://docs.lambda.ai/public-cloud/billing/ (read 2026-12-08, VERIFIED)
- https://docs.lambda.ai/public-cloud/filesystems/ (read 2026-12-08, VERIFIED)
- https://lambda.ai/service/gpu-cloud (read 2026-12-08, VERIFIED)
- https://docs.lambda.ai/public-cloud/on-demand/ (read 2026-12-08, VERIFIED)
- https://techcrunch.com/2026/10/06/ai-computing-startup-lambda-to-raise-4b-ahead-of-planned-ipo (search snippet only, SECONDARY, 2026-12-08)
