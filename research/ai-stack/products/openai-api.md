---
title: OpenAI API (platform)
layer: L7
also_layers: []
role: model-api
operated_by: provider-managed
license: proprietary
maturity: GA (docs read 2026-12-08, https://platform.openai.com/docs/api-reference)
vendor: OpenAI
---
# OpenAI API (platform)
The OpenAI API is OpenAI's hosted developer platform for calling its models over REST (Responses, Chat Completions, Batch, audio, realtime, embeddings, images and more), with keys and billing through the OpenAI dashboard. Developers and product teams use it directly or through SDKs. It is NOT the models (see [GPT models](gpt-models.md), L9) and it is not itself an agent runtime, though the Responses API carries hosted tools that blur the L7/L6 boundary ([OpenAI Responses API](openai-responses-api.md), owned by the agent-platform area). Its Chat Completions shape became the de-facto standard other providers copy ([OpenAI-compatible API](openai-compatible-api.md)).

## Where it sits
- Layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md)
- Runs on: OpenAI-operated infrastructure (also resold on Azure: [Azure AI Foundry Models](azure-ai-foundry-models.md))
- Serves: [L6 agent platforms](../layers/l6-managed-agent-platform.md) such as [Responses API](openai-responses-api.md) and the deprecated [Assistants API](openai-assistants-api.md)
- Speaks: [function calling](function-calling.md), [MCP](mcp.md) (remote MCP tool)
- Alternatives (same layer): [Claude API](anthropic-api.md), [Gemini API](gemini-api.md), [Mistral API](mistral-api.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| API shapes | Responses API (recommended for new projects) and Chat Completions (still supported); API reference also lists Conversations, Items and a beta multi-agent Responses | VERIFIED | https://platform.openai.com/docs/guides/migrate-to-responses.md (2026-12-08) ; https://platform.openai.com/docs/api-reference (2026-12-08) |
| Whose models | OpenAI's own models (GPT family, examples in docs use gpt-5.x / gpt-6.x names); no third-party models seen in the pages read | VERIFIED (docs examples) | https://platform.openai.com/docs/guides/tools.md (2026-12-08) |
| Hosted tools | web search, file search, computer use, code interpreter, image generation, remote MCP servers; tool_search only on gpt-5.4 and later | VERIFIED | https://platform.openai.com/docs/guides/migrate-to-responses.md ; https://platform.openai.com/docs/guides/tools.md (2026-12-08) |
| Statefulness | `store: true` keeps turn-to-turn state; encrypted reasoning for stateless use | VERIFIED | https://platform.openai.com/docs/guides/migrate-to-responses.md (2026-12-08) |
| Batch | Batch API: 50% discount, 24-hour turnaround, separate queued-token limits; endpoints /v1/responses and /v1/chat/completions (list as read) | VERIFIED | https://platform.openai.com/docs/guides/batch.md (2026-12-08) |
| Caching | Prompt caching is documented; vendor says Responses gives 40-80% better cache utilization in internal tests | MARKETING (internal-test claim) | https://platform.openai.com/docs/guides/migrate-to-responses.md (2026-12-08) |
| Agents | Docs nav now shows an "Agents" section ("persistent agents on hosted infrastructure") and an Agents API; details not read | UNVERIFIED | https://platform.openai.com/docs/api-reference (2026-12-08) |
| Regions / data residency | Not read | unknown | - |

## Limits and gotchas
- Assistants API is the older stateful shape; see [its page](openai-assistants-api.md) for deprecation status (not re-verified here).
- Docs are moving to developers.openai.com; platform.openai.com still serves them.
- Hosted tools are only available on the Responses side; the migrate table compares both APIs but its cells were empty in the fetched markdown.

## Run it locally?
No. Hosted only. For a self-hosted OpenAI-shaped endpoint use an [L8 server](../layers/l8-inference-server.md) such as [vLLM](vllm.md).

## Pricing
Checked 2026-12-08 · pricing page: https://platform.openai.com/docs/pricing (markdown: https://platform.openai.com/docs/pricing.md). USD, global/default processing. Prices per 1M tokens. "Short context: ≤272K input tokens. Long context: >272K input tokens." (verbatim). Pricing is per model; the gpt-6.x/5.6 families are named astra / sol / terra / luna on the page.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| input tokens - gpt-6.2-astra (flagship) | prompt/context processed | $8.00 / 1M input tokens (long: $16.00) | per token | VERIFIED | https://platform.openai.com/docs/pricing.md (2026-12-08) |
| output tokens - gpt-6.2-astra | generated text incl. reasoning tokens (see note) | $40.00 / 1M output tokens (long: $60.00) | per token | VERIFIED | same |
| cached input - gpt-6.2-astra | prompt-cache read | $0.40 / 1M cached input tokens (long: $0.80) | per token | VERIFIED | same |
| cache write 30m / 12h - gpt-6.2-astra | writing a prompt-cache entry with a chosen lifetime | $10.00 / 1M (30m write), $20.00 / 1M (12h write) (long: $20.00 / $40.00) | per token | VERIFIED | same |
| input / output / cached - gpt-6.2-sol (mid) | same as above | $2.00 in / $10.00 out / $0.10 cached per 1M tokens; 30m write $2.50, 12h write $5.00; long: $4.00 / $15.00 / $0.20 | per token | VERIFIED | same |
| input / output / cached - gpt-6.1-terra | same | $1.00 / $5.00 / $0.05 per 1M tokens; 30m write $1.25, 12h write $2.50; long: $2.00 / $7.50 / $0.10 | per token | VERIFIED | same |
| input / output / cached - gpt-6-luna (cheapest current gpt-6 text model) | same | $0.10 / $0.50 / $0.01 per 1M tokens; 30m write $0.125, 12h write $0.25; long: $0.20 / $0.75 / $0.02 | per token | VERIFIED | same |
| input / output / cached - gpt-5-nano (older, still listed, cheaper) | same | $0.05 / $0.40 / $0.005 per 1M tokens | per token | VERIFIED | same |
| older rows (gpt-5.4-mini $0.75/$4.50; gpt-4.1 $2.00/$8.00; gpt-4o $2.50/$10.00; o3 $2.00/$8.00; o3-pro $20.00/$80.00; gpt-5.5-pro $30.00/$180.00) | same | input/output per 1M tokens as listed | per token | VERIFIED | same |
| web search tool call | each web-search call | $10.00 / 1k calls (+ search content tokens at model rates); preview, non-reasoning models: $25.00 / 1k calls, content tokens free | per call | VERIFIED | same |
| Hosted Shell / Code Interpreter container | container session time | "1 GB $0.03, 4 GB $0.12, 16 GB $0.48, 64 GB $1.92 per 20-minute session per container" | "billed by the minute, with a 5-minute minimum per session" | VERIFIED | same |
| file search storage | vector-store bytes stored | $0.10 / GB per day, 1 GB free | per GB-day | VERIFIED | same |
| file search tool call | each file-search call | $2.50 / 1k calls (Responses API only) | per call | VERIFIED | same |
| ChatKit file/image upload storage | stored uploads | $0.10 / GB-day, 1 GB free per account per month | per GB-day | VERIFIED | same |
| image tokens - gpt-image-2 (also 2.5/2.6 variants, same rates) | image input/output | image: $8.00 in / $30.00 out / $2.00 cached per 1M tokens; text input $5.00 / 1M, cached $1.25 | per token | VERIFIED | same |
| realtime audio tokens - gpt-realtime-2.1 | speech in/out | audio $32.00 in / $64.00 out / $0.40 cached per 1M; text $4.00 in / $24.00 out; image input $5.00 | per token | VERIFIED | same |
| GPT-Live voice session | seconds of voice session | gpt-live-1.1: $0.05 / minute active, $0.02 / minute standby; "bills voice sessions per second" | per second | VERIFIED | same |
| transcription | audio minutes | gpt-transcribe $0.0045 / minute; gpt-4o-transcribe $0.006 / minute; Whisper $0.006 / minute; gpt-live-transcribe $0.017 / minute | per minute | VERIFIED | same |
| TTS | characters | tts-1 $15.00 / 1M characters; tts-1-hd $30.00 / 1M characters; gpt-4o-mini-tts $12.00 / 1M audio output tokens + $0.60 / 1M text input | per character/token | VERIFIED | same |
| embeddings | input tokens | text-embedding-3-small $0.02 / 1M; text-embedding-3-large $0.13 / 1M; ada-002 $0.10 / 1M | per token | VERIFIED | same |
| moderation | n/a | omni-moderation-latest: Free | - | VERIFIED | same |
| fine-tuning (closed to new users) | training tokens + hosted inference | gpt-4.1: $25.00 / 1M training tokens, inference $3.00 in / $12.00 out / $0.75 cached; gpt-4.1-mini: $5.00 training, $0.80 / $3.20 / $0.20 | per token | VERIFIED | same |

**Modifiers:**
- Batch: 50% below Standard on the listed models, e.g. gpt-6.2-astra $4.00 in / $20.00 out / $0.20 cached per 1M tokens; gpt-6-luna $0.05 / $0.25 / $0.005 (VERIFIED, pricing.md). 24-hour turnaround per the Capabilities table above. Cached-input and cache-write rates are also halved on batch rows.
- Flex: ~50% below Standard (gpt-6-astra $5.00 / $25.00; gpt-6.1-sol $1.00 / $5.00; gpt-6-luna $0.05 / $0.25). Page note: "Flex remains available on the models listed here as we wind down the beta. We won't be adding Flex to new models." Flex has no gpt-6.2 rows (VERIFIED).
- Fast mode (renamed from Priority on 2026-07-30): 2x Standard, e.g. gpt-6.2-astra $16.00 in / $80.00 out / $0.80 cached per 1M; gpt-6.2-sol $4.00 / $20.00 (VERIFIED).
- Ultrafast: gpt-6.2-astra promo $24.00 in / $120.00 out per 1M (3x Standard) until 2027-02-28, then list $48.00 / $240.00 (6x) from 2027-03-01; gpt-6.2-sol $6.00 / $30.00 promo then $12.00 / $60.00; gpt-6-astra $60.00 / $300.00; gpt-6.1-sol $12.00 / $60.00 (VERIFIED). Page text: "For GPT-6.2 Astra and GPT-6.2 Sol, Ultrafast costs 3 times the Standard rate through February 28, 2027, and 6 times the Standard rate starting March 1, 2027 (Pacific time)."
- Long context: input >272K tokens switches the whole request to the long-context columns (about 2x input, 1.5x output on gpt-6.2-astra: $16.00 / $60.00) (VERIFIED; whole-request application is CALCULATED reading of the "Long context" columns, not stated).
- Background discounted windows: "model token rates for eligible background requests are 30% below Standard for the 2-hour completion window and 40% below Standard for the 8-hour completion window" (GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna) (VERIFIED).
- Cache: two paid cache-write rates (30m, 12h) on gpt-6.x/5.6 models; older models show only a cached-input read rate (VERIFIED).
- Regional processing (data residency) and FedRAMP endpoints: "charged a 10% uplift for models released on or after March 5, 2026" (VERIFIED). Private Inference: "40% uplift on the model's standard token rates"; contact your OpenAI account team (contact sales).
- Reasoning tokens: billed as output tokens (standard OpenAI behaviour; not restated on the pricing page text read) - UNVERIFIED on this page.
- Tool tokens: "Tokens used for built-in tools are billed at the chosen model's per-token rates." For gpt-4o-mini / gpt-4.1-mini non-preview web search, content is "a fixed block of 8,000 input tokens per call" (VERIFIED).

**Free tier and credits:** Rate-limits page lists a "Free" tier with "$100 / month" usage limit, available to users "in an allowed geography" (VERIFIED, https://platform.openai.com/docs/guides/rate-limits.md, 2026-12-08). Whether free-tier models include current gpt-6.x was not read - UNVERIFIED. No free credit grant seen.

**Tier gates:** Usage tiers (monthly spend limits): Free $100 / month; Build ($5 total credit purchases) $500 / month; Launch ($100) $5,000 / month; Grow ($500) $200,000 / month (VERIFIED). Scale Tier (enterprise, "more predictable capacity") and Reserved Tier ("For GPT-5.6 and later models") are enterprise capacity products - price not published, contact sales. Private Inference, FedRAMP endpoints: contact account team. Trusted-access models (gpt-6-cyber $20.00 / $100.00; gpt-6-rosalind $10.00 / $50.00) need program access (VERIFIED rates). ZDR/SSO/audit logs not on the pricing page - not checked.

**Limits that act like prices:** Build tier, models Astra/Sol/Terra: 5,000 RPM, 1,000,000 TPM (first table rows read; other tiers not transcribed here). Monthly usage limit per tier above is a hard cap on spend. Batch has separate queued-token limits (per capabilities row). Fine-tuning: "Fine-tuning is closed to new users"; no new self-serve jobs for any org from 2026-12-15 (https://platform.openai.com/docs/deprecations.md, 2026-12-08).

**Idle / hidden costs:** file search vector storage $0.10 / GB-day past 1 GB free accrues while idle; ChatKit upload storage same; containers have 5-minute minimum; GPT-Live standby $0.02 / minute while a session is open; web-search/file-search content tokens billed on top of per-call fee; Fast/Ultrafast multipliers apply to cache rates too.

**Price history (last 12 months):** VERIFIED-ARCHIVE (https://openai.com/api/pricing/, text read from raw snapshots): 2025-12-11 | flagship listed as GPT-5.1 Input $1.250 / Cached $0.125 / Output $10.000 per 1M; GPT-5 mini $0.250 / $0.025 / $2.000; GPT-5 nano $0.050 / $0.005 | http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/ . 2026-03-08 | flagship listed as GPT-5.4 $2.50 / $0.25 / $15.00 per 1M (page note: "standard processing rates for context lengths under 270K"); GPT-5 mini unchanged at $0.250 / $0.025 / $2.000 | http://web.archive.org/web/20260308192816/https://openai.com/api/pricing/ . Unchanged between both snapshots: GPT-4.1 fine-tuning $3.00 in / $0.75 cached / $12.00 out / $25.00 training per 1M; GPT-4.1 mini fine-tuning $0.80 / $0.20 / $3.20 / $5.00 training (same as today). Batch API "Save 50% on inputs and outputs ... over 24 hours" on 2025-12-11 (same 50% as today). The gpt-6.x lineup (current rates above) was not on the 2025-12-11 or 2026-03-08 pages. Snapshots 2026-06-10 and 2026-09-09 of openai.com/api/pricing/ contain no rendered prices (14 KB shell / empty), and platform.openai.com/docs/pricing(.md) has no price-bearing snapshot (the 2025-12-09 capture is a 7.7 KB JavaScript shell; pricing.md has no snapshot), so the exact dates the gpt-6.x prices appeared are not determinable from Wayback. Notable dated changes read on the live page: Priority processing renamed Fast mode 2026-07-30; Ultrafast 3x to 6x step on 2027-03-01 (scheduled). Wayback has about 40 distinct captures of https://platform.openai.com/docs/pricing between 2025-12-03 and 2026-10-29 (CDX list), but the oldest snapshot read (http://web.archive.org/web/20251209122507/https://platform.openai.com/docs/pricing, 7.7 KB) is a JavaScript shell with no price table, so no old rate was read (not checked beyond that; no change claimed). Notable dated changes read on the live page: Priority processing renamed Fast mode 2026-07-30; Ultrafast 3x to 6x step on 2027-03-01 (scheduled).

## Sources
- https://platform.openai.com/docs/pricing.md (accessed 2026-12-08)
- https://platform.openai.com/docs/guides/rate-limits.md (accessed 2026-12-08)
- https://platform.openai.com/docs/deprecations.md (accessed 2026-12-08)
- https://platform.openai.com/docs/api-reference (accessed 2026-12-08)
- https://platform.openai.com/docs/guides/migrate-to-responses.md (accessed 2026-12-08)
- https://platform.openai.com/docs/guides/tools.md (accessed 2026-12-08)
- https://platform.openai.com/docs/guides/batch.md (accessed 2026-12-08)
- http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/ (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260308192816/https://openai.com/api/pricing/ (Wayback, accessed 2026-12-08)
