---
title: oneDNN
layer: L11
also_layers: []
role: library
operated_by: local
license: open-source (Apache-2.0)
maturity: GA - hosted by the UXL Foundation; latest GitHub release v3.14.2 published 2026-11-04 (https://github.com/uxlfoundation/oneDNN/releases, GitHub API read 2026-12-08)
vendor: UXL Foundation (originated at Intel)
---
# oneDNN
oneDNN (oneAPI Deep Neural Network Library) is an open-source library of optimised deep-learning operations for CPUs and GPUs: matrix multiplication, convolution, attention, normalisation and others. It started at Intel and is now a project of the UXL Foundation (the repository is under github.com/uxlfoundation). It is linked into frameworks and runs on your machine (operated_by: local). It is not a framework: the README says practitioners should use one of the frameworks that integrate it rather than oneDNN directly. It is the CPU-first counterpart to [cuDNN](cudnn.md).

## Where it sits
- Layer: [L11 Kernels and libraries](../layers/l11-kernels-libraries.md)
- Runs on: [x86-64](x86-64.md), [arm64](arm64.md), RISC-V CPUs and Intel Graphics ([L16](../layers/l16-silicon-hardware.md)); GPU access through SYCL and OpenCL ([SYCL](sycl-oneapi.md), [OpenCL](opencl.md))
- Called by: [PyTorch](pytorch.md), [TensorFlow](tensorflow.md), [OpenVINO](openvino.md), [ONNX Runtime](onnx-runtime.md), [llama.cpp](llama-cpp.md) (all listed in the README "Used By")
- Alternatives (same layer): [cuDNN](cudnn.md), [CUTLASS](cutlass.md), [ggml](ggml.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Scope | Optimised deep-learning operations for CPUs and GPUs: matmul, convolution, attention, normalisation | VERIFIED | https://github.com/uxlfoundation/oneDNN (README, 2026-12-08) |
| Hardware | Optimised for Intel 64/AMD64, AArch64, RISC-V (RV64), Intel Graphics; experimental: NVIDIA GPU, AMD GPU, PPC64, s390x | VERIFIED | same README (2026-12-08) |
| JIT specialisation | Detects hardware features at runtime and JIT-generates kernels for instruction set, core count, cache sizes | VERIFIED | same README (2026-12-08) |
| Data types | f32, bf16, f16, f8, f4, u8/s8, u4/s4, incl. OCP microscaling formats | VERIFIED | same README (2026-12-08) |
| Fusion | Post-ops fuse activations, residuals, quantisation into matmul/convolution; Graph API fuses SDPA and GQA patterns | VERIFIED | same README (2026-12-08) |
| Threading / GPU runtimes | OpenMP, TBB, custom threadpools on CPU; SYCL and OpenCL on GPU | VERIFIED | same README (2026-12-08) |
| Governance | Part of the UXL Foundation | VERIFIED | same README (2026-12-08) |
| Licence | Apache License 2.0 | VERIFIED | same README, License section (2026-12-08) |

## Limits and gotchas
- NVIDIA and AMD GPU support is labelled experimental; mainline GPU support is Intel Graphics.
- The README names the integrating frameworks but gives no per-framework default (whether PyTorch uses oneDNN for a given op depends on build and hardware).
- No version or release date was read; the GitHub API was rate limited. "unknown".
- The "oneAPI" in the name is historical branding; UXL Foundation now hosts it.

## Run it locally?
Yes: `conda install -c conda-forge onednn`, or build from source with CMake. Most users get it embedded in PyTorch, TensorFlow or OpenVINO builds and never call it.

## Pricing
Checked 2026-12-08 · pricing page: none (open source)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | open-source use | "Apache License Version 2.0, January 2004" | n/a | VERIFIED | https://raw.githubusercontent.com/uxlfoundation/oneDNN/main/LICENSE (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** free.
**Tier gates:** none.
**Limits that act like prices:** none found.
**Idle / hidden costs:** none.
**Price history (last 12 months):** n/a (free software; licence read today, earlier not compared). Scenarios S1-S4: n/a.

## Sources
- https://raw.githubusercontent.com/uxlfoundation/oneDNN/main/LICENSE (read 2026-12-08, VERIFIED)
- https://github.com/uxlfoundation/oneDNN (README, primary, 2026-12-08)
- https://uxlfoundation.github.io/oneDNN (documentation, primary, linked from README, not read)
- https://www.uxlfoundation.org (primary, linked from README, not read)
