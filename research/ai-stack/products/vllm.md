---
title: vLLM
layer: L8
also_layers: []
role: inference-server
operated_by: self-hosted
license: open-source (Apache-2.0)
maturity: GA (v0.35.0, 2026-12-08; still 0.x versioning)
vendor: vllm-project
---
# vLLM
vLLM is an open-source library and server for LLM inference, started in the Sky Computing Lab at UC Berkeley and now maintained by a large multi-company community. Operators run it themselves on their own GPUs or cloud instances to serve open-weight models over an HTTP API. It is not a model, a hosted API, or a chat UI; it is the engine that loads weights and schedules requests. Many other products (NIM, Dynamo, KServe, Ray Serve) wrap it.

## Where it sits
- Layer: [L8 Inference server](../layers/l8-inference-server.md)
- Wrapped by (same layer): [NIM](nvidia-nim.md), [Dynamo](nvidia-dynamo.md), [KServe](kserve.md), [Ray Serve](ray-serve.md); hosted behind many L7 providers
- Runs on: [PyTorch](pytorch.md), [CUDA](cuda.md), [ROCm](rocm.md), [FlashAttention](flashattention.md), [Triton language](triton-lang.md) (attention kernels), [Google TPU](google-tpu.md) (via plugin)
- Deploys to: [Docker](docker.md), [Kubernetes](kubernetes.md)
- Speaks: [OpenAI-compatible API](openai-compatible-api.md); loads [safetensors](safetensors.md) and [GGUF](gguf.md)
- Alternatives (same layer): [SGLang](sglang.md), [TGI](tgi.md), [TensorRT-LLM](tensorrt-llm.md), [llama.cpp](llama-cpp.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Memory management | PagedAttention for KV cache | VERIFIED | https://github.com/vllm-project/vllm (README), 2026-12-08 |
| Batching / scheduling | Continuous batching, chunked prefill, prefix caching, speculative decoding (n-gram, suffix, EAGLE, DFlash) | VERIFIED | https://github.com/vllm-project/vllm, 2026-12-08 |
| Quantisation | FP8, MXFP8/MXFP4, NVFP4, INT8, INT4, GPTQ/AWQ, GGUF, compressed-tensors, ModelOpt, TorchAO | VERIFIED | https://github.com/vllm-project/vllm, 2026-12-08 |
| Hardware backends | NVIDIA, AMD, Intel GPUs; x86/ARM/PowerPC CPUs; plugins for Google TPU, Intel Gaudi, IBM Spyre, Huawei Ascend, Apple Silicon and others | VERIFIED | https://github.com/vllm-project/vllm, 2026-12-08 |
| API | OpenAI-compatible server, plus Anthropic Messages API and gRPC; tool calling, structured output (xgrammar, guidance) | VERIFIED | https://github.com/vllm-project/vllm, 2026-12-08 |
| Multi-GPU / multi-node | Tensor, pipeline, data, expert and context parallelism; disaggregated prefill/decode/encode | VERIFIED | https://github.com/vllm-project/vllm, 2026-12-08 |
| Models | 200+ Hugging Face architectures (LLM, MoE, hybrid, multimodal, embedding); multi-LoRA | VERIFIED | https://github.com/vllm-project/vllm, 2026-12-08 |
| Latest release | v0.35.0, published 2026-12-08 | VERIFIED | https://api.github.com/repos/vllm-project/vllm/releases/latest, 2026-12-08 |

## Limits and gotchas
- Still 0.x: flags and defaults change between releases; pin versions.
- Hardware other than NVIDIA/AMD/CPU relies on out-of-tree plugins whose maturity varies (unknown per plugin).
- Triton Inference Server's release notes warn that vLLM's v0 API and Ray are affected by vulnerabilities: do not expose vLLM or Ray hosts to untrusted networks (SECONDARY, https://github.com/triton-inference-server/server/releases/tag/v2.75.0, 2026-12-08).
- Licence: Apache-2.0 per the GitHub repository licence metadata (VERIFIED, https://api.github.com/repos/vllm-project/vllm, 2026-12-08).

## Run it locally?
Yes, on a GPU box: `uv pip install vllm` then `vllm serve <model>` (install steps from the README). CPU-only and Apple Silicon paths exist but are slower than llama.cpp-style local engines for single-user use; vLLM is aimed at multi-request throughput.

## Pricing
Checked 2026-12-08 · pricing page: none (free open source; licence file https://github.com/vllm-project/vllm/blob/main/LICENSE)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| vLLM software | inference engine | free; Apache License 2.0 (LICENSE file begins "Apache License Version 2.0, January 2004") | n/a | VERIFIED | https://raw.githubusercontent.com/vllm-project/vllm/HEAD/LICENSE, 2026-12-08 |
| GPU/accelerator hours | the real cost: hardware you run it on | set by your provider; see [L14 Compute](../layers/l14-compute-infrastructure.md) | per GPU-hour | UNVERIFIED (no rate on this page; the GPU/hardware is priced on L14 pages) | n/a  |

**Modifiers:** none (no vendor billing). Managed hosting of vLLM by third parties (including NIM, which wraps vLLM: [NVIDIA NIM](nvidia-nim.md)) is priced by those vendors; none verified for this page.
**Free tier and credits:** n/a - free software.
**Tier gates:** none; no enterprise edition found.
**Limits that act like prices:** none; throughput is bounded by GPU memory and count.
**Idle / hidden costs:** idle GPUs still bill at your provider's rate; no scale-to-zero in the engine itself (autoscaling is a deployment-layer concern).
**Price history (last 12 months):** n/a (no price); licence not re-checked historically.

## Sources
- https://raw.githubusercontent.com/vllm-project/vllm/HEAD/LICENSE — accessed 2026-12-08
- https://github.com/vllm-project/vllm (README) — accessed 2026-12-08
- https://docs.vllm.ai/ — accessed 2026-12-08 (linked from README, not fetched)
- https://arxiv.org/abs/2309.06180 (PagedAttention paper) — linked from README, accessed 2026-12-08
- https://api.github.com/repos/vllm-project/vllm/releases/latest — 2026-12-08
