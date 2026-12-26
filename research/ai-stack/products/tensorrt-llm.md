---
title: TensorRT-LLM
layer: L8
also_layers: []
role: inference-server
operated_by: self-hosted
license: open-source (Apache-2.0; some prebuilt kernel/cubin directories under the NVIDIA Software License Agreement)
maturity: GA (v1.3.0, 2026-11-20; 1.4.0rc builds in progress)
vendor: NVIDIA
---
# TensorRT-LLM
TensorRT LLM is NVIDIA's open-source inference engine for LLMs and visual-generation models, with specialised kernels, an efficient runtime and a Python framework. Operators self-host it, almost always in NVIDIA containers, on NVIDIA GPUs only. It is not the TensorRT compiler itself (see [TensorRT](tensorrt.md)) and, since v1.3.0, no longer builds TensorRT engines at all.

## Where it sits
- Layer: [L8 Inference server](../layers/l8-inference-server.md)
- Runs on: [PyTorch](pytorch.md), [CUDA](cuda.md), [NCCL](nccl.md), [NVIDIA H100](nvidia-h100.md), [NVIDIA Blackwell](nvidia-blackwell.md)
- Deploys to: [Docker](docker.md), [Kubernetes](kubernetes.md) (via Triton, NIM, Dynamo)
- Speaks: [OpenAI-compatible API](openai-compatible-api.md) via `trtllm-serve`
- Alternatives (same layer): [vLLM](vllm.md), [SGLang](sglang.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Backend | v1.3.0: "TensorRT backend removed. PyTorch is the only backend"; `trtllm-build` removed; TensorRT is no longer a dependency | VERIFIED | https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0, 2026-12-08 |
| Hardware | NVIDIA only: Hopper, Blackwell, Rubin (preview), Ada (via Marlin W4A16), A100 | VERIFIED | v1.3.0 release notes, 2026-12-08 |
| API | `trtllm-serve` with OpenAI-compatible APIs, Responses API, Anthropic Messages API (`/v1/messages`), gRPC, `/v1/embeddings` | VERIFIED | v1.3.0 release notes, 2026-12-08 |
| Batching / cache | Prefix-aware scheduling (default on), KV Cache Manager V2, block reuse, host/disk offload, LMCache connector | VERIFIED | v1.3.0 release notes, 2026-12-08 |
| Quantisation | FP8, MXFP8, NVFP4, W4A16 NVFP4, NVFP4 KV cache; ModelOpt 1.x configs | VERIFIED | v1.3.0 release notes, 2026-12-08 |
| Parallelism | Tensor, expert, attention-DP, Helix context parallelism, disaggregated serving | VERIFIED | v1.3.0 release notes, 2026-12-08 |
| Extras | Speculative decoding (EAGLE3, MTP, suffix), multi-LoRA with CUDA graphs, VisualGen image/video serving | VERIFIED | v1.3.0 release notes, 2026-12-08 |
| Latest release | v1.3.0, 2026-11-20 | VERIFIED | https://api.github.com/repos/NVIDIA/TensorRT-LLM/releases/latest, 2026-12-08 |

## Limits and gotchas
- NVIDIA GPUs only; no AMD, TPU or CPU path.
- Licence is mixed: Apache-2.0 "unless otherwise specified", but several prebuilt kernel/cubin directories are under the NVIDIA Software License Agreement (VERIFIED, https://github.com/NVIDIA/TensorRT-LLM/blob/main/LICENSE, 2026-12-08).
- v1.3.0 has many breaking changes (legacy executor, TensorRT-engine Triton models, AutoDeploy removed); older engine-based guides no longer apply.
- Usage telemetry is on by default; opt out with `TRTLLM_NO_USAGE_STATS=1` or `DO_NOT_TRACK=1`.
- Known issues include `/v1/responses` compatibility gaps and some disaggregated-serving failures on B300.

## Run it locally?
Only with a supported NVIDIA GPU; use the NGC container or wheels (Python 3.10/3.12 per release notes). Consumer-GPU support is unknown from sources read.

## Pricing
Checked 2026-12-08 · pricing page: none (open source; NGC containers/AI Enterprise per https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| TensorRT-LLM source | the inference engine | free; Apache License 2.0 for most of the repo, but "The following directories in this project are licensed under the NVIDIA Software License Agreement, with product specific terms for NVIDIA AI products" (prebuilt kernel/cubin directories such as cpp/tensorrt_llm/kernels/internal_cutlass_kernels) | n/a | VERIFIED | https://raw.githubusercontent.com/NVIDIA/TensorRT-LLM/HEAD/LICENSE, 2026-12-08 |
| Enterprise support | supported builds via NIM / AI Enterprise | "$4,500 / GPU" per year list, "$1 / hour / GPU" on cloud marketplaces (applies to AI Enterprise generally; coverage of TensorRT-LLM containers specifically not stated) | per GPU | UNVERIFIED (applicability) | https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html, 2026-12-08 |
| GPUs underneath | compute | see [L14 Compute](../layers/l14-compute-infrastructure.md); NVIDIA GPUs only | per GPU-hour | UNVERIFIED (no rate on this page; the GPU/hardware is priced on L14 pages) | n/a  |

**Modifiers:** none found.
**Free tier and credits:** free to use under the licences above.
**Tier gates:** support/CVE SLAs only via AI Enterprise (see [NVIDIA NIM](nvidia-nim.md)).
**Limits that act like prices:** none; NVIDIA GPU requirement is the constraint.
**Idle / hidden costs:** the GPU. Usage telemetry on by default (not a cost).
**Price history (last 12 months):** not checked (no pricing page).

## Sources
- https://raw.githubusercontent.com/NVIDIA/TensorRT-LLM/HEAD/LICENSE — accessed 2026-12-08
- https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html — accessed 2026-12-08
- https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0 — 2026-12-08
- https://github.com/NVIDIA/TensorRT-LLM (README, partially read) — 2026-12-08
- https://nvidia.github.io/TensorRT-LLM/ (linked, not fetched)
