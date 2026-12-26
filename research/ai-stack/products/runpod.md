---
title: RunPod
layer: L14
also_layers: []
role: compute
operated_by: provider-managed
license: proprietary
maturity: GA (docs last modified 2026-10-23 per docs.runpod.io/pods/overview, accessed 2026-12-08)
vendor: RunPod
---
# RunPod

RunPod (the docs write "Runpod") is a GPU and CPU cloud sold by Runpod. It rents GPUs as container-based Pods, as autoscaling Serverless endpoints, and as multi-node Instant Clusters, and it also hosts ready-made model endpoints ("Public Endpoints"). Users are ML developers who want cheap, quick GPU access. It is not a hyperscaler, and a Pod is a container rather than a full VM, so you cannot run your own Docker daemon inside it.

## Where it sits
- Layer: [L14 Compute infrastructure](../layers/l14-compute-infrastructure.md)
- Runs on: [NVIDIA H100/H200](nvidia-h100.md), [NVIDIA Blackwell](nvidia-blackwell.md), [AMD Instinct](amd-instinct.md) (MI300X), plus consumer/workstation NVIDIA cards
- Deploys to: customer container images (Docker templates)
- Alternatives (same layer): [Lambda Cloud](lambda-cloud.md), [Modal](modal.md), [CoreWeave](coreweave.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Product forms | Pods (dedicated GPU/CPU instances for containerized workloads), Serverless (pay-per-second, autoscaling), Instant Clusters (managed multi-node), Public Endpoints (hosted models), Flash (run Python functions on remote GPUs from a local terminal) | VERIFIED | https://docs.runpod.io/overview (2026-12-08) |
| Billing unit | Pods billed by the second for compute and storage; no ingress/egress fees. On-demand needs at least one hour of credit to deploy. Savings plans are deprecated | VERIFIED | https://docs.runpod.io/pods/pricing (2026-12-08) |
| Storage prices (docs) | Container disk $0.10/GB/month running; volume disk $0.10 running / $0.20 stopped; network volume $0.07/GB/month under 1 TB (as of 2026-12-08) | VERIFIED | https://docs.runpod.io/pods/pricing (2026-12-08) |
| GPU types | Docs list includes H100 SXM 80 GB, H100 NVL 94, H200 SXM 141, B200 180, B300 288, AMD MI300X 192, A100, L40S, RTX 4090/5090, RTX PRO 6000 and more | VERIFIED | https://docs.runpod.io/references/gpu-types (2026-12-08) |
| Secure vs Community | Secure Cloud runs in T3/T4 data centres; Community Cloud connects individual compute providers through a "vetted peer-to-peer system" | VERIFIED | https://docs.runpod.io/pods/overview (2026-12-08) |
| Isolation model | Container (Docker run by Runpod for you). Underlying sandbox technology: unknown | VERIFIED (container); unknown (runtime) | https://docs.runpod.io/pods/overview (2026-12-08) |
| Instant Clusters | Managed multi-node, stated 1600-3200 Gbps between nodes; Slurm clusters documented | VERIFIED (vendor figure) | https://docs.runpod.io/instant-clusters (2026-12-08) |
| Hybrid Cloud | Beta feature to attach your own compute | VERIFIED (listed in docs nav only) | https://docs.runpod.io/pods/pricing (2026-12-08) |

## Limits and gotchas
- Docker Compose is not supported on Pods, UDP is not supported (TCP/HTTP only), and Windows is not supported (docs, 2026-12-08).
- Container disk is erased when a Pod stops; use volume or network volumes for persistence.
- Community Cloud hosts are third-party providers; the docs call the system vetted but give no isolation detail.
- GPU availability per type and region was not checked; prices are shown in the console at deploy time, not in the docs.
- Company details (funding, ownership) not researched.

## Run it locally?
No. It is a rented service. Serverless worker images and Pod templates are ordinary Docker images that can be run on any NVIDIA Docker host, but the platform itself is not available to self-host (Hybrid Cloud beta lets you add your own compute to the Runpod platform; details unread).

## Pricing
Checked 2026-12-08 · pricing page: https://www.runpod.io/pricing (page header: "Updated December 3, 2026"); docs: https://docs.runpod.io/pods/pricing , https://docs.runpod.io/serverless/pricing

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Pod GPU-hour, H100 SXM 80 GB | dedicated GPU container (20 vCPU, 125 GB RAM included) | $4.39 / hr (= $0.001219 / sec CALCULATED: 4.39 / 3600) | "billed by the second"; need 1 hour of credit to deploy | VERIFIED | https://www.runpod.io/pricing (2026-12-08) |
| Pod GPU-hour, H100 PCIe / H100 NVL | same | $2.89 / hr / $3.19 / hr | per second | VERIFIED | same |
| Pod GPU-hour, H200 / B200 / B300 | same | $5.29 / hr / $8.99 / hr / $9.29 / hr | per second | VERIFIED | same |
| Pod GPU-hour, A100 PCIe / A100 SXM 80 GB | same | $2.09 / hr / $2.19 / hr | per second | VERIFIED | same |
| Pod GPU-hour, L40S / RTX 4090 / L4 / A40 | same | $1.09 / $0.89 / $0.69 / $0.59 per hr | per second | VERIFIED | same |
| Serverless GPU-hour, H100 80 GB (worker) | GPU time while a worker runs (cold start + execution + idle timeout) | $5.89 / hr (= $0.001636 / sec CALCULATED: 5.89 / 3600) | "rounded up to the nearest second" | VERIFIED | same + https://docs.runpod.io/serverless/pricing |
| Serverless GPU-hour, H200 / B200 / B300 / A100 / L40-class 48 GB / L4-class 24 GB | same | $6.99 / $12.19 / $13.99 / $2.99 / $1.89 / $0.75 per hr | per second | VERIFIED | same |
| Instant Cluster GPU-hour (up to 64 GPUs) | multi-node GPU time | H100 SXM $4.79 / GPU / hr; H200 SXM $6.35; B200 $9.59; B300 $10.79; A100 SXM $2.15 | "no commitments" | VERIFIED | same |
| Container disk GB-month | worker/pod local disk | $0.10 / GB / month running; "Not charged" when Pod stopped | per second (pods); 5-minute intervals (serverless) | VERIFIED | https://docs.runpod.io/pods/pricing (2026-12-08) |
| Volume disk GB-month | persistent pod disk | $0.10 / GB / month running; $0.20 / GB / month stopped | per second | VERIFIED | same |
| Network volume GB-month | shared persistent storage | $0.07 / GB / month (< 1 TB); $0.05 / GB / month (> 1 TB); same when stopped; High-Performance tier $0.14 / GB / mo | hourly | VERIFIED | same + pricing page |
| Egress / ingress | data transfer | "no fees for data ingress or egress" | n/a | VERIFIED | https://docs.runpod.io/pods/pricing |
| Public Endpoints | hosted models | e.g. Seedream 4.0 T2I $0.0270 per request; Whisper V3 Large $0.05 per 1000 characters | per request / characters | VERIFIED | https://www.runpod.io/pricing |
| Pod GPU-hour, Community Cloud (peer-hosted) | same GPU time on community hosts | H100 SXM $2.69 / hr; H100 PCIe $1.99; H100 NVL $2.59; H200 $3.59; B200 $5.98; B300 $6.94; A100 SXM $1.39; L40S $0.79; L4 $0.44 (page text: "Community Cloud $2.69/hr, Secure Cloud $4.39/hr" for H100 SXM) | per second | VERIFIED (lead review) | https://www.runpod.io/pricing (2026-12-08, structured data on the page) |

**Modifiers:** Community Cloud vs Secure Cloud: the Pod rates in the rows above (other than the Community row) are the **Secure Cloud** rates; the page states, for example, "On-demand H100 SXM cloud GPU rental on Runpod. Community Cloud $2.69/hr, Secure Cloud $4.39/hr" (H100 SXM Community = 38.7% cheaper, CALCULATED: 1 - 2.69/4.39). Flex vs Active serverless workers: docs say flex = "Standard per-second rate", active = "Discounts available through sales inquiry"; the pricing page extract lists one rate per GPU, active-worker rate UNVERIFIED. Savings plans: "deprecated and can no longer be purchased" (existing ones cover GPU compute only). Reserved Clusters (1/3/6/12/12+ months): "Contact sales" for B200, H200 SXM, H100 SXM, A100 SXM, B300, L40S. No spot/interruptible price on the page.
**Free tier and credits:** none found on the pricing or docs pages read (prepaid credits balance model).
**Tier gates:** "Runpod offers custom pricing plans for large scale and enterprise workloads" (contact sales); volume discounts for active workers via sales.
**Limits that act like prices:** "Minimum balance: Pods are automatically stopped when your account balance reaches $0"; pods without a network volume are terminated and data lost. "Spend limit: Default limit of $80/hour across all resources. Contact support to increase."
**Idle / hidden costs:** Serverless "Workers are billed during" cold start (model load in handler; image pull and model-cache download normally not billed), execution, and idle timeout (default 5 seconds); a scaled-down worker "is not billed". Stopped pods still pay volume disk $0.20 / GB / mo and network volumes $0.07 / GB / mo; container disk is free when stopped (data erased). No egress fees.
**Price history (last 12 months):** 2025-12-07 snapshot (https://web.archive.org/web/20251207140114/https://www.runpod.io/pricing, VERIFIED-ARCHIVE) loaded, but its GPU rates are JavaScript-rendered (shown as "$ 0 /s"), so GPU rate changes could not be compared. Storage on that snapshot: container disk $0.10 / GB / mo, volume disk $0.10 running / $0.20 idle, network volume $0.07 under 1 TB / $0.05 over 1 TB per GB / mo (all unchanged). Docs show Pods pricing last modified 2026-10-23, Serverless pricing 2026-12-03, pricing page updated 2026-12-03 (date stamps only, not rate changes).
Backfill 2026-12-08 (VERIFIED-ARCHIVE, raw snapshots of https://www.runpod.io/pricing; the 2026-03-13 snapshot also renders GPU rates as "$ 0 /s", so only two later snapshots carry numbers):
- 2026-03-13 | not determinable (GPU rates JavaScript-rendered, "$ 0 /s"); meta description "Rent H100 80GB from $1.99/hr, RTX 4090 from $0.34/hr" (the same text appears in all four snapshots) | http://web.archive.org/web/20260313111731/https://www.runpod.io/pricing
- 2026-06-11 | per-hour rates in the page text (Secure-Cloud style single price per GPU): H100 SXM "$ 3.29 /hr", H100 PCIe "$ 2.89", H100 NVL "$ 3.19", H200 "$ 4.39", B200 "$ 5.89", RTX Pro 6000 "$ 2.09", A100 PCIe "$ 1.39", A100 SXM "$ 1.49", L40S "$ 0.86", RTX 4090 "$ 0.69", RTX A5000 "$ 0.27" | http://web.archive.org/web/20260611044548/https://www.runpod.io/pricing
- between 2026-06-11 and 2026-09-11 | the page now prints Community Cloud and Secure Cloud prices: Secure Cloud H100 SXM $3.29 -> "$3.49/hr" (Community "$2.69/hr"), B200 $5.89 -> "$6.79/hr" (Community "$5.98/hr"), A100 PCIe $1.39 -> "$1.59/hr" (Community "$1.19/hr"), A100 SXM $1.49 -> "$1.59/hr" (Community "$1.39/hr"), RTX 4090 $0.69 -> "$0.74/hr" (Community "$0.34/hr"); H100 PCIe "$2.89/hr" and H100 NVL "$3.19/hr" (Secure) unchanged (Community "$1.99" and "$2.59") | http://web.archive.org/web/20260911181522/https://www.runpod.io/pricing
- Not reconciled: the rates in the table above (H100 SXM $4.39, B200 $8.99, A100 $2.09 / $2.19, RTX 4090 $0.89 per hour) are higher than every archived figure; they may be a different price class (the archived pages show Secure and Community Cloud only) or a later increase - no snapshot after 2026-09-11 was read, so the cause and date are unknown.

## Sources
- https://www.runpod.io/pricing (read 2026-12-08, VERIFIED)
- https://docs.runpod.io/serverless/pricing (read 2026-12-08, VERIFIED)
- https://docs.runpod.io/overview (read 2026-12-08, VERIFIED)
- https://docs.runpod.io/pods/overview (read 2026-12-08, VERIFIED)
- https://docs.runpod.io/pods/pricing (read 2026-12-08, VERIFIED)
- https://docs.runpod.io/references/gpu-types (read 2026-12-08, VERIFIED)
- https://docs.runpod.io/instant-clusters (read 2026-12-08, VERIFIED)
- Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251207140114/https://www.runpod.io/pricing ; http://web.archive.org/web/20260313111731/https://www.runpod.io/pricing ; http://web.archive.org/web/20260611044548/https://www.runpod.io/pricing ; http://web.archive.org/web/20260911181522/https://www.runpod.io/pricing
