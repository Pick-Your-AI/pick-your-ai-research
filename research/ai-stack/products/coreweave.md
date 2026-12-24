---
title: CoreWeave
layer: L14
also_layers: []
role: compute
operated_by: provider-managed
license: proprietary
maturity: GA (public company, Nasdaq ticker CRWV; docs site live, accessed 2026-12-08)
vendor: CoreWeave
---
# CoreWeave
CoreWeave is a GPU cloud that runs its own data centers and rents NVIDIA GPU capacity on a Kubernetes-based platform. Its customers are AI labs and companies that train and serve models. It is a company and a cloud service in one: this page covers the cloud service (as a product on the compute layer) and notes the company facts below. It is NOT a hyperscaler general-purpose cloud, and it is NOT a model provider; its Weights & Biases tooling (acquired) is an L5 developer-tool product handled elsewhere, and CoreWeave Inference (model serving) is only mentioned as plain text.

## Where it sits
- Layer: [L14 Compute infrastructure](../layers/l14-compute-infrastructure.md)
- Runs on: [L16 silicon](../layers/l16-silicon-hardware.md), NVIDIA GPUs such as GB200 (see [NVIDIA Blackwell](nvidia-blackwell.md))
- Hosts: [Kubernetes](kubernetes.md) workloads (CKS), Slurm via SUNK (plain text)
- Alternatives (same layer): [Lambda](lambda-cloud.md), [RunPod](runpod.md), [Amazon EC2](aws-ec2.md), [Google Compute Engine](google-compute-engine.md), [Azure VMs](azure-vms.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Kubernetes-native platform | Docs describe the CoreWeave Kubernetes Service (CKS) plus the storage and networking products clusters use | VERIFIED | https://docs.coreweave.com/ (2026-12-08) |
| Slurm and serving | Docs list SUNK for Slurm on Kubernetes and CoreWeave Inference for serving models | VERIFIED | https://docs.coreweave.com/ (2026-12-08) |
| GPU claim | Homepage says it is the "First NVIDIA Exemplar Cloud for training on NVIDIA GB200 NVL72" | MARKETING | https://www.coreweave.com/ (2026-12-08) |
| Public company | Homepage structured data gives the ticker as XNAS CRWV (Nasdaq). IPO was in 2025 (March per a secondary source); the sources I saw disagree on IPO price and size, so none is recorded | VERIFIED (ticker); SECONDARY (date) | https://www.coreweave.com/ ; https://www.constellationr.com/index.php/insights/news/coreweaves-ipo-what-you-need-know (search result, 2026-12-08) |
| Weights & Biases | CoreWeave announced the acquisition of Weights & Biases in March 2025; completion reported as May 5, 2025; price not disclosed by the companies (about $1.7 billion reported by press citing sources) | SECONDARY | https://latent.space/wiki/coreweave/ (search result, 2026-12-08; a second press URL returned 404 and was removed) |
| Billing unit | Pricing page lists On-Demand and Spot prices "Per Hour" per instance (e.g. GB300 NVL72 rows; some "Contact sales"); rates not copied here | VERIFIED | https://www.coreweave.com/pricing (2026-12-08) |
| Isolation / platform | Docs centre on CoreWeave Kubernetes Service (CKS) with its storage and networking products; whether nodes are bare metal or VMs and InfiniBand details were not read | VERIFIED (CKS) / UNVERIFIED (rest) | https://docs.coreweave.com/ (2026-12-08) |

## Limits and gotchas
- GPU instance types and which GPU each maps to were not read from CoreWeave's own pages in this pass; unknown here.
- Capacity is contracted and region-limited; availability and pricing are not recorded.
- The Weights & Biases deal price is not company-confirmed.
- As a public company its financials, customers and capacity change quarterly; none are claimed here.

## Run it locally?
No. Provider-managed cloud; customers use CKS clusters and the CoreWeave console/API.

## Pricing
Checked 2026-12-08 · pricing page: https://www.coreweave.com/pricing (US list price; the page does not name a region)

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Instance-hour, NVIDIA HGX H100 (8 GPU, 128 vCPU, 2,048 GB RAM) | whole 8-GPU node, On-Demand | $64.56 / hr (= $8.07 / GPU / hr CALCULATED: 64.56 / 8; page lists "Inference Single GPU Price" $8.07 / hr) | page says "Per Hour"; billing increment not stated | VERIFIED | https://www.coreweave.com/pricing (2026-12-08) |
| Instance-hour, HGX H100, Spot | same, interruptible | $22.24 / hr (= $2.78 / GPU / hr CALCULATED) | not stated | VERIFIED | same |
| Instance-hour, HGX H200 | 8-GPU node | On-Demand $65.12 / hr; Spot $23.68 / hr | not stated | VERIFIED | same |
| Instance-hour, HGX B200 | 8-GPU node | On-Demand $115.04 / hr; Spot $40.08 / hr | not stated | VERIFIED | same |
| Instance-hour, HGX B300 | 8-GPU node | On-Demand $150.40 / hr; Spot $43.20 / hr | not stated | VERIFIED | same |
| Instance-hour, GB200 NVL72 (4 GPU instance) | 4-GPU instance | On-Demand $55.08 / hr; Spot "N/A"; single-GPU inference price $13.77 / hr | not stated | VERIFIED | same |
| Instance-hour, GB300 NVL72 (4 GPU) | 4-GPU instance | "Contact sales" | n/a | VERIFIED | same |
| Instance-hour, A100 / L40S / L40 / GH200 | 8-GPU nodes (GH200 1 GPU) | A100 $33.92 (Spot $11.04); L40S $26.40 (Spot $9.04); L40 $21.20 (Spot $7.52); GH200 $6.50 (Spot N/A) | not stated | VERIFIED | same |
| Instance-hour, RTX PRO 6000 Blackwell (8 GPU) | 8-GPU node | High Memory $43.36 (Spot $14.00); Standard Memory $39.20 (Spot $12.40) | not stated | VERIFIED | same |
| Instance-hour, CPU-only | CPU nodes | e.g. AMD Turin 9655P 192 vCPU / 768 GB: $13.74 On-Demand, $5.21 Spot; Intel Ice Lake 96 vCPU: $3.36 / $2.40; AMD Genoa 9654 384 vCPU: $7.25 / $4.35 | not stated | VERIFIED | same |
| AI Object Storage GB-month | object storage | Hot $0.06, Warm $0.03, Cold $0.015, Archive $0.0125 per GB / mo (Archive "Limited Availability, Contact CoreWeave") | monthly; GB = GiB (2^30 bytes) | VERIFIED | same |
| Distributed File Storage GB-month | file storage | $0.070 / GB / mo | monthly | VERIFIED | same |
| Public IP | address | $4.00 per IP / month; Bring Your Own IP $4.00 one-time setup per IP | monthly | VERIFIED | same |
| Direct Connect | dedicated/virtual network ports | Dedicated: 10G $1,250, 100G $12,500, 400G $50,000 per month; Virtual DX 10G $1,500 | monthly | VERIFIED | same |
| Egress / transfer | internet and intra-CoreWeave data transfer | "Free" ("Data transfer between CoreWeave and internet": Free; within CoreWeave: Free); NAT Gateway Free; VPC Free | n/a | VERIFIED | same |
| CKS control plane / SUNK | Kubernetes / Slurm | "Free"; SUNK "Free*" ("*Excludes CPU Resource Usage required to operate SUNK") | n/a | VERIFIED | same |

**Modifiers:** Spot is roughly one third of On-Demand for HGX nodes (H100 22.24 / 64.56 = 34% CALCULATED); spot terms are a separate "Spot Terms of Service" page (unread). "Reserved Compute Capacity: CoreWeave offers up to 60% discounts over our On-Demand prices for committed usage" - actual reserved rates and term lengths not published (contact sales). Inference single-GPU price "is exclusively applicable to the CoreWeave inference platform customers". No batch or cache modifiers (not a token product).
**Free tier and credits:** none found on the pricing page.
**Tier gates:** reserved/committed capacity, GB300 NVL72, Archive storage, and single-GPU inference pricing are sales-led ("Contact sales" / account executive). Dedicated Storage (VAST clusters) priced by contact. Weights & Biases / CoreWeave Forge (serverless inference per token, sandboxes) has a separate "Forge Pricing" page, not read.
**Limits that act like prices:** smallest H100 shape is 8 GPUs ($64.56 / hr); GB200/GB300 instances are 4 GPUs; capacity is not guaranteed on On-Demand/Spot (spot is interruptible); no self-serve quota numbers on the page.
**Idle / hidden costs:** instances bill per hour listed while allocated (idle time not addressed on the page: UNVERIFIED). Storage "no operational, early deletion, egress, or transfer fees". Public IPs $4.00 / month each. Direct Connect cross-connect costs extra ("does not include the cost of cross connect").
**Price history (last 12 months):** 2025-12-16 snapshot (https://web.archive.org/web/20251216064621/https://coreweave.com/pricing, VERIFIED-ARCHIVE) listed On-Demand per hour: HGX H100 $49.24, HGX H200 $50.44, GB200 NVL72 $42.00, L40S $18.00, A100 $21.60, GH200 $6.50 (no Spot column on that snapshot). Now: HGX H100 $64.56 (+31.1% CALCULATED: 64.56 / 49.24), H200 $65.12 (+29.1%), GB200 NVL72 $55.08 (+31.1%), L40S $26.40 (+46.7%), A100 $33.92 (+57.0%), GH200 $6.50 (no change); storage Hot $0.06 / Warm $0.03 / Cold $0.015 per GB / mo and public IP $4.00 unchanged. Exact change dates unknown (later snapshots not fetched). The page also links to "CoreWeave classic pricing" (unread).

## Sources
- https://www.coreweave.com/pricing (read 2026-12-08, VERIFIED)
1. https://docs.coreweave.com/ (accessed 2026-12-08)
2. https://www.coreweave.com/ (accessed 2026-12-08)
3. https://latent.space/wiki/coreweave/ (search result only, 2026-12-08)
4. https://www.constellationr.com/index.php/insights/news/coreweaves-ipo-what-you-need-know (search result only, 2026-12-08)
