---
title: CUDA
layer: L12
also_layers: [L11]
role: runtime
operated_by: local
license: proprietary (NVIDIA CUDA EULA; some components such as CCCL are open source)
maturity: GA - CUDA Toolkit 13.5.1 listed December 2026 (https://developer.nvidia.com/cuda-toolkit-archive, accessed 2026-12-08)
vendor: NVIDIA
---
# CUDA
CUDA is NVIDIA's GPU compute platform. "CUDA" names several separate things: a C++ language extension, the nvcc compiler driver, a runtime API and a driver API, and a family of libraries shipped in the CUDA Toolkit. It is installed and run on your own machine (operated_by: local). It is not the kernel driver (that is [NVIDIA GPU driver](nvidia-gpu-driver.md), L13), and the libraries such as [cuBLAS](cublas.md) and [cuDNN](cudnn.md) are L11 products with their own pages. It only targets NVIDIA GPUs.

## Where it sits
- Layer: [L12 GPU runtime / compiler](../layers/l12-gpu-runtime-compiler.md) (also touches [L11](../layers/l11-kernels-libraries.md) through bundled libraries)
- Runs on: [NVIDIA GPU driver](nvidia-gpu-driver.md) (L13), [H100](nvidia-h100.md), [Blackwell](nvidia-blackwell.md) (L16)
- Compiles to: [PTX](ptx.md) and [SASS](sass.md)
- Used by: [PyTorch](pytorch.md), [JAX](jax.md), [TensorFlow](tensorflow.md), [vLLM](vllm.md), [llama.cpp](llama-cpp.md)
- Alternatives (same layer): [ROCm](rocm.md), [Metal](metal.md), [SYCL/oneAPI](sycl-oneapi.md), [OpenCL](opencl.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Latest release | Online docs release notes are titled "CUDA Toolkit 13.5 Update 1"; the archive lists 13.5.1 (December 2026), then 13.5.0, 13.4.x, 13.3.x ... down to 13.0 | VERIFIED | https://docs.nvidia.com/cuda/cuda-toolkit-release-notes/index.html ; https://developer.nvidia.com/cuda-toolkit-archive (2026-12-08) |
| Compiler | NVCC 13.5.79; NVRTC 13.5.79 (runtime compilation). Pipeline: CUDA C++ -> NVVM IR ("a compiler IR based on the LLVM IR", spec v13.5, with an "NVVM ABI for PTX" chapter) -> PTX -> ptxas -> SASS for one GPU architecture (see [PTX](ptx.md), [SASS](sass.md)) | VERIFIED | https://docs.nvidia.com/cuda/cuda-toolkit-release-notes/index.html , https://docs.nvidia.com/cuda/nvvm-ir-spec/ (2026-12-08) |
| Runtime | CUDA Runtime (cudart) 13.5.76; driver API is in the kernel-driver package | VERIFIED | same release notes (2026-12-08) |
| Platforms | x86_64, arm64-sbsa on Linux; x86_64 and arm64 on Windows | VERIFIED | same release notes (2026-12-08) |
| Bundled libraries | cuBLAS 13.11.0.59, cuFFT 12.5.0.65, cuSOLVER, cuSPARSE, Thrust/CUB/libcu++ 3.5.0 | VERIFIED | same release notes (2026-12-08) |
| Tile IR | Component "CUDA TILE-IR AS" 13.5.79 is in the toolkit; its user-facing programming model (cuTile) was not read this session | VERIFIED (component exists), UNVERIFIED (cuTile details) | same release notes (2026-12-08) |
| Tools | cuda-gdb, Compute Sanitizer, CUPTI, nvdisasm, cuobjdump | VERIFIED | same release notes (2026-12-08) |
| Open vs proprietary | Toolkit and compiler are proprietary under the NVIDIA EULA; CUDA C++ Core Libraries (Thrust, CUB, libcu++) are open source on GitHub (licence not re-checked) | SECONDARY | https://docs.nvidia.com/cuda/ (2026-12-08) |

## Limits and gotchas
- NVIDIA hardware only; code written in CUDA C++ must be ported (HIP, SYCL) for other vendors.
- Toolkit version, driver version and GPU architecture must be compatible; a new toolkit may drop old architectures. Check the release notes for your GPU.
- CUDA Python and cuTile status: UNVERIFIED here; check docs.nvidia.com/cuda.
- The exact release date of 13.5.0 and 13.5.1 beyond "December 2026" for 13.5.1 is unknown.

## Run it locally?
Yes, on a machine with an NVIDIA GPU: install the driver, then the toolkit (Linux or Windows) and compile with nvcc. Most users get CUDA indirectly through PyTorch wheels, which bundle the runtime and libraries.

## Pricing
Checked 2026-12-08 · pricing page: https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (CUDA Toolkit, free of charge under the NVIDIA EULA) | right to install and use the SDK; no per-use metering | no price listed in the EULA; licence grant: "Install and use the SDK" | n/a | VERIFIED | https://docs.nvidia.com/cuda/eula/index.html (2026-12-08) |
| NVIDIA AI Enterprise subscription, 1 year (per GPU) | licence + Business Standard support + production-branch software for each GPU the software runs on | "$4,500 / GPU" list; EDU/Inception "$1,125 / GPU" | per GPU; 1-year term | VERIFIED | https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing (2026-12-08) |
| NVIDIA AI Enterprise subscription, 2 / 3 / 4 / 5 years (per GPU) | same, longer term | 2 yr "$9,000 / GPU"; 3 yr "$13,500 / GPU"; 4 yr "$18,000 / GPU"; 5 yr "$18,000 / GPU" (footnote: "Multi-year discount, five years for the price of four years"; 5-yr "Included with NVIDIA H100, H200 NVL and A800 PCIe GPUs") | per GPU; whole term billed | VERIFIED | same page (2026-12-08) |
| NVIDIA AI Enterprise perpetual (per GPU) | indefinite use + 5 years of Business Standard support | "$22,500 / GPU" ("5 years support"); EDU/Inception "$5,625 / GPU" | per GPU; support renewable annually after 5 years | VERIFIED | same page (2026-12-08) |
| Cloud marketplace "Consumption / Pay as you go" (per GPU-hour) | hours a GPU runs the AI Enterprise software on AWS / Azure / Google Cloud / Oracle marketplaces | "$1 / hour / GPU + CSP Instance Cost(s)" | per GPU-hour; instance cost is separate | VERIFIED (list price on NVIDIA's guide; each marketplace page not read) | same page (2026-12-08) |
| Cloud "Private Offer" | committed-term cloud licence | "Custom quote" (1- to 3-year subscription) | n/a | VERIFIED (contact sales) | same page (2026-12-08) |
| Business Critical Support (24/7), Technical Account Manager | upgrades to support | contact sales (no price on the page; "for an additional cost") | n/a | VERIFIED (no public price) | same page; https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/licensing/ (2026-12-08) |
**Modifiers:** EDU / NVIDIA Inception / Connect programme pricing is 25% of list (e.g. "$1,125 / GPU" vs "$4,500 / GPU"; ratio = 1,125 / 4,500, CALCULATED). Multi-year: 5 years for the price of 4. No batch, cache, long-context, region or spot modifiers apply (software licence). For hardware without NVIDIA GPUs: "one NVIDIA AI Enterprise subscription or license per server or instance, independent of the number of CPUs."
**Free tier and credits:** CUDA Toolkit, driver and the listed libraries are free to download. NVIDIA AI Enterprise: "a 90-day trial license for NVIDIA AI Enterprise to run anywhere" (https://www.nvidia.com/en-us/data-center/products/ai-enterprise/, 2026-12-08, VERIFIED). Cloud "Development" tier: "Free to use or BYOL + CSP Instance Cost(s)" with "Developer Forum and Discord" support. NVIDIA Developer Program members "can download and self-host any license-restricted NVIDIA NIM for personal use on up to 16 GPUs" (licensing guide, 2026-12-08). Subscription is also bundled with some GPUs ("included with selected GPUs"; start date is "ship date of the GPU board to the OEM partner, plus 90 days").
**Tier gates:** Enterprise support (Business Standard included in subscription; Business Critical 24/7 and TAM cost extra), production/long-term branches and NIM licensing are the AI Enterprise reasons to pay. Plain CUDA needs no licence. vGPU: UNVERIFIED here (see the [NVIDIA GPU driver](nvidia-gpu-driver.md) page).
**Limits that act like prices:** The EULA is not open source. Quoted word for word from the CUDA EULA (https://docs.nvidia.com/cuda/eula/index.html, 2026-12-08, VERIFIED): grant is "a non-exclusive, non-transferable license, without the right to sublicense (except as expressly provided in this Agreement) to: Install and use the SDK, Modify and create derivative works of sample source code delivered in the SDK, and Distribute those portions of the SDK that are identified in this Agreement as distributable". Redistribution: "Your application must have material additional functionality, beyond the included portions of the SDK." and "you may not distribute or sublicense the SDK as a stand-alone product." Hardware restriction / translation: "You may not reverse engineer, decompile or disassemble any portion of the output generated using SDK elements for the purpose of translating such output artifacts to target a non-NVIDIA platform." (section 1.2). Hardware restriction, CUDA Toolkit supplement section 2.1: "The SDK is licensed for you to develop applications only for use in systems with NVIDIA GPUs." Also: "You may not use the SDK in any manner that would cause it to become subject to an open source software license." Practical lock-in: CUDA code runs only on NVIDIA GPUs; porting to [ROCm](rocm.md) or [SYCL](sycl-oneapi.md) costs engineering time. Open parts: Thrust is "subject to the terms and conditions of the Apache License Version 2.0"; CUDA-GDB is "GPL v3".
**Idle / hidden costs:** AI Enterprise is billed per GPU whether idle or not (subscription) or per GPU-hour while the marketplace VM runs. Cloud marketplace rate is on top of the instance cost. No storage or egress fee for the software itself.
**Price history (last 12 months):** not checked (Wayback returned HTTP 429 / connection failure on 2026-12-08; the CDX query for the pricing URL returned an empty list, i.e. no snapshots indexed since 2025-12-01).

**Scenarios (CALCULATED):** S1, S2 = n/a. S3 (1 GPU, 720 h of AI Enterprise): subscription = $4,500 / 12 months = $375 per month; marketplace pay-as-you-go = $1 / GPU-hour x 720 h = $720 plus CSP instance cost. S4 = same as S3 ($375 on subscription, or $720 + instance) - no storage/egress for software. CUDA alone: $0.

## Sources
- https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing (pricing table, read 2026-12-08, VERIFIED)
- https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/licensing/ (licensing guide, read 2026-12-08, VERIFIED)
- https://www.nvidia.com/en-us/data-center/products/ai-enterprise/ (90-day trial, read 2026-12-08, VERIFIED)
- https://docs.nvidia.com/cuda/eula/index.html (CUDA EULA, read 2026-12-08, VERIFIED)
- https://docs.nvidia.com/cuda/cuda-toolkit-release-notes/index.html (primary, 2026-12-08)
- https://developer.nvidia.com/cuda-toolkit-archive (primary, 2026-12-08)
- https://docs.nvidia.com/cuda/ (primary, 2026-12-08)
