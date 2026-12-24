---
title: Kubernetes
layer: L13
also_layers: []
role: os-infra
operated_by: self-hosted
license: open-source (Apache-2.0, not re-verified this pass)
maturity: GA (latest minor 1.37, patch 1.37.3 released 2026-11-25; source: kubernetes.io/releases, accessed 2026-12-08)
vendor: CNCF
---
# Kubernetes
Kubernetes is the open-source container orchestrator, governed by the Cloud Native Computing Foundation (CNCF). It schedules containers across a cluster of machines and is the common substrate for running model servers, training jobs and agent workloads at scale. You run it yourself or use a managed offering from a cloud provider (those managed services are products of the provider, not covered here). It is NOT a container runtime (it uses containerd or CRI-O), NOT an inference server (see [vLLM](vllm.md), [KServe](kserve.md), which run on it), and has no GPU awareness of its own beyond generic device and resource APIs.

## Where it sits
- Layer: [L13 Driver / OS / container](../layers/l13-driver-os-container.md)
- Runs on: [Linux kernel](linux-kernel.md), nodes on [L14](../layers/l14-compute-infrastructure.md) such as [Amazon EC2](aws-ec2.md), [CoreWeave](coreweave.md)
- Uses: [NVIDIA Container Toolkit](nvidia-container-toolkit.md) and the NVIDIA device plugin / GPU Operator (plain text)
- Serves: [KServe](kserve.md), [vLLM](vllm.md) deployments
- Alternatives (same layer): Nomad, Slurm for HPC-style scheduling (plain text); single-host [Docker](docker.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Release cadence | Latest listed: 1.37 (patch 1.37.3, 2026-11-25), 1.36.7 also 2026-11-25; minor versions get about 1 year of patch support | VERIFIED | https://kubernetes.io/releases/ (2026-12-08) |
| Dynamic Resource Allocation (DRA) | Feature lets you request and share resources (such as GPUs) among Pods; Stable since v1.35, first available in v1.30; feature gate is locked on | VERIFIED | https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/ (2026-12-08) |
| GPU scheduling (classic) | Via vendor device plugins exposing extended resources such as nvidia.com/gpu | SECONDARY | NVIDIA device plugin docs not fetched; see https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/index.html (2026-12-08) |
| AI Conformance program | CNCF launched the Certified Kubernetes AI Conformance program in Nov 2025; per-release requirements start at v1.33; 31 certified platforms by March 2026 (up from 18) | SECONDARY | https://www.cncf.io/announcements/2026/03/24/cncf-nearly-doubles-certified-kubernetes-ai-platforms/ (search result, 2026-12-08) |
| Conformance scope | March 2026 update added agentic-workload validation and aligned to v1.35 primitives; requirements are developed in the open at github.com/cncf/ai-conformance | SECONDARY | same CNCF announcement (search result, 2026-12-08) |
| Analyst criticism | TechTarget reported analysts questioning vendor participation in the program | SECONDARY | https://www.techtarget.com/searchitoperations/news/366634474/CNCF-Kubernetes-AI-program-faces-scrutiny-from-IT-analysts (search result, 2026-12-08) |
| Isolation | Pods are containers sharing the node kernel; stronger sandboxes (e.g. [gVisor](gvisor.md)) plug in through RuntimeClass | SECONDARY | https://gvisor.dev/docs/ (see gVisor page, 2026-12-08) |

## Limits and gotchas
- Kubernetes does not know GPU models, topology or interconnect by itself; DRA and vendor drivers supply that, and their versions must match the Kubernetes version.
- I did not read the DRA page beyond its feature-state notice; DRA's maturity of sub-features (e.g. partitionable devices) is unknown here.
- AI Conformance figures come from CNCF's March 2026 announcement as seen in a search snippet; the current count is unknown.
- Operating a cluster (upgrades, networking, storage) is substantial work; managed services reduce it.

## Run it locally?
Yes, in small form: kind, minikube or k3s run a cluster on a laptop. Real GPU testing needs a Linux machine with an NVIDIA GPU, driver and container toolkit.

## Pricing
Checked 2026-12-08 · pricing pages: https://aws.amazon.com/eks/pricing/ , https://cloud.google.com/kubernetes-engine/pricing , https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/ (Kubernetes itself has no price; the three paid items below are the managed control planes of the cloud providers, priced per cluster-hour). USD, list price, US regions (EKS and GKE fees are flat; AKS rows from the Azure Retail Prices API for eastus).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | the Kubernetes software | free; LICENSE file begins "Apache License Version 2.0, January 2004" | n/a | VERIFIED | https://raw.githubusercontent.com/kubernetes/kubernetes/master/LICENSE (2026-12-08) |
| Amazon EKS cluster, standard Kubernetes version support | control-plane hours per cluster | `$0.10 per cluster per hour` | per hour on the page; "per cluster per hour fee based on the cluster's Kubernetes version" | VERIFIED | https://aws.amazon.com/eks/pricing/ (2026-12-08) |
| Amazon EKS cluster, extended Kubernetes version support | control-plane hours per cluster | `$0.60 per cluster per hour` ("Standard Kubernetes version support + $0.50 per cluster per hour") | per cluster-hour | VERIFIED | same page (2026-12-08) |
| GKE cluster management fee (all modes) | control-plane hours per cluster | "A flat cluster management fee of $0.10 per cluster per hour (charged in 1 second increments) applies to all GKE clusters irrespective of the mode of operation, cluster size, or topology." | 1 second increments | VERIFIED | https://cloud.google.com/kubernetes-engine/pricing (2026-12-08) |
| GKE free tier credit | offsets the fee of one zonal or Autopilot cluster | "The GKE free tier provides $74.40 in monthly credits per billing account, which is equivalent to one free Autopilot or zonal Standard cluster per month." | per billing account per month | VERIFIED | same page (2026-12-08) |
| AKS Standard tier ("Standard Uptime SLA" meter) | control-plane hours per cluster | `$0.1 / hour` (API, effective 2020-03-01) | per hour | VERIFIED | https://prices.azure.com/api/retail/prices (2026-12-08) |
| AKS Premium / Long Term Support ("Standard Long Term Support" meter) | control-plane hours per cluster on a long-term-support version | `$0.6 / hour` (API, effective 2023-05-01) | per hour | VERIFIED | same API (2026-12-08) |
| AKS Automatic hosted control plane | control-plane hours | `$0.16 / hour` (API, effective 2025-10-01); further "Automatic" meters of `$0.007312` to `$0.035952` per hour not decoded | per hour | VERIFIED (row); UNVERIFIED (what the other meters count) | same API (2026-12-08) |
| AKS Free tier | control plane | page text: "Start with the Free tier (No SLA) for experimentation and development and pay only for underlying resources." | n/a | VERIFIED | https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/ (2026-12-08) |
| AKS "FreeTierInfrastructureCost Uptime SLA" meter | not explained on the pages read | `$0.05 / hour` (API, effective 2026-10-01) | per hour | VERIFIED (row exists); UNVERIFIED (when it is charged) | same API (2026-12-08) |

**Modifiers:** EKS extended support is +`$0.50 / cluster-hour` (6x standard, CALCULATED 0.60 / 0.10); a version enters extended support 14 months after its release in EKS and extended support lasts 12 months (page text: "first 14 months ... next 12 months"). GKE Extended release channel can add a further fee for versions in extended support (exact rate not read). AKS Long Term Support is 6x the Standard fee (CALCULATED 0.6 / 0.1).
**Free tier and credits:** GKE: $74.40 per month per billing account (above; applies only to zonal and Autopilot clusters, not Regional clusters; unused credit does not roll over). AKS: Free tier has no SLA and no control-plane fee on the page. EKS: no free control plane.
**Tier gates:** AKS Free = no SLA; Standard (paid) = uptime SLA; Premium = long-term support (per the meter names above). EKS pays more to stay on old versions.
**Limits that act like prices:** none read (cluster-count and node quotas not read).
**Idle / hidden costs:** the control-plane fee accrues whether or not any node runs; worker nodes (EC2 / Compute Engine / VMs - see [Amazon EC2](aws-ec2.md), [Google Compute Engine](google-compute-engine.md), [Azure VMs](azure-vms.md)), load balancers, disks and egress are billed separately. EKS Auto Mode and EKS Capabilities have their own pricing (named on the EKS page; not read).
**Price history (last 12 months):** AKS: new meter "FreeTierInfrastructureCost" effective 2026-10-01 and Automatic meters effective 2025-10-01 (Retail Prices API fields); Standard `$0.1` (2020-03-01) and Long Term Support `$0.6` (2023-05-01) unchanged. EKS and GKE: not checked.

**Scenarios (S3 = 720 h of one control plane; S1, S2, S4 = n/a for the software; CALCULATED):**
- EKS standard `0.10 x 720 = $72.00`; EKS extended support `0.60 x 720 = $432.00`.
- GKE `0.10 x 720 = $72.00` for a Regional cluster; a first zonal or Autopilot cluster per billing account is covered by the `$74.40` credit (`72.00 - 74.40 < 0`, so `$0.00`).
- AKS Free `$0.00` (control plane; the unexplained `$0.05` meter would add `0.05 x 720 = $36.00` if it applies, UNVERIFIED); AKS Standard `0.1 x 720 = $72.00`; AKS Premium / Long Term Support `0.6 x 720 = $432.00`; AKS Automatic hosted control plane `0.16 x 720 = $115.20`.

## Sources
1. https://kubernetes.io/releases/ (accessed 2026-12-08)
5. https://raw.githubusercontent.com/kubernetes/kubernetes/master/LICENSE (read 2026-12-08, VERIFIED); https://aws.amazon.com/eks/pricing/ , https://cloud.google.com/kubernetes-engine/pricing , https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/ , https://prices.azure.com/api/retail/prices (all read 2026-12-08, VERIFIED)
2. https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/ (accessed 2026-12-08)
3. https://www.cncf.io/announcements/2026/03/24/cncf-nearly-doubles-certified-kubernetes-ai-platforms/ (search result only, 2026-12-08)
4. https://www.techtarget.com/searchitoperations/news/366634474/CNCF-Kubernetes-AI-program-faces-scrutiny-from-IT-analysts (search result only, 2026-12-08)
