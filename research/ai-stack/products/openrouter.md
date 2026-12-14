---
title: OpenRouter
layer: L7
also_layers: []
role: model-api
operated_by: provider-managed
license: proprietary
maturity: GA (hosted service live as of 2026-12-08; source https://openrouter.ai/docs/quickstart)
vendor: openrouter
---
# OpenRouter
OpenRouter is a hosted router and marketplace: one API key and one endpoint that forward requests to many upstream model providers. It is run by OpenRouter, Inc. as a managed service. It is NOT an inference engine and does not own the models; the upstream providers (labs and open-model hosts) run them. It is also not self-hostable, unlike [LiteLLM](litellm.md).

## Where it sits
- Layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md)
- Routes to (same layer, upstream providers that run the models): for example [Claude API](anthropic-api.md), [Together AI](together-ai.md)
- Used by: [HF Inference Providers](hf-inference-providers.md), whose docs say its routing "is powered by OpenRouter"
- Deploys to: hosted only
- Speaks: [OpenAI-compatible API](openai-compatible-api.md), Anthropic Messages shape
- Alternatives (same layer): [LiteLLM](litellm.md), [Portkey](portkey.md), [Cloudflare AI Gateway](cloudflare-ai-gateway.md), [HF Inference Providers](hf-inference-providers.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| API shapes | Primary `/api/v1/responses`; `/chat/completions` and `/completions` also listed; OpenAI SDK works as a drop-in via base URL; Anthropic clients work with base URL `https://openrouter.ai/api` (`/v1/messages`); also embeddings, images, speech, transcription, video endpoints | VERIFIED | https://openrouter.ai/docs/quickstart (2026-12-08) |
| Whose models | Third-party only: "hundreds of AI models"; no provider count stated | VERIFIED | https://openrouter.ai/docs/quickstart (2026-12-08) |
| Routing | Default routing weighs price, throughput, latency, rate limits, reliability, tool-call quality; `provider` object (`order`, `only`, `ignore`, `sort`, `allow_fallbacks`, `zdr`, `data_collection`, `max_price`...); `:nitro` and `:floor` shortcuts | VERIFIED | https://openrouter.ai/docs/features/provider-routing (2026-12-08) |
| Fallback | Automatic fall-through to the next provider on error; `models` array for model-level fallback | VERIFIED | https://openrouter.ai/docs/faq (2026-12-08) |
| Caching | Provider prompt caching passed through; sticky routing for 60 minutes of inactivity, keyed by `session_id`; Anthropic/Gemini/Alibaba need `cache_control` | VERIFIED | https://openrouter.ai/docs/guides/best-practices/prompt-caching.md (2026-12-08) |
| Batch | `POST /api/v1/batches`, one model per batch, `completion_window` 24h only, webhooks | VERIFIED | https://openrouter.ai/docs/batch-quickstart.md (2026-12-08) |
| Pricing / BYOK | No inference markup; credit purchase fee 5.5% by card ($0.80 min), 5% crypto; BYOK fee 5% with first $25,000/month fee-free on pay-as-you-go | VERIFIED | https://openrouter.ai/docs/faq (2026-12-08) |
| Observability | Activity page and credits API; other export options not read | UNVERIFIED | https://openrouter.ai/docs/faq (2026-12-08) |
| Self-hostable | Not described in docs read; hosted API only | UNVERIFIED | https://openrouter.ai/docs/quickstart (2026-12-08) |

## Limits and gotchas
- Latency and data policy depend on the upstream provider chosen; use `data_collection`/`zdr` filters when this matters.
- Fee is on credit purchase, not per token; BYOK adds a 5% fee beyond the allowance.
- Feature support varies per upstream model (`require_parameters` exists for this reason).
- Batch pricing discount and batch support are per-model; not stated in the pages read.

## Run it locally?
No. It is a hosted service; for a self-hosted equivalent use [LiteLLM](litellm.md) or Portkey OSS. Local servers can be reached only as BYOK-style upstreams if the provider is public; unknown otherwise.

## Pricing
Checked 2026-12-08 · pricing page: https://openrouter.ai/pricing
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Model tokens, passed through | inference at the upstream provider's list rate | "We pass through the pricing of the underlying model providers without any markup, so you pay the same rate as you would directly with the provider." | per 1M tokens, deducted from credits when the request finishes | VERIFIED | https://openrouter.ai/docs/faq.md (2026-12-08) |
| Credit purchase by card (PayGo Standard) | funding the balance (not per request) | "5.5% ($0.80 minimum) fee on card credit purchases" | per purchase; fee added on top of the credit amount ($10 credits charges $10.80 by card) | VERIFIED | https://openrouter.ai/docs/faq.md (2026-12-08) |
| Credit purchase by crypto (PayGo Standard) | funding the balance | "a 5% fee on crypto credit purchases (no minimum fee on crypto)" | per purchase ($10 credits charges $10.50) | VERIFIED | https://openrouter.ai/docs/faq.md (2026-12-08) |
| Business plan platform fee | funding the balance | "The 8% Business platform fee applies to credit purchases. It is charged when you buy credits, not on individual API requests, and model token prices are the same as on every other plan." | per purchase; no contract, no minimum spend; downgrade allowed 30 days after upgrade | VERIFIED | https://openrouter.ai/pricing (2026-12-08) |
| BYOK usage above allowance | routing through your own provider key | "Usage above the allowance has a fee of 5% of what the same model and provider would normally cost on OpenRouter." Allowance: "$25,000 per month with no BYOK fee" on pay-as-you-go | measured by list-price inference cost, not request count; fee deducted from OpenRouter credits | VERIFIED | https://openrouter.ai/docs/faq.md (2026-12-08) |
| Enterprise | volume plan | "pricing is set by contract and based on volume, prepaid credits and annual commitments, with invoicing"; "We offer discounted OpenRouter fees in our enterprise plan. We do not discount inference." Rate: contact sales | contract | VERIFIED | https://openrouter.ai/pricing (2026-12-08) |
| Example token rate: `anthropic/claude-sonnet-5.5` | input tokens / output tokens | $2.00 / 1M input tokens; $10.00 / 1M output tokens (API field `prompt` 0.000002, `completion` 0.00001 per token) | per token | VERIFIED | https://openrouter.ai/api/v1/models (2026-12-08) |
| Example cache rates: `anthropic/claude-sonnet-5.5` | cache read / cache write | cache read $0.10 / 1M tokens; cache write 5-minute $2.50 / 1M tokens; cache write 1-hour $4.00 / 1M tokens (`input_cache_read` 0.0000001, `input_cache_write` 0.0000025, `input_cache_write_1h` 0.000004) | per token | VERIFIED | https://openrouter.ai/api/v1/models (2026-12-08) |
| Example web search: `anthropic/claude-sonnet-5.5` | web-search tool | `web_search` field value `0.01` (unit is not stated in the API; treat as $0.01 per search, UNVERIFIED unit) | per search | UNVERIFIED | https://openrouter.ai/api/v1/models (2026-12-08) |
Every model has its own per-token rate; list is at https://openrouter.ai/models (not reproduced here). Rates in the model list can carry `overrides` by prompt size, e.g. `anthropic/claude-haiku-5.5` shows $0.10 / 1M input tokens and $0.50 / 1M output tokens, but from `min_prompt_tokens` 100000 shows $0.50 / 1M input tokens and $2.50 / 1M output tokens (VERIFIED, https://openrouter.ai/api/v1/models, 2026-12-08).

**Modifiers:** Prompt caching passes through at the upstream model's cache rates, with sticky routing for 60 minutes of inactivity (see Capabilities above). Batch: endpoint exists (24h window), discount per model, rate not read (UNVERIFIED). Long-context: per-model `overrides` by `min_prompt_tokens` (example above). Region: in-region routing (`eu.openrouter.ai`, `us.openrouter.ai`) is "included on Business and Enterprise plans" (VERIFIED, https://openrouter.ai/pricing, 2026-12-08); any regional uplift not read. Priority/spot: none found.
**Free tier and credits:** "All new users receive a small free allowance to test out OpenRouter." Free `:free` models: 20 requests per minute; 50 requests per day with under 10 credits purchased, 1000 requests per day with at least 10 credits purchased (VERIFIED, https://openrouter.ai/docs/api_reference/limits.md, 2026-12-08). "we reserve the right to expire unused credits after one year of purchase" (VERIFIED, https://openrouter.ai/docs/faq.md).
**Tier gates:** SSO (SAML) and SCIM: Enterprise only ("contact sales"). Workload Identity Federation: Business and Enterprise. In-region routing: Business and Enterprise. Support SLA with committed response times: Enterprise. (VERIFIED, https://openrouter.ai/pricing, 2026-12-08)
**Limits that act like prices:** "limits on paid models come from the provider, not from your plan" on Enterprise; free models 20/min plus daily caps above; key-management 10,000 requests per day; a prepaid in-flight spending budget can reject a paid request with 402 even with a positive balance (accounts below a balance threshold); per-key and workspace/guardrail budgets return 403 when spent (VERIFIED, https://openrouter.ai/docs/api_reference/limits.md, 2026-12-08).
**Idle / hidden costs:** No idle billing found. Card fee has a $0.80 minimum, so small top-ups cost proportionally more (a $5 card top-up charges $5.80 = 16% fee, CALCULATED: 5.00 + 0.80). Prices exclude tax ("Prices are exclusive of applicable taxes"). Unused credits can expire after one year. Fees apply when buying credits, so unspent credits already carry the fee.
**Price history (last 12 months):** VERIFIED-ARCHIVE (https://openrouter.ai/pricing): platform fee row "Platform Fees N/A 5.5% Bulk discounts available" (Free / Pay-as-you-go / Enterprise) on 2025-12-09 and 2026-06-08; "5.5% Fee discounts available" on 2026-09-08 (5.5% unchanged; Enterprise wording changed from "Bulk discounts" to "Fee discounts") | http://web.archive.org/web/20251209094043/https://openrouter.ai/pricing , http://web.archive.org/web/20260608135624/https://openrouter.ai/pricing , http://web.archive.org/web/20260908165422/https://openrouter.ai/pricing . BYOK limit changed: 2025-12-09 "1M free reqs/month, 5% fee after 5M free reqs/month; custom pricing" (request-count allowance) -> 2026-09-08 "$25,000 of list price inference / month with no fees, 5% fee after" (and "$200,000 of list price inference / month with no fees, 5% fee after" in the adjacent column) (dollar-based allowance; the 2026-06-08 capture shows no BYOK numbers, so the change date lies between 2025-12-09 and 2026-09-08). Today's page: $25,000 per month on pay-as-you-go (same as 2026-09-08). Free-tier rate limits "50 reqs/day" unchanged on 2025-12-09, 2026-06-08, 2026-09-08. Model count on page: 300+ (2025-12-09) -> 400+ (2026-06-08) -> 500+ models, 80+ providers (2026-09-08). The 2026-03-08 capture is a 131-byte stub (not determinable).

## Sources
- https://openrouter.ai/docs/quickstart (accessed 2026-12-08)
- http://web.archive.org/web/20251209094043/https://openrouter.ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260608135624/https://openrouter.ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260908165422/https://openrouter.ai/pricing (Wayback, accessed 2026-12-08)
- https://openrouter.ai/docs/features/provider-routing (2026-12-08)
- https://openrouter.ai/docs/faq (2026-12-08)
- https://openrouter.ai/docs/use-cases/byok (2026-12-08)
- https://openrouter.ai/docs/batch-quickstart.md (2026-12-08)
- https://openrouter.ai/docs/guides/best-practices/prompt-caching.md (2026-12-08)
- https://openrouter.ai/pricing (accessed 2026-12-08)
- https://openrouter.ai/docs/faq.md (accessed 2026-12-08)
- https://openrouter.ai/docs/api_reference/limits.md (accessed 2026-12-08)
- https://openrouter.ai/api/v1/models (accessed 2026-12-08)
