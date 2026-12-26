---
title: Gemini API (Google AI Studio / Gemini Developer API)
layer: L7
also_layers: []
role: model-api
operated_by: provider-managed
license: proprietary
maturity: GA (docs read 2026-12-08, https://ai.google.dev/gemini-api/docs)
vendor: Google
---
# Gemini API (Google AI Studio / Gemini Developer API)
The Gemini API is Google's developer-facing hosted API (`generativelanguage.googleapis.com`) for Gemini models, keyed through Google AI Studio (API key at aistudio.google.com/apikey). It also covers generation of images, video, music and Live (voice/video) streaming per the docs home. It is NOT the models ([Gemini models](gemini-models.md), L9), and it is NOT the enterprise cloud offering: Google Cloud sells Gemini separately through [Vertex AI](vertex-ai.md), with Google Cloud IAM and billing. Docs now describe a newer "Interactions API" alongside classic `generateContent`.

## Where it sits
- Layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md)
- Runs on: Google-operated infrastructure
- Speaks: own REST (`generateContent`, `interactions`), plus an OpenAI-compatible endpoint ([OpenAI-compatible API](openai-compatible-api.md))
- Serves: [L6](../layers/l6-managed-agent-platform.md) agent runtimes (docs mention "hand multi-step work to a managed agent")
- Alternatives (same layer): [Claude API](anthropic-api.md), [OpenAI API](openai-api.md), [Mistral API](mistral-api.md); same models on Google Cloud: [Vertex AI](vertex-ai.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| API shapes | Interactions API (`POST /v1beta/interactions`) shown as the primary quickstart; GenerateContent API still exists; Live API | VERIFIED | https://ai.google.dev/gemini-api/docs (2026-12-08) |
| OpenAI-compatible | OpenAI SDKs work by changing three lines; base_url `https://generativelanguage.googleapis.com/v1beta/openai/`; Google recommends calling Gemini directly if not already on OpenAI libraries | VERIFIED | https://ai.google.dev/gemini-api/docs/openai.md.txt (2026-12-08) |
| Whose models | Google's own: Gemini (docs sample uses "gemini-4-carbon"), image/video/music models (Nano Banana, Gemini Omni, Lyria); Gemma not confirmed here | VERIFIED (docs home) | https://ai.google.dev/gemini-api/docs (2026-12-08) |
| Hosted tools | Grounding with Google Search: real-time web content with citations | VERIFIED | https://ai.google.dev/gemini-api/docs/google-search.md.txt (2026-12-08) |
| Batch | Batch API at 50% of standard cost, 24-hour target; only with generateContent API | VERIFIED | https://ai.google.dev/gemini-api/docs/batch-api.md.txt (2026-12-08) |
| Caching | Implicit caching (no setup, no storage fees): cached input tokens 95% cheaper on Gemini 4, up to 90% on Gemini 3 / 2.5; explicit caches only on Gemini 3 / 2.5 via GenerateContent | VERIFIED | https://ai.google.dev/gemini-api/docs/caching.md.txt (2026-12-08) |
| Managed agents / Decisions API | Docs home advertises a "Decisions API" and managed agents; not read in detail | UNVERIFIED | https://ai.google.dev/gemini-api/docs (2026-12-08) |
| Regions / data residency | Not read; Vertex AI is the Google route for enterprise controls | unknown | - |

## Limits and gotchas
- Two API shapes (Interactions vs GenerateContent) have different feature coverage: batch is GenerateContent-only, explicit caching is GenerateContent-only.
- "Gemini API" (AI Studio key) and Vertex AI use different auth, endpoints and terms; do not treat their model IDs or features as identical.
- Docs here use model names newer than I could cross-check in a second source.

## Run it locally?
No. Hosted API. Open-weight Google models ([Gemma](gemma.md)) can be run locally but are a different artifact.

## Pricing
Checked 2026-12-08 · pricing page: https://ai.google.dev/gemini-api/docs/pricing (read via the .md.txt text version; Gemini Developer API paid tier, USD, list price, no region split shown)

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| input tokens - Gemini 4 Carbon (flagship) | prompt | $4.00 / 1M input tokens ("Paid Tier, per 1M tokens in USD") | per token; not on Free tier | VERIFIED | https://ai.google.dev/gemini-api/docs/pricing (2026-12-08) |
| output tokens - Gemini 4 Carbon | generation incl. thinking ("Output price (including thinking tokens)") | $20.00 / 1M output tokens | per token | VERIFIED | same |
| cached input - Gemini 4 Carbon | implicit cache hit | $0.20 / 1M tokens; "Implicit caching only (explicit caching is not supported)" | per token, no storage fee | VERIFIED | same |
| input / output - Gemini 4 Neon | prompt / generation | $3.00 / 1M input tokens; $15.00 / 1M output tokens; cache $0.15 / 1M | per token | VERIFIED | same |
| input / output - Gemini 4 Hydrogen (mid) | prompt / generation | $1.50 / 1M input tokens; $7.50 / 1M output tokens; cache $0.075 / 1M | per token; has a Free tier ("Free of charge") | VERIFIED | same |
| input / output - Gemini 3.8 Flash | prompt / generation | $0.75 / 1M input tokens and $3.75 / 1M output tokens "through December 31, 2026"; $1.50 and $7.50 "starting January 1, 2027" | per token | VERIFIED | same |
| input / output - Gemini 3.5 Flash-Lite | prompt / generation | $0.30 / 1M input tokens (text/image/video/audio); $2.50 / 1M output tokens; cache $0.03 / 1M | per token | VERIFIED | same |
| input / output - Gemini 3.1 Flash-Lite | prompt / generation | $0.25 / 1M input tokens (text/image/video), $0.50 audio; $1.50 / 1M output tokens | per token | VERIFIED | same |
| input / output - Gemini 2.5 Flash-Lite (cheapest listed text model) | prompt / generation | $0.10 / 1M input tokens (text/image/video), $0.30 audio; $0.40 / 1M output tokens; cache $0.01 / 1M | per token | VERIFIED | same |
| context cache storage - Flash-Lite models | explicit cache held | "$1.00 / 1,000,000 tokens per hour (storage price)" (Gemini 3.1/3.5/2.5 Flash-Lite rows) | per token-hour | VERIFIED | same |
| Grounding with Google Search (Gemini 3 and newer) | each search query run | "5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests" (default daily cap 1,500 requests/day/project) | per query; one prompt can run several | VERIFIED | same |
| Grounding with Google Search (Gemini 2.5) | grounded prompts | free 1,500 RPD (shared Flash/Flash-Lite), then "$35 / 1,000 grounded prompts" | per grounded prompt | VERIFIED | same |
| Grounding with Google Maps (Gemini 3+) | map queries | 5,000 requests/month free, then "$14 / 1,000 search queries" | per query | VERIFIED | same |
| Code execution | sandboxed code | "billed at the standard token rates for the selected model"; no runtime charge | tokens only | VERIFIED | same |
| URL context | page fetch | "Charged as input tokens per model pricing" | tokens only | VERIFIED | same |
| File search | RAG store | embeddings at Gemini Embedding "$0.15 / 1M tokens" (or Embedding 2); retrieved tokens at normal model rates | per embedding token | VERIFIED | same |
| Computer use / tool retrieval | agent tools | regular tokens per model pricing; no separate charge | tokens only | VERIFIED | same |
| managed agents (preview) | environment compute | model tokens at list rate; "Environment compute (CPU, memory, sandbox execution) is not billed during the preview period." | - | VERIFIED | same |

**Modifiers:** Batch (Carbon): $2.00 / 1M input tokens, $10.00 / 1M output tokens, cache $0.10 / 1M (50 percent of Standard; 24-hour target per batch docs). Flex (Carbon): $2.00 / $10.00, same as Batch. Priority (Carbon): $7.20 / 1M input tokens, $36.00 / 1M output tokens, cache $0.36 / 1M; Neon Priority $5.40 / $27.00; Hydrogen Priority $2.70 / $13.50. Batch Neon $1.50 / $7.50; Batch Hydrogen $0.75 / $3.75. Long-context (>200k prompt) surcharge: none shown on the Gemini 4 rows (all models list one rate; "1M-token context window"); older >200k tiers not found on the rows read. Gemini 4 Argon is deprecated: "Starting December 15, 2026, requests automatically route to" a newer model. Image output (Nano Banana 3): "$30 per 1,000,000 tokens (Standard) and $15 ... (Batch)". VERIFIED, same URL.
**Free tier and credits:** Free tier gives "Free input & output tokens" on some models (Gemini 4 Hydrogen, 3.8 Flash, Flash-Lite family) but "Content used to improve our products"; Gemini 4 Carbon and Neon are "Not available" on Free. Free-tier RPM/RPD per model: not extracted (UNVERIFIED). VERIFIED.
**Tier gates:** Paid tier gives higher rate limits, context caching access, Batch API, and "Content **not** used to improve our products". Enterprise (via Google Cloud, "Contact Sales"): dedicated support, provisioned throughput, volume discounts. Contributor tier is invite-only private preview. VERIFIED.
**Limits that act like prices:** Usage tiers (https://ai.google.dev/gemini-api/docs/rate-limits, 2026-12-08): Tier 1 - set up billing and "add at least $5 to your Prepay balance", billing tier cap $250; Tier 2 - add $100 total (postpay: paid $100 + 3 days), cap $2,000; Tier 3 - add $1,000 total (postpay: paid $1,000 + 30 days), cap $20,000 - $100,000+. Spend-based rate limit per rolling 10 minutes: Tier 1 $10, Tier 2 $200, Tier 3 $200. Grounding daily cap 1,500 requests per day per project. VERIFIED.
**Idle / hidden costs:** "Every token the model processes is counted and billed, including thinking tokens and internal tool system instructions and function declarations when using grounding." Explicit cache storage $1.00 / 1M tokens per hour on the Flash-Lite rows (Gemini 4 has no explicit caching, so no storage fee). One request can trigger several billed search queries.
**Price history (last 12 months):** Gemini 3.8 Flash, 3.6 Flash and Robotics ER 2 carry an introductory price that doubles on 2027-01-01 (e.g. 3.8 Flash $0.75 -> $1.50 / 1M input tokens) - VERIFIED on the current page. Gemini 4 Argon deprecated 2026-12-15. VERIFIED-ARCHIVE (paid tier, per 1M tokens): 2025-12-09 | flagship Gemini 3 Pro Preview $2.00 input (up to 200k) / $4.00 (>200k); Gemini 2.5 Pro $1.25 / $2.50 (>200k); Gemini 2.5 Flash-Lite $0.10 input (text/image/video), $0.30 audio | http://web.archive.org/web/20251209031712/https://ai.google.dev/gemini-api/docs/pricing . 2026-03-08 | Gemini 3.1 Pro Preview $2.00 / $4.00 (>200k) input, $12.00 / $18.00 (>200k) output; "Gemini 3 Pro Preview is deprecated and will be shut down March 9, 2026"; Gemini 3.1 Flash-Lite Preview listed | http://web.archive.org/web/20260308060347/https://ai.google.dev/gemini-api/docs/pricing . 2026-09-09 | Gemini 3.8 Flash $0.75 input with the same "through ..." introductory wording; Gemini 3.5 Flash $1.50 input; Gemini 3.5 Flash-Lite $0.30 input; Gemini 2.5 Flash-Lite $0.10 input (unchanged since 2025-12); Gemini 4 not listed | http://web.archive.org/web/20260909032251/https://ai.google.dev/gemini-api/docs/pricing . Gemini 4 Carbon / Neon / Hydrogen first appear after 2026-09-09 (exact date not determinable); 2026-06-08 has no snapshot.

## Sources
- https://ai.google.dev/gemini-api/docs (accessed 2026-12-08)
- http://web.archive.org/web/20251209031712/https://ai.google.dev/gemini-api/docs/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260308060347/https://ai.google.dev/gemini-api/docs/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260909032251/https://ai.google.dev/gemini-api/docs/pricing (Wayback, accessed 2026-12-08)
- https://ai.google.dev/gemini-api/docs/pricing (accessed 2026-12-08)
- https://ai.google.dev/gemini-api/docs/rate-limits (accessed 2026-12-08)
- https://ai.google.dev/gemini-api/docs/openai.md.txt (accessed 2026-12-08)
- https://ai.google.dev/gemini-api/docs/batch-api.md.txt (accessed 2026-12-08)
- https://ai.google.dev/gemini-api/docs/caching.md.txt (accessed 2026-12-08)
- https://ai.google.dev/gemini-api/docs/google-search.md.txt (accessed 2026-12-08)
