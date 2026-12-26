---
title: Text Generation Inference (TGI)
layer: L8
also_layers: []
role: inference-server
operated_by: self-hosted
license: open-source (Apache-2.0)
maturity: deprecated (maintenance-mode notice in README; GitHub repo archived, last push 2026-03-21; last release v3.3.7, 2025-12-19)
vendor: Hugging Face
---
# Text Generation Inference (TGI)
TGI is Hugging Face's Rust, Python and gRPC server for LLM text generation, used in production at Hugging Face for Hugging Chat, the Inference API and Inference Endpoints. Operators run it themselves from Docker. It is not a model hub and not under active feature development: the README says it is in maintenance mode and points users to vLLM, SGLang, llama.cpp or MLX.

## Where it sits
- Layer: [L8 Inference server](../layers/l8-inference-server.md)
- Runs on: [PyTorch](pytorch.md), [CUDA](cuda.md), [ROCm](rocm.md), [FlashAttention](flashattention.md), [NCCL](nccl.md), [Google TPU](google-tpu.md) (via optimum-tpu)
- Deploys to: [Docker](docker.md), [Kubernetes](kubernetes.md)
- Speaks: [OpenAI-compatible API](openai-compatible-api.md) (Messages API); loads [safetensors](safetensors.md)
- Alternatives (same layer): [vLLM](vllm.md), [SGLang](sglang.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Status | "now in maintenance mode"; only minor bug fixes, docs and lightweight maintenance accepted | VERIFIED | https://github.com/huggingface/text-generation-inference (README), 2026-12-08 |
| Repository archived | GitHub API reports `archived: true`, last push 2026-03-21; licence metadata Apache-2.0 | VERIFIED | https://api.github.com/repos/huggingface/text-generation-inference, 2026-12-08 |
| Batching | Continuous batching; Flash Attention and Paged Attention on popular architectures | VERIFIED | same README, 2026-12-08 |
| API | `/generate`, SSE streaming, Messages API compatible with OpenAI Chat Completions | VERIFIED | same README, 2026-12-08 |
| Quantisation | bitsandbytes, GPT-Q, EETQ, AWQ, Marlin, fp8 | VERIFIED | same README, 2026-12-08 |
| Weights | Safetensors loading | VERIFIED | same README, 2026-12-08 |
| Multi-GPU | Tensor parallelism (NCCL); no multi-node described | VERIFIED | same README, 2026-12-08 |
| Hardware | NVIDIA, AMD (-rocm image; MI210/MI250), Inferentia, Intel GPU, Gaudi, Google TPU | VERIFIED | same README, 2026-12-08 |
| Latest release | v3.3.7, 2025-12-19 (release notes include the "Maintenance mode" PRs) | VERIFIED | https://api.github.com/repos/huggingface/text-generation-inference/releases/latest, 2026-12-08 |

## Limits and gotchas
- Maintenance mode: new models and features should not be expected; README recommends vLLM or SGLang going forward.
- The repository is archived (read-only) as of 2026-12-08, so even the maintenance-mode bug fixes have stopped.
- Licence: Apache-2.0 today (repo metadata, VERIFIED). The earlier HFOIL period (2023-2024) is UNVERIFIED here.
- CPU is "not the intended platform"; performance may be subpar (README).

## Run it locally?
Yes, on an NVIDIA GPU: `docker run --gpus all --shm-size 1g -p 8080:80 -v $PWD/data:/data ghcr.io/huggingface/text-generation-inference:3.3.5 --model-id <model>`. For anything new, prefer [vLLM](vllm.md).

## Pricing
Checked 2026-12-08 · pricing page: https://huggingface.co/pricing (software itself: https://raw.githubusercontent.com/huggingface/text-generation-inference/main/LICENSE)
TGI is free, open-source software: the repo `LICENSE` on `main` is the Apache License, Version 2.0, January 2004 ("Copyright 2022 Hugging Face" in the appendix). No licence fee, no per-GPU fee, commercial use allowed under Apache-2.0 terms. The earlier HFOIL period is not visible in the current LICENSE file; its dates are UNVERIFIED here. Maintenance: README says "maintenance mode" and the GitHub repo is archived (see Capabilities above), so the free software gets no new features. The real cost is the GPU underneath (see [L14 Compute infrastructure](../layers/l14-compute-infrastructure.md)).
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| TGI software | running the server yourself | $0; Apache-2.0 | none | VERIFIED | https://raw.githubusercontent.com/huggingface/text-generation-inference/main/LICENSE (2026-12-08) |
| Hugging Face Inference Endpoints, NVIDIA T4 1 GPU (16GB) | dedicated hosted serving (a managed route to run models; the Hub docs say Inference Endpoints are a production serving route, engine choice not verified on this page) | $0.50 / hour ($360 / month as listed) | per hour while running | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Inference Endpoints, NVIDIA L4 1 GPU (24GB) | same | $0.80 / hour ($576 / month) | per hour | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Inference Endpoints, NVIDIA L40S 1 GPU (48GB) | same | $1.80 / hour ($1,296 / month) | per hour | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Inference Endpoints, NVIDIA A100 1 GPU (80GB) | same | $2.50 / hour ($1,800 / month) | per hour | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Inference Endpoints, NVIDIA H200 1 GPU (141GB) | same | $5.00 / hour ($3,600 / month) | per hour | VERIFIED | https://huggingface.co/pricing (2026-12-08) |
| Self-hosted GPU rental | the GPU under the server | see [L14](../layers/l14-compute-infrastructure.md) pages | per GPU-hour | UNVERIFIED (no rate on this page; the GPU/hardware is priced on L14 pages) | n/a  |
Whether current Inference Endpoints still run TGI as the default engine is UNVERIFIED (the TGI README says TGI is used for Inference Endpoints; the repo is now archived). Scenarios S1 to S4: n/a for TGI (self-hosted server, no per-token price).

**Modifiers:** none for the software. Endpoints: other hardware rows (CPU from $0.03 / hour, Inf2 Neuron $1.95 / hour for 1 instance) exist; autoscaling and scale-to-zero billing rules not read (UNVERIFIED).
**Free tier and credits:** software free. PRO "$2 of included inference credits monthly" can be spent on Inference Endpoints (docs: https://huggingface.co/docs/inference-providers/pricing.md).
**Tier gates:** none in the software; Endpoints features by plan not read.
**Limits that act like prices:** none for the software; archived repo means no fixes (risk, not price).
**Idle / hidden costs:** a self-hosted TGI node costs GPU time whether or not it serves traffic; an Endpoint bills per hour while running ($360 / month for an always-on T4, CALCULATED: $0.50 x 720 hours, matches the listed monthly price).
**Price history (last 12 months):** software: no change found in `LICENSE` on `main` today (Apache-2.0); history not checked via Wayback. Endpoint prices: not compared (same Wayback fetch failure as the Hugging Face Hub page; see [Hugging Face Hub](hugging-face-hub.md)).

## Sources
- https://github.com/huggingface/text-generation-inference (README) — accessed 2026-12-08
- https://api.github.com/repos/huggingface/text-generation-inference/releases/latest — 2026-12-08
- https://raw.githubusercontent.com/huggingface/text-generation-inference/main/LICENSE (accessed 2026-12-08)
- https://huggingface.co/pricing (accessed 2026-12-08)
