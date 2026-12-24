---
title: LocalAI
layer: L8
also_layers: []
role: inference-server
operated_by: self-hosted
license: open-source (MIT; name, logo and mascot art are not MIT)
maturity: GA (v5.2.0 published 2026-12-05; source: GitHub releases, accessed 2026-12-08)
vendor: mudler
---
# LocalAI
LocalAI is a self-hosted server that exposes one OpenAI- and Anthropic-format API in front of many inference backends (llama.cpp, vLLM, MLX, whisper.cpp and more than 80 others), covering text, vision, speech, images, video, embeddings and reranking. It is run by individuals and teams on a laptop, server, container or Kubernetes. It is a router and packager of engines, not an engine of its own for most models: the README says most backends wrap an upstream engine, though the team also wrote 18 native C/C++/GGML ones. Recent versions add chat, files and agent features that sit above this layer (L1-like); this page covers the server only.

## Where it sits
- Layer: [L8 Inference server](../layers/l8-inference-server.md)
- Wraps (same layer): [llama.cpp](llama-cpp.md), [vLLM](vllm.md) and other engines as backends
- Runs on: [ggml](ggml.md), [MLX](mlx.md), [CUDA](cuda.md), [ROCm](rocm.md), [SYCL](sycl-oneapi.md) (oneAPI), [Metal](metal.md), [Vulkan](vulkan.md)
- Deploys to: Docker, Docker Compose, Kubernetes, bare metal; distributed mode across machines
- Speaks: [OpenAI-compatible API](openai-compatible-api.md), Anthropic format, ElevenLabs-compatible TTS
- Alternatives (same layer): [Ollama](ollama.md), [llama.cpp](llama-cpp.md), [vLLM](vllm.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| API compatibility | OpenAI and Anthropic formats; OpenAI-compatible tools API; constrained grammars | VERIFIED | https://github.com/mudler/LocalAI (2026-12-08) |
| Backends | more than 80; text via llama.cpp, transformers, vllm and others; each backend pulled as its own image on demand | VERIFIED | https://github.com/mudler/LocalAI (2026-12-08) |
| Hardware | NVIDIA (CUDA 12 and 13), AMD (ROCm), Intel (oneAPI/SYCL), Apple Silicon (Metal), Vulkan, Jetson, CPU only | VERIFIED | https://github.com/mudler/LocalAI (2026-12-08) |
| Formats loaded | whatever the chosen backend loads (GGUF via llama.cpp, safetensors via others); models from Hugging Face and a model gallery | VERIFIED | https://github.com/mudler/LocalAI (2026-12-08) |
| Own engines | 18 native engines, e.g. vllm.cpp (C++ port of vLLM: paged KV cache, continuous batching, prefix caching) | VERIFIED (claim by project README) | https://github.com/mudler/LocalAI (2026-12-08) |
| Batching | depends on backend (vllm.cpp and vLLM provide continuous batching) | VERIFIED (per backend) | https://github.com/mudler/LocalAI (2026-12-08) |
| Licence | MIT; brand assets reserved | VERIFIED | https://github.com/mudler/LocalAI (2026-12-08) |
| Latest release | v5.2.0, 2026-12-05 | VERIFIED | https://api.github.com/repos/mudler/LocalAI/releases/latest (2026-12-08) |

## Limits and gotchas
- Behaviour, speed and features differ per backend; check the compatibility table before assuming a feature works for a given model.
- Backends download as separate images, so first start needs network or a pre-seeded volume.
- Version 4.9.0 notes mention deny-by-default authentication; configure API keys before exposing the port.
- Quantisation choices are the backend's; LocalAI itself defines none in the sources read.

## Run it locally?
Yes. Install script (`local-ai` starts the server), or Docker Compose with GPU-specific image tags. No GPU is required, though one helps.

## Pricing
Checked 2026-12-08 · pricing page: none (free open source; licence file https://github.com/mudler/LocalAI/blob/master/LICENSE)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| LocalAI software | local OpenAI-compatible server | free; MIT License ("Copyright (c) 2023-2025 Ettore Di Giacinto"); README notes brand assets reserved | n/a | VERIFIED | https://raw.githubusercontent.com/mudler/LocalAI/HEAD/LICENSE, 2026-12-08 |
| Your hardware | the real cost; no GPU required | see [L14 Compute](../layers/l14-compute-infrastructure.md) if renting | per hour | UNVERIFIED (no rate on this page; the GPU/hardware is priced on L14 pages) | n/a  |

**Modifiers:** none found.
**Free tier and credits:** n/a - free software. Hosted/managed LocalAI offering: none looked up (UNVERIFIED).
**Tier gates:** none found.
**Limits that act like prices:** none.
**Idle / hidden costs:** hardware only.
**Price history (last 12 months):** n/a (no price).

## Sources
- https://raw.githubusercontent.com/mudler/LocalAI/HEAD/LICENSE — accessed 2026-12-08
- https://github.com/mudler/LocalAI (README, accessed 2026-12-08)
- https://api.github.com/repos/mudler/LocalAI/releases/latest (accessed 2026-12-08)
- https://localai.io/docs/models/compatibility-table/ (linked from README; not fetched, UNVERIFIED)
