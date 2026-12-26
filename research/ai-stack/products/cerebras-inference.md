---
title: Cerebras Inference
layer: L7
also_layers: []
role: model-api
operated_by: provider-managed
license: proprietary
maturity: GA for shared inference; batch in Private Preview (docs 2026-12-08; source https://inference-docs.cerebras.ai/)
vendor: Cerebras
---
# Cerebras Inference
Cerebras Inference is Cerebras's hosted inference API serving open-weight models, with a shared pay-per-use tier and a dedicated tier for enterprises. Run by Cerebras. It runs on Cerebras wafer-scale (WSE) hardware (plain text; the pages read did not state this, so it is background knowledge). It does NOT own the models it serves and is not a gateway.

## Where it sits
- Layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md)
- Runs on: Cerebras WSE ([L16](../layers/l16-silicon-hardware.md))
- Deploys to: hosted; dedicated capacity via sales
- Speaks: [OpenAI-compatible API](openai-compatible-api.md)
- Alternatives (same layer): [GroqCloud](groqcloud.md), [Together AI](together-ai.md), [Fireworks AI](fireworks-ai.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| OpenAI shape | Base URL `https://api.cerebras.ai/v1`; only `n: 1`; no `tool_stream`; extras `reasoning_format`, `clear_thinking` | VERIFIED | https://inference-docs.cerebras.ai/resources/openai.md (2026-12-08) |
| Anthropic shape | Not mentioned in pages read | UNVERIFIED | https://inference-docs.cerebras.ai/ (2026-12-08) |
| Whose models | Shared: `gpt-oss-120b`, `qwen-3.8-27b`; Dedicated lists more (Llama 3.3 70B, DeepSeek V3.2, GLM 5.1, Kimi K3) | VERIFIED | https://inference-docs.cerebras.ai/models/overview (2026-12-08) |
| Speed claim | ~3000 tokens/s gpt-oss-120b, ~1850 tokens/s qwen-3.8-27b | MARKETING | https://inference-docs.cerebras.ai/models/overview (2026-12-08) |
| Batch | Private Preview; 24h completion guarantee; 50,000 requests / 200 MB per file; 10 concurrent; results kept 7 days; discount unknown | VERIFIED | https://inference-docs.cerebras.ai/capabilities/batch.md (2026-12-08) |
| Dedicated | Reserved capacity, fine-tuning, custom weights, Management API; enterprise, contact sales | VERIFIED | https://inference-docs.cerebras.ai/dedicated/overview.md (2026-12-08) |
| Caching / routing / observability | Not found | UNVERIFIED | n/a |
| Self-hostable | On-prem not mentioned | UNVERIFIED | https://inference-docs.cerebras.ai/dedicated/overview.md (2026-12-08) |

## Limits and gotchas
- Small shared catalogue; model list changes.
- Pricing page redirects to cerebras.ai/pricing and was not read.
- Batch is Private Preview, not generally available.

## Run it locally?
No. Open models served here can be run with [vLLM](vllm.md) on your own GPUs.

## Pricing
Checked 2026-12-08 · pricing page: https://www.cerebras.ai/pricing

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| input tokens - GPT OSS 120B (Developer tier) | prompt tokens | `$0.35/M tokens` (page cell: "$$0.35/M tokens") | per token | VERIFIED | https://www.cerebras.ai/pricing (accessed 2026-12-08) |
| output tokens - GPT OSS 120B | generated tokens | `$0.75/M tokens` | per token | VERIFIED | same |
| input tokens - Qwen 3.8 27B | prompt tokens | `$0.99/M tokens` | per token | VERIFIED | same |
| output tokens - Qwen 3.8 27B | generated tokens | `$1.49/M tokens` | per token | VERIFIED | same |
| Dedicated Inference endpoint | reserved capacity | "Contact us for a quote" / "Dedicated Endpoint pricing varies by organization" | n/a | VERIFIED | same; https://inference-docs.cerebras.ai/support/rate-limits.md |
| fine-tuning and training services | model customisation | contact sales (listed under the Enterprise column, no rate shown) | n/a | VERIFIED | https://www.cerebras.ai/pricing |

The Developer-tier table lists only these two models (GPT OSS 120B at "~3000 tokens/s", Qwen 3.8 27B at "~1,850 tokens/s"); the page cites "Full list of supported models" elsewhere. "Cheapest current text model" on the pricing page is therefore Qwen 3.8 27B by listing but GPT OSS 120B is cheaper per token.

**Modifiers:**
- Prompt cache: "There is no additional fee for using prompt caching. Input tokens, whether served from the cache or processed fresh, are billed at the standard input token rate for the respective model." So no cache discount and no write fee; TTL "guaranteed 5 minutes, up to 1 hour". VERIFIED https://inference-docs.cerebras.ai/capabilities/prompt-caching.md (2026-12-08). Caching only helps rate limits (cached tokens do not count to uncached TPM).
- Batch: "This feature is in Private Preview. For access or more information, contact us"; "Batch requests are guaranteed to complete in 24 hours"; "You're only charged for requests that completed"; results kept 7 days. No batch discount rate is stated on the batch page or pricing page (none found). VERIFIED https://inference-docs.cerebras.ai/capabilities/batch.md (2026-12-08).
- Long-context surcharge, regional uplift, priority: none found; "Best priority, higher rate limits, and enhanced latency options" is listed under the Production/Enterprise tier with no rate (contact sales).

**Free tier and credits:** "Self-serve pay-as-you-go with free $5 credit to start". "Add a valid payment method to receive a one-time $5 promotional credit. The credit expires 30 days after activation. You will not be charged or automatically enrolled in paid usage. API and Playground access will pause when the credit expires or is exhausted unless you separately purchase PayGo credits." Free Trial limits: gpt-oss-120b `5 RPM, 30K uncached TPM, 90K total TPM, 1M TPH, 1M TPD`; qwen-3.8-27b `300 RPM, 150K uncached TPM`. FAQ: no permanently free tier. VERIFIED https://www.cerebras.ai/pricing and https://inference-docs.cerebras.ai/support/rate-limits.md (2026-12-08).

**Tier gates:** Exploration/free trial -> Developer (Pay as You Go, first credit purchase "moves you to the Developer tier with no hourly or daily token caps") -> Production/Enterprise ("Contact us for a quote": dedicated account team, best priority, higher limits, fine-tuning). SSO/ZDR/private networking by tier: not stated on the pages read (caching page says caching is "fully ZDR-compliant"; plan eligibility for ZDR UNVERIFIED).

**Limits that act like prices:** Dual-bucket limits per organisation. Developer: gpt-oss-120b `500K uncached TPM, 1.5M total TPM, 1K RPM`; qwen-3.8-27b `150K uncached TPM, 750K total TPM (temporarily raised from 450K), 300 RPM`. Request is rejected with 429 if estimated tokens (input + `max_completion_tokens`) exceed quota before processing, so oversized `max_completion_tokens` throttles you. Hard cap, no overage; "You can use as many tokens as needed within your budget" on Developer.

**Idle / hidden costs:** Pay-as-you-go credits (prepaid purchase; minimum purchase and credit expiry not stated on pages read, UNVERIFIED). No per-request, storage or egress fees found. Dedicated endpoints: reserved capacity, contact sales (idle billing presumably applies, UNVERIFIED).

**Price history (last 12 months):** VERIFIED-ARCHIVE (https://www.cerebras.ai/pricing, per 1M tokens, input / output): 2025-12-08 | GPT OSS 120B $0.35 / $0.75; Llama 3.1 8B $0.10 / $0.10; Qwen 3 32B $0.40 / $0.80; tiers "Free", "Developer" ("Self-serve payment starting at just $10", "10x higher rate limits than free tier") | http://web.archive.org/web/20251208055612/https://www.cerebras.ai/pricing ; 2026-03-06 | GPT OSS 120B $0.35 / $0.75 (unchanged); Llama 3.1 8B $0.10 / $0.10; Qwen 3 235B Instruct $0.60 / $1.20; ZAI GLM 4.7 $2.25 / $2.75; same Developer wording | http://web.archive.org/web/20260306161952/https://www.cerebras.ai/pricing . Today's GPT OSS 120B rates ($0.35 input / $0.75 output) equal the archived ones: no change found between 2025-12-08 and 2026-03-06 or since. The 2026-06-04 and 2026-09-10 captures are tiny shells (1.4 KB / 218 bytes) with no prices (not determinable). Qwen 3.8 27B (today's second model) was not listed on the pages read.

## Sources
- https://inference-docs.cerebras.ai/ (2026-12-08)
- http://web.archive.org/web/20251208055612/https://www.cerebras.ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260306161952/https://www.cerebras.ai/pricing (Wayback, accessed 2026-12-08)
- https://inference-docs.cerebras.ai/resources/openai.md (2026-12-08)
- https://inference-docs.cerebras.ai/models/overview (2026-12-08)
- https://inference-docs.cerebras.ai/capabilities/batch.md (2026-12-08)
- https://inference-docs.cerebras.ai/dedicated/overview.md (2026-12-08)
- https://www.cerebras.ai/pricing (accessed 2026-12-08)
- https://inference-docs.cerebras.ai/support/rate-limits.md (accessed 2026-12-08)
- https://inference-docs.cerebras.ai/capabilities/prompt-caching.md (accessed 2026-12-08)
