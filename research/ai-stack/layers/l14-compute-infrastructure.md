---
title: L14 Compute infrastructure
layer: L14
---
# L14 Compute infrastructure

**Definition.** Machines you rent or own to run AI workloads: hyperscaler virtual machines and bare metal with GPUs or
accelerators, specialised GPU clouds, serverless GPU platforms billed per second, and desktops/workstations. What you
get is a machine, a container on a machine, or GPU-seconds, not a model API and not an agent.

**What belongs here.** AWS EC2, Google Compute Engine (and Cloud TPU VMs), Azure VMs, CoreWeave, Lambda, RunPod, Modal,
and owned hardware such as a Mac Studio or a DGX workstation (as a machine; the chip is L16).
**What does not.**
- If you send tokens and get tokens back and someone else chose the server: [L7](l7-model-api-gateway.md)
  (Together AI, Bedrock), even if the same company also rents GPUs.
- If you get an agent resource with sessions and identity: [L6](l6-managed-agent-platform.md).
- The chip itself: [L16](l16-silicon-hardware.md). The OS/container inside the machine:
  [L13](l13-driver-os-container.md).
- A serverless-GPU product with a sandbox API (Modal) is L14 with also_layers L5.

**Boundary tests.** Do you choose the GPU type and pay per machine-hour/second? -> L14. Do you choose a model and pay
per token? -> L7.

## Sub-kinds
| sub-kind | examples |
|---|---|
| hyperscaler instances | AWS EC2, Google Compute Engine, Azure VMs |
| GPU clouds ("neoclouds") | CoreWeave, Lambda, RunPod (pods) |
| serverless GPU | Modal, RunPod Serverless |
| owned machines | workstations, Apple silicon Macs, DGX-class desktops |

## Comparison
See [Compare: GPU clouds](../compare/gpu-clouds.md).

| product | vendor | sub-kind | billing unit | GPU types offered (source) | isolation | notable AI features |
|---|---|---|---|---|---|---|
| [Amazon EC2](../products/aws-ec2.md) | AWS | hyperscaler | per second (Linux On-Demand) | P5 H100, P5e H200, P6 B200/B300, P6e GB200; Trainium, Inferentia | Nitro VM | Capacity Blocks, EFA, UltraServers |
| [Google Compute Engine](../products/google-compute-engine.md) | Google | hyperscaler | 1-min minimum then per second | A3 H100/H200, A4 B200, A4X GB200, A4X Max GB300 | VM | TPUs via Cloud TPU; up to 3,600 Gbps/VM |
| [Azure VMs](../products/azure-vms.md) | Microsoft | hyperscaler | unknown | ND H100/H200 v5, ND GB200/GB300 v6, ND MI300X v5 | VM | Grace+Blackwell VMs |
| [CoreWeave](../products/coreweave.md) | CoreWeave | GPU cloud | per hour | GB200/GB300 NVL72 and others | Kubernetes (CKS) | Kubernetes-native |
| [Lambda](../products/lambda-cloud.md) | Lambda | GPU cloud | per minute | B200, H100, GH200, A100... | VM | 1-8 GPU instances |
| [RunPod](../products/runpod.md) | RunPod | GPU cloud + serverless | per second | B200, B300, H100, H200, MI300X... | container | Pods, Serverless, Instant Clusters |
| [Modal](../products/modal.md) | Modal | serverless GPU (also L5) | per second | B200, B300, H100, H200, A100... | gVisor or microVM | Sandboxes API |

Owned hardware (desktops) as machines: see [DGX Spark](../products/dgx-spark.md) and
[Apple silicon](../products/apple-silicon.md) Macs (their chips are L16). Details: [Compare: GPU clouds](../compare/gpu-clouds.md).

## Depends on (below)
Chips [L16](l16-silicon-hardware.md); the provider runs hypervisors and drivers
([L13](l13-driver-os-container.md)).

## Serves (above)
Everything that needs a machine: inference servers [L8](l8-inference-server.md), training jobs at L10,
sandbox services at [L5](l5-tools-services.md), hosted model APIs at L7.
