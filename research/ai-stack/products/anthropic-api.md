---
title: Claude API (Anthropic API / Claude Developer Platform)
layer: L7
also_layers: []
role: model-api
operated_by: provider-managed
license: proprietary
maturity: GA (current docs "Claude Platform Docs", read 2026-12-08, https://docs.claude.com/en/api/overview)
vendor: Anthropic
---
# Claude API (Anthropic API / Claude Developer Platform)
The Claude API is Anthropic's own hosted REST API (`https://api.anthropic.com`) for calling Claude models. Developers sign up via the Claude Console and authenticate with API keys. The docs now call it "the Claude API" and the docs site "Claude Platform Docs" (older names: Anthropic API, Claude Developer Platform; the docs still serve under docs.claude.com). It is NOT the models themselves (see [Claude models](claude-models.md), L9) and it is NOT an agent platform, although Anthropic also runs a separate beta Managed Agents API on the same host ([Claude Managed Agents](claude-managed-agents.md), L6).

## Where it sits
- Layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md)
- Runs on: Anthropic-operated infrastructure (not disclosed in the docs read)
- Serves: [L6 agent platforms](../layers/l6-managed-agent-platform.md) and application code; speaks its own Messages API plus an OpenAI-SDK compatibility layer ([OpenAI-compatible API](openai-compatible-api.md))
- Same models are also sold by clouds: [Amazon Bedrock](amazon-bedrock.md), [Vertex AI](vertex-ai.md), [Azure AI Foundry Models](azure-ai-foundry-models.md)
- Alternatives (same layer): [OpenAI API](openai-api.md), [Gemini API](gemini-api.md), [Mistral API](mistral-api.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| API shapes | Own Messages API `POST /v1/messages`; also Token Counting, Models, Files, Skills APIs | VERIFIED | https://docs.claude.com/en/api/overview (2026-12-08) |
| OpenAI-compatible | OpenAI SDK works against the Claude API by changing base URL, key and model; docs call it for testing/comparison, "not ... long-term or production-ready" | VERIFIED | https://docs.claude.com/en/api/openai-sdk (2026-12-08) |
| Models | Claude only: Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5 (1M context, 128K max output listed) | VERIFIED | https://docs.claude.com/en/docs/about-claude/models/overview (2026-12-08) |
| Server tools | Run on Anthropic infrastructure: web_search, web_fetch, code_execution, tool_search; client tools (bash, text_editor) run in your app | VERIFIED | https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview (2026-12-08) |
| Batch | Message Batches API, `POST /v1/messages/batches`, 50 percent cost reduction | VERIFIED | https://docs.claude.com/en/api/overview (2026-12-08) |
| Prompt caching | `cache_control` automatic or explicit breakpoints, 5-minute or 1-hour TTL | VERIFIED | https://docs.claude.com/en/docs/build-with-claude/prompt-caching (2026-12-08) |
| Files | Files API for upload and reuse across calls | VERIFIED | https://docs.claude.com/en/api/overview (2026-12-08) |
| Other clouds | Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed and Google managed), Amazon Bedrock, Microsoft Foundry; feature availability varies | VERIFIED | https://docs.claude.com/en/api/overview (2026-12-08) |
| Regions / data residency | Not read on the pages fetched | unknown | - |

## Limits and gotchas
- Cloud-platform feature parity differs; the beta features come first on the direct API, per platform pages (not read).
- The OpenAI layer omits native features such as PDF, citations, thinking and prompt caching per the vendor.
- Pricing listed: Opus 5.5 $4 in / $20 out per MTok; Fable 5.2 $8 / $40 (docs page, 2026-12-08).
- Managed Agents, Agents, Sessions and Environments APIs are beta.

## Run it locally?
No. It is a hosted API. Claude weights are not distributed; use a cloud platform listed above for private networking.

## Pricing
Checked 2026-12-08 · pricing page: https://docs.claude.com/en/docs/about-claude/pricing (redirects to https://platform.claude.com/docs/en/about-claude/pricing)

Token rates, Claude API (first-party), global routing, USD, base (non-batch) prices. Quoted from the model-pricing table: "Claude Fable 5.2 | $8 / MTok | $10 / MTok | $16 / MTok | $0.20 / MTok | $40 / MTok" (columns: base input, 5m cache write, 1h cache write, cache hit, output).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| input tokens - Claude Fable 5.2 (flagship) | prompt text/images sent | $8 / 1M input tokens | per token; 1M context at one rate | VERIFIED | https://docs.claude.com/en/docs/about-claude/pricing (2026-12-08) |
| output tokens - Claude Fable 5.2 | generated text incl. thinking | $40 / 1M output tokens | per token | VERIFIED | same |
| 5m cache write / 1h cache write / cache hit - Fable 5.2 | storing / re-reading a prompt prefix | $10 / 1M, $16 / 1M, $0.20 / 1M tokens | per token | VERIFIED | same |
| input / output - Claude Opus 5.5 | prompt / generation | $4 / 1M input tokens; $20 / 1M output tokens | per token | VERIFIED | same |
| 5m / 1h write, hit - Opus 5.5 | cache | $5 / 1M; $8 / 1M; $0.20 / 1M tokens | per token | VERIFIED | same |
| input / output - Claude Sonnet 5.5 (mid) | prompt / generation | $2 / 1M input tokens; $10 / 1M output tokens | per token | VERIFIED | same |
| 5m / 1h write, hit - Sonnet 5.5 | cache | $2.50 / 1M; $4 / 1M; $0.10 / 1M tokens | per token | VERIFIED | same |
| input / output - Claude Haiku 5.5, prompt up to 100,000 tokens (cheapest current) | prompt / generation | $0.10 / 1M input tokens; $0.50 / 1M output tokens | per request, by prompt length | VERIFIED | same |
| 5m / 1h write, hit - Haiku 5.5 (up to 100k) | cache | $0.125 / 1M; $0.20 / 1M; $0.01 / 1M tokens | per token | VERIFIED | same |
| input / output - Haiku 5.5, prompt over 100,000 tokens | long prompt | $0.50 / 1M input tokens; $2.50 / 1M output tokens (writes $0.625 / 1M and $1 / 1M, hit $0.05 / 1M) | whole request repriced | VERIFIED | same |
| older still-listed models | - | Haiku 4.5 $1 in / $5 out per 1M; Sonnet 4.6 $3 / $15; Opus 4.6-5 $5 / $25 (Opus 5.5 is cheaper than Opus 5); Fable 5.1 and Fable 5 $10 / $50; Mythos 5.2 $8 / $40 ("limited availability") | per token | VERIFIED | same |
| web search tool | live search calls | $10 USD per 1,000 searches, plus tokens for results; failed search not billed | per search | VERIFIED | same |
| web fetch tool | URL fetch | "no additional charges" beyond tokens (typical page 10 kB ~2,500 tokens; PDF 500 kB ~125,000 tokens) | tokens only | VERIFIED | same |
| code execution container time | sandboxed code | $0.05 USD per hour, per container, after 1,550 free hours/org/month | minimum 5 minutes; free when used with web_search_20260209 / web_fetch_20260209 or later | VERIFIED | same |
| tool-use system prompt tokens | tools parameter overhead | Opus 5.5, Sonnet 5.5, Haiku 5.5: 286 tokens (auto, none); Haiku 5.5 406 tokens (any, tool); Sonnet 4.6 497 / 589; Haiku 4.5 496 / 588 | added to input every request with tools | VERIFIED | same |
| bash / text editor / computer / browser tool definitions | tool schema tokens | bash 325 tokens (4.7+) ; text editor 974 tokens (4.7+); computer toolset ~4,500 tokens; browser toolset ~6,600 tokens | input tokens, billed at model input rate | VERIFIED | same |
| managed agent session runtime | running-status time (see [Claude Managed Agents](claude-managed-agents.md)) | $0.08 USD per session-hour | to the millisecond, only while status `running` | VERIFIED | same |

**Modifiers:**
- Batch API: "50 percent discount on both input and output tokens" - Fable 5.2 $4 / 1M input, $20 / 1M output; Opus 5.5 $2 / $10; Sonnet 5.5 $1 / $5; Haiku 5.5 (up to 100k) $0.05 / $0.25, (over 100k) $0.25 / $1.25 (all per 1M tokens). Stacks with caching. VERIFIED, same URL.
- Prompt caching multipliers: "5-minute cache write 1.25x base input price", "1-hour cache write 2x base input price", read 0.1x on most models; Fable 5.2/5.1 and Mythos read 0.025x, Opus 5.5 and Sonnet 5.5 read 0.05x. Break-even: one read for 5m, two reads for 1h. VERIFIED.
- Long context: "Claude 4.6 and later models (except Claude Haiku 5.5) ... include the full 1M token context window at standard pricing." Haiku 5.5 is the exception: over 100,000 tokens (cache reads and writes count) the higher rates above apply, per request. VERIFIED.
- Data residency: `inference_geo: "us"` is a 1.1x multiplier "on all token pricing categories, including input tokens, output tokens, cache writes, and cache reads"; global is default; Claude 4.6+ only. VERIFIED.
- Fast mode (Fable 5.2, Mythos 5.2, Opus 5.5, Opus 5): Fable 5.2 $16 / 1M input, $80 / 1M output; Opus 5.5 $8 / $40; Opus 5 $10 / $50; up to 2.5x output speed; not available with Batch; stacks with caching and residency. VERIFIED.
- Thinking tokens: counted in output (standard output rate; not separately itemised on the pricing page - UNVERIFIED on this page).
- Tokenizer: Claude 4.7 and later "produces approximately 30% more tokens for the same text" - same text can cost more tokens than on older models. VERIFIED.
- Cloud variants: Bedrock and Vertex "Regional and multi-region endpoints include a 10 percent premium over global endpoints"; Claude Platform on AWS / Microsoft Foundry bill via Claude Consumption Units at $0.01 USD per CCU. VERIFIED.

**Free tier and credits:** "The Claude API has no free tier or self-serve trial, and new accounts don't include free credits." Minimum credit purchase $5 USD. Max/Ultra/Team plans can claim monthly API credits. Code execution: 1,550 free hours per org per month. VERIFIED.

**Tier gates:** Limited-availability models (Mythos) only for organizations verified via Anthropic's verification programs (e.g. Cyber Verification Program). Custom rate limits, volume discounts, dedicated support, custom terms are enterprise ("contact sales"). Fast mode needs Start/Build/Scale tier (not Evaluation). Zero data retention / SSO / audit logs: not on the pricing page (UNVERIFIED).

**Limits that act like prices:** Tiers move automatically "based on usage history and account standing" (page names no dollar deposit that unlocks a tier; UNVERIFIED for any deposit amount). Monthly spend caps: Start $500, Build $1,000, Scale $200,000; at the cap "API usage pauses until 00:00 UTC on the first day of the next month". Rate limits per minute (RPM / ITPM / OTPM): Start - Fable 5.2 4,000 / 500,000 / 100,000, Sonnet 5.5 and Opus 5.5 and Haiku 5.5 4,000 / 2,000,000 / 400,000; Build - Fable 5.2 10,000 / 1,500,000 / 300,000, others 10,000 / 5,000,000 / 1,000,000; Scale - Fable 5.2 13,000 / 4,000,000 / 800,000, others 13,000 / 10,000,000 / 2,000,000. Only uncached input plus cache-write tokens count toward ITPM. New orgs may start in an Evaluation tier below these. Ramp limits cap growth speed. VERIFIED (https://docs.claude.com/en/api/rate-limits.md, 2026-12-08).

**Idle / hidden costs:** Tool definitions add tokens to every request (286-6,600 tokens above); files in a code-execution request bill container time even if the tool is not called; search results count as input tokens in later turns; Haiku 5.5 requests over 100,000 tokens reprice entirely; no idle or storage fee found for tokens. Prompt cache storage is only the write/read multipliers.

**Price history (last 12 months):** The page itself states Sonnet 5's introductory $2 / $10 pricing "is now the standard price. The previously scheduled increase to $3/$15 ... on September 1, 2026 will not occur." (VERIFIED, current page). VERIFIED-ARCHIVE (https://platform.claude.com/docs/en/about-claude/pricing, per MTok = per 1M tokens, input / 5m write / 1h write / cache hit / output): 2025-12-09 | lineup: Opus 4.5 $5 in / $6.25 5m write / $2.50 batch in / $12.50 batch out; Sonnet 4.5 $3 / $3.75; Haiku 4.5 $1 / $1.25 (batch $0.50 / $2.50), no Opus 4.6 / Sonnet 4.6 yet | http://web.archive.org/web/20251209001552/https://platform.claude.com/docs/en/about-claude/pricing . The docs.claude.com capture of 2025-11-19 (before Opus 4.5 was listed) shows Sonnet 4.5 $3 / $3.75 / $6 / $0.30 / $15, Haiku 4.5 $1 / $1.25 / $2 / $0.10 / $5, Opus 4.1 and 4 $15 / $18.75 / $30 / $1.50 / $75, Haiku 3.5 $0.80 / $4 | http://web.archive.org/web/20251119183815/https://docs.claude.com/en/docs/about-claude/pricing . 2026-03-08 | Opus 4.6 $5 / $6.25 / $10 / $0.50 / $25 and Sonnet 4.6 $3 / $3.75 / $6 / $0.30 / $15 now listed (same rates as the 4.5 generation); Batch Opus 4.6 $2.50 in / $12.50 out, Sonnet 4.6 $1.50 / $7.50, Haiku 4.5 $0.50 / $2.50; "Data residency pricing ... US-only inference via the inference_geo parameter incurs a 1.1x multiplier" | http://web.archive.org/web/20260308001328/https://platform.claude.com/docs/en/about-claude/pricing . 2026-06-08 snapshot is a 1.4 KB shell with no prices (not determinable) | http://web.archive.org/web/20260608233204/https://platform.claude.com/docs/en/about-claude/pricing . 2026-09-09 | lineup Fable 5.1 $10 / $12.50 / $20 / $0.25 / $50 (cache-hit footnote 1; Fable 5 hit $1); Mythos 5.1 same; Opus 5 $5 / $6.25 / $10 / $0.50 / $25; Sonnet 5 $2 / $2.50 / $4 / $0.20 / $10 ("introductory pricing through August 31, 2026, is now the standard price"); Haiku 4.5 $1 / $5; Opus 4.6-4.8 $5 / $25 | http://web.archive.org/web/20260909000250/https://platform.claude.com/docs/en/about-claude/pricing . Comparison with today's page (not a change of the same model, but of the cheapest listed tier): between 2026-09-09 and 2026-12-08, Opus 5.5 $4 / $20 (vs Opus 5 $5 / $25), Sonnet 5.5 $2 / $10 (same as Sonnet 5), and Haiku 5.5 $0.10 / $0.50 (vs Haiku 4.5 $1 / $5) appear; Opus 5.5, Sonnet 5.5, Haiku 5.5 were not listed on 2026-09-09. Exact date of the new-model listings is not determinable (no snapshot between 2026-09-09 and today was read). No change found in Opus/Sonnet/Haiku 4.x list rates across 2025-12-09, 2026-03-08, 2026-09-09.

## Sources
- https://docs.claude.com/en/api/overview (accessed 2026-12-08)
- http://web.archive.org/web/20251119183815/https://docs.claude.com/en/docs/about-claude/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20251209001552/https://platform.claude.com/docs/en/about-claude/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260308001328/https://platform.claude.com/docs/en/about-claude/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260909000250/https://platform.claude.com/docs/en/about-claude/pricing (Wayback, accessed 2026-12-08)
- https://docs.claude.com/en/docs/about-claude/models/overview (accessed 2026-12-08)
- https://docs.claude.com/en/api/openai-sdk (accessed 2026-12-08)
- https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview (accessed 2026-12-08)
- https://docs.claude.com/en/docs/build-with-claude/prompt-caching (accessed 2026-12-08)
- https://docs.claude.com/en/docs/about-claude/pricing (accessed 2026-12-08)
- https://docs.claude.com/en/api/rate-limits (accessed 2026-12-08)
