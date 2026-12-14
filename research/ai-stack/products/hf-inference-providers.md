---
title: Hugging Face Inference Providers
layer: L7
also_layers: []
role: model-api
operated_by: provider-managed
license: proprietary
maturity: GA (docs read 2026-12-08, https://huggingface.co/docs/inference-providers/index)
vendor: Hugging Face
---
# Hugging Face Inference Providers
Inference Providers is Hugging Face's serverless inference router: one Hugging Face token and one API reach open models served by many partner inference companies, billed through the Hugging Face account. Developers use it from the `huggingface_hub` clients, the OpenAI SDK, or plain HTTP. It is NOT a model host of its own in general (partners such as Cerebras, Fireworks, Together AI, Replicate and fal run the models; the built-in "hf-inference" provider is the exception) and NOT [the Hub](hugging-face-hub.md) (L9 artifacts) or Inference Endpoints (dedicated deployments). The vendor is Hugging Face; the providers are the products' suppliers, not peers.

## Where it sits
- Layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md)
- Routes to (same layer, partner providers that run the models): ([Together AI](together-ai.md), [Fireworks AI](fireworks-ai.md), [Cerebras Inference](cerebras-inference.md) and others); the docs say routing is powered by OpenRouter
- Speaks: [OpenAI-compatible API](openai-compatible-api.md) (chat completions) plus native HF clients
- Models come from: [Hugging Face Hub](hugging-face-hub.md)
- Alternatives (same layer): [OpenRouter](openrouter.md), [LiteLLM](litellm.md), [Portkey](portkey.md), [Cloudflare AI Gateway](cloudflare-ai-gateway.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Router | Each request goes to a provider serving the model, with automatic failover if down or rate limited; "routing is powered by OpenRouter" | VERIFIED (vendor docs) | https://huggingface.co/docs/inference-providers/index (2026-12-08) |
| Endpoint | OpenAI-compatible base URL `https://router.huggingface.co/v1` (chat completions at `/v1/chat/completions`); described as a "drop-in replacement for the OpenAI chat completions API" | VERIFIED | same page (2026-12-08) |
| Provider selection | Model id suffix `:fastest`, `:cheapest` or `:<provider>` (e.g. `:novita`); default routing balances price, speed and reliability | VERIFIED | same page (2026-12-08) |
| Which providers | Named: Cerebras, Fireworks, Together AI, Replicate, fal, Novita; full list not read | VERIFIED (partial) | same page (2026-12-08) |
| Task coverage | Text generation with tool calling, image and video generation, embeddings, classification, NER, summarization, speech recognition | VERIFIED | same page (2026-12-08) |
| Billing | Pay-as-you-go at provider rates, "no markup from Hugging Face"; PRO gets $2 monthly credits, Team/Enterprise $2 per seat; free users must buy credits | VERIFIED | https://huggingface.co/docs/inference-providers/pricing.md (2026-12-08) |
| Catalog size | "200+ models" per the pricing page (the index page says "thousands"; inconsistent) | MARKETING | pricing.md (2026-12-08) |
| Batch / caching / data residency | Not documented in the pages read | unknown | - |

## Limits and gotchas
- Behavior, rate limits and data handling depend on the provider that serves a given request; per-provider terms apply.
- The "no markup" claim is a vendor claim; compare with provider list prices before relying on it.
- "hf-inference" (former serverless Inference API) is billed by compute time x hardware price.
- Not every Hub model is served; only models with at least one provider (`hf models ls --warm`).

## Run it locally?
No. It is a hosted router. To self-host open models locally use an L8 server such as [vLLM](vllm.md) or [SGLang](sglang.md) ([TGI](tgi.md) is archived).

## Pricing
Checked 2026-12-08 · pricing page: https://huggingface.co/docs/inference-providers/pricing
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Provider token / unit price | inference at the serving provider | "Hugging Face charges you the same rates as the provider, with no additional fees. We just pass through the provider costs directly." (no routing fee) | provider's own unit (per token, per image, per second) | VERIFIED | https://huggingface.co/docs/inference-providers/pricing.md (2026-12-08) |
| `hf-inference` provider compute time | CPU-class inference run by Hugging Face (embeddings, text-ranking, classification, small models) | "compute time x price of the underlying hardware"; example: "a request that takes 10 seconds to complete on a machine costing $0.00012 per second will be billed $0.0012" | per second of compute | VERIFIED | https://huggingface.co/docs/inference-providers/pricing.md (2026-12-08) |
| Included monthly credits: Free users | prepaid compute credit | "None"; extra usage "yes (credits purchase required)" | per month | VERIFIED | https://huggingface.co/docs/inference-providers/pricing.md (2026-12-08) |
| Included monthly credits: PRO users | prepaid compute credit | $2.00 per month | per month; applied before pay-as-you-go | VERIFIED | https://huggingface.co/docs/inference-providers/pricing.md (2026-12-08) |
| Included monthly credits: Team or Enterprise organizations | prepaid compute credit | $2.00 per seat per month; shared among all members | per seat per month | VERIFIED | https://huggingface.co/docs/inference-providers/pricing.md (2026-12-08) |
Per-model token rates are the individual providers' and vary per model and provider; they are not reproduced here (UNVERIFIED for any single model). Routing is "powered by OpenRouter" per the same docs; note OpenRouter's own credit-purchase fee is a separate account on [OpenRouter](openrouter.md) and is NOT stated to apply here.

**Modifiers:** none from Hugging Face. Batch, cache and long-context discounts depend on the serving provider; not documented on this page. Selecting `:cheapest` or `:fastest` changes which provider is billed.
**Free tier and credits:** Free users: none included. PRO: $2.00 per month; Team/Enterprise: $2.00 per seat per month. These are "general-purpose compute credits" that can also be spent on Inference Endpoints, upgraded Spaces hardware (including ZeroGPU beyond quota) and Jobs, "credited every month and applied automatically before any pay-as-you-go usage is billed". Rollover: not stated.
**Tier gates:** Programmatic org usage API (daily series by member, model, provider) is "part of the Enterprise plan and above". Team & Enterprise administrators can set an org spending limit and disable providers; Enterprise with Resource Groups can attribute cost to a resource group via `X-HF-Bill-To`.
**Limits that act like prices:** Free users must buy credits before any use. Rate limits per tier: not stated on this page (UNVERIFIED).
**Idle / hidden costs:** none idle (pay per request). To get Team/Enterprise credits you must send `X-HF-Bill-To: <org>`; otherwise usage bills to the personal account. Org usage rows are rounded to the nearest cent.
**Price history (last 12 months):**
| date | change | source |
|---|---|---|
| 2025-12-01 (snapshot) vs 2026-12-08 | Free users: then "Every Hugging Face user receives monthly credits"; Free Users "$0.10, subject to change", no pay-as-you-go extra usage. Now: Free users get no included credits but may buy credits. PRO $2.00 and Team/Enterprise $2.00 per seat unchanged | https://web.archive.org/web/20251201122920/https://huggingface.co/docs/inference-providers/pricing |
| same | "no markup from Hugging Face" / pass-through wording unchanged | same snapshot |
Wayback CDX (from 20251201) lists distinct digests on 20251201, 20251210, 20251225 and later; only the 20251201 snapshot was compared, so the date the free credit was removed is not pinned.

## Sources
- https://huggingface.co/docs/inference-providers/index (accessed 2026-12-08)
- https://huggingface.co/docs/inference-providers/pricing (accessed 2026-12-08)
- https://huggingface.co/docs/inference-providers/pricing.md (accessed 2026-12-08)
