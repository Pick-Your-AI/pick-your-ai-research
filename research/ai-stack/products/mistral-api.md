---
title: Mistral AI API (La Plateforme)
layer: L7
also_layers: []
role: model-api
operated_by: provider-managed
license: proprietary
maturity: GA (docs read 2026-12-08, https://docs.mistral.ai/); OpenAI-compatible endpoint is public preview
vendor: Mistral AI
---
# Mistral AI API (La Plateforme)
The Mistral AI API (`https://api.mistral.ai`, historically branded "La Plateforme"; docs now speak of the Mistral platform with Vibe, Studio and Inference sections) is Mistral AI's hosted inference service. Developers call Mistral-hosted models with an API key. It is NOT the models ([Mistral models](mistral-models.md), L9), and the agent features (Agents API, Studio workflows) are separate L6 products ([Mistral Agents API](mistral-agents-api.md)). Note the 2026 docs home also lists third-party open-weight models hosted by Mistral (Z.ai GLM, DeepSeek), so it is not Mistral-models-only.

## Where it sits
- Layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md)
- Runs on: GPU infrastructure managed by Mistral (per regional-inference page)
- Speaks: native Mistral Chat Completions format; OpenAI-compatible endpoint ([OpenAI-compatible API](openai-compatible-api.md))
- Serves: [Mistral Agents API](mistral-agents-api.md) and application code
- Alternatives (same layer): [Claude API](anthropic-api.md), [OpenAI API](openai-api.md), [Gemini API](gemini-api.md), [Together AI](together-ai.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| API shapes | Native `POST /v1/chat/completions`; Mistral SDKs | VERIFIED | https://docs.mistral.ai/llms/inference/conversations/chat-completion/llms.txt (2026-12-08) |
| OpenAI-compatible | `https://api.mistral.ai/openai/v1/chat/completions`, OpenAI SDK with Mistral key; public preview, behavior may change | VERIFIED | same URL as above (2026-12-08) |
| Whose models | Mistral's own plus listed third-party open weights (GLM-5.4, DeepSeek V4.1 Flash, GLM 5.3 Flash) and Voxtral, Clipstral | VERIFIED | https://docs.mistral.ai/ (2026-12-08) |
| Batch | Async batch at 50% discount: upload file, create job, retrieve results | VERIFIED | https://docs.mistral.ai/llms.txt (index entry, 2026-12-08) |
| Caching | Prompt caching with `prompt_cache_key`, cached tokens reported in usage | VERIFIED (index description only) | https://docs.mistral.ai/llms.txt (2026-12-08) |
| Regions | Optional regional inference endpoints in EU or US, billed 1.1x list price; control-plane metadata may remain outside region | VERIFIED | https://docs.mistral.ai/llms/inference/regional-inference/llms.txt (2026-12-08) |
| Priority tier | Priority queueing option for completions | VERIFIED (index description) | https://docs.mistral.ai/llms.txt (2026-12-08) |
| Hosted tools | Agents and tools live in the separate Agents API / Studio; not covered here | unknown | - |

## Limits and gotchas
- The OpenAI-compatible endpoint is a preview; use the native endpoint for production features.
- Regional inference only covers inference execution, not account data.
- Pages for batch and caching were read only as index summaries; details (limits, TTL) unknown.

## Run it locally?
No for the hosted API. Some Mistral models are open-weight and can be self-hosted (for example behind [vLLM](vllm.md)); the docs themselves describe pointing the Vibe Code CLI at a local OpenAI-compatible server.

## Pricing
Checked 2026-12-08 · pricing page: https://docs.mistral.ai/inference/pricing (per-model API rates; the marketing page https://mistral.ai/pricing#api-pricing carries the plan prices and FAQ). Region: global endpoint list price in USD.

Standard tab, USD per 1M tokens (page columns: Input, Cached input, Output):

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| tokens - Mistral Large 4 (flagship Mistral model) | prompt / cache-hit prompt / generated | `$0.7 / 1M input`, `$0.07 / 1M cached input`, `$2.1 / 1M output` | per token | VERIFIED | https://docs.mistral.ai/inference/pricing (accessed 2026-12-08) |
| tokens - Magistral Medium (reasoning) | same | `$2 / 1M input`, cached "-", `$5 / 1M output` | per token | VERIFIED | same |
| tokens - Magistral Small | same | `$0.5` input, `$1.5` output per 1M | per token | VERIFIED | same |
| tokens - Mistral Small 4 | same | `$0.15` input, cached "-", `$0.6` output per 1M | per token | VERIFIED | same |
| tokens - Ministral 3 (14B / 8B / 3B) | same | `$0.2 / $0.2`, `$0.15 / $0.15`, `$0.1 / $0.1` input / output per 1M | per token | VERIFIED | same |
| tokens - Mistral 7B | same | `$0.25` input, `$0.25` output per 1M (cheapest listed text model is Ministral 3 (3B) at `$0.1 / $0.1`) | per token | VERIFIED | same |
| tokens - third-party hosted: GLM-5.4 / GLM 5.3 | same | `$1.4` input, `$0.14` cached, `$4.4` output per 1M | per token | VERIFIED | same |
| tokens - GLM 5.3 Flash | same | `$0.15` input, `$0.03` cached, `$0.5` output per 1M | per token | VERIFIED | same |
| tokens - DeepSeek V4.1 Flash 1017 | same | `$0.3` input, `$0.007` cached, `$1.2` output per 1M | per token | VERIFIED | same |
| pages - OCR 4.1 / OCR 3 | document pages processed | `$4 /1000 Pages` / `$2 /1000 Pages` | per 1,000 pages | VERIFIED | same |
| audio minutes - Voxtral Mini Transcribe 3 / Small Transcribe 3 / Mini Transcribe Realtime 3 | transcribed audio | `$0.0035 /Min`, `$0.004 /Min`, `$0.008 /Min` | per minute | VERIFIED | same |
| audio minutes in + tokens out - Voxtral Small | audio understanding | `$0.004 /Min` input, `$0.3` output per 1M tokens | per minute / token | VERIFIED | same |
| characters - Voxtral Mini TTS 3 | text-to-speech | `$13 /M Chars` | per 1M characters | VERIFIED | same |
| embedding tokens - Mistral Embed / Codestral Embed | vectorised input | `$0.1` / `$0.15` per 1M tokens | per token | VERIFIED | same |
| moderation - Mistral Moderation 2 | safety classification | "Free" | n/a | VERIFIED | same |
| Timestral time-series models | forecasting | "Self-hosted" (no API price) | n/a | VERIFIED | same |
| Vibe/Le Chat seats (not API) | chat app seat | Pro `$14.99/mo`; Team `$24.99/user/mo` ("$50/mo" minimum shown with "Users"); Enterprise "Contact Sales"; students `$5.99 / month` | per month | VERIFIED | https://mistral.ai/pricing (accessed 2026-12-08) |

**Modifiers:**
- Batch: "Batch processing, for high-volume work, reduces the price by 50%" (FAQ text; per-model Batch tab exists, its numbers are JS-rendered and not read). VERIFIED text, https://mistral.ai/pricing.
- Cached input: "cached input tokens reduce input cost by up to 90% for repeated prompts" - e.g. Mistral Large 4 `$0.07` vs `$0.7` (90% off, CALCULATED 1 - 0.07/0.7); models with "-" have no cached rate listed. No cache-write fee shown.
- Regional inference: "Choose global or EU inference endpoints for supported models with regional data processing." Label "Regional inference (+10%)". VERIFIED https://docs.mistral.ai/inference/pricing.
- Priority tier: a "Priority" tab exists; "Send completion requests with Priority Tier for priority queueing ... review access, quotas and billing" (docs index, https://docs.mistral.ai/llms.txt). Rate not read (UNVERIFIED).
- Tool APIs: "tool APIs are priced per call" (mistral.ai FAQ); per-call rates not read (UNVERIFIED). Fine-tuning rates: UNVERIFIED (not on pages read). Long-context surcharge: none found.
- "Extend usage with PAYG credits: Keep going past your plan limit by paying only for what you use beyond it at API rate." (Vibe plans).

**Free tier and credits:** "Does Mistral have a free plan? Yes ... limited access to Vibe ... you also get access to Mistral Studio." API free-tier token limits not stated on the pages read (UNVERIFIED). Mistral Moderation 2 is "Free".

**Tier gates:** Enterprise (contact sales): "custom SLAs, dedicated support, and private deployments", Audit logs, SAML SSO, White label, custom models. Team: "Domain name verification", "Data export", "Up to 30GB of storage /user". Model training: "Opt-out available" on Free/Pro/Team, "Opt-out" on Enterprise (columns as rendered). Priority Tier has "access" conditions (UNVERIFIED).

**Limits that act like prices:** Plan usage is "Subject to fair usage limits"; API rate-limit tiers not read (UNVERIFIED).

**Idle / hidden costs:** None for serverless (pure usage). Regional inference +10%. Self-hosting terms differ per model licence - see [Mistral models](mistral-models.md).

**Price history (last 12 months):** VERIFIED-ARCHIVE, input / output per 1M tokens. From https://mistral.ai/pricing: 2025-12-09 | Mistral Large 3 $0.5 / $1.5; Mistral Medium 3 $0.4 / $2 | http://web.archive.org/web/20251209011005/https://mistral.ai/pricing ; 2026-06-10 | Large 3 $0.5 / $1.5 (unchanged); Medium 3.5 $1.5 / $7.5 (new, replaces Medium 3 at $0.4 / $2); Small 4 $0.1 / $0.3 | http://web.archive.org/web/20260610205726/https://mistral.ai/pricing ; 2026-09-09 | page text says "Mistral Large costs $0.5 /M tokens in and $1.5 /M tokens out. Batch processing ... reduces the price by 50%" | http://web.archive.org/web/20260909062153/https://mistral.ai/pricing . From https://docs.mistral.ai/inference/pricing (only captures 2026-08-13 and 2026-09-09 exist): Large 3 $0.5 / $1.5 (cached $0.05), Medium 3.5 $1.5 / $7.5 (cached $0.15), Small 4 $0.15 / $0.6 (cached $0.015), Codestral $0.3 / $0.9 | http://web.archive.org/web/20260813151414/https://docs.mistral.ai/inference/pricing , http://web.archive.org/web/20260909064244/https://docs.mistral.ai/inference/pricing . Apparent change: Small 4 $0.1 / $0.3 on 2026-06-10 (mistral.ai/pricing) -> $0.15 / $0.6 by 2026-08-13 (docs.mistral.ai/inference/pricing, same as today's page); this compares two different pages, so treat as probable rather than certain. Mistral Large 4 ($0.7 / $2.1, today) was not listed on any archived page read (Large 3 was the flagship through 2026-09-09).

## Sources
- https://docs.mistral.ai/ (accessed 2026-12-08)
- http://web.archive.org/web/20251209011005/https://mistral.ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260610205726/https://mistral.ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260909062153/https://mistral.ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260813151414/https://docs.mistral.ai/inference/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260909064244/https://docs.mistral.ai/inference/pricing (Wayback, accessed 2026-12-08)
- https://docs.mistral.ai/llms.txt (accessed 2026-12-08)
- https://docs.mistral.ai/llms/inference/conversations/chat-completion/llms.txt (accessed 2026-12-08)
- https://docs.mistral.ai/llms/inference/regional-inference/llms.txt (accessed 2026-12-08)
- https://docs.mistral.ai/inference/pricing (accessed 2026-12-08)
- https://mistral.ai/pricing (accessed 2026-12-08)
