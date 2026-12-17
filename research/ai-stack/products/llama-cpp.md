---
title: llama.cpp
layer: L8
also_layers: []
role: inference-server
operated_by: local
license: open-source (MIT)
maturity: GA (v1.0.0 line; v1.1.1 stable tag published 2026-12-04, nightly b13083 on 2026-12-08; source: GitHub releases, accessed 2026-12-08)
vendor: ggml-org
---
# llama.cpp
llama.cpp is a C/C++ engine for running LLM (and multimodal) inference on your own hardware, from laptops to servers. You run it yourself: the `llama cli` chat tool, or `llama serve` (the `llama-server` HTTP server). It is built on the ggml tensor library and loads models in the GGUF format only. It is not a model, not a hosted API, and not a training framework; desktop apps such as LM Studio and Ollama embed or build on the same engine family.

## Where it sits
- Layer: [L8 Inference server](../layers/l8-inference-server.md)
- Runs on: [ggml](ggml.md) (L11) and, through ggml, [CUDA](cuda.md), [Metal](metal.md), [ROCm](rocm.md) (HIP), [Vulkan](vulkan.md), [SYCL](sycl-oneapi.md), on [Apple silicon](apple-silicon.md) and CPUs
- Deploys to: local machines, Docker
- Speaks: [OpenAI-compatible API](openai-compatible-api.md), Anthropic Messages-style API; reads [GGUF](gguf.md)
- Alternatives (same layer): [Ollama](ollama.md), [LocalAI](localai.md), [MLX-LM](mlx-lm.md), [vLLM](vllm.md), [SGLang](sglang.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Built on ggml | "built on top of the ggml library"; repo is ggml-org/llama.cpp | VERIFIED | https://github.com/ggml-org/llama.cpp (2026-12-08) |
| Licence | MIT | VERIFIED | https://github.com/ggml-org/llama.cpp (2026-12-08) |
| Model format | GGUF (quick start pulls `-GGUF` repos from Hugging Face with `-hf`) | VERIFIED | https://github.com/ggml-org/llama.cpp (2026-12-08) |
| Backends | Build guide has sections for BLAS, Metal, SYCL, CUDA, MUSA, HIP (also CPU; Vulkan pre-built binaries exist) | VERIFIED | https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md (2026-12-08) |
| OpenAI-compatible API | chat completions, responses and embeddings routes; Anthropic Messages-compatible route also listed | VERIFIED | https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md (2026-12-08) |
| Batching | parallel decoding with multi-user slots (`--parallel`); continuous batching on by default | VERIFIED | same server README (2026-12-08) |
| Other server features | multimodal input, speculative decoding, LoRA adapters (`--lora`), multi-model "router" mode | VERIFIED | same server README (2026-12-08) |
| Multi-GPU | split modes none/layer/row; tensor split experimental | VERIFIED | same server README (2026-12-08) |
| Release cadence | v1.0.0 announced; latest stable tag v1.1.1 (2026-12-04); nightly `bNNNN` builds almost daily, latest b13083 (2026-12-08) | VERIFIED | https://api.github.com/repos/ggml-org/llama.cpp/releases (2026-12-08) |

## Limits and gotchas
- GGUF only: Hugging Face safetensors checkpoints must be converted first.
- Two version schemes: stable `v1.x` tags and nightly `bNNNN` build numbers. Older docs cite only `bNNNN`.
- Optimised for single-node, modest concurrency; it is not a datacentre scheduler like vLLM (design comparison, SECONDARY, not benchmarked here).
- The CLI was renamed (`llama cli`, `llama serve`); older tutorials use `llama-cli` / `llama-server` binaries.
- Quantisation type list and per-backend op coverage: see the repo's ops.md (not read in this pass; UNVERIFIED here).

## Run it locally?
Yes, that is the purpose. Install via the script at llama.app, Docker, a pre-built release binary or a source build, then `llama serve -hf <gguf-repo>` and point any OpenAI client at it.

## Pricing
Checked 2026-12-08 · pricing page: none (free open source; licence file https://github.com/ggml-org/llama.cpp/blob/master/LICENSE)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| llama.cpp software | local inference engine | free; MIT License ("Copyright (c) 2023-2026 The ggml authors") | n/a | VERIFIED | https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/LICENSE, 2026-12-08 |
| Your hardware / electricity | the real cost; runs on CPU, so no GPU is required | see [L14 Compute](../layers/l14-compute-infrastructure.md) if renting | per hour | UNVERIFIED (no rate on this page; the GPU/hardware is priced on L14 pages) | n/a  |

**Modifiers:** quantised GGUF weights cut memory need - see [Quantization formats](quantization-formats.md).
**Free tier and credits:** n/a - free software.
**Tier gates:** none.
**Limits that act like prices:** none.
**Idle / hidden costs:** none beyond hardware.
**Price history (last 12 months):** n/a (no price).

## Sources
- https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/LICENSE — accessed 2026-12-08
- https://github.com/ggml-org/llama.cpp (README, accessed 2026-12-08)
- https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md (accessed 2026-12-08)
- https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md (accessed 2026-12-08)
- https://api.github.com/repos/ggml-org/llama.cpp/releases (accessed 2026-12-08)
