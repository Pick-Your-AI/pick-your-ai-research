---
title: OpenVINO
layer: L10
also_layers: []
role: framework
operated_by: local
license: open-source (Apache-2.0)
maturity: GA (2026.5.0 published 2026-11-30 on GitHub releases; accessed 2026-12-08)
vendor: Intel
---
# OpenVINO
OpenVINO is Intel's open-source toolkit for optimising and running neural-network inference, mainly on Intel CPUs, integrated and discrete GPUs, and NPUs. It loads models in several formats, applies optimisations and runs them through device plugins in the user's process (operated_by: local). It is NOT a training framework, not a model server (OpenVINO Model Server is a separate L8-type product), and not limited to Intel hardware for CPU use (ARM CPU support exists: background knowledge, UNVERIFIED).

## Where it sits
- Layer: [L10 ML framework / graph runtime](../layers/l10-ml-framework.md)
- Runs on: [oneDNN](onednn.md) kernels on CPU, Intel GPU runtime, Intel NPU driver
- Deploys to: embedded apps; also an ONNX Runtime execution provider ([ONNX Runtime](onnx-runtime.md))
- Speaks: [ONNX](onnx.md), PyTorch and TensorFlow models, OpenVINO IR (background knowledge; GGUF/Hugging Face via add-ons UNVERIFIED)
- Alternatives (same layer): [ONNX Runtime](onnx-runtime.md), [TensorRT](tensorrt.md), [Core ML](core-ml.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| role | inference optimisation and deployment toolkit (inference-only) | VERIFIED (README: "Inference Optimization") | https://github.com/openvinotoolkit/openvino/blob/master/README.md (2026-12-08) |
| hardware backends | Intel CPU, GPU, NPU | SECONDARY | https://phoronix.com/news/intel-openvino-2026.0-released (2026-12-08) |
| latest version | 2026.5.0, published 2026-11-30 (GitHub releases API, read 2026-12-08); previous 2026.4 dated 2026-09-16 (SECONDARY) | VERIFIED (2026.5.0) | https://github.com/openvinotoolkit/openvino/releases (2026-12-08) |
| versioning | year.minor scheme: 2026.0, 2026.2.1, 2026.3, 2026.4 seen | SECONDARY | https://github.com/openvinotoolkit/openvino/releases (2026-12-08) |
| 2026.0 NPU | compiler integrated into the NPU plug-in, allowing on-device compilation without OEM driver updates | SECONDARY | https://phoronix.com/news/intel-openvino-2026.0-released |
| 2026.3 / 2026.4 | 2026.3 added FP8 quantization for ONNX models; 2026.4 extended ITT/VTune profiling to NPU | SECONDARY (partly from an unread full page) | https://www.edge-ai-vision.com/?p=59176 (2026-12-08) |
| graph format in | models trained with PyTorch, TensorFlow, ONNX, Keras, PaddlePaddle, JAX/Flax; Hugging Face models via Optimum Intel; runs on Intel CPU, integrated/discrete GPU and NPU | VERIFIED (README) | https://github.com/openvinotoolkit/openvino/blob/master/README.md (2026-12-08) |
| license | Apache-2.0 | VERIFIED (GitHub repo licence metadata) | https://github.com/openvinotoolkit/openvino (2026-12-08) |

## Limits and gotchas
- NPU support depends on a separate Intel NPU driver (Windows version 32.0.100.4841 dated 2026-08-03 seen in search results).
- Operator coverage varies per device plugin.
- Feature notes above come from search summaries; the full 2026.4 notes were not read.

## Run it locally?
Yes: `pip install openvino`. Best on Intel hardware; Core Ultra laptops expose the NPU.

## Pricing
Checked 2026-12-08 · pricing page: none (open source)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (software licence) | open-source use | "Apache License Version 2.0, January 2004" | n/a | VERIFIED | https://raw.githubusercontent.com/openvinotoolkit/openvino/master/LICENSE (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** free.
**Tier gates:** none found.
**Limits that act like prices:** none found.
**Idle / hidden costs:** none.
**Price history (last 12 months):** n/a (free software; licence read today, earlier not compared). Scenarios S1-S4: n/a.

## Sources
- https://raw.githubusercontent.com/openvinotoolkit/openvino/master/LICENSE (read 2026-12-08, VERIFIED)
1. https://docs.openvino.ai/releasenotes (search result, 2026-12-08)
2. https://phoronix.com/news/intel-openvino-2026.0-released (SECONDARY)
3. https://www.edge-ai-vision.com/?p=59176 (SECONDARY)
4. https://github.com/openvinotoolkit/openvino/releases (listed in search; not read)
