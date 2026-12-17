---
title: Vertex AI (now the "Gemini platform" on Google Cloud)
layer: L7
also_layers: []
role: model-api
operated_by: provider-managed
license: proprietary
maturity: GA, renamed twice; docs page last updated 2026-12-04 (https://docs.cloud.google.com/gemini/platform)
vendor: Google
---
# Vertex AI (now the "Gemini platform" on Google Cloud)
Vertex AI is Google Cloud's managed AI platform. Its generative-AI part is the L7 piece covered here: Gemini and other first- and third-party models served as managed APIs under Google Cloud IAM, billing, quotas and data-residency controls. It is NOT the consumer/developer-key route (that is the [Gemini API](gemini-api.md)), NOT the models ([Gemini models](gemini-models.md)), and its agent features are L6 (see [Gemini Enterprise Agent Runtime](gemini-enterprise-agent-runtime.md)).

**Naming (verify before linking):** Google's name-changes page lists three generations: "Vertex AI" -> "Gemini Enterprise Agent Platform" -> "Gemini platform". The docs URL `cloud.google.com/vertex-ai/docs` now redirects to `docs.cloud.google.com/gemini/platform`. Examples: Vertex AI Studio -> Studio; Vertex AI Model Garden -> Model garden; Vertex AI Agent Engine -> Agent runtime. The slug stays `vertex-ai`.

## Where it sits
- Layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md)
- Runs on: Google Cloud infrastructure ([L14](../layers/l14-compute-infrastructure.md))
- Serves: [L6](../layers/l6-managed-agent-platform.md) agent runtime (same console family)
- Alternatives (same layer): [Amazon Bedrock](amazon-bedrock.md), [Azure AI Foundry Models](azure-ai-foundry-models.md); for the same Gemini models via key: [Gemini API](gemini-api.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Own models | Gemini (3.1 Pro, 3 Flash named), Veo 3.1, Lyria 3 | VERIFIED | https://docs.cloud.google.com/gemini/platform (2026-12-08) |
| Partner models | "curated third-party models offered as managed APIs. Includes Claude, Grok, and Mistral" | VERIFIED | https://docs.cloud.google.com/gemini/platform (2026-12-08) |
| Open models | Llama, DeepSeek, Mistral, Qwen with a choice of serving option (Model as a Service or deploy) | VERIFIED | https://docs.cloud.google.com/gemini/platform (2026-12-08) |
| Claude also direct | Anthropic lists "Claude Models on Google Cloud" both Google-managed and Anthropic-managed | VERIFIED | https://docs.claude.com/en/docs/about-claude/models/overview (2026-12-08) |
| Agent features | Agent Development Kit, Agent Studio, Managed Agents API, Agent Engine, Sessions, Memory Bank, Agent Gateway: L6, listed on the same site | VERIFIED | https://docs.cloud.google.com/gemini/platform (2026-12-08) |
| Governance | IAM, Agent Gateway, data residency page, zero-data-retention page in nav | VERIFIED (nav entries only) | https://docs.cloud.google.com/gemini/platform (2026-12-08) |
| Rename history | Vertex AI -> Gemini Enterprise Agent Platform -> Gemini platform | VERIFIED | https://docs.cloud.google.com/gemini/platform/name-changes (2026-12-08) |
| API shape / OpenAI compat, batch, caching | Not read on these pages | unknown | - |

## Limits and gotchas
- Docs, console and API names are mid-migration; old "Vertex AI" strings and `aiplatform.googleapis.com` endpoint names may persist. Whether the API endpoint itself was renamed: unknown.
- Model availability and features differ from the Gemini Developer API.
- Partner model availability varies by region (details unread).

## Run it locally?
No. Managed Google Cloud service. Open models listed can be self-hosted separately on [L8](../layers/l8-inference-server.md) servers like [vLLM](vllm.md).

## Pricing
Checked 2026-12-08 · pricing page: https://cloud.google.com/vertex-ai/generative-ai/pricing (now titled "Agent Platform Pricing"; Claude and other partner models are on https://cloud.google.com/model-garden/partner-models/pricing). Page text read from server-rendered HTML; USD, Global endpoint unless stated. "You're charged only for requests that return a 200 response code."

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| input tokens - Gemini 4 Carbon (Global) | prompt | $4.00 / 1M input tokens (Starting December 1, 2026; promo $2.00 through November 30, 2026); cache read $0.20 / 1M | per token | VERIFIED | https://cloud.google.com/vertex-ai/generative-ai/pricing (2026-12-08) |
| output tokens - Gemini 4 Carbon (Global) | response and reasoning | $20.00 / 1M output tokens | per token | VERIFIED | same |
| input / output - Gemini 4 Neon (Global) | prompt / response | $3.00 / 1M input tokens; $15.00 / 1M output tokens; cache read $0.15 / 1M; cache write $3.75 / 1M ("Pricing for cache write effective January 12, 2027") | per token | VERIFIED | same |
| input / output - Gemini 4 Hydrogen (Global) | prompt / response | $1.50 / 1M input tokens; $7.50 / 1M output tokens; cache read $0.075 / 1M; cache write $1.875 / 1M (from 2027-01-12) | per token | VERIFIED | same |
| input / output - Gemini 3.5 Flash-Lite (Global) | prompt / response | $0.30 / 1M input tokens; $2.50 / 1M output tokens; cache $0.03 / 1M | per token | VERIFIED | same |
| non-global endpoints, Gemini 3 and later | regional serving | Neon $3.30 / 1M input, $16.50 / 1M output (1.1x Global); "Tuned model endpoint will be 1.5 times of the base model in non-global region" | per token | VERIFIED | same |
| Claude Fable 5.2 on Vertex (Google managed) | prompt / response | $8.00 / 1M input tokens; $40.00 / 1M output tokens; 5m write $10.00, 1h write $16.00, cache hit $0.20 (per 1M) | per token | VERIFIED | https://cloud.google.com/model-garden/partner-models/pricing (2026-12-08) |
| Claude Opus 5.5 on Vertex | prompt / response | $4.00 / 1M input tokens; $20.00 / 1M output tokens; 5m write $5.00, 1h write $8.00, hit $0.20 | per token | VERIFIED | same |
| Claude Sonnet 5.5 on Vertex | prompt / response | $2.00 / 1M input tokens; $10.00 / 1M output tokens; 5m write $2.50, 1h write $4.00, hit $0.10 | per token | VERIFIED | same |
| Claude Haiku 5.5 on Vertex | prompt / response | $0.10 / 1M input tokens, $0.50 / 1M output tokens (up to 100K input); $0.50 / $2.50 above 100K; hit $0.01 / $0.05 | per request | VERIFIED | same |
| Grounding with Google Search / Web Grounding for Enterprise | each grounding query | "Includes 5,000 Grounding Queries per month at no charge, aggregated across all Gemini 3 and Gemini 4 models"; then "$14 per 1,000 Grounding Queries"; grounding input tokens not charged | per query | VERIFIED | same |
| Grounding with Google Maps | map queries | 5,000 free per month, then $14.00 / 1,000 queries | per query | VERIFIED | same |
| Grounding with your data | enterprise data prompts | "$2.50 per 1,000 prompts." | per prompt | VERIFIED | same |
| Provisioned Throughput | reserved capacity in generative AI scale units (GSUs) | Global: 1 week commit $7.14 per GSU (hourly); 1 month $3.698630137; 3 month $3.287671233; 1 year $2.739726027. Non-global: $7.854 / $4.068493151 / $3.616438356 / $3.01369863 | minimum GSU purchase increment is 1 for the example model; burndown rates per token type (e.g. audio input 7 tokens, output text 4 tokens for gemini-2.0-flash) | VERIFIED | same |

**Modifiers:** Batch/Deferred (Gemini 4, Global): Neon $1.50 / $7.50, Carbon $2.00 / $10.00, Hydrogen $0.75 / $3.75 (per 1M input / output; Deferred not supported on non-global endpoints or Hydrogen). Priority (Gemini 4, Global): Neon $5.40 / $27.00, Carbon $7.20 / $36.00, Hydrogen $2.70 / $13.50. Long context: "If a query input context is longer than 200K tokens, all tokens (input and output) are charged at long context rates" (the Gemini 4 rows list one rate; Claude rows list Fable/Sonnet/Opus 5.5 at the same rate above 200K). Claude Batch (Vertex rows): Fable 5.2 $4.00 / $20.00; Sonnet 5.5 $1.00 / $5.00; Haiku 5.5 $0.05 / $0.25; Opus 5.5 listed $2.50 / $12.50 (Anthropic's own page lists $2 / $10 - mismatch, UNVERIFIED which is right). Regional vs global: "Regional and multi-region endpoints include a 10 percent premium over global endpoints" for Claude (Anthropic pricing page, VERIFIED); Gemini non-global 1.1x; the Claude partner page has a regional selector (Global, US/EU multi-region, us-east5, europe-west1, asia-southeast1, asia-east1) whose per-region numbers were not read. A completion over 32K tokens "will be charged for retrievable token usage even if the request ultimately fails" (effective 2026-11-13). Flexible Savings Plans are spend-based committed-use discounts. "50% credits back on net spend" promos apply to select models. VERIFIED.
**Free tier and credits:** grounding allowances above; no general token free tier found on these pages (Google Cloud new-customer credits not read - UNVERIFIED). Gemini 3.8 Flash "introductory pricing of $0.75 / $3.75 per 1M tokens input / output through December 31, 2026" then $1.5 / $7.5.
**Tier gates:** Provisioned Throughput needs a commitment; "Cyber" model variants (Gemini 4 Neon Cyber, Carbon Cyber Permissive) are listed at the same Neon price but excluded from promos; Claude Mythos models limited-availability per Anthropic. Zero data retention and data-residency controls: listed in docs navigation, rates not on pricing page (UNVERIFIED).
**Limits that act like prices:** Provisioned Throughput GSU quota (burndown by token type); per-model quotas not read (UNVERIFIED). Grounding "contact your account team if you require more than 1 million Grounding Prompts per day".
**Idle / hidden costs:** Provisioned Throughput bills per GSU-hour for the full commit term whether used or not (commit terms: 1 week, 1 month, 3 month, 1 year); cache write fee on Gemini 4 starts 2027-01-12; non-global endpoints cost 10 percent more; tuned models on non-global endpoints 1.5x base. CALCULATED example from the page: 17 GSUs x $2.739726027 per GSU-hour x 730 h = $33,997 per month ~ page's "$2,000 * 17 GSUs = $34,000 per month" (the page's older example figures).
**Price history (last 12 months):** Gemini 4 Carbon $2.00 / $10.00 promo through 2026-11-30, then $4.00 / $20.00 from 2026-12-01 (page text). Non-global pricing for Gemini 3+ in effect from 2026-07-01 (before that Global price applied). Cache write on Gemini 4 from 2027-01-12. VERIFIED-ARCHIVE (https://cloud.google.com/vertex-ai/generative-ai/pricing, per 1M tokens): 2025-12-07 | Gemini 3 Pro Preview input $2 (>200K $4), cached $0.2, output $12 ($18 >200K), batch input $1; Gemini 2.5 Pro $1.25 / $2.5 input, $10 / $15 output; Gemini 2.5 Flash input $0.30, output $2.50; Search grounding "5,000 search queries per month at no additional charge", then "$14 per 1,000 search queries"; Claude Opus 4.5 input $5.00 | http://web.archive.org/web/20251207232406/https://cloud.google.com/vertex-ai/generative-ai/pricing . 2026-03-10 | Gemini 2.5 Pro and Flash rates unchanged ($1.25 / $10, $0.30 / $2.50); layout now "Gemini 3 Standard"; Claude Opus 4.6 $5.00 in / $25.00 out | http://web.archive.org/web/20260310042505/https://cloud.google.com/vertex-ai/generative-ai/pricing . 2026-04-22 (the nearest capture to both 2026-06-08 and 2026-09-08; no later one exists) | Gemini 2.5 Pro / Flash rates unchanged; Claude Opus 4.7 $5.00 / $25.00 | http://web.archive.org/web/20260422063712/https://cloud.google.com/vertex-ai/generative-ai/pricing . Gemini 4 Carbon pricing and its promo window were not on any archived page read (capture ends 2026-04-22), so their start dates come only from the live page text above.

## Sources
- https://docs.cloud.google.com/gemini/platform (accessed 2026-12-08; redirect from https://cloud.google.com/vertex-ai/docs)
- http://web.archive.org/web/20251207232406/https://cloud.google.com/vertex-ai/generative-ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260310042505/https://cloud.google.com/vertex-ai/generative-ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260422063712/https://cloud.google.com/vertex-ai/generative-ai/pricing (Wayback, accessed 2026-12-08)
- https://cloud.google.com/vertex-ai/generative-ai/pricing (accessed 2026-12-08)
- https://cloud.google.com/model-garden/partner-models/pricing (accessed 2026-12-08)
- https://docs.cloud.google.com/gemini/platform/name-changes (accessed 2026-12-08)
- https://docs.claude.com/en/docs/about-claude/models/overview (accessed 2026-12-08)
