---
title: Fireworks AI
layer: L7
also_layers: []
role: model-api
operated_by: provider-managed
license: proprietary
maturity: GA (docs live 2026-12-08; source https://docs.fireworks.ai/)
vendor: fireworks-ai
---
# Fireworks AI
Fireworks AI is a hosted inference platform serving 100+ mostly open-weight models through a serverless pay-per-token API and dedicated on-demand GPU deployments, plus fine-tuning. Run by Fireworks AI. It does NOT own the open models it serves, and it is not a gateway over other providers.

## Where it sits
- Layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md)
- Runs on: Fireworks-managed GPUs (its own engine; "FireAttention" claim unverified)
- Deploys to: hosted
- Speaks: [OpenAI-compatible API](openai-compatible-api.md); an Anthropic-compatibility page is linked
- Alternatives (same layer): [Together AI](together-ai.md), [GroqCloud](groqcloud.md), [Cerebras Inference](cerebras-inference.md), [HF Inference Providers](hf-inference-providers.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| OpenAI shape | `base_url=https://api.fireworks.ai/inference/v1`; `max_tokens` auto-adjusted; `context_length_exceeded_behavior` truncate/error | VERIFIED | https://docs.fireworks.ai/tools-sdks/openai-compatibility.md (2026-12-08) |
| Anthropic shape | Docs link an Anthropic compatibility page; not read | UNVERIFIED | https://docs.fireworks.ai/tools-sdks/openai-compatibility.md (2026-12-08) |
| Whose models | "100+ text, vision, audio, image, and embedding models", e.g. `accounts/fireworks/models/llama-v3p1-8b-instruct`, gpt-oss-120b | VERIFIED | https://docs.fireworks.ai/ (2026-12-08) |
| Serverless vs on-demand | Serverless pay per token; on-demand dedicated GPUs, no rate limits, autoscaling, scale to zero, created with `firectl deployment create` | VERIFIED | https://docs.fireworks.ai/getting-started/ondemand-quickstart.md (2026-12-08) |
| Batch | Page says 50% off serverless prices, but new batch jobs are no longer accepted and uploads return an error (as read) | VERIFIED | https://docs.fireworks.ai/guides/batch-inference.md (2026-12-08) |
| Caching | Prompt caching guide exists (unread); batch page mentions extra 50% saving on cached tokens | SECONDARY | https://docs.fireworks.ai/guides/batch-inference.md (2026-12-08) |
| Fine-tuning | Supervised or reinforcement learning up to "1T+ parameters", then deploy | MARKETING | https://docs.fireworks.ai/ (2026-12-08) |
| Routing / observability | Not found in pages read | UNVERIFIED | n/a |
| Self-hostable | Not described | UNVERIFIED | https://docs.fireworks.ai/ (2026-12-08) |

## Limits and gotchas
- Batch inference appeared paused at the time of reading; check the migration/large-workloads guides.
- Own-engine (FireAttention) claims not found in docs read.
- Serverless rate limits not read.

## Run it locally?
No, hosted. The open models can be run yourself on [vLLM](vllm.md) or [SGLang](sglang.md).

## Pricing
Checked 2026-12-08 · pricing page: https://fireworks.ai/pricing

Serverless (pay per token, "Every serverless request bills on input, cached input and output tokens"), Standard mode, USD per 1M tokens:

| meter (what is counted) | function it measures | rate (input / cached input / output, per 1M tokens) | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| tokens - Kimi K3 and Ember-1 (largest listed) | prompt / cache-hit prompt / generated | `$3.00 / $0.30 / $15.00` | per token | VERIFIED | https://fireworks.ai/pricing (accessed 2026-12-08) |
| tokens - Kimi K3.1 Pro | same | `$2.00 / $0.20 / $10.00` | per token | VERIFIED | same |
| tokens - Qwen 3.8 Max | same | `$2.00 / $0.25 / $6.00` | per token | VERIFIED | same |
| tokens - GLM 5.3 | same | `$1.40 / $0.26 / $4.40` | per token | VERIFIED | same |
| tokens - Muse Spark Open | same | `$1.25 / $0.15 / $4.25` | per token | VERIFIED | same |
| tokens - NVIDIA Nemotron 3 Ultra (Preview) | same | `$0.60 / $0.12 / $2.40` | per token | VERIFIED | same |
| tokens - DeepSeek V4.1 Flash (and "1017" variant) | same | `$0.30 / $0.006 / $1.20` | per token | VERIFIED | same |
| tokens - MiniMax M3 | same | `$0.30 / $0.06 / $1.20` | per token | VERIFIED | same |
| tokens - GLM 5.3 Flash | same | `$0.15 / $0.03 / $0.50` | per token | VERIFIED | same |
| tokens - OpenAI GPT OSS 120B | same | `$0.15 / $0.015 / $0.60` | per token | VERIFIED | same |
| tokens - NVIDIA Nemotron 3.5 Lightning 30B A3B (cheapest listed) | same | `$0.05 / $0.01 / $0.20` | per token | VERIFIED | same |
| embedding input tokens | text embedding | up to 150M params `$0.008`; 150M to 350M params `$0.016`; Qwen3 8B `$0.10` per 1M input tokens | per token | VERIFIED | same |
| GPU-second, On Demand dedicated deployment | reserved GPU time serving any model | H100 80 GB `$8.00` per hour (`$0.134` per minute); H200 141 GB `$8.00`/hr; B200 180 GB `$13.00`/hr (`$0.217`/min); B300 288 GB `$15.00`/hr (`$0.250`/min); GB300 288 GB `$20.00`/hr (`$0.334`/min) | billed "per GPU-second"; "No charge for On Demand start-up time" | VERIFIED | same |
| training tokens - Serverless Training API (e.g. GLM 5.3 Flash, 195K ctx) | tokens prefilled, sampled, trained | Prefill `$2.96`, Cached prefill `$0.593`, Sample `$7.41`, Train `$8.89` per 1M tokens; DeepSeek V4.1 Flash 1017: Prefill `$0.60`, Cached prefill `$0.12`; Qwen 3.8 27B: `$1.86 / $0.372 / $5.595 / $4.103`; Kimi K3: `$10.87 / $2.17 / $27.11 / $32.55` | "Repeated prefixes bill 80% off" | VERIFIED | same |
| GPU-hour - Dedicated Training API | full-scale training | "From $8.00 / GPU-hour", "Billed at On Demand GPU rates" | per GPU-hour | VERIFIED | same |
| Reserved Throughput | reserved dollars per minute | "Reserve dollars per minute · Serverless rates, reserved by the minute"; commitment yes; price "Talk to us" | n/a | VERIFIED | same |
| Fireworks Sovereign (private preview) | inference in your cloud | "By contract" / "Talk to us" | n/a | VERIFIED | same |
| Nexus plans (agent product, not API) | seat | Pro `$8 / month`; Team `$10 per seat / month` (up to 200 seats); Enterprise "Let's talk" | per month | VERIFIED | same |

**Modifiers:**
- Priority mode (Standard rate x1.25 on every column): Kimi K3 `$3.75 / $0.375 / $18.75`; GLM 5.3 `$1.75 / $0.325 / $5.50`; DeepSeek V4.1 Flash `$0.375 / $0.0075 / $1.50`; GPT OSS 120B `$0.18 / $0.018 / $0.72` (listed values; the x1.25 is CALCULATED from them).
- Spot: "Spare capacity at 50% off Standard. Under heavy load your requests can return 429s"; e.g. GLM 5.3 Spot `$0.13 cached / $0.70 uncached input / $2.20 output`; Kimi K3 Spot `$0.15 / $1.50 / $7.50`; DeepSeek V4.1 Flash Spot `$0.003 / $0.15 / $0.60`. Available only on GLM 5.3, Kimi K3, DeepSeek V4.1 Flash and its 1017 variant.
- Flex: "50% off Standard at slower speeds, and your requests aren't preempted"; DeepSeek V4.1 Flash 1017 Flex `$0.003 / $0.15 / $0.60`; GLM 5.3 Flash Flex `$0.015 / $0.075 / $0.25`; GLM 5.3 Flex `$0.13 / $0.70 / $2.20`.
- Fast and Ultra-fast modes: listed ("Fast: 100+ tokens per second"; "Ultra-fast: 3-6x the output token speed of Standard", GA on DeepSeek V4.1 Flash 1017, preview on Kimi K3.1 Pro) but no rate shown on the page read (UNVERIFIED).
- Prompt caching: "Caching is automatic, with no setup and no write fee. Cached input bills at 50% off by default, with deeper discounts on select models." (see cached column above, e.g. DeepSeek V4.1 Flash 98% off).
- US-only Serverless: "available on select models at a premium (varies by model)", rate not on this page. Region-restricted On Demand deployments "priced at 1.5x".
- Batch discount: not stated on the pricing page; the existing page cites https://docs.fireworks.ai/guides/batch-inference.md, rate not read (UNVERIFIED).
- Fine-tuned model serving: "Does serving a trained model cost extra? No. You pay for the deployment by the GPU-second, plus the cost of the training job."

**Free tier and credits:** "FREE THROUGH JANUARY 7: Train Inkling 2 Small and GLM-5.3-Flash for free ... No credit card required" (training promotion, expires 2027-01-07 by the page's wording). Free inference credits: not stated on the page (UNVERIFIED). Serverless "Usage draws down prepaid credits."

**Tier gates:** Reserved Throughput (SLA, "99.9% uptime terms") and Sovereign require contracts. Enterprise Nexus plan: "SSO, SCIM and audit logs". Security for all: "Zero data retention by default. SOC 2 Type II, ISO 27001, 27701 and 42001, and HIPAA with a BAA." Volume: "Discounts are available for bulk and prepaid purchases. Contracted customers can move to post-paid invoicing." Available through Microsoft Foundry and counts toward the Azure Consumption Commitment.

**Limits that act like prices:** "adaptive rate limits" on Serverless (numbers not on the page); Reserved Throughput "Adds to your adaptive rate limits"; overage above reservation "can bill at standard Serverless rates, never a penalty rate. Overage isn't covered by the SLA". Monthly spend limit settable; "Auto Reload ... never raises your limit". Spot returns 429s under load.

**Idle / hidden costs:** "Idle deployments scale to zero after one hour by default" (so an idle dedicated GPU bills up to an hour); reserve GPUs "typically for one year" for lower hourly rates (rate not given). Dedicated Training API bills GPU-hours. Serverless Training: "Nothing to provision, no idle cost."

**Price history (last 12 months):** VERIFIED-ARCHIVE (https://fireworks.ai/pricing). On-demand dedicated GPU, $ / hour: 2025-12-09 | A100 80 GB $2.90, H100 $4.00, H200 $6.00, B200 $9.00 (billed per second) | http://web.archive.org/web/20251209092433/https://fireworks.ai/pricing ; 2026-03-10 | same four rates | http://web.archive.org/web/20260310014836/https://fireworks.ai/pricing ; 2026-06-03 | A100 no longer listed; H100 $4.00 -> $7.00, H200 $6.00 -> $7.00, B200 $9.00 -> $10.00, B300 $12.00 listed | http://web.archive.org/web/20260603092052/https://fireworks.ai/pricing (change happened between 2026-03-10 and 2026-06-03); 2026-09-11 | page shows "upto Aug 31" and "from Sep 1" columns: H100 $7.00 -> $8.00, H200 $7.00 -> $8.00, B200 $10.00 -> $13.00, B300 $12.00 -> $15.00, GB300 $18.00 -> $20.00 (these are today's rates) | http://web.archive.org/web/20260911180921/https://fireworks.ai/pricing . Serverless token rates: 2025-12-09 DeepSeek V3 family $0.56 input / $1.68 output, GLM-4.5/4.6 $0.55 / $2.19, Llama 4 Maverick $0.22 / $0.88, Llama 4 Scout $0.15 / $0.60; 2026-03-10 DeepSeek V3 family unchanged, GLM-4.7 $0.60 / $2.20, GLM-5 $1.00 input / $0.20 cached / $3.20 output; later snapshots list newer models (GLM-5.1, Kimi K2.6) and the same-model comparison was not read. Fine-tuning (SFT, per 1M training tokens): models up to 16B $0.50, 16.1B-80B $3.00 on 2025-12-09 and 2026-09-11 (no change found); the 2026-06 page adds LoRA vs Full-Param columns (e.g. >300B: $10.00 LoRA SFT, $20.00 full-param SFT).

## Sources
- https://docs.fireworks.ai/ (2026-12-08)
- http://web.archive.org/web/20251209092433/https://fireworks.ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260310014836/https://fireworks.ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260603092052/https://fireworks.ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260911180921/https://fireworks.ai/pricing (Wayback, accessed 2026-12-08)
- https://docs.fireworks.ai/tools-sdks/openai-compatibility.md (2026-12-08)
- https://docs.fireworks.ai/getting-started/ondemand-quickstart.md (2026-12-08)
- https://docs.fireworks.ai/guides/batch-inference.md (2026-12-08)
- https://fireworks.ai/pricing (accessed 2026-12-08)
