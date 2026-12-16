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
| Pricing / BYOK | No inference markup (vendor); fees on credit purchase and on BYOK above an allowance. Rates not reproduced here | LINK ONLY | https://openrouter.ai/pricing |
| Observability | Activity page and credits API; other export options not read | UNVERIFIED | https://openrouter.ai/docs/faq (2026-12-08) |
| Self-hostable | Not described in docs read; hosted API only | UNVERIFIED | https://openrouter.ai/docs/quickstart (2026-12-08) |

## Limits and gotchas
- Latency and data policy depend on the upstream provider chosen; use `data_collection`/`zdr` filters when this matters.
- Fees are charged on credit purchase, not per token; BYOK carries a fee above an allowance. See the pricing page for rates.
- Feature support varies per upstream model (`require_parameters` exists for this reason).
- Batch pricing discount and batch support are per-model; not stated in the pages read.

## Run it locally?
No. It is a hosted service; for a self-hosted equivalent use [LiteLLM](litellm.md) or Portkey OSS. Local servers can be reached only as BYOK-style upstreams if the provider is public; unknown otherwise.

## Pricing
Not reproduced. OpenRouter's terms prohibit copying site or service information, and the project source list allows only manual, limited citation of `src-openrouter`. Current fees and per-model rates: https://openrouter.ai/pricing and https://openrouter.ai/models.

**Tier gates:** SSO (SAML) and SCIM: Enterprise only ("contact sales"). Workload Identity Federation: Business and Enterprise. In-region routing: Business and Enterprise. Support SLA with committed response times: Enterprise. (VERIFIED, https://openrouter.ai/pricing, 2026-12-08)

## Sources
- https://openrouter.ai/docs/quickstart (accessed 2026-12-08)
- https://openrouter.ai/docs/features/provider-routing (2026-12-08)
- https://openrouter.ai/docs/faq (2026-12-08)
- https://openrouter.ai/docs/use-cases/byok (2026-12-08)
- https://openrouter.ai/docs/batch-quickstart.md (2026-12-08)
- https://openrouter.ai/docs/guides/best-practices/prompt-caching.md (2026-12-08)
- https://openrouter.ai/pricing (accessed 2026-12-08)
- https://openrouter.ai/docs/faq.md (accessed 2026-12-08)
- https://openrouter.ai/docs/api_reference/limits.md (accessed 2026-12-08)
- https://openrouter.ai/api/v1/models (accessed 2026-12-08)
