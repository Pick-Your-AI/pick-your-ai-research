---
title: cuDNN
layer: L11
also_layers: []
role: library
operated_by: local
license: backend proprietary (NVIDIA licence); frontend open-source (Apache-2.0, not MIT)
maturity: GA - backend cuDNN 9.29.0 is the top entry in the release notes (https://docs.nvidia.com/deeplearning/cudnn/backend/latest/release-notes.html, accessed 2026-12-08); release date unknown
vendor: NVIDIA
---
# cuDNN
cuDNN (CUDA Deep Neural Network library) is NVIDIA's library of GPU primitives for deep learning: convolutions, matrix multiplies, normalisation, and fused scaled-dot-product attention (SDPA), exposed through a graph API. It has two parts: a closed backend (the library binary) and cuDNN Frontend, an open-source header-only C++ and Python API plus open kernels. NVIDIA ships both; they run on your machine (operated_by: local). It is not a framework and not a model server; it is not the BLAS library ([cuBLAS](cublas.md)).

## Where it sits
- Layer: [L11 Kernels and libraries](../layers/l11-kernels-libraries.md)
- Runs on: [CUDA](cuda.md) (L12), Hopper and Blackwell GPUs ([H100](nvidia-h100.md), [Blackwell](nvidia-blackwell.md))
- Called by: [PyTorch](pytorch.md) (cuDNN convolution and attention; SECONDARY, general knowledge), [TensorFlow](tensorflow.md), [JAX](jax.md); the frontend README states "native PyTorch integration"
- Alternatives (same layer): [oneDNN](onednn.md) (Intel), [CUTLASS](cutlass.md), [FlashAttention](flashattention.md) (attention only)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Latest backend | cuDNN 9.29.0 heads the release notes | VERIFIED | https://docs.nvidia.com/deeplearning/cudnn/backend/latest/release-notes.html (2026-12-08) |
| Targets | Notes name Hopper, Blackwell data-centre and Rubin-architecture GPUs; compute capability 10.x and 11.0 for large-stride convolutions | VERIFIED | same release notes (2026-12-08) |
| Convolution | Forward, backward-data, fused conv+bias+activation engines; 9.29.0 about 2x faster on average for BF16 NHWC depthwise convolution on Hopper/Blackwell | VERIFIED (vendor figure) | same release notes (2026-12-08) |
| Graph API | Frontend is the entry point to the cuDNN Graph API | VERIFIED | https://github.com/NVIDIA/cudnn-frontend (README, 2026-12-08) |
| SDPA / attention | Frontend provides SDPA ("Flash Attention") kernels; FP16, BF16, FP8, MXFP8 on Hopper and Blackwell | VERIFIED | https://raw.githubusercontent.com/NVIDIA/cudnn-frontend/main/README.md (2026-12-08) |
| MoE / GEMM kernels | Open-source CuTe-DSL grouped-GEMM fusions (SwiGLU, GLU, quant) and a Blackwell "FROST" GEMM engine, enabled by CUDNN_FRONTEND_ENABLE_FROST_ENGINES=1 | VERIFIED | same README (2026-12-08) |
| Frontend licence | Apache-2.0 badge and LICENSE.txt (copyright 2020-2026 NVIDIA) | VERIFIED | https://raw.githubusercontent.com/NVIDIA/cudnn-frontend/main/LICENSE.txt (2026-12-08) |

## Limits and gotchas
- NVIDIA GPUs only. The research plan expected the frontend to be MIT; the repository shows Apache-2.0.
- The backend is closed; only the frontend and its listed kernels can be read and changed.
- Some engines return CUDNN_STATUS_NOT_SUPPORTED for shapes with tensor strides of 2^31 elements or more (release notes).
- Frontend version number and date: unknown (GitHub API was rate limited; releases page not read).
- Which L10 frameworks call it is general knowledge here, not read from a framework source.

## Run it locally?
Yes, on an NVIDIA GPU. Install through the CUDA ecosystem packages or pip (nvidia-cudnn packages, nvidia-cudnn-frontend on PyPI); PyTorch wheels bundle the backend.

## Pricing
Checked 2026-12-08 · pricing page: none (free of charge); paid support is via NVIDIA AI Enterprise, see [CUDA](cuda.md) (https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (cuDNN backend, free under the NVIDIA cuDNN SDK licence) | right to "Install and use the SDK" | no fee in the licence | n/a | VERIFIED | https://docs.nvidia.com/deeplearning/cudnn/latest/reference/eula.html (2026-12-08) |
| none (software licence): cuDNN Frontend | open-source API and kernels | "Apache-2.0" (LICENSE.txt) | n/a | VERIFIED | https://raw.githubusercontent.com/NVIDIA/cudnn-frontend/main/LICENSE.txt (2026-12-08) |
| NVIDIA AI Enterprise (optional support) | per-GPU subscription | headline: "$4,500 / GPU" for 1 year; "$1 / hour / GPU + CSP Instance Cost(s)" on cloud marketplaces; details on the CUDA page | per GPU | VERIFIED | https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing (2026-12-08) |
**Modifiers:** none (software licence).
**Free tier and credits:** free download; AI Enterprise has a "90-day trial license".
**Tier gates:** enterprise support and production branches only with AI Enterprise.
**Limits that act like prices:** Licence quotes (cuDNN EULA, 2026-12-08, VERIFIED): grant "Install and use the SDK, Modify and create derivative works of sample source code delivered in the SDK, and Distribute those portions of the SDK that are identified in this Agreement as distributable"; "Your application must have material additional functionality, beyond the included portions of the SDK."; supplement "The SDK is licensed for you to develop applications only for use in systems with NVIDIA GPUs." Distributable: "the runtime files .so and .dll."
**Idle / hidden costs:** none for the software.
**Price history (last 12 months):** not checked (Wayback rate-limited, HTTP 429). Scenarios S1-S4: n/a (free); AI Enterprise S3 = $375 (= $4,500 / 12, CALCULATED), see CUDA.

## Sources
- https://docs.nvidia.com/deeplearning/cudnn/latest/reference/eula.html (cuDNN SLA, read 2026-12-08, VERIFIED)
- https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing (read 2026-12-08, VERIFIED)
- https://docs.nvidia.com/deeplearning/cudnn/backend/latest/release-notes.html (primary, 2026-12-08)
- https://github.com/NVIDIA/cudnn-frontend (README via raw.githubusercontent.com, primary, 2026-12-08)
- https://raw.githubusercontent.com/NVIDIA/cudnn-frontend/main/LICENSE.txt (primary, 2026-12-08)
