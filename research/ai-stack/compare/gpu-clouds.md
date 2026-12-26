---
title: "Compare: GPU clouds (L14)"
layer: L14
---
# Compare: GPU clouds (L14 only)

Scope: places that rent you a machine, a container or GPU-seconds, on
[L14 Compute infrastructure](../layers/l14-compute-infrastructure.md). Token APIs (L7) and agent platforms (L6) are
out of scope even when the same company sells them. Facts come from the providers' own pages, cited on each product page
(accessed 2026-12-08). No prices are copied. Rates change; read the provider's pricing page.

| product | sub-kind | billing unit | NVIDIA Hopper | NVIDIA Blackwell | other accelerators | isolation | notable AI features |
|---|---|---|---|---|---|---|---|
| [Amazon EC2](../products/aws-ec2.md) | hyperscaler VMs | per second for Linux On-Demand (partial hours); Capacity Blocks paid up front | P5 = H100; P5e/P5en = H200 | P6-B200, P6-B300, P6e-GB200 | Trainium (Trn1/2/3), Inferentia (Inf1/2), Gaudi (DL1), Qualcomm AI100 (DL2q) | VM on the Nitro system | Capacity Blocks for ML, EFA networking, UltraServers |
| [Google Compute Engine](../products/google-compute-engine.md) | hyperscaler VMs | 1-minute minimum, then per second | A3 High/Mega/Edge = H100; A3 Ultra = H200 | A4 = B200; A4X = GB200; A4X Max = GB300 | TPUs via Cloud TPU (separate product, see [Google TPU](../products/google-tpu.md)) | VM (hypervisor not read) | NVLink mesh within VM; up to 3,600 Gbps per VM network (A3 Ultra, A4) |
| [Azure Virtual Machines](../products/azure-vms.md) | hyperscaler VMs | unknown (pricing page not conclusive) | ND-H100-v5, ND-H200-v5, NCads_H100_v5 | ND GB200-v6, ND GB300-v6 | ND_MI300X_v5 (AMD) | VM (hypervisor not read) | ND GB200-v6: 2 Grace CPUs + 4 Blackwell GPUs per VM |
| [CoreWeave](../products/coreweave.md) | GPU cloud | per hour (On-Demand and Spot listed) | not read | GB200 NVL72 (homepage, MARKETING), GB300 NVL72 (pricing page) | none found | Kubernetes service (CKS); node type not read | Kubernetes-native; public company (Nasdaq CRWV) |
| [Lambda](../products/lambda-cloud.md) | GPU cloud | per minute | H100 SXM/PCIe, GH200 | HGX B200 | none found | VM ("GPU-backed virtual machine instances") | 1x/2x/4x/8x GPU instance sizes |
| [RunPod](../products/runpod.md) | GPU cloud + serverless | per second (Pods) | H100 SXM/NVL, H200 | B200, B300 | AMD MI300X | container (runtime unknown) | Pods, Serverless endpoints, Instant Clusters; Secure vs Community cloud |
| [Modal](../products/modal.md) (also L5) | serverless GPU | per second | H100, H200 | B200, B300 | none found | gVisor containers or microVMs | Python-defined functions; up to 8 GPUs per container; Sandboxes API for untrusted code |

## Reading the table
- **Hyperscalers** have the widest catalogue and their own accelerators. Capacity for the newest GPUs often needs a
  reservation (EC2 Capacity Blocks).
- **GPU clouds** (CoreWeave, Lambda, RunPod pods) rent NVIDIA machines with fewer surrounding services, mostly by the hour or minute.
- **Serverless GPU** (Modal, RunPod Serverless) bills by the second and scales to zero. You give it code or a container,
  not a VM.
- **Isolation differs:** full VMs (EC2, GCE, Azure, Lambda), containers (RunPod), gVisor or microVM sandboxes (Modal).
  This matters when running untrusted agent code: compare [sandbox isolation](sandbox-isolation.md).

## Gaps
Azure's billing granularity, the hypervisors behind GCE and Azure, CoreWeave node isolation, and RunPod's container
runtime are unknown from the pages read.
