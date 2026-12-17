---
title: XLA (OpenXLA)
layer: L10
also_layers: []
role: framework
operated_by: local
license: open-source (Apache-2.0)
maturity: GA (no versioned release; developed continuously at github.com/openxla/xla; accessed 2026-12-08)
vendor: OpenXLA project (Google and partners)
---
# XLA (OpenXLA)
XLA (Accelerated Linear Algebra) is a machine-learning compiler. It takes a graph of tensor operations, expressed as StableHLO, optimises it (fusion, layout, memory planning) and generates code for CPU, GPU and TPU. It is developed in the open as part of the OpenXLA project. It is a compiler role on L10: it runs inside the process of its frontend (operated_by: local). It is NOT a user-facing framework: [JAX](jax.md), [TensorFlow](tensorflow.md) and PyTorch/XLA call it. It is not the kernel layer, though it emits or calls kernels.

## Where it sits
- Layer: [L10 ML framework / graph runtime](../layers/l10-ml-framework.md)
- Runs on: LLVM-based CPU/GPU codegen; on GPU it uses [cuBLAS](cublas.md), [cuDNN](cudnn.md), [NCCL](nccl.md) and Triton ([Triton language](triton-lang.md)); TPU via libTPU ([Google TPU](google-tpu.md))
- Deploys to: via PJRT plugins (Intel GPU, Apple Metal plugins exist)
- Speaks: StableHLO in; PJRT as runtime interface
- Alternatives (same layer): [TensorRT](tensorrt.md), [OpenVINO](openvino.md), [ONNX Runtime](onnx-runtime.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| role | compiler (training and inference programs) | SECONDARY | https://openxla.org/ (2026-12-08) |
| graph format in | StableHLO; JAX, TensorFlow and PyTorch feed it through StableHLO | SECONDARY (search summary of OpenXLA pages) | https://openxla.org/stablehlo/awesome (2026-12-08) |
| internals | target-independent optimisations on StableHLO, converted to internal HLO; CPU/GPU backends use LLVM | SECONDARY | https://openxla.org/ (2026-12-08) |
| hardware backends | TPU, GPU, CPU; third-party PJRT plugins for Intel GPU and Apple Metal | SECONDARY | https://opensource.googleblog.com/2023/05/pjrt-simplifying-ml-hardware-and-framework-integration.html (2026-12-08) |
| GPU backend | native PTX emitters via LLVM plus Triton IR emitters; uses cuBLAS, cuDNN, NCCL; Triton for some matmul/softmax fusions | SECONDARY | https://openxla.org/xla/gpu_architecture (2026-12-08) |
| PJRT | hardware- and framework-independent runtime interface, shipped with XLA; primary interface for TensorFlow and JAX, fully supported for PyTorch | SECONDARY (2023 post, may have changed) | same Google blog post |
| version | no semantic release; latest version: unknown (tracks git commits) | UNVERIFIED | https://github.com/openxla/xla |
| license | Apache-2.0 | VERIFIED (GitHub repo licence metadata) | https://github.com/openxla/xla (2026-12-08) |

## Limits and gotchas
- Not installed standalone by most users; its version is whatever JAX/jaxlib or TensorFlow bundles.
- Compile times and shape-dependent recompilation are a known cost of the jit-then-run model (background knowledge, UNVERIFIED).
- The GPU architecture page and the PJRT post are dated; check the docs for current state.

## Run it locally?
Indirectly: install JAX (or TensorFlow) and XLA runs inside it. Building openxla/xla from source is possible but not needed for typical use.

## Pricing
Checked 2026-12-08 · pricing page: none (free software); licence: https://github.com/openxla/xla/blob/main/LICENSE
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | ML compiler (HLO/StableHLO to device code) | free; "Apache License Version 2.0, January 2004" | n/a | VERIFIED | https://raw.githubusercontent.com/openxla/xla/main/LICENSE (2026-12-08) |

**Modifiers:** none.
**Free tier and credits:** none needed; no hosted offering from the project. TPU hardware is priced on [Google Compute Engine](google-compute-engine.md).
**Tier gates:** none.
**Limits that act like prices:** none from the licence.
**Idle / hidden costs:** none from the software.
**Price history (last 12 months):** not checked (licence read today only).

## Sources
- https://raw.githubusercontent.com/openxla/xla/main/LICENSE (read 2026-12-08, VERIFIED)
1. https://openxla.org/ (search result, 2026-12-08)
2. https://openxla.org/xla/gpu_architecture (search result)
3. https://opensource.googleblog.com/2023/05/pjrt-simplifying-ml-hardware-and-framework-integration.html (search result)
4. https://github.com/openxla/xla (not fetched; UNVERIFIED)
