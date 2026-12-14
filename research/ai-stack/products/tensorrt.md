---
title: NVIDIA TensorRT
layer: L10
also_layers: []
role: framework
operated_by: local
license: proprietary (SDK); open-source parts on GitHub under Apache-2.0
maturity: GA (TensorRT 11.5 release published 2026-11-18 on github.com/NVIDIA/TensorRT; accessed 2026-12-08)
vendor: NVIDIA
---
# NVIDIA TensorRT
TensorRT is NVIDIA's SDK for optimising trained networks and running them on NVIDIA GPUs. It takes a network (typically ONNX), applies layer fusion, precision selection and kernel auto-tuning, and produces a serialized engine that the TensorRT runtime executes. It runs in the user's process (operated_by: local). It is NOT TensorRT-LLM ([TensorRT-LLM](tensorrt-llm.md), an L8 LLM serving library) and not NVIDIA Triton ([Triton Inference Server](triton-inference-server.md), L8), and not a training framework.

## Where it sits
- Layer: [L10 ML framework / graph runtime](../layers/l10-ml-framework.md)
- Runs on: [CUDA](cuda.md), [cuDNN](cudnn.md)/[cuBLAS](cublas.md) kernels, NVIDIA GPUs such as [H100](nvidia-h100.md)
- Deploys to: embedded by [ONNX Runtime](onnx-runtime.md) (TensorRT execution provider), [Triton Inference Server](triton-inference-server.md)
- Speaks: [ONNX](onnx.md) in; TensorRT engine (plan) out
- Alternatives (same layer): [OpenVINO](openvino.md), [ONNX Runtime](onnx-runtime.md), [XLA](xla.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| role | inference-only optimizer + runtime (builds engines, executes them) | UNVERIFIED (background knowledge) | https://docs.nvidia.com/deeplearning/tensorrt/latest/ (2026-12-08, not read) |
| hardware backends | NVIDIA GPUs only (CUDA); 10.16.1 notes mention early-access Orin iGPU support via the ARM SBSA build ahead of JetPack 7.x | SECONDARY | https://docs.nvidia.com/deeplearning/tensorrt/10.x.x/index.html (2026-12-08) |
| graph format in | ONNX via the ONNX parser (source in the GitHub repo), or networks built through the C++/Python API | VERIFIED (ONNX parser, README) / UNVERIFIED (API detail) | https://github.com/NVIDIA/TensorRT/blob/main/README.md (2026-12-08) |
| latest version | 11.5 ("TensorRT 11.5 Release", published 2026-11-18 on the NVIDIA/TensorRT GitHub repo (GitHub releases API, read 2026-12-08)); 10.16.1 is the newest 10.x on the docs index (SECONDARY). Changes between 10.x and 11.x not read | VERIFIED (11.5) | https://github.com/NVIDIA/TensorRT/releases (2026-12-08); https://docs.nvidia.com/deeplearning/tensorrt/10.x.x/index.html (2026-12-08) |
| 10.16.0 notes | interactive support matrix, multi-device preview feature, fix for an FP16 multi-head-attention fusion regression | SECONDARY (search summary) | https://docs.nvidia.com/deeplearning/tensorrt/10.x.x/getting-started/release-notes-10/10.16.0.html (2026-12-08) |
| engine portability | engines are tied to GPU architecture and TensorRT version (background knowledge) | UNVERIFIED | https://docs.nvidia.com/deeplearning/tensorrt/latest/ |
| licence split | core SDK proprietary; the NVIDIA/TensorRT GitHub repo (open-source parts: parsers, plugins, samples) is Apache-2.0 | VERIFIED (GitHub repo licence metadata) | https://github.com/NVIDIA/TensorRT |

## Limits and gotchas
- NVIDIA-only; the engine must be rebuilt per GPU architecture and TensorRT version.
- Unsupported ONNX operators need custom plugins.
- The latest version (11.5) is from the GitHub releases API; what changed between 10.x and 11.x was not read. The support matrix page was not read.

## Run it locally?
Yes, on a machine with an NVIDIA GPU and CUDA: pip wheels or NVIDIA downloads (account may be needed for tarballs).

## Pricing
Checked 2026-12-08 · pricing page: none (free of charge); paid support is via NVIDIA AI Enterprise, see [CUDA](cuda.md) (https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none (TensorRT SDK, free under the NVIDIA TensorRT SLA) | right to "Install and use the SDK" | no fee in the licence | n/a | VERIFIED | https://docs.nvidia.com/deeplearning/tensorrt/latest/reference/sla.html (2026-12-08) |
| none (software licence): open-source parts on GitHub (parsers, plugins, samples) | open components | Apache-2.0 (as stated on this page's capability table; LICENSE file not re-read today) | n/a | SECONDARY | https://github.com/NVIDIA/TensorRT |
| NVIDIA AI Enterprise (optional support) | per-GPU subscription | headline: "$4,500 / GPU" for 1 year; "$1 / hour / GPU + CSP Instance Cost(s)" on cloud marketplaces; details on the CUDA page | per GPU | VERIFIED | https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing (2026-12-08) |
**Modifiers:** none (software licence).
**Free tier and credits:** free download; AI Enterprise "90-day trial license".
**Tier gates:** enterprise support and production branches only with AI Enterprise.
**Limits that act like prices:** TensorRT SLA quotes (2026-12-08, VERIFIED): grant "Install and use the SDK, Modify and create derivative works of sample source code delivered in the SDK, and Distribute those portions of the SDK that are identified in this Agreement as distributable"; "Your application must have material additional functionality, beyond the included portions of the SDK."; supplement "The SDK is licensed for you to develop applications only for use in systems with NVIDIA GPUs." Distributable: "the runtime files .so and .dll." Engines are tied to GPU architecture and version, so rebuild time is a cost.
**Idle / hidden costs:** none for the software.
**Price history (last 12 months):** not checked (Wayback rate-limited, HTTP 429). Scenarios S1-S4: n/a (free); AI Enterprise S3 = $375 (= $4,500 / 12, CALCULATED), see CUDA.

## Sources
- https://docs.nvidia.com/deeplearning/tensorrt/latest/reference/sla.html (TensorRT SLA, read 2026-12-08, VERIFIED)
- https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing (read 2026-12-08, VERIFIED)
1. https://docs.nvidia.com/deeplearning/tensorrt/10.x.x/index.html (search result, 2026-12-08)
2. https://docs.nvidia.com/deeplearning/tensorrt/10.x.x/getting-started/release-notes-10/10.16.0.html (search result)
3. https://docs.nvidia.com/deeplearning/tensorrt/latest/ (listed, not read)
4. https://github.com/NVIDIA/TensorRT (not fetched; UNVERIFIED)
