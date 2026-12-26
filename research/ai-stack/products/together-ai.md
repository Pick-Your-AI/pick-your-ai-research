---
title: Together AI (inference API)
layer: L7
also_layers: [L14]
role: model-api
operated_by: provider-managed
license: proprietary
maturity: GA (docs live 2026-12-08; source https://docs.together.ai/)
vendor: together-ai
---
# Together AI (inference API)
Together AI is a hosted inference platform: a serverless per-token API and dedicated GPU endpoints serving mostly third-party open-weight models, run by Together AI. It also rents GPU clusters, so it spans L7 and [L14](../layers/l14-compute-infrastructure.md). It does NOT own the open models it serves (for example GLM, DeepSeek, Kimi, gpt-oss families as named in its docs); it is not a self-hosted tool.

## Where it sits
- Layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md); also L14 (GPU clusters)
- Runs on: NVIDIA HGX B200 / H200 / H100 clusters (per its cluster docs)
- Deploys to: hosted; dedicated containers on managed GPUs
- Speaks: [OpenAI-compatible API](openai-compatible-api.md), Anthropic Messages shape
- Alternatives (same layer): [Fireworks AI](fireworks-ai.md), [HF Inference Providers](hf-inference-providers.md), [GroqCloud](groqcloud.md), [Cerebras Inference](cerebras-inference.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| OpenAI shape | Base URL `https://api.together.ai/v1`: chat, completions, images, audio, Responses API; embeddings on dedicated only; Assistants, OpenAI-shaped batches, files, fine-tuning jobs not supported | VERIFIED | https://docs.together.ai/docs/inference/openai-compatibility.md (2026-12-08) |
| Anthropic shape | `POST /v1/messages` with streaming and `count_tokens`; Claude model names 404; server tools and structured outputs return 400; no `messages.batches` | VERIFIED | https://docs.together.ai/docs/inference/messages-api.md (2026-12-08) |
| Whose models | Third-party open-weight models, e.g. `zai-org/GLM-5.3`, `deepseek-ai/DeepSeek-V4.1-Flash-1017`, `moonshotai/Kimi-K3.1-Pro`, `openai/gpt-oss-120b` | VERIFIED | https://docs.together.ai/docs/inference/messages-api.md (2026-12-08) |
| Serverless vs dedicated | Serverless billed per token; dedicated billed per GPU-minute, autoscaling, upload fine-tuned models/LoRA adapters, bring your own container | VERIFIED | https://docs.together.ai/docs/dedicated-endpoints/overview.md (2026-12-08) |
| Caching | Automatic prefix caching on Messages API (`cache_control` ignored); discount rate not read | VERIFIED | https://docs.together.ai/docs/inference/messages-api.md (2026-12-08) |
| Batch | Native batch API exists (linked page); details and discount unread | UNVERIFIED | https://docs.together.ai/ (2026-12-08) |
| Fine-tuning | Home page cites SFT, DPO and reinforcement learning post-training; details unread | SECONDARY | https://docs.together.ai/ (2026-12-08) |
| GPU clusters (L14) | Kubernetes or Slurm clusters; B200/H200/H100; reserved (3 to 180 days), on-demand, scheduled | VERIFIED | https://docs.together.ai/docs/gpu-clusters-overview.md (2026-12-08) |
| Self-hostable | No self-host option found in pages read | UNVERIFIED | https://docs.together.ai/ (2026-12-08) |

## Limits and gotchas
- Not a drop-in for Claude models via its Messages shape.
- US-only endpoint `us-api.together.ai` costs 1.25x standard.
- Model catalogue changes often; check the live list. Batch and fine-tuning pages not read.

## Run it locally?
No. It is hosted; the open models it serves can be run locally with [vLLM](vllm.md) or [SGLang](sglang.md) if you have the hardware.

## Pricing
Checked 2026-12-08 · pricing page: https://www.together.ai/pricing (page header: "Last Published: Mon Dec 07 2026"). Page text was extracted from HTML; column labels on the page are "Input", "(cached)", "output" in order shown.

| meter (what is counted) | function it measures | rate (per 1M tokens unless stated) | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| tokens - Kimi K3 | prompt / cached prompt / generated | `$3.00` input / `$0.30` cached / `$15.00` output | per token | VERIFIED | https://www.together.ai/pricing (accessed 2026-12-08) |
| tokens - Kimi K3.1 Pro | same | `$2.00 / $0.20 / $10.00` | per token | VERIFIED | same |
| tokens - Qwen3.7-Max | same | `$2.50 / $0.50 / $7.50` | per token | VERIFIED | same |
| tokens - Qwen4 Max | same | `$1.50 / $0.075 / $4.50` | per token | VERIFIED | same |
| tokens - GLM-5.3 | same | `$1.40 / $0.26 / $4.40` | per token | VERIFIED | same |
| tokens - Muse Spark Open 816B A42B | same | `$1.25 / $0.15 / $4.25` | per token | VERIFIED | same |
| tokens - DeepSeek V4.1 Flash | same | `$0.30 / $0.006 / $1.20` | per token | VERIFIED | same |
| tokens - gpt-oss-120B | prompt / generated (no cached price shown) | `$0.15` input / `$0.60` output | per token | VERIFIED | same |
| tokens - Qwen3.5 9B (small) | prompt / generated | `$0.17` input / `$0.25` output | per token | VERIFIED | same |
| tokens - Tev1 4B Experimental (smallest listed) | prompt / generated | `$0.042` input (output cell shown as "$0.00") | per token | VERIFIED (as read; odd cell) | same |
| tokens - Ternary Bonsai 27B | prompt / generated | "Free" / "Free" | per token | VERIFIED | same |
| Llama 4 Maverick / Scout serverless | prompt / generated | not in the serverless table read (listed only in the fine-tuning menu) | n/a | UNVERIFIED | same |
| image generation, e.g. FLUX.2 [pro], GPT Image 2 | per image or per megapixel | FLUX.2 [pro] `$0.03` per image; GPT Image 2 `$0.053` per image; FLUX.2 [max] `$0.070` per MP at 50 default steps | per image / MP; "Additional costs apply only when exceeding default steps" | VERIFIED | same |
| video generation | per video | e.g. Google Veo 3.1 `$0.08` per video; Veo 3.1 Lite `$0.05` ("Displayed prices refer to the lowest resolution/duration settings") | per video | VERIFIED | same |
| TTS characters | text-to-speech input | Kokoro-82M `$4.00`, Qwen3 TTS 12Hz 1.7B `$20.00`, Cartesia Sonic-3 `$65.00` per 1M characters | per character | VERIFIED | same |
| audio minutes (STT) | transcribed audio | Whisper Large v3 `$0.0015` per audio minute; Whisper Large v3 (Streaming) `$0.0035` | per minute | VERIFIED | same |
| GPU-hour, Dedicated Model Inference, on-demand | single-tenant GPU time | HGX H100 `$5.49`, HGX H200 `$5.99`, HGX B200 `$9.29`, HGX B300 `$11.49`, GB300 NVL72 `$15.79` per GPU per hour; GB200 NVL72 "Contact us"; Reserved "Contact sales" | per GPU-hour | VERIFIED | same |
| GPU-hour, GPU Clusters | self-managed cluster time | Preemptible pay-as-you-go H100 `$2.00`, H200 `$3.00`, B200 `$4.65`, B300 `$5.75`; On-demand H100 `$3.99`, H200 `$5.99`, B200 `$9.29`, B300 `$11.49`; Reserved H100 `$3.69` (3-30 days) / `$3.45` (31-90 days), H200 `$4.99` / `$4.15`, B200 `$8.69` / `$7.99`, B300 `$10.59` / `$9.89`; 91+ days "Request Capacity" | per GPU-hour | VERIFIED | same |
| fine-tuning tokens (LoRA) | training dataset tokens x epochs + eval tokens | Supervised / DPO per 1M tokens (minimum charge): Llama 3.1 8B `$0.34 / $0.84` (`$4.00`); Llama 3.3 70B `$2.03 / $5.08` (`$4.00`); Llama 4 Scout `$2.10 / $5.25` (`$6.00`); Llama 4 Maverick `$5.60 / $14.00` (`$16.00`); Qwen3.8 27B `$1.05 / $2.62` (`$4.00`); Qwen3.5 397B A17B `$5.60 / $14.00` (`$22.00`); gpt-oss-120B `$2.50 / $6.25` (`$6.00`); DeepSeek-V3.1 `$7.00 / $17.50` (`$20.00`) | per 1M tokens, per-job minimum charge | VERIFIED | same |
| fine-tuning tokens (full fine-tuning tab) | same | e.g. Llama 3.3 70B `$2.24 / $5.60` (`$4.00`); Llama 3.1 8B `$0.38 / $0.94` | per 1M tokens | VERIFIED | same |
| Post-Training GPU-hour | managed RL/SFT loop | NVIDIA HGX B200 "PROMO ... valid until 12/14/2026": `$11.00` -> `$9.00` per GPU per hour ("billed per minute for each active model resource") | per minute | VERIFIED | same |
| Code Interpreter | sandbox session | `$0.03` per session (60 minutes) | per 60-min session | VERIFIED | same |
| Sandbox compute | VM CPU/RAM | `$0.0446` per vCPU-hour; `$0.0149` per GiB RAM-hour | per hour | VERIFIED | same |
| Managed storage | shared filesystem | `$0.16` per GiB/month | per GiB-month | VERIFIED | same |
| Provisioned Throughput (PTU) | reserved token capacity per minute | rate by model/token type; the page's calculator is JS-only (example "Est. monthly cost $21 600"); "~43,800 min/mo" assumed | commitment terms not read | UNVERIFIED (per-PTU rate not shown in static HTML) | same |

**Modifiers:** Cached-input price is shown per model (e.g. DeepSeek V4.1 Flash `$0.006` vs `$0.30` input). Batch: the page has a "Batch API price" heading and a second table with the same listed rates, so a batch discount cannot be read from the page (UNVERIFIED; docs not read). Long-context surcharge, regional uplift: none found on the page. Fine-tuning: "Price is based on the sum of tokens processed in the fine-tuning training dataset (training dataset size x number of epochs) plus any tokens in the optional evaluation dataset"; "Each job is subject to the minimum charge shown for its model."

**Free tier and credits:** none stated on the pricing page (UNVERIFIED); "Ternary Bonsai 27B" is listed as Free.

**Tier gates:** Reserved GPU and GB200 NVL72: "Contact sales"/"Contact us". Provisioned Throughput = "Reserve dedicated capacity in throughput units (PTUs)" with SLAs. Rate-limit tiers, SSO, ZDR: not on the pricing page (UNVERIFIED).

**Limits that act like prices:** per-job fine-tuning minimum charges (`$4.00` to `$60.00`); GPU Clusters "Capacity is checked live" (availability limited); rate limits per tier not on this page (UNVERIFIED).

**Idle / hidden costs:** Dedicated endpoints bill per GPU-hour while deployed ("Single-tenant GPU instances"), so idle replicas bill (autoscaling is advertised; scale-to-zero not stated, UNVERIFIED). Managed Storage `$0.16` per GiB/month. Sandbox per vCPU/GiB-hour. Image/video prices exclude higher resolution/duration/extra steps.

**Price history (last 12 months):** VERIFIED-ARCHIVE (https://www.together.ai/pricing, serverless input / output per 1M tokens): 2025-12-05 | Llama 3.3 70B Turbo $0.88 / $0.88; Llama 4 Maverick $0.27 / $0.85; DeepSeek-V3.1 $0.60 / $1.70; gpt-oss-120B $0.15 / $0.60 | http://web.archive.org/web/20251205231819/https://www.together.ai/pricing ; 2026-03-09 | same rates (Llama 3.3 70B $0.88 / $0.88, DeepSeek-V3.1 $0.60 / $1.70, gpt-oss-120B $0.15 / $0.60); Kimi K2.5 $0.50 / $2.80, GLM-5 $1.00 / $3.20 listed; dedicated endpoints "1x H100 80GB $3.99, 1x H200 141GB $5.49, 1x B200 180GB $9.95" per hour; GPU Clusters on-demand HGX H100 $3.49 | http://web.archive.org/web/20260309021035/https://www.together.ai/pricing ; 2026-06-14 | Llama 3.3 70B $0.88 -> $1.04 / $1.04 (change between 2026-03-09 and 2026-06-14); gpt-oss-120B unchanged $0.15 / $0.60 | http://web.archive.org/web/20260614124212/https://www.together.ai/pricing ; 2026-09-10 | Llama 3.3 70B $1.04 / $1.04 (same as June); dedicated HGX H100 "$5.49" with "Promotion valid until 09/30/26" at $3.99, HGX B200 $8.99; GPU clusters on-demand HGX H100 $3.99 (vs $3.49 on 2026-03-09), H200 $5.99, B200 $8.19 | http://web.archive.org/web/20260910011519/https://www.together.ai/pricing . The archived 2026-09-10 tables mix dedicated-endpoint and cluster rows, so a like-for-like comparison with today's GPU rows (dedicated H100 $5.49, B200 $9.29) was not made; the archived promo text says the $3.99 H100 promotion was "valid until 09/30/26". Dec-2025 GPU hourly rates were not readable in the 2025-12-05 capture (nav-only).

## Sources
- https://docs.together.ai/ (2026-12-08)
- http://web.archive.org/web/20251205231819/https://www.together.ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260309021035/https://www.together.ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260614124212/https://www.together.ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260910011519/https://www.together.ai/pricing (Wayback, accessed 2026-12-08)
- https://docs.together.ai/docs/inference/openai-compatibility.md (2026-12-08)
- https://docs.together.ai/docs/inference/messages-api.md (2026-12-08)
- https://docs.together.ai/docs/dedicated-endpoints/overview.md (2026-12-08)
- https://docs.together.ai/docs/gpu-clusters-overview.md (2026-12-08)
- https://www.together.ai/pricing (accessed 2026-12-08)
