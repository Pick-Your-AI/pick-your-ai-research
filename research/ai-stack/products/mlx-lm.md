---
title: MLX-LM
layer: L8
also_layers: []
role: inference-server
operated_by: local
license: open-source (MIT)
maturity: GA (v0.32.2 published 2026-10-16; source: GitHub releases, accessed 2026-12-08)
vendor: Apple
---
# MLX-LM
MLX LM is a Python package from the ml-explore organisation (Apple) for generating text with, and fine-tuning, large language models on Apple silicon using the MLX framework. You run it yourself with `pip install mlx-lm`, then the `mlx_lm.generate`, `mlx_lm.chat` or `mlx_lm.server` commands, or as a Python module. It is not a framework (that is MLX itself), not a model hub, and not a production serving stack.

## Where it sits
- Layer: [L8 Inference server](../layers/l8-inference-server.md)
- Runs on: [MLX](mlx.md) (L10), [Metal](metal.md), [Apple silicon](apple-silicon.md)
- Deploys to: a Mac (laptop, desktop); distributed runs across machines via `mx.distributed`
- Speaks: HTTP API "similar to" the OpenAI chat API ([OpenAI-compatible API](openai-compatible-api.md), partial); reads Hugging Face repos, mostly [MLX Community](hugging-face-hub.md) models
- Alternatives (same layer): [llama.cpp](llama-cpp.md), [Ollama](ollama.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Purpose | text generation and fine-tuning of LLMs on Apple silicon with MLX | VERIFIED | https://github.com/ml-explore/mlx-lm (2026-12-08) |
| Repo and licence | ml-explore/mlx-lm; MIT, copyright Apple Inc. | VERIFIED | https://github.com/ml-explore/mlx-lm/blob/main/LICENSE (2026-12-08) |
| Model sources | Hugging Face Hub, thousands of models; default `mlx-community/Llama-3.2-3B-Instruct-4bit`; uses safetensors weights (prompt-cache files are safetensors) | VERIFIED | https://github.com/ml-explore/mlx-lm (2026-12-08) |
| Server | `mlx_lm.server`, default localhost:8080, API intended to be similar to OpenAI chat API | VERIFIED | https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/SERVER.md (2026-12-08) |
| Quantisation | `convert` quantises (example 4-bit) and can upload to the Hub | VERIFIED | https://github.com/ml-explore/mlx-lm (2026-12-08) |
| Fine-tuning | low-rank (LoRA) and full fine-tuning, including on quantised models | VERIFIED | https://github.com/ml-explore/mlx-lm (2026-12-08) |
| Batching | batch generation example in the repo; server concurrency not documented in sources read | VERIFIED (example) / unknown (server) | https://github.com/ml-explore/mlx-lm (2026-12-08) |
| Distributed | inference and fine-tuning via `mx.distributed` | VERIFIED | https://github.com/ml-explore/mlx-lm (2026-12-08) |
| Latest release | v0.32.2, 2026-10-16 | VERIFIED | https://api.github.com/repos/ml-explore/mlx-lm/releases/latest (2026-12-08) |

## Limits and gotchas
- The README describes Apple silicon as the target. Whether non-Apple builds of MLX (for example CUDA) work with mlx-lm was not checked: unknown.
- The server docs say it is not recommended for production, as it only implements basic security checks.
- Does not load GGUF in the sources read; use MLX-format (safetensors) repos.
- Not a drop-in for every OpenAI feature; the API is "similar to", not guaranteed identical.

## Run it locally?
Yes, on a Mac: `pip install mlx-lm`, `mlx_lm.chat`, or `mlx_lm.server --model mlx-community/...` and point an OpenAI client at port 8080.

## Pricing
Checked 2026-12-08 · pricing page: none (free open source; licence file https://github.com/ml-explore/mlx-lm/blob/main/LICENSE)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| mlx-lm software | inference and fine-tuning on Apple silicon | free; MIT License ("Copyright © 2023 Apple Inc.") | n/a | VERIFIED | https://raw.githubusercontent.com/ml-explore/mlx-lm/HEAD/LICENSE, 2026-12-08 |
| Your Mac | the real cost: hardware you already own | one-off purchase; no rental market looked up | n/a | UNVERIFIED (no rate on this page; the GPU/hardware is priced on L14 pages) | n/a  |

**Modifiers:** 4-bit `convert` shrinks memory need - see [Quantization formats](quantization-formats.md).
**Free tier and credits:** n/a - free software.
**Tier gates:** none.
**Limits that act like prices:** none.
**Idle / hidden costs:** none.
**Price history (last 12 months):** n/a (no price).

## Sources
- https://raw.githubusercontent.com/ml-explore/mlx-lm/HEAD/LICENSE — accessed 2026-12-08
- https://github.com/ml-explore/mlx-lm (README, accessed 2026-12-08)
- https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/SERVER.md (accessed 2026-12-08)
- https://github.com/ml-explore/mlx-lm/blob/main/LICENSE (accessed 2026-12-08)
- https://api.github.com/repos/ml-explore/mlx-lm/releases/latest (accessed 2026-12-08)
