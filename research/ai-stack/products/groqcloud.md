---
title: GroqCloud (Groq API)
layer: L7
also_layers: []
role: model-api
operated_by: provider-managed
license: proprietary
maturity: GA (docs live 2026-12-08; source https://console.groq.com/docs/overview)
vendor: Groq
---
# GroqCloud (Groq API)
GroqCloud is Groq's hosted inference API, serving open-weight models at high speed. Groq's own hardware is the Groq LPU (the docs pages read did not state this, so treat it as background knowledge). Run by Groq. It does NOT own the models it serves (Llama, gpt-oss, Whisper, Qwen and others) and is not a gateway.

Ownership status: on 2025-12-24 Groq announced a non-exclusive inference-technology licensing agreement with Nvidia; Jonathan Ross, Sunny Madra and others join Nvidia; Groq says it "will continue to operate as an independent company" and that "GroqCloud will continue to operate without interruption" (Groq newsroom, VERIFIED, vendor statement). Press-reported price (about $20B) is unconfirmed. Status later in 2026 beyond the Groq page: unknown.

## Where it sits
- Layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md)
- Runs on: Groq LPU (plain text; [L16](../layers/l16-silicon-hardware.md))
- Deploys to: hosted
- Speaks: [OpenAI-compatible API](openai-compatible-api.md)
- Alternatives (same layer): [Cerebras Inference](cerebras-inference.md), [Together AI](together-ai.md), [Fireworks AI](fireworks-ai.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| OpenAI shape | Base URL `https://api.groq.com/openai/v1`; Responses API also; unsupported: `logprobs`, `logit_bias`, `top_logprobs`, `n`>1 | VERIFIED | https://console.groq.com/docs/openai (2026-12-08) |
| Anthropic shape | Not mentioned in pages read | UNVERIFIED | https://console.groq.com/docs/overview (2026-12-08) |
| Whose models | Production: `llama-3.1-8b-instant`, `llama-3.3-70b-versatile`, `openai/gpt-oss-120b`, `openai/gpt-oss-20b`, Whisper v3; previews incl. Qwen | VERIFIED | https://console.groq.com/docs/models (2026-12-08) |
| Speed claim | "~500 tps" for GPT-OSS 120B | MARKETING | https://console.groq.com/docs/models (2026-12-08) |
| Batch | 50% discount vs synchronous; 24h to 7 day window; chat completions and audio endpoints | VERIFIED | https://console.groq.com/docs/batch (2026-12-08) |
| Caching | Automatic prompt caching, 50% off cached input tokens, gpt-oss models only, 2h expiry; does not stack with batch discount | VERIFIED | https://console.groq.com/docs/prompt-caching (2026-12-08) |
| Routing / observability | Not read | UNVERIFIED | n/a |
| Self-hostable / on-prem | Not found | UNVERIFIED | https://console.groq.com/docs/overview (2026-12-08) |

## Limits and gotchas
- Fewer models than broad hosts; several are previews.
- Temperature 0 is converted to 1e-8.
- Corporate situation (Nvidia licence, leadership changes) may affect roadmap; only the Dec 2025 post was read.

## Run it locally?
No. LPU hardware is not sold through this API; run open models locally with [vLLM](vllm.md).

## Pricing
Checked 2026-12-08 · pricing page: https://console.groq.com/docs/models (per-model price column). https://groq.com/pricing now returns a corporate landing page with no rates (fetched 2026-12-08), so the docs table is the primary source.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| input tokens - openai/gpt-oss-120b (flagship, production) | prompt tokens sent | `$0.33 input` per 1M tokens (page text: "$0.33 input$0.71 output") | per token | VERIFIED | https://console.groq.com/docs/models (accessed 2026-12-08) |
| output tokens - openai/gpt-oss-120b | generated tokens | `$0.71 output` per 1M tokens | per token | VERIFIED | same |
| input / output tokens - openai/gpt-oss-20b (cheapest production text model with a public price) | prompt / generated tokens | `$0.17 input` / `$0.36 output` per 1M tokens | per token | VERIFIED | same |
| input / output tokens - qwen/qwen3.8-27b (preview) | prompt / generated tokens | `$0.80 input` / `$4.00 output` per 1M tokens | per token; preview, "may be discontinued at short notice" | VERIFIED | same |
| tokens - llama-3.1-8b-instant, llama-3.3-70b-versatile | prompt / generated tokens | "ContactSales" (marked Enterprise) | n/a | VERIFIED | same |
| tokens - meta-llama/llama-prompt-guard-2-22m / 86m (preview) | safety classification of a prompt | `$0.03 input$0.03 output` / `$0.04 input$0.04 output` per 1M tokens | per token | VERIFIED | same |
| audio hours - whisper-large-v3 / whisper-large-v3-turbo | speech-to-text audio duration | `$0.111 per hour` / `$0.04 per hour` | per hour of audio (minimum billed length not stated on page) | VERIFIED | same |
| characters - canopylabs/orpheus-v1-english / orpheus-arabic-saudi (preview) | text-to-speech input characters | `$22.00 per 1M characters` / `$40.00 per 1M characters` | per character | VERIFIED | same |

**Modifiers:**
- Batch: "50% lower cost", 24-hour to 7-day window; chat (text and vision), audio transcription and translation; models gpt-oss-20b/120b, llama-3.3-70b, llama-3.1-8b, llama-guard-4-12b, whisper. "The batch discount does not stack with prompt caching discounts. All batch tokens are billed at the 50% batch rate regardless of cache status." Expired batches: "You are only charged for successfully completed requests". VERIFIED https://console.groq.com/docs/batch (2026-12-08).
- Prompt cache: "There is a 50% discount for cached input tokens"; "no additional fees"; automatic; supported only gpt-oss-20b, gpt-oss-120b, gpt-oss-safeguard-20b; expires "after 2 hours without use"; "Pricing discount will only apply on successful cache hits." No cache-write fee. Cached tokens also do not count toward rate limits. VERIFIED https://console.groq.com/docs/prompt-caching (2026-12-08).
- Flex tier: `"service_tier": "flex"`; "Pricing matches the on-demand tier"; "10x higher rate limits"; paid customers only; fails fast with status 498 `capacity_exceeded` when capacity is short. VERIFIED https://console.groq.com/docs/flex-processing (2026-12-08).
- Long-context surcharge, regional uplift, priority tier: none found on the pages read. Built-in tool fees (browser search, code execution for gpt-oss): UNVERIFIED (not read).

**Free tier and credits:** The rate-limits page states base limits per model, e.g. openai/gpt-oss-120b `30 RPM, 1K RPD, 8K TPM, 200K TPD`; the page says these are "the base limits for the Developer plan" and says "Upgrade to Developer plan to access higher limits, Batch and Flex processing". A free plan with no card is implied but its name and credit amount are not stated on these pages (UNVERIFIED). https://console.groq.com/docs/rate-limits (2026-12-08).

**Tier gates:** Batch and Flex require the paid Developer plan (quoted above). Llama 3.1 8B, Llama 3.3 70B, MiniMax M2.7 and Muse Spark Open are marked "Enterprise" with "ContactSales" pricing. Developer-plan limits (models table): `250K TPM 1K RPM` for gpt-oss-120b/20b and qwen3.8-27b; `150K TPM 1K RPM` for gpt-oss-safeguard-20b; `200K ASH 300 RPM` for whisper-large-v3. Developer plan monthly fee: not stated on the pages read (UNVERIFIED). Higher limits "for select workloads and enterprise use cases". SSO/ZDR/private networking: not read (UNVERIFIED).

**Limits that act like prices:** Rate limits are per organisation, measured in RPM/RPD/TPM/TPD/ASH/ASD and optionally separate ITPM/OTPM; "You can hit any limit type depending on which threshold you reach first"; breaching returns HTTP 429 (hard cap, no overage billing mentioned). Note the two Groq pages differ: the models table shows 250K TPM for Developer, the rate-limits table shows 8K TPM for gpt-oss-120b as "base limits" (the exact limits are on the console limits page, behind login). VERIFIED docs, discrepancy flagged.

**Idle / hidden costs:** No idle billing (pure per-token). Batch input/output files kept "up to 30 days" (no storage fee mentioned). Reasoning tokens for gpt-oss: whether billed as output not stated on pages read (UNVERIFIED). No egress fee found.

**Price history (last 12 months):** VERIFIED-ARCHIVE (https://groq.com/pricing, per 1M tokens, input / output): no change found across 2025-12-06, 2026-03-08, 2026-06-09 and 2026-08-04 in gpt-oss-120b ($0.15 uncached input, $0.075 cached input, $0.60 output) or Llama 3.3 70B Versatile ($0.59 / $0.79) | http://web.archive.org/web/20251206224504/https://groq.com/pricing , http://web.archive.org/web/20260308235915/https://groq.com/pricing , http://web.archive.org/web/20260609055431/https://groq.com/pricing , http://web.archive.org/web/20260804151728/https://groq.com/pricing . Other rows: Qwen3 32B $0.29 / $0.59 (2025-12-06, 2026-03-08 and 2026-06-09); Kimi K2-0905 $1.00 / $3.00 (2025-12-06 and 2026-03-08); by 2026-08-04 Qwen 3.6 27B $0.60 / $3.00 is listed and Llama 3.1 8B Instant is still priced $0.05 / $0.08 (so the "ContactSales" listing seen today began after 2026-08-04; exact date not determinable). The 2025-12-06 capture's Llama 3.1 8B price was not isolated.

## Sources
- https://console.groq.com/docs/overview (2026-12-08)
- http://web.archive.org/web/20251206224504/https://groq.com/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260308235915/https://groq.com/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260609055431/https://groq.com/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260804151728/https://groq.com/pricing (Wayback, accessed 2026-12-08)
- https://console.groq.com/docs/openai (2026-12-08)
- https://console.groq.com/docs/models (2026-12-08)
- https://console.groq.com/docs/batch (2026-12-08)
- https://console.groq.com/docs/prompt-caching (2026-12-08)
- https://groq.com/newsroom/groq-and-nvidia-enter-non-exclusive-inference-technology-licensing-agreement-to-accelerate-ai-inference-at-global-scale (2026-12-08)
- https://console.groq.com/docs/rate-limits (accessed 2026-12-08)
- https://console.groq.com/docs/flex-processing (accessed 2026-12-08)
- https://groq.com/pricing (accessed 2026-12-08; landing page, no rates)
