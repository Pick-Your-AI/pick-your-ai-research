---
title: Vercel AI SDK
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (Apache-2.0)
maturity: GA
vendor: Vercel
---
# Vercel AI SDK
The AI SDK (npm package `ai`) is Vercel's open-source TypeScript toolkit for building AI applications and agents. It gives one API for generating and streaming text and structured output across model providers, a tool-calling loop, an agent abstraction, an MCP client, and UI hooks (AI SDK UI, e.g. `useChat`) for chat front ends. It is a library you import, not a hosted service; the Vercel AI Gateway (a model router, L7) is a separate product and only one of several ways to reach models.

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Runs on: Node.js / edge runtimes / browsers (TypeScript); model APIs at [L7](../layers/l7-model-api-gateway.md) such as [OpenAI API](openai-api.md), [Anthropic API](anthropic-api.md), [Gemini API](gemini-api.md)
- Deploys to: anywhere JavaScript runs; docs show Vercel Functions, Next.js and durable-execution add-ons
- Speaks: [MCP](mcp.md) (client)
- Alternatives (same layer): [Mastra](mastra.md), [LangChain](langchain.md) (JS), [OpenAI Agents SDK](openai-agents-sdk.md), [Pydantic AI](pydantic-ai.md) (Python)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | TypeScript / JavaScript | VERIFIED | https://ai-sdk.dev/llms.txt ("The TypeScript toolkit for building AI applications and agents", 2026-12-08) |
| Model-agnostic | Provider packages (`@ai-sdk/openai`, `@ai-sdk/anthropic`, ...) or AI Gateway model ID strings; full provider list not read | VERIFIED | https://ai-sdk.dev/llms.txt (2026-12-08) |
| Agent abstraction and tool loop | `ToolLoopAgent` (docs "building agents"); `defineAgent` accepts a gateway model ID or any `LanguageModel`; `WorkflowAgent` also exists | VERIFIED | https://ai-sdk.dev/llms.txt (2026-12-08) |
| MCP support | Client: docs "mcp-tools" under AI SDK Core, including transport and remote-URL security guidance. Serving MCP: not checked | VERIFIED (client) | https://ai-sdk.dev/llms.txt (2026-12-08) |
| A2A support | Not found in the docs text I read; unknown | UNVERIFIED | https://ai-sdk.dev/llms.txt (2026-12-08) |
| State / persistence | Durability docs: `ai-sdk-azure-durable-task` wraps a `ToolLoopAgent` and checkpoints model steps and tool activities; `WorkflowAgent` compared in "Durability" page. Conversation storage is the app's job | VERIFIED | https://ai-sdk.dev/docs/agents/azure-durable-task (via llms.txt, 2026-12-08) |
| UI hooks | AI SDK UI: `useChat`, `useCompletion`, stop/resume streaming helpers | VERIFIED | https://ai-sdk.dev/llms.txt (2026-12-08) |
| Tracing / observability | Not confirmed in the pages I read; unknown | UNVERIFIED | https://ai-sdk.dev/llms.txt (2026-12-08) |
| Versions | `ai` v5.0.0 published 2025-07-31; v6.0.0 2025-12-22; v7.0.0 2026-06-25; npm `latest` = 7.1.2, published 2026-12-08. Maintenance tags `ai-v5` (5.0.297) and `ai-v6` (6.0.344); `beta` and `canary` are 7.x pre-releases | VERIFIED | https://registry.npmjs.org/ai (2026-12-08) |

## Limits and gotchas
- Major versions arrive roughly every 3-6 months (5, 6, 7 within 11 months); older tutorials target removed APIs. The v5 and v6 lines still receive tagged releases.
- Durability is not in the core loop: it comes from companion packages (e.g. Azure Durable Task) or `WorkflowAgent`.
- The Vercel AI Gateway is a separate L7 product; do not conflate it with the SDK.
- Not a multi-agent framework with built-in roles or graphs; multi-agent patterns are composed in code.

## Run it locally?
Yes. `npm install ai @ai-sdk/openai` (or another provider package), set the provider key, and call `generateText` or a `ToolLoopAgent` from Node. Works against local OpenAI-compatible servers via community providers (not checked here).

## Pricing
Checked 2026-12-08 · pricing page: https://vercel.com/docs/ai-gateway/pricing (docs "last_updated: 2026-11-13")
Software: the AI SDK is free and open source (Apache-2.0); it has no meter of its own. The vendor's hosted offering is Vercel AI Gateway (model routing). Vercel Functions active-CPU billing for hosting your app was not read. US list prices.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Gateway tokens | model input/output tokens passed through to a provider | "AI Gateway charges no markup and no platform fee on tokens. You pay the provider's list price on a pay-as-you-go basis." | per token, provider/model rates on the model list (billed at L7) | VERIFIED | https://vercel.com/docs/ai-gateway/pricing (2026-12-08) |
| Team-wide provider allowlist | restricting which providers can serve traffic | "$0.10 per 1,000 billed requests" (Pro and Enterprise) | per billed request | VERIFIED | same |
| Team-wide zero data retention | routing only to ZDR providers | "$0.10 per 1,000 requests" (Pro, Enterprise or purchased credits); per-request ZDR "No additional cost" | per request | VERIFIED | same |
| Regional hosting (beta) | regional endpoint (EU or US) | "5% of inference cost" (Pro and Enterprise) | percent of inference cost, incl. BYOK | VERIFIED | same |
| BYOK without fallback | own-key requests when fallback to Vercel keys is off | "$0.20 per 1,000 requests" (default: no fee while fallback is on) | per request | VERIFIED | same |
| Custom Reporting | tags/user IDs on requests | "Write $0.075 / 1,000 tag/user ID/quota entity ID writes"; "Query $5 / 1,000 queries to the reporting endpoint" | per write / per query | VERIFIED | same |
| Trace Drains | OpenTelemetry traces forwarded to your tool | "AI Gateway Traces $0.05 per 1,000 traces"; "Trace egress $0.50 per 1 GB" | per trace / per GB; "Pro plans include no allowance for either meter" | VERIFIED | same |

**Modifiers:** volume discounts: "custom discounts on token spend are also available" (https://vercel.com/docs/ai-gateway/pricing/discounts, not read). Regional inference "passes through the provider's regional price, which can be higher." Add-ons are off by default and "apply to BYOK requests too"; "Per-request surcharges apply to each request AI Gateway bills", including provider-blocked responses that are still charged. Batch/cache modifiers: those are the model providers' (L7).
**Free tier and credits:** "Every Vercel team account gets access to both a free tier and a paid tier"; the free tier covers "a subset of models" and is rate limited per model. "Your free credits start when you make your first AI Gateway request." "Once you purchase credits, your account transitions to the paid tier and the monthly free credit no longer applies." Free-credit amount is not stated on this page (UNVERIFIED).
**Tier gates:** BYOK requires the paid tier ("you'll need purchased AI Gateway Credits and a positive credit balance"); ZDR and team-wide allowlist need Pro, Enterprise or purchased credits ("Free credits don't count" on a Pro trial); regional endpoints return HTTP 403 for Hobby and Pro-trial teams; invoiced billing and custom rates are Enterprise.
**Limits that act like prices:** free tier "rate limited per model, with lower limits than the paid tier. If you exceed a limit, AI Gateway returns a 429 error"; purchasing credits raises limits. Budgets can cap team/project/key/member spend, but "AI Gateway budgets exclude BYOK spend".
**Idle / hidden costs:** "You're responsible for any payment processing fees that may apply" (Enterprise invoice billing has none). No idle fee stated. Credits top-up/auto-reload is disabled by default.
**Price history (last 12 months):** (VERIFIED-ARCHIVE, raw snapshots of https://vercel.com/docs/ai-gateway/pricing read as text on 2026-12-08). Docs page last updated 2026-11-13. The AI SDK itself is free open-source software; only the Gateway has prices.
- 2025-12-20 baseline | "There are no markups to use the AI Gateway"; "tokens are provided with zero markup, even in the case of bring your own key"; free tier "Every Vercel team account includes $5 of free usage per month"; "once you create a paid account, you will not receive $5 of AI Gateway Credits per month"; no add-on surcharge section found in the snapshot text | http://web.archive.org/web/20251220224510/https://vercel.com/docs/ai-gateway/pricing
- 2026-03-01 | same: "pay-as-you-go model with no markups"; table "Monthly credit $5 /month included" (free) vs "None - pay as you go" (paid); no add-on surcharge section found | http://web.archive.org/web/20260301042155/https://vercel.com/docs/ai-gateway/pricing
- between 2026-03-01 and 2026-06-06 | NEW "Add-on surcharges" section (off by default): Custom Reporting "Write $0.075 / 1,000 tag/user ID/quota entity ID writes", "Query $5 / 1,000 queries to the reporting endpoint"; "Team-wide provider allowlist $0.10 per 1,000 successful requests" (Pro and Enterprise); "Team-wide zero data retention $0.10 per 1,000 requests" (Pro and Enterprise); "$5 /month" free credit and zero token markup unchanged | http://web.archive.org/web/20260606200143/https://vercel.com/docs/ai-gateway/pricing
- between 2026-06-06 and 2026-09-16 | NEW Trace Drains meters "AI Gateway Traces $0.05 per 1,000 traces" and "Trace egress $0.50 per 1 GB"; free tier now "includes a subset of models, not the full catalog" and is "rate limited per model" (the 2026-03 and 2026-06 pages said free credits work across all models); other rates unchanged | http://web.archive.org/web/20260916102426/https://vercel.com/docs/ai-gateway/pricing
- Not found in any snapshot: the "$0.20 per 1,000 requests" BYOK-without-fallback fee listed in the table above (date it was added is unknown).

**Scenarios (CALCULATED; token costs excluded, billed at L7 at provider list price with no gateway markup; assumption: one gateway request per LLM call = 21 per S1 session; add-ons off unless stated):**
- S1: gateway fee $0. With team-wide ZDR on: 21 × $0.10 / 1,000 = $0.0021; with trace drains on (1 trace per request, assumption): 21 × $0.05 / 1,000 = $0.00105.
- S2: n/a (embedding/retrieval not metered by the gateway beyond tokens; the 2,000 requests would add 2,000 × $0.10 / 1,000 = $0.20 only with team-wide ZDR).
- S3: base gateway fee $0. 6,000 sessions × 21 = 126,000 requests; with team ZDR: 126,000 × $0.10 / 1,000 = $12.60; with traces also: 126,000 × $0.05 / 1,000 = $6.30.
- S4: seats not billed by the gateway; S4 = S3 = $0 base (or $12.60 with team ZDR, $18.90 with ZDR + traces). Vercel plan fees (Pro per-seat) are a separate matter and not read here.

## Sources
- https://vercel.com/docs/ai-gateway/pricing (accessed 2026-12-08)
- https://github.com/vercel/ai (repo; LICENSE: Apache License 2.0, "Copyright 2023 Vercel, Inc."), accessed 2026-12-08, primary
- https://ai-sdk.dev/llms.txt (docs text), accessed 2026-12-08
- https://registry.npmjs.org/ai (versions and publish times), accessed 2026-12-08
- https://ai-sdk.dev/docs/agents/azure-durable-task , accessed 2026-12-08
- Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251220224510/https://vercel.com/docs/ai-gateway/pricing ; http://web.archive.org/web/20260301042155/https://vercel.com/docs/ai-gateway/pricing ; http://web.archive.org/web/20260606200143/https://vercel.com/docs/ai-gateway/pricing ; http://web.archive.org/web/20260916102426/https://vercel.com/docs/ai-gateway/pricing
