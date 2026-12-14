---
title: OpenAI Responses API
layer: L7
also_layers: []
role: model-api
operated_by: provider-managed  # OpenAI
license: proprietary (hosted service)
maturity: GA (current primary OpenAI API; docs read 2026-12-08; exact GA date unknown; OpenAI's deprecations notes say it was released March 2025)
vendor: OpenAI
l6_test: boundary
---
# OpenAI Responses API
The Responses API is OpenAI's main model endpoint. You send input items and get output items back, with optional stored state (`store`, Conversations API, `previous_response_id`) and hosted tools that OpenAI executes during the request. It replaced the Assistants API (shut down 2026-08-26) as the way to get hosted tools and server-side state. It is a model API: OpenAI's own comparison table describes it as "Calling models directly or building an agent from scratch", with the loop in your application. It is not a hosted agent platform ([OpenAI Agents API](openai-agents-api.md) is that) and not a framework ([OpenAI Agents SDK](openai-agents-sdk.md) builds on it).

## Where it sits
- Layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md)
- Runs on: [OpenAI API](openai-api.md), [GPT models](gpt-models.md)
- Deploys to: n/a (hosted)
- Speaks: [MCP](mcp.md) (remote MCP tool), [function calling](function-calling.md)
- Alternatives (same layer): [Anthropic API](anthropic-api.md), [Mistral API](mistral-api.md), [Gemini API](gemini-api.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | not met | hosted tools run inside a request, but the guide lists "Where the agent runs: Your application, with optional hosted orchestration" | https://developers.openai.com/api/docs/guides/agents.md (2026-12-08) |
| T2 agent lifecycle as service resource | not met | no agent resource; per the migration guide, model, instructions and tools are passed in each request ("Assistants -> Responses request configuration") | https://developers.openai.com/api/docs/assistants/migration.md (2026-12-08) |
| T3 agent-ops facility beyond inference | met | stored responses, Conversations API (persistent conversation object), background mode, hosted tools | https://developers.openai.com/api/docs/guides/migrate-to-responses.md , .../background.md (2026-12-08) |

Verdict: boundary (L7). It has hosted state and tools but no agent as a deployable resource; the L6 role sits in the Agents API.

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Nothing; you send a request carrying model, instructions and tools | VERIFIED | migration guide (2026-12-08) |
| Hosted tools | web search, file search, remote MCP, computer use, image generation, shell in hosted containers, tool search (gpt-5.4 and later), programmatic tool calling | VERIFIED | https://developers.openai.com/api/docs/guides/tools.md (2026-12-08) |
| Code interpreter | Not seen in the tool list read; status unknown | UNVERIFIED | - |
| State / memory | Responses stored by default; `store: false` disables; Conversations API for persistent conversations; `previous_response_id` chaining | VERIFIED | https://developers.openai.com/api/docs/guides/migrate-to-responses.md (2026-12-08) |
| Background mode | Async long-running requests with `background_options.completion_window` of `soonest`, `2h` (30% below Standard) or `8h` (40% below) | VERIFIED | https://developers.openai.com/api/docs/guides/background.md (2026-12-08) |
| Session isolation / max length | No session concept; hosted shell uses containers; limits unknown | UNVERIFIED | - |
| Identity, A2A, observability | API key and project; agent identity and A2A: unknown | UNVERIFIED | - |
| Pricing unit | Per token (model rates) plus per-tool charges; exact numbers not read | UNVERIFIED | - |
| Regions | unknown (not read) | UNVERIFIED | - |

## Limits and gotchas
- You run the agent loop. For hosted loops use the Agents API.
- Storage on by default; set `store: false` if you need it off. Data controls differ per endpoint.
- Tool-search availability is limited to newer models.

## Run it locally?
No. Hosted by OpenAI; third-party servers implementing a similar shape exist (see [OpenAI-compatible API](openai-compatible-api.md)) but were not checked here.

## Pricing
Checked 2026-12-08 · pricing page: https://platform.openai.com/docs/pricing (markdown: https://platform.openai.com/docs/pricing.md). The endpoint itself has no separate fee: tokens are billed at the model rates on [OpenAI API](openai-api.md) (full per-model table, Batch / Flex / Fast / Ultrafast, long-context and cache-write rates are there). Below are the meters that belong to Responses (hosted tools, state).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| input / output / cached tokens (model rates) | model reading and generating, incl. tool-result tokens | e.g. gpt-6.2-astra $8.00 / 1M input tokens, $40.00 / 1M output tokens, $0.40 / 1M cached input; gpt-6-luna $0.10 / $0.50 / $0.01 per 1M | per token | VERIFIED | https://platform.openai.com/docs/pricing.md (2026-12-08) |
| web search tool call | each web search the model runs | $10.00 / 1k calls + search content tokens at model rates; preview (other models) $25.00 / 1k calls with content tokens free | per call | VERIFIED | same |
| file search tool call | each file-search query | $2.50 / 1k calls ("File search tool call pricing applies to the Responses API only.") | per call | VERIFIED | same |
| file search storage | vector-store data kept | $0.10 / GB per day, 1 GB free | per GB-day | VERIFIED | same |
| Hosted Shell / Code Interpreter container | sandbox container time | "1 GB $0.03, 4 GB $0.12, 16 GB $0.48, 64 GB $1.92 per 20-minute session per container" | "billed by the minute, with a 5-minute minimum per session" | VERIFIED | same |
| image generation tool | image tokens | gpt-image-2: image $8.00 in / $30.00 out per 1M tokens; text input $5.00 / 1M; cached image input applies "only to images generated with the Responses API" | per token | VERIFIED | same |
| computer use, remote MCP, tool search, programmatic tool calling | tool-driven steps | no separate per-call fee on the pricing page; "Tokens used for built-in tools are billed at the chosen model's per-token rates." | per token | VERIFIED (absence on page) | same |

**Modifiers:** Background mode with `completion_window`: "30% below Standard for the 2-hour completion window and 40% below Standard for the 8-hour completion window" for GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna (VERIFIED, pricing.md). Batch 50%, Flex, Fast (2x), Ultrafast, +10% regional / FedRAMP endpoints, +40% Private Inference: see [OpenAI API](openai-api.md). Prompt-cache write rates (30m, 12h) on gpt-6.x also apply.
**Free tier and credits:** none specific to Responses; see OpenAI API (Free usage tier $100 / month limit).
**Tier gates:** same usage tiers as the OpenAI API (Build / Launch / Grow). Hosted tool availability varies by model (tool search only on gpt-5.4 and later, per Capabilities).
**Limits that act like prices:** rate limits per usage tier shared with the OpenAI API (https://platform.openai.com/docs/guides/rate-limits.md, 2026-12-08); no Responses-specific cap read.
**Idle / hidden costs:** `store` defaults on, but the pricing page lists no fee for stored responses or Conversations objects (none found on the page; not confirmed in the docs). File-search vector storage accrues daily past 1 GB free; web-search content tokens add to input tokens; container 5-minute minimum.
**Price history (last 12 months):** shares the OpenAI pricing page; VERIFIED-ARCHIVE (https://openai.com/api/pricing/): 2025-12-11 | flagship GPT-5.1 $1.250 / $0.125 cached / $10.000 per 1M | http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/ -> 2026-03-08 | flagship GPT-5.4 $2.50 / $0.25 / $15.00 per 1M | http://web.archive.org/web/20260308192816/https://openai.com/api/pricing/ . Archived pages do not show per-tool fees; snapshots 2026-06-10 and 2026-09-09 contain no rendered prices, so later changes are not determinable from Wayback. See [OpenAI API](openai-api.md).

## Sources
- https://platform.openai.com/docs/pricing.md (accessed 2026-12-08)
- http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/ (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260308192816/https://openai.com/api/pricing/ (Wayback, accessed 2026-12-08)
- https://platform.openai.com/docs/guides/rate-limits.md (accessed 2026-12-08)
- https://developers.openai.com/api/docs/guides/agents.md (VERIFIED, 2026-12-08)
- https://developers.openai.com/api/docs/guides/migrate-to-responses.md (VERIFIED, 2026-12-08)
- https://developers.openai.com/api/docs/guides/tools.md (VERIFIED, 2026-12-08)
- https://developers.openai.com/api/docs/guides/background.md (VERIFIED, 2026-12-08)
- https://developers.openai.com/api/docs/assistants/migration.md (VERIFIED, 2026-12-08)
