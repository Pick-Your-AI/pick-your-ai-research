---
title: Pricing compared - L10 ML frameworks, L11 kernels, L12 GPU runtimes, L13 OS/containers, L14 compute
---
# Pricing compared: L10-L14 (frameworks, kernels, GPU runtimes, OS/containers, compute infrastructure)

Checked 2026-12-08. Hubs: [Pricing hub](../pricing.md) · [Meters glossary](../meters-glossary.md).

The software in L10-L13 is almost entirely free: the meter there is a licence, not a rate. Money changes hands in
four places only: GPU machine time (L14), NVIDIA AI Enterprise subscriptions, Docker Desktop seats above a
company-size threshold, and managed Kubernetes control planes. Every rate below was read on the vendor's page on
2026-12-08 unless labelled otherwise; full tables, quotes and sources are on each product page.
Regions: AWS us-east-1 (N. Virginia); Azure East US; Google Cloud us-central1 (A3 H100 shapes; Google rates are
SECONDARY from a SKU mirror because the Google page renders prices with JavaScript).

## Meters

| product | meter (vendor's name) | function it measures | headline rate | evidence |
|---|---|---|---|---|
| [Amazon EC2](../products/aws-ec2.md) | On-Demand instance-hour ("per-second billing", 60 s minimum) | GPU machine time | p5.4xlarge (1 x H100) `$6.88 / hour`; p5.48xlarge (8 x H100) `$55.04 / hour`; p6-b200.48xlarge `$113.9328 / hour`; Capacity Block 8 x H100 `$47.757 / hour` | VERIFIED |
| [Google Compute Engine](../products/google-compute-engine.md) | VM instance-hour (1-minute minimum, then per second) | GPU machine time | a3-highgpu-1g (1 x H100) `$11.0612 / hour`; a3-highgpu-8g `$88.49 / hour` | SECONDARY (rates); VERIFIED (billing rule) |
| [Azure Virtual Machines](../products/azure-vms.md) | VM-hour ("1 Hour" meter in the Retail Prices API) | GPU machine time | NC40ads H100 v5 (1 x H100) `$6.98 / hour`; ND96isr H100 v5 (8 x H100) `$98.32 / hour` | VERIFIED |
| [CoreWeave](../products/coreweave.md) | instance-hour ("On-Demand Price ... / Hour"), 8-GPU node | GPU node time | HGX H100 `$64.56 / hour` (= `$8.07 / GPU-hour` CALCULATED); Spot `$22.24 / hour` | VERIFIED |
| [Lambda Cloud](../products/lambda-cloud.md) | price per GPU per hour, "bills in one-minute increments" | GPU VM time while running | 1x H100 SXM `$4.89 / GPU-hour`; 8x H100 SXM `$4.59 / GPU-hour` | VERIFIED |
| [Modal](../products/modal.md) | "GPU Tasks" per second, plus CPU per physical core-second and memory per GiB-second | serverless GPU time incl. load and idle keep-alive | H100 `$0.001192 / sec` (= `$4.2912 / hour` CALCULATED); CPU `$0.0000131 / core / sec`; memory `$0.00000222 / GiB / sec` | VERIFIED |
| [RunPod](../products/runpod.md) | Pod GPU-hour (billed by the second); Serverless worker-second | GPU container time | H100 SXM Pod `$4.39 / hour` Secure Cloud, `$2.69 / hour` Community Cloud; Serverless H100 `$5.89 / hour` | VERIFIED |
| [Kubernetes](../products/kubernetes.md) | none (Apache License 2.0); managed: cluster-hour (EKS, GKE "cluster management fee", AKS tier) | control-plane uptime | EKS `$0.10 / cluster-hour` (`$0.60` extended support); GKE `$0.10 / cluster-hour`; AKS Standard `$0.10 / cluster-hour`, Free tier `$0` | VERIFIED |
| [Docker](../products/docker.md) | Docker Desktop seat ("per user/mo") | named-user licence for Docker Desktop in larger organisations | Pro `$9`, Team `$15`, Business `$24` per user per month (annual billing) | VERIFIED |
| [CUDA](../products/cuda.md) | free (CUDA EULA); paid: NVIDIA AI Enterprise "Subscription" per GPU, or "Consumption / Pay as you go" per GPU-hour | licence + support per GPU | `$4,500 / GPU` per year; `$1 / hour / GPU + CSP Instance Cost(s)`; perpetual `$22,500 / GPU` | VERIFIED |
| [cuDNN](../products/cudnn.md) | none (NVIDIA cuDNN SLA, free); AI Enterprise as for CUDA | - | free | VERIFIED |
| [cuBLAS](../products/cublas.md) | none (ships under the CUDA EULA) | - | free | VERIFIED |
| [TensorRT](../products/tensorrt.md) | none (NVIDIA TensorRT SLA, free; some GitHub parts Apache-2.0) | - | free | VERIFIED |
| [NCCL](../products/nccl.md) | none (open source; repo LICENSE.txt) | - | free | VERIFIED |
| [CUTLASS](../products/cutlass.md) | none (BSD-3-Clause) | - | free | VERIFIED |
| [NVIDIA GPU driver](../products/nvidia-gpu-driver.md) | none (NVIDIA driver licence; open kernel modules MIT/GPLv2) | - | free; vGPU needs a paid licence (price not read) | VERIFIED |
| [NVIDIA Container Toolkit](../products/nvidia-container-toolkit.md) | none (Apache-2.0) | - | free | VERIFIED |
| [Triton](../products/triton-lang.md) | none (MIT) | - | free | VERIFIED |
| [FlashAttention](../products/flashattention.md) | none (BSD-3-Clause) | - | free | VERIFIED |
| [ROCm](../products/rocm.md) | none (MIT for the repo; some components proprietary) | - | free | VERIFIED |
| [oneDNN](../products/onednn.md) | none (Apache-2.0) | - | free | VERIFIED |
| [OpenVINO](../products/openvino.md) | none (Apache-2.0) | - | free | VERIFIED |
| [SYCL / oneAPI](../products/sycl-oneapi.md) | toolkits free; Intel Priority Support per named user per term | vendor support | "starts at $699" | SECONDARY |
| [OpenCL](../products/opencl.md) | open specification, free to implement; Khronos Adopter fee to claim conformance | conformance / trademark use | OpenCL 3.0 adopter fee `$25,000` member / `$30,000` non-member | VERIFIED |
| [Vulkan](../products/vulkan.md) | open specification; Khronos Adopter subscription | conformance / trademark use | `$95,000` member / `$120,000` non-member | VERIFIED |
| [WebGPU](../products/webgpu.md) | none (W3C royalty-free patent policy) | - | free | VERIFIED |
| [Metal](../products/metal.md) | free with Xcode (Apple platforms only); Apple Developer Program membership to distribute | App Store distribution | `$99` per membership year; Enterprise `$299` per year | VERIFIED |
| [Core ML](../products/core-ml.md) | free with Xcode; coremltools BSD-3-Clause; Apple Developer Program to distribute | App Store distribution | `$99` per membership year | VERIFIED |
| [PyTorch](../products/pytorch.md) | none (BSD-style) | - | free | VERIFIED |
| [TensorFlow](../products/tensorflow.md) | none (Apache-2.0) | - | free | VERIFIED |
| [JAX](../products/jax.md) | none (Apache-2.0) | - | free | VERIFIED |
| [XLA](../products/xla.md) | none (Apache-2.0) | - | free | VERIFIED |
| [ExecuTorch](../products/executorch.md) | none (BSD licence) | - | free | VERIFIED |
| [MLX](../products/mlx.md) | none (MIT) | - | free | VERIFIED |
| [ONNX Runtime](../products/onnx-runtime.md) | none (MIT) | - | free | VERIFIED |
| [ggml](../products/ggml.md) | none (MIT) | - | free | VERIFIED |
| [Firecracker](../products/firecracker.md) | none (Apache-2.0; you pay the host) | - | free | VERIFIED |
| [gVisor](../products/gvisor.md) | none (Apache-2.0; you pay the host) | - | free | VERIFIED |
| [Linux kernel](../products/linux-kernel.md) | none (GPL-2.0 WITH Linux-syscall-note); paid support per machine-year (Ubuntu Pro, RHEL) | vendor support and patches | Ubuntu Pro `$500` per server per year, `$25` per workstation per year; RHEL Server "Starting at US$383.90" | VERIFIED |

## Scenarios S1-S4

Area definitions (tokens do not apply): S1 = 10 minutes of one H100-class GPU. S2 = n/a (no token meter in
L10-L14). S3 = one H100-class GPU for 720 hours: on-demand / spot / 1-year commitment. S4 = S3 on-demand +
100 GB storage for a month + 100 GB internet egress. All results CALCULATED; formulas below.

| product (SKU) | S1 (10 min, 1 GPU) | S2 | S3 on-demand | S3 spot | S3 1-year | S4 |
|---|---|---|---|---|---|---|
| Amazon EC2 (p5.4xlarge, 1 x H100) | $1.15 | n/a | $4,953.60 | $3,363.98 | $3,900.96 (Savings Plan); $4,298.40 (Capacity Block) | $4,965.20 |
| Google Compute Engine (a3-highgpu-1g, us-central1) | $1.84 | n/a | $7,964.06 | $4,743.07 | $5,601.26 (1-year CUD, monthly figure) | $7,974.06 + egress (rate UNVERIFIED) |
| Azure VMs (NC40ads H100 v5) | $1.16 | n/a | $5,025.60 | $1,123.22 | $3,769.23 (1-year reservation) | $5,045.31 |
| CoreWeave (HGX H100 node, 8 GPUs; per GPU) | $1.35 per GPU ($10.76 per node), if billed pro rata (increment not published) | n/a | $5,810.40 per GPU ($46,483.20 per node) | $2,001.60 per GPU | at least $2,324.16 per GPU ("up to 60%" off; contact sales) | $46,490.20 per node |
| Lambda Cloud (1x H100 SXM) | $0.82 | n/a | $3,520.80 | n/a (no spot) | n/a (1 year+ = contact sales) | $3,520.80 + filesystem (rate UNVERIFIED) |
| Modal (H100, serverless) | $0.72 | n/a | $3,094.63 (GPU + minimum CPU/memory) | n/a (no spot tier) | n/a (contact sales) | $3,094.63 |
| RunPod (H100 SXM Pod) | $0.73 Secure / $0.45 Community / $0.98 Serverless | n/a | $3,160.80 Secure; $1,936.80 Community | n/a (no spot price on page) | n/a (savings plans deprecated; reserved = contact sales) | $3,167.80 |
| Kubernetes (managed control plane, 1 cluster) | n/a | n/a | EKS $72.00; GKE $72.00 ($0 net with the $74.40 credit); AKS Standard $72.00, Free $0 | n/a | n/a | n/a |
| CUDA + NVIDIA AI Enterprise (1 GPU) | n/a | n/a | $375.00 (subscription) or $720.00 (pay as you go) | n/a | $4,500 per year | $375.00 |
| Docker (Team, 10 seats) | n/a | n/a | n/a | n/a | n/a | $150.00 per month |
| Linux kernel (Ubuntu Pro, 1 server) | n/a | n/a | $41.67 | n/a | $500 per year | $41.67 |
| All other L10-L13 pages | n/a (free) | n/a | n/a | n/a | n/a | n/a |

## Workings

Constants: 10 min = 600 s = 1/6 h; 720 h = 2,592,000 s.

- **Amazon EC2** (us-east-1, AWS price feed): S1 `6.88 x 600 / 3600 = $1.1467` (per-second billing, 60 s minimum is
  below 600 s). S3 on-demand `6.88 x 720 = $4,953.60`; spot (p5.4xlarge spot price on 2026-12-08; spot prices move)
  `4.6722 x 720 = $3,363.98`; 1-year Compute Savings Plan No Upfront for p5.48xlarge `$43.344 / hour / 8 GPUs =
  $5.418 per GPU-hour x 720 = $3,900.96` (per-GPU share of the 8-GPU rate); Capacity Block 1 x H100 `$5.970 x 720 =
  $4,298.40`. S4 `4,953.60 + gp3 100 GB x $0.08 = $8.00 + public IPv4 $0.005 x 720 = $3.60 + egress $0 (first
  100 GB/month free) = $4,965.20`; if the free 100 GB is already used, add `100 x $0.09 = $9.00` -> `$4,974.20`.
- **Google Compute Engine** (us-central1; SECONDARY rates): S1 `11.0612 x 600 / 3600 = $1.8435` (1-minute minimum
  is below 600 s). S3 `11.0612 x 720 = $7,964.06`; Spot `6.5876 x 720 = $4,743.07`; 1-year CUD as published per
  month for a3-highgpu-1g `$5,601.26` (3-year `$3,546.37`). S4 `7,964.06 + pd-balanced 100 GB x $0.10 = $10.00 =
  $7,974.06` + egress (not retrieved).
- **Azure** (East US, Retail Prices API): S1 `6.98 x 600 / 3600 = $1.1633`. S3 `6.98 x 720 = $5,025.60`; Spot
  `1.56003 x 720 = $1,123.22`; 1-year reservation `$45,859 / 8,760 h x 720 = $3,769.23`. S4 `5,025.60 + P10
  managed disk (128 GiB) $19.71 + egress $0 (first 100 GB/month free) = $5,045.31`; above the free 100 GB,
  `100 x $0.087 = $8.70` more.
- **CoreWeave**: per GPU `64.56 / 8 = $8.07 / GPU-hour`. S1 `8.07 / 6 = $1.345` per GPU (`64.56 / 6 = $10.76` per
  node; only if billing is pro rata - the page does not state an increment). S3 `8.07 x 720 = $5,810.40` per GPU
  (`64.56 x 720 = $46,483.20` per node); Spot `22.24 / 8 x 720 = $2,001.60`; reserved lower bound `5,810.40 x
  (1 - 0.60) = $2,324.16`. S4 per node `46,483.20 + distributed file storage 100 GB x $0.070 = $7.00 + egress $0 =
  $46,490.20` (`$5,817.40` on a per-GPU basis). The smallest H100 shape is 8 GPUs, so one GPU cannot be rented alone.
- **Lambda**: S1 `4.89 x 10 / 60 = $0.815` (one-minute increments). S3 `4.89 x 720 = $3,520.80` (8x node per GPU
  `4.59 x 720 = $3,304.80`). S4 `3,520.80 + filesystem (rate not published) + egress $0`.
- **Modal**: S1 GPU `600 x 0.001192 = $0.7152` + minimum CPU `0.125 core x 600 x 0.0000131 = $0.00098` + minimum
  memory `0.125 GiB x 600 x 0.00000222 = $0.00017` = `$0.7163` (plus load time and the 60 s default keep-alive, if
  billed: `60 x 0.001192 = $0.0715` more). S3 `2,592,000 x 0.001192 = $3,089.66` + CPU `2,592,000 x 0.125 x
  0.0000131 = $4.24` + memory `2,592,000 x 0.125 x 0.00000222 = $0.72` = `$3,094.63` (a real job requests more CPU
  and memory). S4 `= $3,094.63`: 100 GB volume inside the 1 TiB included, 100 GB egress inside Starter's 1 TiB/month;
  the Starter `$30 / month` credit would reduce the bill to `$3,064.63`.
- **RunPod**: S1 Secure `4.39 / 6 = $0.7317`; Community `2.69 / 6 = $0.4483`; Serverless `5.89 / 6 = $0.9817`
  (+ cold start). S3 Secure `4.39 x 720 = $3,160.80`; Community `2.69 x 720 = $1,936.80`. S4 `3,160.80 + network
  volume 100 GB x $0.07 = $7.00 + egress $0 = $3,167.80`.
- **Kubernetes control plane** (720 h): EKS `0.10 x 720 = $72.00` (extended support `0.60 x 720 = $432.00`); GKE
  `0.10 x 720 = $72.00` minus the `$74.40` monthly credit (zonal and Autopilot clusters only) = `$0`; AKS Standard
  `0.10 x 720 = $72.00`, Long Term Support `0.60 x 720 = $432.00`, Automatic `0.16 x 720 = $115.20`. Worker nodes extra.
- **NVIDIA AI Enterprise**: subscription `4,500 / 12 = $375.00` per GPU-month; pay as you go `$1 x 720 = $720.00`
  plus the cloud instance. Included at no extra cost with NVIDIA H100, H200 NVL and A800 PCIe GPUs (licensing guide
  footnote).
- **Docker**: a company above the threshold needs a paid plan; Pro is single-user, so 10 users means Team:
  `10 x $15 = $150.00` per month (annual billing), `10 x $16 = $160.00` on monthly billing.
- **Ubuntu Pro**: `500 / 12 = $41.67` per server-month.

## What the pricing pages don't tell you

- **GPU prices went up, not down, in 2026.** The 8x H100 rate on Lambda went from `$2.99` per GPU-hour (Wayback
  2025-12-09) to `$3.99` (2026-06) to `$4.59` today. The AWS Capacity Block rate for 8 x H100 in N. Virginia rose
  `$31.464 -> $34.608 -> $41.528 -> $47.757` per hour (snapshots 2026-03-08, 2026-06-11, 2026-09-11 and live), yet
  the page's own worked example still uses `$31.464`. CoreWeave HGX H100 rose `$49.24 -> $64.56` per hour since the
  2025-12-16 snapshot. Modal H100 went from `$0.001097` to `$0.001192` per second. See each product page's price history.
- **Idle time is billed.** Lambda: "Instances are billed for as long as they're running, regardless if they're
  actively being used." Modal: "By default, we keep containers alive for 60 seconds after the last inputs before we
  shut them down, which we also bill for." RunPod Serverless bills cold start, execution and the idle timeout
  (default 5 seconds). Azure: "If it says 'Stopped Allocated,' you're still being billed for allocated virtual cores."
- **Stopping does not stop storage.** RunPod volume disk costs `$0.10 / GB / month` running but `$0.20 / GB / month`
  stopped. Lambda: "Billing continues as long as a filesystem exists, even if it's not mounted to an instance."
  AWS EBS and every public IPv4 address (`$0.005 / hour`) keep billing on a stopped instance.
- **Separate meters behind one GPU price.** Modal bills CPU (`$0.0000131 / core / sec`) and memory
  (`$0.00000222 / GiB / sec`) on top of the GPU. Modal Sandboxes are non-preemptible and charged at 3x the CPU and
  memory rates. Region selection on Modal adds 1.15-1.75x.
- **Smallest shape is the real minimum.** CoreWeave's smallest H100 instance is an 8-GPU node (`$64.56 / hour`);
  AWS p5.48xlarge and Azure ND H100 v5 are 8-GPU only (AWS p5.4xlarge and Azure NC40ads H100 v5 give a single GPU).
  CoreWeave reserved pricing is "up to 60% discounts over our On-Demand prices for committed usage", with the rate
  only from sales.
- **Spend and balance caps.** RunPod: "Spend limit: Default limit of $80/hour across all resources. Contact support
  to increase." and "Pods are automatically stopped when your account balance reaches $0". Modal Starter caps GPU
  concurrency at 10 (Team 50).
- **Expiring credits.** Modal's `$30` (Starter) and `$100` (Team) monthly credits do not apply to Model APIs. Lambda
  refunds come as service credits that "expire 12 months after they've been issued".
- **Licences that act like prices.** CUDA: "The SDK is licensed for you to develop applications only for use in
  systems with NVIDIA GPUs", and the EULA bars translating SDK output "to target a non-NVIDIA platform". NVIDIA
  driver: GeForce or Titan software "is not licensed for datacenter deployment". Docker Desktop is free only for
  "Small businesses (fewer than 250 employees AND less than $10 million in annual revenue)", personal use, education
  and non-commercial open source.
- **Control planes bill with zero nodes.** EKS charges `$0.10` per cluster-hour, and `$0.60` while the cluster runs a
  Kubernetes version in extended support (the EKS page: clusters can stay on a version "for up to 26 months from the
  time the version is generally available on Amazon EKS"; the extra months cost 6x). GKE's `$74.40`
  credit covers one zonal or Autopilot cluster but not regional clusters, and unused credit does not roll over.
- **NVIDIA AI Enterprise may already be paid for.** The licensing guide footnote: "Included with NVIDIA H100, H200
  NVL and A800 PCIe GPUs". The cloud pay-as-you-go rate (`$1 / hour / GPU`) is on top of the instance cost.

Sources: each product page's "## Pricing" section (links and quotes there), read 2026-12-08; Wayback snapshots as cited.
