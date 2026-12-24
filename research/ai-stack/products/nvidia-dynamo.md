---
title: NVIDIA Dynamo
layer: L8
also_layers: []
role: inference-server
operated_by: self-hosted
license: open-source (Apache-2.0)
maturity: GA (v1.7.1, 2026-12-04)
vendor: NVIDIA
---
# NVIDIA Dynamo
Dynamo is NVIDIA's open-source, datacenter-scale distributed inference stack, written in Rust with Python bindings. It is an orchestration layer above inference engines: it does not replace SGLang, TensorRT-LLM or vLLM, it coordinates them across many GPUs and nodes. Operators self-host it, typically on Kubernetes. It is not a single-GPU engine and not the old Triton server (NVIDIA's release naming for that is Dynamo-Triton; see [Triton](triton-inference-server.md)).

## Where it sits
- Layer: [L8 Inference server](../layers/l8-inference-server.md) (control plane above engines)
- Orchestrates (same layer): engines [vLLM](vllm.md), [SGLang](sglang.md), [TensorRT-LLM](tensorrt-llm.md)
- Runs on: [CUDA](cuda.md), [NVIDIA Blackwell](nvidia-blackwell.md)
- Deploys to: [Kubernetes](kubernetes.md), [Docker](docker.md)
- Speaks: [OpenAI-compatible API](openai-compatible-api.md)
- Alternatives (same layer): [Ray Serve](ray-serve.md), [KServe](kserve.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Disaggregated serving | Separate prefill and decode GPU pools; multimodal encode/prefill/decode | VERIFIED | https://github.com/ai-dynamo/dynamo (README), 2026-12-08 |
| KV-aware routing | Routes on worker load and KV-cache overlap; Kubernetes Gateway API Inference Extension plugin | VERIFIED | README, 2026-12-08 |
| Engines | SGLang, TensorRT-LLM, vLLM, all with disaggregation, routing, planner, multimodal, tool calling | VERIFIED | README, 2026-12-08 |
| Autoscaling | SLA-based Planner; zero-config DGDR deployment request (beta) | VERIFIED | README, 2026-12-08 |
| KV tiers / fast start | Storage-tier KV offload (S3/Azure), ModelExpress GPU-to-GPU weight streaming via NIXL | VERIFIED | README, 2026-12-08 |
| API | OpenAI-compatible frontend with OpenAPI spec at `/openapi.json` | VERIFIED | README, 2026-12-08 |
| Pinned engine versions (v1.7.1) | SGLang 0.5.23, TensorRT-LLM 1.4.0rc2, vLLM 0.33.0 | VERIFIED | https://github.com/ai-dynamo/dynamo/releases/tag/v1.7.1, 2026-12-08 |
| Benchmarks | "7x higher throughput per GPU" etc. | MARKETING | README, 2026-12-08 |
| Latest release | v1.7.1, 2026-12-04 | VERIFIED | https://api.github.com/repos/ai-dynamo/dynamo/releases/latest, 2026-12-08 |

## Limits and gotchas
- The README says that for one model on one GPU, the engine alone is probably enough.
- Pins older engine versions than the engines' own latest releases (e.g. vLLM 0.33.0 vs 0.35.0).
- Optimised mainly for NVIDIA hardware (Grove topology scheduling targets NVL72); other accelerators: unknown.
- A paid "Dynamo Enterprise" image on NIM vLLM bases exists (release notes).

## Run it locally?
Yes for development: `docker run --gpus all ... nvcr.io/nvidia/ai-dynamo/vllm-runtime:1.7.1` or `pip install "ai-dynamo[vllm]"`, then `python3 -m dynamo.frontend` plus a worker with `--discovery-backend file`. Value shows only on multi-GPU clusters.

## Pricing
Checked 2026-12-08 · pricing page: none (open source; paid route is NVIDIA AI Enterprise, see https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Open-source Dynamo | the serving framework | free; Apache 2.0 ("The rest of this codebase is licensed under the Apache License 2.0"; test data under ./lib/frontend/llm/tests/data/deepseek-v3.2 is MIT) | n/a | VERIFIED | https://raw.githubusercontent.com/ai-dynamo/dynamo/HEAD/LICENSE, 2026-12-08 |
| "Dynamo Enterprise" image (NIM vLLM base) | supported enterprise build | no Dynamo-specific price published; whether it is covered by the AI Enterprise per-GPU subscription ("$4,500 / GPU" 1 year, "$1 / hour / GPU" on cloud marketplaces, see [NVIDIA NIM](nvidia-nim.md)) is not stated on pages read | per GPU if so | UNVERIFIED | https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html, 2026-12-08 |
| GPUs underneath | actual compute | see [L14 Compute](../layers/l14-compute-infrastructure.md) | per GPU-hour | UNVERIFIED (no rate on this page; the GPU/hardware is priced on L14 pages) | n/a  |

**Modifiers:** none found.
**Free tier and credits:** all open-source code free to use.
**Tier gates:** enterprise image/support only with a paid NVIDIA subscription (terms UNVERIFIED).
**Limits that act like prices:** none found; value appears only at multi-GPU scale, so cost scales with GPU count.
**Idle / hidden costs:** real cost is the GPU fleet (idle GPUs bill at your provider's rate).
**Price history (last 12 months):** no change found for the licence (not diffed); pricing not applicable - not checked.

## Sources
- https://raw.githubusercontent.com/ai-dynamo/dynamo/HEAD/LICENSE — accessed 2026-12-08
- https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html — accessed 2026-12-08
- https://github.com/ai-dynamo/dynamo (README) — 2026-12-08
- https://github.com/ai-dynamo/dynamo/releases/tag/v1.7.1 — 2026-12-08
- https://docs.nvidia.com/dynamo/ (linked, not fetched)
