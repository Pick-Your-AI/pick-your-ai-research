---
title: CUTLASS (including CuTe and CuTe DSL)
layer: L11
also_layers: []
role: library
operated_by: local
license: open-source (BSD-3-Clause)
maturity: GA - CUTLASS 4.9.0, December 2026 (https://github.com/NVIDIA/cutlass, README read 2026-12-08); CuTe DSL "public beta", planned to leave beta by end of summer 2026 per the same README (current status unknown)
vendor: NVIDIA
---
# CUTLASS (including CuTe and CuTe DSL)
CUTLASS is NVIDIA's open-source collection of CUDA C++ template abstractions for matrix multiplication (GEMM) and related computations. CuTe is its layout and tensor algebra core. CUTLASS 4 adds Python-native "CUTLASS DSLs"; the first is CuTe DSL for writing GPU kernels in Python. NVIDIA develops it; you build or install it on your own machine (operated_by: local). It is a toolkit for kernel authors, not a ready-made BLAS: [cuBLAS](cublas.md) is the closed prebuilt counterpart. It is not an inference server.

## Where it sits
- Layer: [L11 Kernels and libraries](../layers/l11-kernels-libraries.md)
- Runs on: [CUDA](cuda.md) (L12) and NVIDIA Tensor Cores ([H100](nvidia-h100.md), [Blackwell](nvidia-blackwell.md))
- Called by: [FlashAttention](flashattention.md) 4 (written in CuTeDSL, per its README), [cuDNN](cudnn.md) frontend open-source GEMM kernels (CuTe DSL), JAX integration via `cutlass_call` (README)
- Alternatives (same layer): [Triton](triton-lang.md), cuBLAS, [oneDNN](onednn.md) (other vendor)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Version | CUTLASS 4.9.0, dated Dec. 2026 | VERIFIED | https://github.com/NVIDIA/cutlass (README, 2026-12-08) |
| C++ templates | GEMM abstractions since 2017: hierarchical decomposition, custom tile sizes, data types, async copy | VERIFIED | same README (2026-12-08) |
| Data types | FP64, FP32, TF32, FP16, BF16, FP8 (e5m2, e4m3), block-scaled NVFP4 and OCP MXFP4/6/8, 4 and 8-bit integers, 1-bit | VERIFIED | same README (2026-12-08) |
| Architectures | Volta, Turing, Ampere, Ada, Hopper, Blackwell; 4.9 adds "Rubin" support in CuTe DSL | VERIFIED | same README (2026-12-08) |
| CuTe DSL | Python-native, low-level model consistent with CuTe C++ (layouts, tensors, hardware atoms); targets Ampere, Hopper, Blackwell Tensor Cores; faster compile than C++ | VERIFIED (vendor claim on compile speed: MARKETING) | same README (2026-12-08) |
| Framework glue | Native integration with DL frameworks; improved JAX support (`cutlass_call`, jax.vmap); distributed JAX + NCCL examples | VERIFIED | same README (2026-12-08) |
| Platforms | CuTe DSL on Windows ARM64 from 4.9; LTOIR linking experimental on Linux | VERIFIED | same README (2026-12-08) |
| Licence | 3-clause BSD, SPDX BSD-3-Clause | VERIFIED | same README (2026-12-08) |

## Limits and gotchas
- NVIDIA only. Heavy C++ template compile times in the C++ API; the DSL is the stated answer.
- CuTe DSL was a public beta per the README; APIs changed between 4.x releases (for example divmod semantics are migrating).
- Reading the README alone gives no performance numbers; claims of speed are vendor claims.
- Which architectures a given example supports varies; check the example's notes.

## Run it locally?
Yes: header-only C++ library (clone, build examples with CMake and nvcc) or the Python DSL (installable per the CuTe DSL Quick Start). Needs an NVIDIA GPU of a supported generation.

## Pricing
Checked 2026-12-08 · pricing page: none (open source)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | open-source use | "SPDX-License-Identifier: BSD-3-Clause" (Copyright 2017 - 2026 NVIDIA) | n/a | VERIFIED | https://raw.githubusercontent.com/NVIDIA/cutlass/main/LICENSE.txt (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** free.
**Tier gates:** none.
**Limits that act like prices:** builds with nvcc, so the [CUDA](cuda.md) EULA applies to the toolchain; NVIDIA GPUs only.
**Idle / hidden costs:** none.
**Price history (last 12 months):** n/a (free software; licence read today, earlier not compared). Scenarios S1-S4: n/a.

## Sources
- https://raw.githubusercontent.com/NVIDIA/cutlass/main/LICENSE.txt (read 2026-12-08, VERIFIED)
- https://github.com/NVIDIA/cutlass (README, primary, 2026-12-08)
- https://docs.nvidia.com/cutlass/latest/media/docs/pythonDSL/quick_start.html (primary, linked from README, not read)
- https://docs.nvidia.com/cutlass/latest/media/docs/cpp/quickstart.html (primary, linked from README, not read)
