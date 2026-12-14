---
title: ONNX Runtime
layer: L10
also_layers: []
role: framework
operated_by: local
license: open-source (MIT)
maturity: GA (v1.32.0 published 2026-11-13 on GitHub releases; accessed 2026-12-08)
vendor: Microsoft
---
# ONNX Runtime
ONNX Runtime (ORT) is Microsoft's engine that loads ONNX graphs and executes them, partitioning the graph across pluggable "execution providers" that call hardware-specific libraries. It is mainly an inference engine, with a training add-on. It runs inside the application's process (operated_by: local). It is NOT the ONNX format ([ONNX](onnx.md), L9), NOT an LLM server (though onnxruntime-genai exists for generation loops), and NOT a compiler like [XLA](xla.md).

## Where it sits
- Layer: [L10 ML framework / graph runtime](../layers/l10-ml-framework.md)
- Runs on: CPU and, through execution providers, [CUDA](cuda.md), [TensorRT](tensorrt.md), [OpenVINO](openvino.md), [Core ML](core-ml.md), DirectML, QNN, [WebGPU](webgpu.md)
- Deploys to: embedded in desktop, mobile, browser and server apps
- Speaks: [ONNX](onnx.md) (.onnx), ORT format
- Alternatives (same layer): [OpenVINO](openvino.md), [TensorRT](tensorrt.md), [ExecuTorch](executorch.md), [Core ML](core-ml.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| role | "a cross-platform inference and training machine-learning accelerator" (inference is the main use; training is a separate path) | VERIFIED (README) | https://github.com/microsoft/onnxruntime/blob/main/README.md (2026-12-08) |
| execution providers | docs list NVIDIA CUDA, TensorRT, TensorRT RTX; Intel OpenVINO, oneDNN; Windows DirectML; Qualcomm QNN; Android NNAPI; Apple CoreML; XNNPACK; AMD ROCm, MIGraphX, Vitis AI; Cloud Azure; WebGPU; plus community-maintained Arm ACL, Arm NN and others | VERIFIED (EP index page) | https://onnxruntime.ai/docs/execution-providers/ (2026-12-08) |
| graph format in | ONNX models; ORT-optimised format | UNVERIFIED | https://onnxruntime.ai/docs/ |
| latest version | 1.32.0, published 2026-11-13 (GitHub releases API, read 2026-12-08). Earlier 2026 releases include 1.24.4 (2026-03-17) and 1.26.0 (2026-05-08) (SECONDARY) | VERIFIED (1.32.0) | https://github.com/microsoft/onnxruntime/releases (2026-12-08) |
| release cadence | roadmap says quarterly releases (earlier snapshot: 1.23.2 Oct 2025, 1.24 Jan 2026) | SECONDARY | https://onnxruntime.ai/roadmap (2026-12-08) |
| build note | 1.25.0 requires C++20 to build from source; 1.25.1 notes list opset 25 Reshape, opset 24 Transpose | SECONDARY | https://newreleases.io/project/pypi/onnxruntime/release/1.25.1 (2026-12-08) |
| language bindings | Python, C/C++, C#, Java, JS (background knowledge) | UNVERIFIED | https://onnxruntime.ai/docs/ |
| license | MIT | VERIFIED (GitHub repo licence metadata) | https://github.com/microsoft/onnxruntime (2026-12-08) |

## Limits and gotchas
- Operator coverage differs per execution provider; unsupported nodes fall back to CPU, which can erase speedups.
- Separate pip packages per accelerator (`onnxruntime`, `onnxruntime-gpu`, ...) must not be mixed.
- The 1.26.0 GitHub notes are stated to be LLM-generated from git history; read the commits for exact changes.

## Run it locally?
Yes. `pip install onnxruntime` (CPU) or `onnxruntime-gpu`; also npm, NuGet, Maven packages.

## Pricing
Checked 2026-12-08 · pricing page: none (free software); licence: https://github.com/microsoft/onnxruntime/blob/main/LICENSE
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | model inference runtime | free; "MIT License ... Copyright (c) Microsoft Corporation ... Permission is hereby granted, free of charge" | n/a | VERIFIED | https://raw.githubusercontent.com/microsoft/onnxruntime/main/LICENSE (2026-12-08) |

**Modifiers:** none.
**Free tier and credits:** none needed; no hosted offering from the project.
**Tier gates:** none.
**Limits that act like prices:** none from the licence; some execution providers depend on vendor SDKs with their own terms (not read).
**Idle / hidden costs:** none from the software.
**Price history (last 12 months):** not checked (licence read today only).

## Sources
- https://raw.githubusercontent.com/microsoft/onnxruntime/main/LICENSE (read 2026-12-08, VERIFIED)
1. https://github.com/microsoft/onnxruntime/releases (via search summary, 2026-12-08)
2. https://onnxruntime.ai/roadmap (search result)
3. https://newreleases.io/project/pypi/onnxruntime/release/1.25.1 (SECONDARY)
4. https://onnxruntime.ai/docs/execution-providers/ (listed, not read)
