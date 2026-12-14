---
title: cuBLAS
layer: L11
also_layers: []
role: library
operated_by: local
license: proprietary (NVIDIA CUDA EULA, shipped in the CUDA Toolkit)
maturity: GA - cuBLAS 13.11.0.59 in CUDA Toolkit 13.5 Update 1 (https://docs.nvidia.com/cuda/cuda-toolkit-release-notes/index.html, accessed 2026-12-08); release date unknown
vendor: NVIDIA
---
# cuBLAS
cuBLAS is NVIDIA's implementation of BLAS (dense linear algebra, including matrix multiply, GEMM) on the CUDA runtime. It includes cuBLASLt, a lighter GEMM-focused API. NVIDIA ships it in the CUDA Toolkit and it is linked into your applications on your machine (operated_by: local). It is not a framework and not a kernel DSL: [PyTorch](pytorch.md) and others call it for matmuls. Closed-source; the open-source alternative for custom GEMM is [CUTLASS](cutlass.md).

## Where it sits
- Layer: [L11 Kernels and libraries](../layers/l11-kernels-libraries.md)
- Runs on: [CUDA](cuda.md) runtime (L12), NVIDIA GPUs such as [H100](nvidia-h100.md) and [Blackwell](nvidia-blackwell.md)
- Called by: [PyTorch](pytorch.md) (CUDA matmul; not re-checked this session), [TensorFlow](tensorflow.md), [JAX](jax.md) via XLA, [ggml](ggml.md) CUDA backend (all SECONDARY, general knowledge)
- Alternatives (same layer): [CUTLASS](cutlass.md), [oneDNN](onednn.md), [cuDNN](cudnn.md) (DNN primitives, not BLAS)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Four API sets | cuBLAS API, cuBLASLt, cuBLASXt (host or multi-GPU data, library dispatches), cuBLASDx (device-side) | VERIFIED | https://docs.nvidia.com/cuda/cublas/index.html (2026-12-08) |
| cuBLASLt | Lightweight GEMM library with flexible data layouts, input types, compute types | VERIFIED | https://docs.nvidia.com/cuda/cublas/index.html (2026-12-08) |
| Floating-point emulation | Section 1.5 and emulation-strategy API; release notes cite emulated DGEMM/ZGEMM on B200 and RTX PRO 6000 Blackwell Server (up to 175 and 45 TFLOPS DGEMM) | VERIFIED (vendor figures) | https://docs.nvidia.com/cuda/cuda-toolkit-release-notes/index.html (2026-12-08) |
| Latest version | 13.11.0.59 in CUDA 13.5 Update 1 | VERIFIED | https://docs.nvidia.com/cuda/cuda-toolkit-release-notes/index.html (2026-12-08) |
| Platforms | x86_64, arm64-sbsa on Linux; Windows x86_64 and arm64 | VERIFIED | same release notes (2026-12-08) |
| Licence | Proprietary; source not published | SECONDARY | https://docs.nvidia.com/cuda/ (2026-12-08) |

## Limits and gotchas
- NVIDIA GPUs only. AMD counterparts (rocBLAS, hipBLASLt) are on the [ROCm](rocm.md) page.
- Closed source, so performance behaviour for new shapes or data types is only visible through docs and release notes.
- Results can vary between versions and heuristics; deterministic output needs documented settings.
- Which supported low-precision types (FP8, FP4 block scaling) exist per architecture was not checked here.

## Run it locally?
Yes, with an NVIDIA GPU and the CUDA Toolkit, or via PyTorch wheels that bundle it. Call it from C/C++ or use it indirectly through frameworks.

## Pricing
Checked 2026-12-08 · pricing page: none (free in the CUDA Toolkit); paid support via NVIDIA AI Enterprise, see [CUDA](cuda.md) (https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (cuBLAS, free in the CUDA Toolkit under the CUDA EULA) | right to "Install and use the SDK" | no fee in the licence | n/a | VERIFIED | https://docs.nvidia.com/cuda/eula/index.html (2026-12-08) |
| NVIDIA AI Enterprise (optional support) | per-GPU subscription | headline: "$4,500 / GPU" for 1 year; "$1 / hour / GPU + CSP Instance Cost(s)" on cloud marketplaces; details on the CUDA page | per GPU | VERIFIED | https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** free; AI Enterprise "90-day trial license".
**Tier gates:** enterprise support only with AI Enterprise.
**Limits that act like prices:** CUDA EULA (see [CUDA](cuda.md)): "The SDK is licensed for you to develop applications only for use in systems with NVIDIA GPUs."; "you may not distribute or sublicense the SDK as a stand-alone product."
**Idle / hidden costs:** none for the software.
**Price history (last 12 months):** not checked (Wayback rate-limited). Scenarios S1-S4: n/a (free).

## Sources
- https://docs.nvidia.com/cuda/eula/index.html (read 2026-12-08, VERIFIED)
- https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing (read 2026-12-08, VERIFIED)
- https://docs.nvidia.com/cuda/cublas/index.html (primary, 2026-12-08)
- https://docs.nvidia.com/cuda/cuda-toolkit-release-notes/index.html (primary, 2026-12-08)
