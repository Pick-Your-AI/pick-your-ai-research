---
title: SGLang
layer: L8
also_layers: []
role: inference-server
operated_by: self-hosted
license: open-source (Apache-2.0)
maturity: GA (v1.0.0, 2026-12-04)
vendor: sgl-project (LMSYS)
---
# SGLang
SGLang is an open-source inference framework for large language, vision-language and diffusion models, optimised for agentic workloads, large-scale serving and RL rollouts. It is hosted by the non-profit LMSYS and run by operators on their own accelerators. It is not a hosted API and not an agent framework, although it began as a language for structured LLM programs. Other stacks (Dynamo, Ray Serve, NIM) can use it as their engine.

## Where it sits
- Layer: [L8 Inference server](../layers/l8-inference-server.md)
- Runs on: [PyTorch](pytorch.md), [CUDA](cuda.md), [ROCm](rocm.md), [Google TPU](google-tpu.md), [NVIDIA Blackwell](nvidia-blackwell.md), [H100](nvidia-h100.md), [AMD Instinct](amd-instinct.md)
- Deploys to: [Docker](docker.md), [Kubernetes](kubernetes.md) (via RBG, llm-d, Dynamo, Ray Serve)
- Speaks: [OpenAI-compatible API](openai-compatible-api.md)
- Alternatives (same layer): [vLLM](vllm.md), [TensorRT-LLM](tensorrt-llm.md), [TGI](tgi.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Prefix caching | RadixAttention: KV cache kept in a radix tree for automatic prefix reuse, LRU eviction, cache-aware scheduling | SECONDARY (search summary of the paper) | https://arxiv.org/pdf/2312.07104 (via search result), 2026-12-08 |
| Hardware | NVIDIA (B200/GB300, H100/H200, A100, RTX, Jetson), AMD MI300X–MI355X, Google TPU (v6e, v7), Intel Arc/Xeon, Apple Silicon, Huawei Ascend, Moore Threads | VERIFIED | https://github.com/sgl-project/sglang, 2026-12-08 |
| Modalities | LLM, vision-language, diffusion (image/video/audio) built in | VERIFIED | https://github.com/sgl-project/sglang, 2026-12-08 |
| Multi-node / orchestration | Deployed via RBG, llm-d, Ray Serve, NVIDIA Dynamo; TPU multi-host tensor/expert parallelism | VERIFIED | https://github.com/sgl-project/sglang, 2026-12-08 |
| API | OpenAI-compatible server | UNVERIFIED (not stated in README; follow-up: docs.sglang.io) | https://docs.sglang.io/ , not fetched |
| Weight / quantisation formats | Not listed in README | UNVERIFIED | unknown |
| Latest release | v1.0.0, published 2026-12-04 | VERIFIED | https://api.github.com/repos/sgl-project/sglang/releases/latest, 2026-12-08 |

## Limits and gotchas
- README lists some platforms (AWS Trainium, Cambricon, Qualcomm, MetaX) as "integrations in progress", not supported.
- Install uses `--prerelease=allow` with uv; dependencies move fast.
- Feature details (batching, quantisation, OpenAI endpoints) were not confirmed from docs in this session.

## Run it locally?
Yes: `docker pull lmsysorg/sglang:latest` or `uv pip install --prerelease=allow sglang`, then launch via the quickstart/cookbook. Consumer RTX GPUs, DGX Spark, Jetson and Apple Silicon are listed as supported.

## Pricing
Checked 2026-12-08 · pricing page: none (free open source; licence file https://github.com/sgl-project/sglang/blob/main/LICENSE)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| SGLang software | inference engine | free; Apache License 2.0 (LICENSE file begins "Apache License Version 2.0, January 2004") | n/a | VERIFIED | https://raw.githubusercontent.com/sgl-project/sglang/HEAD/LICENSE, 2026-12-08 |
| GPU hours | the real cost: hardware | set by provider; see [L14 Compute](../layers/l14-compute-infrastructure.md) | per GPU-hour | UNVERIFIED (no rate on this page; the GPU/hardware is priced on L14 pages) | n/a  |

**Modifiers:** none (no vendor billing). NIM can wrap SGLang ([NVIDIA NIM](nvidia-nim.md), per-GPU licence for certified production branch).
**Free tier and credits:** n/a - free software.
**Tier gates:** none found.
**Limits that act like prices:** none.
**Idle / hidden costs:** idle GPU time at your provider's rate.
**Price history (last 12 months):** n/a (no price).

## Sources
- https://raw.githubusercontent.com/sgl-project/sglang/HEAD/LICENSE — accessed 2026-12-08
- https://github.com/sgl-project/sglang (README) — accessed 2026-12-08
- https://arxiv.org/pdf/2312.07104 (RadixAttention paper; only search-summary read) — 2026-12-08
- https://api.github.com/repos/sgl-project/sglang/releases/latest — 2026-12-08
