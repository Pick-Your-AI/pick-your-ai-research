---
title: Triton Inference Server (NVIDIA Dynamo-Triton)
layer: L8
also_layers: []
role: inference-server
operated_by: self-hosted
license: open-source (BSD-3-Clause)
maturity: GA (v2.75.0, 2026-11-17)
vendor: NVIDIA
---
# Triton Inference Server (NVIDIA Dynamo-Triton)
Triton Inference Server is NVIDIA's multi-framework model server: it hosts models from TensorRT, PyTorch, ONNX, OpenVINO, Python and others behind HTTP/REST and gRPC endpoints, on NVIDIA GPUs, x86/ARM CPUs or AWS Inferentia. Teams run it themselves, usually from NGC containers. It is not the Triton GPU programming language (see [triton-lang](triton-lang.md)), and it is not NVIDIA Dynamo ([Dynamo](nvidia-dynamo.md)), though NVIDIA now brands it under Dynamo.

## Where it sits
- Layer: [L8 Inference server](../layers/l8-inference-server.md)
- Runs on: [CUDA](cuda.md), [TensorRT](tensorrt.md), [PyTorch](pytorch.md), [ONNX Runtime](onnx-runtime.md)
- Deploys to: [Docker](docker.md), [Kubernetes](kubernetes.md)
- Speaks: HTTP/gRPC based on the KServe v2 protocol
- Alternatives (same layer): [KServe](kserve.md), [Ray Serve](ray-serve.md), [vLLM](vllm.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Current name | NVIDIA states it is part of the Dynamo platform and now called Dynamo-Triton (rename reported March 2025); the GitHub repo and README still say "Triton Inference Server" | SECONDARY | https://developer.nvidia.com/dynamo-triton (search result only), 2026-12-08 |
| Backends | TensorRT, PyTorch, ONNX Runtime, OpenVINO, Python, RAPIDS FIL; custom C/C++ and Python backends | VERIFIED | https://github.com/triton-inference-server/server (README), 2026-12-08 |
| LLM backends | TensorRT-LLM backend and vLLM backend exist (named in release notes known issues) | VERIFIED | https://github.com/triton-inference-server/server/releases/tag/v2.75.0, 2026-12-08 |
| Batching | Dynamic batching, sequence batching, concurrent model execution, ensembles, BLS | VERIFIED | README, 2026-12-08 |
| API | HTTP/REST and gRPC (KServe protocol), C and Java in-process APIs; OpenAI-compatible frontend: UNVERIFIED | VERIFIED / UNVERIFIED | README, 2026-12-08 |
| Weight formats | Per-backend (TensorRT plans, TorchScript/AOTI, ONNX, Python); GGUF: unknown | VERIFIED | README, 2026-12-08 |
| Support | Part of NVIDIA AI Enterprise for paid support | VERIFIED | README, 2026-12-08 |
| Latest release | v2.75.0 (NGC 26.11), 2026-11-17 | VERIFIED | https://api.github.com/repos/triton-inference-server/server/releases/latest, 2026-12-08 |

## Limits and gotchas
- Naming is split: product pages say Dynamo-Triton, repo and release notes say Triton Inference Server.
- Release notes: the Triton TensorRT-LLM Backend container is not included in v2.75.0; vLLM-backend tensor parallelism > 1 has documented caveats.
- Not an LLM-specialist scheduler; for LLMs it usually wraps another engine.

## Run it locally?
Yes: `docker run --gpus=1 ... nvcr.io/nvidia/tritonserver:26.11-py3 tritonserver --model-repository=/models`; a CPU-only quickstart exists per the README.

## Pricing
Checked 2026-12-08 · pricing page: none (open source; supported route via https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Triton server source | model serving | free; BSD-style licence ("Copyright (c) 2018-2026, NVIDIA CORPORATION ... Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met") - BSD 3-clause form, name of licence not printed in file head | n/a | VERIFIED | https://raw.githubusercontent.com/triton-inference-server/server/HEAD/LICENSE, 2026-12-08 |
| Supported use (Dynamo-Triton, AI Enterprise) | enterprise support | AI Enterprise list "$4,500 / GPU" per year; "$1 / hour / GPU" cloud marketplace (coverage of Triton specifically not stated) | per GPU | UNVERIFIED (applicability) | https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html, 2026-12-08 |
| GPUs underneath | compute | see [L14 Compute](../layers/l14-compute-infrastructure.md); a CPU-only quickstart exists | per hour | UNVERIFIED (no rate on this page; the GPU/hardware is priced on L14 pages) | n/a  |

**Modifiers:** none found.
**Free tier and credits:** free to use.
**Tier gates:** enterprise support via AI Enterprise (see [NVIDIA NIM](nvidia-nim.md)).
**Limits that act like prices:** none found.
**Idle / hidden costs:** the hardware it runs on.
**Price history (last 12 months):** not checked (no pricing page).

## Sources
- https://raw.githubusercontent.com/triton-inference-server/server/HEAD/LICENSE — accessed 2026-12-08
- https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html — accessed 2026-12-08
- https://github.com/triton-inference-server/server (README) — 2026-12-08
- https://github.com/triton-inference-server/server/releases/tag/v2.75.0 — 2026-12-08
- https://developer.nvidia.com/dynamo-triton (search listing; not fetched) — 2026-12-08
