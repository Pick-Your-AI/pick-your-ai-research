---
title: NVIDIA NIM
layer: L8
also_layers: [L7]
role: inference-server
operated_by: self-hosted
license: proprietary containers (NVIDIA AI Enterprise terms; free developer access terms UNVERIFIED)
maturity: GA (NIM LLM/VLM docs version 2.1.7)
vendor: NVIDIA
---
# NVIDIA NIM
NVIDIA NIM (NVIDIA Inference Microservices) packages open-source inference engines with curated weights and validated configurations into enterprise containers. NIM for LLMs and VLMs wraps vLLM or SGLang with NVIDIA optimisations; operators run the container on their own NVIDIA GPUs. It is not a new engine, and not the hosted catalogue at build.nvidia.com, which is an L7-style hosted API that serves the same model family (placement of the hosted catalogue is from background knowledge, UNVERIFIED here).

## Where it sits
- Layer: [L8 Inference server](../layers/l8-inference-server.md); the hosted API catalogue is also [L7 Model API gateway](../layers/l7-model-api-gateway.md)
- Wraps (same layer): engines [vLLM](vllm.md) and [SGLang](sglang.md)
- Runs on: [CUDA](cuda.md), [NVIDIA H100](nvidia-h100.md), [NVIDIA Blackwell](nvidia-blackwell.md)
- Deploys to: [Docker](docker.md), [Kubernetes](kubernetes.md)
- Speaks: [OpenAI-compatible API](openai-compatible-api.md)
- Alternatives (same layer): [vLLM](vllm.md) (raw), [TensorRT-LLM](tensorrt-llm.md), [Dynamo](nvidia-dynamo.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Engines | Packages vLLM and SGLang with NVIDIA optimisations; one engine per container image (2.x: "one container, one backend") | VERIFIED | https://docs.nvidia.com/nim/large-language-models/about-nim-llm/overview.md, 2026-12-08 |
| TensorRT-LLM | 1.x containers could use TRT-LLM engines; 2.0 moved away from bundling multiple backends | SECONDARY | search summary of NIM 1.15 docs, 2026-12-08 |
| API | Engine provides native OpenAI-compatible endpoints; management/health APIs via nimlib | VERIFIED | same overview, 2026-12-08 |
| Model packaging | Model-specific NIMs (curated weights, validated quantisation profiles) and model-free NIMs (load from NGC, Hugging Face, S3, GCS, local) | VERIFIED | same overview, 2026-12-08 |
| Weights formats | Depends on engine/profile; specific formats unknown | UNVERIFIED | unknown |
| Enterprise features | CVE patching, LoRA adapters, middleware, TLS proxy, health/observability | VERIFIED | same overview, 2026-12-08 |
| Multi-GPU | Hardware-aware profile selection; details in support matrix, not read | UNVERIFIED | https://docs.nvidia.com/nim/large-language-models/reference/support-matrix |
| Version | Docs "2.1.7 (Latest)" (no release date read) | VERIFIED | same overview, 2026-12-08 |

## Limits and gotchas
- NVIDIA GPUs only in practice; closed container, licence terms (NVIDIA AI Enterprise vs any free developer tier) not read: UNVERIFIED.
- Engine versions lag or follow upstream; Dynamo's enterprise images reference a "NIM vLLM base image" (vLLM 0.33.0 at Dynamo 1.7.1), so NIM may trail vLLM latest.
- Two offerings (NIM vs NIM Certified) differ in publication speed and lifecycle guarantees.

## Run it locally?
Yes, on a local NVIDIA GPU with Docker and an NGC login; terms for non-enterprise use must be checked first (UNVERIFIED).

## Pricing
Checked 2026-12-08 · pricing page: https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| GPU subscription, self-managed (NVIDIA AI Enterprise; required for NIM Certified Production Branch) | right to run licensed NIM/AI Enterprise software per GPU installed | "$4,500 / GPU" for 1 year; "$9,000 / GPU" 2 years; "$13,500 / GPU" 3 years; "$18,000 / GPU" 4 years and 5 years ("five years for the price of four years"); Perpetual + 5 years support "$22,500 / GPU" (list pricing, via NVIDIA Partner Network) | per GPU per term | VERIFIED | https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html, 2026-12-08 |
| GPU-hour, cloud marketplace (AWS, Azure, Google Cloud; Oracle for selected components) | AI Enterprise licence for GPU time in a rented instance | "$1 / hour / GPU + CSP Instance Cost(s)" (Consumption / Pay as you go, Production) | per GPU-hour | VERIFIED | same page, 2026-12-08 |
| Private offer on marketplaces | committed AI Enterprise term | "Custom quote" (1- to 3-year subscription) | n/a | VERIFIED | same page, 2026-12-08 |
| NIM (non-certified) and NIM Certified Feature Branch containers | running the container | "Available at no charge under the applicable license terms" | n/a | VERIFIED | https://docs.nvidia.com/nim/large-language-models/about-nim-llm/nim-offerings.md, 2026-12-08 |
| GPU/instance you run it on | the actual compute | not set by NVIDIA; see [L14 Compute](../layers/l14-compute-infrastructure.md) | per GPU-hour from the GPU provider | UNVERIFIED (no rate on this page; the GPU/hardware is priced on L14 pages) | n/a  |

**Modifiers:** EDU and Inception pricing "$1,125 / GPU" (1 yr), "$2,250 / GPU" (2 yr), "$3,375 / GPU" (3 yr), "$4,500 / GPU" (4 and 5 yr), perpetual "$5,625 / GPU"; only for qualified education/research institutions and NVIDIA Inception or Connect members (Inception: up to 64 one-year subscriptions per 12 months; Connect: up to 16). 5-year term is "Included with NVIDIA H100, H200 NVL and A800 PCIe GPUs." (VERIFIED, pricing page). Support upgrades (Business Critical 24/7, Technical Account Manager) are listed without a price.
**Free tier and credits:** NIM and NIM Certified Feature Branch "available at no charge" (community support via Developer Forums only). Cloud marketplace "Development" tier: "Free to use or BYOL + CSP Instance Cost(s)", support "Developer Forum and Discord". 90-day trial licence for AI Enterprise ("When you're ready to run in production, start with a 90-day trial license"; needs an NVIDIA-Certified server; excludes NVIDIA Run:ai) - https://www.nvidia.com/en-us/data-center/products/ai-enterprise/ (VERIFIED, 2026-12-08). NVIDIA Developer Program terms for hosted build.nvidia.com credits: UNVERIFIED (the FAQ page was a JS shell).
**Tier gates:** NIM Certified Production Branch "requires an active NVIDIA AI Enterprise subscription"; enterprise support, CVE SLAs, STIG/FIPS and Government Ready images only there (nim-offerings.md, VERIFIED). Marketplace pay-as-you-go support is "Limited to 3 calls".
**Limits that act like prices:** per-GPU licensing means cost scales with GPU count, not tokens; no token meter. Hosted catalogue rate limits: UNVERIFIED.
**Idle / hidden costs:** marketplace $1/GPU-hour accrues whenever the licensed instance runs, idle or not (CALCULATED from the hourly rate: 24 h x 30 d x $1 = $720 per GPU-month on top of the instance). Break-even vs $4,500/yr: 4,500 / 8,760 h = about $0.51 per GPU-hour if self-managed 24/7 (CALCULATED).
**Price history (last 12 months):** pricing page Wayback CDX shows 11 distinct digests between 2025-12-05 and 2026-12-07 (e.g. 20260320, 20261015, 20261120), but the digest of 20261207 equals that of 20260114, so content likely unchanged at the table level; snapshot contents not diffed - "not checked" for rates. https://web.archive.org/web/20251205145933/https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html

## Sources
- https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html — accessed 2026-12-08
- https://docs.nvidia.com/nim/large-language-models/about-nim-llm/nim-offerings.md — accessed 2026-12-08
- https://www.nvidia.com/en-us/data-center/products/ai-enterprise/ — accessed 2026-12-08
- https://docs.nvidia.com/nim/large-language-models/about-nim-llm/overview.md — 2026-12-08
- https://docs.nvidia.com/nim/ (index; search listing only) — 2026-12-08
- https://github.com/ai-dynamo/dynamo/releases/tag/v1.7.1 (NIM vLLM base mention) — 2026-12-08
