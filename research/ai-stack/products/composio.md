---
title: Composio
layer: L5
also_layers: []
role: supporting-service
operated_by: provider-managed
license: proprietary (service); open-source SDKs (MIT)
maturity: GA (pricing and docs live 2026-12-08, composio.dev)
vendor: Composio (Sampark Inc.)
---
# Composio
Composio is a hosted integration hub for agents: a catalogue of pre-built toolkits for SaaS apps, with managed OAuth/API-key authentication per end user, triggers (webhook events), and a sandbox. An agent developer creates a session for one of their users, receives that user's tools, and passes them to an agent framework through a provider adapter. Composio Inc. (copyright holder "Sampark Inc.") operates the service; the SDKs are open source but the execution and auth service is a SaaS. It is NOT an agent framework, a model API, or an MCP specification: it consumes and exposes [MCP](mcp.md) as one of several delivery paths.

## Where it sits
- Layer: [L5 Tools and supporting services](../layers/l5-tools-services.md) (tool-integration hub)
- Used by: [OpenAI Agents SDK](openai-agents-sdk.md), [Claude Agent SDK](claude-agent-sdk.md), [LangChain](langchain.md) and others via provider adapters
- Speaks: [MCP](mcp.md) (Streamable HTTP), REST (v3.1 current, v3.0 legacy)
- Alternatives (same layer): other tool hubs; not covered by pages listed here

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Toolkit catalogue | GitHub README says "1000+ pre-authenticated toolkits"; docs index says "1,500+ apps"; pricing page says "2,000+ app toolkits". The counts disagree between pages | MARKETING (counts) | https://raw.githubusercontent.com/ComposioHQ/composio/main/README.md ; https://docs.composio.dev/llms.txt ; https://composio.dev/pricing.md, 2026-12-08 |
| Per-user sessions and auth | `composio.create(user_id)` returns a session scoped to one user; managed auth, per-user OAuth via Connect Link and Proxy Execute (you receive responses, not tokens) | VERIFIED | https://raw.githubusercontent.com/ComposioHQ/composio/main/README.md ; https://docs.composio.dev/llms.txt, 2026-12-08 |
| SDKs and licence | TypeScript `@composio/core`, Python `composio`, CLI, adapters for OpenAI Agents, Claude Agent SDK, Vercel AI SDK, LangChain; repo licence MIT (copyright 2025 Sampark Inc.) | VERIFIED | https://raw.githubusercontent.com/ComposioHQ/composio/main/LICENSE, 2026-12-08 |
| MCP | Per-user session MCP endpoint apps can create; Composio Connect (`connect.composio.dev/mcp`, needs auth) for connected-app execution; public read-only documentation-search MCP servers. Official | VERIFIED | https://docs.composio.dev/llms.txt, 2026-12-08 |
| Tool Router | Name from the research plan; not found as a term in the docs index read: unknown (the session API may be its successor) | UNVERIFIED | https://docs.composio.dev/llms.txt, 2026-12-08 |
| Free tier | Hobby $0: 100,000 tool calls/month (up to 20,000 on Composio-managed apps), 50,000 trigger events, 3 team members, $2 credit, no card; 2,000 requests/min | VERIFIED | https://composio.dev/pricing.md, 2026-12-08 |
| Paid | Pro $29/month with $29 usage credit, then $0.0003 per tool call, 10,000 requests/min; Enterprise custom (SSO, SCIM, customer-managed keys, BAA) | VERIFIED | https://composio.dev/pricing.md, 2026-12-08 |
| OTel / tracing | No OpenTelemetry or OpenInference claim found: unknown | UNVERIFIED | n/a, 2026-12-08 |

## Limits and gotchas
- Search snippets and third-party posts quote older or different limits (10K, 20K, 100K tool calls; Pro prices); the first-party pricing markdown is the source used here and may change.
- Hobby's 100K calls include only up to 20K on Composio-managed apps; the rest need your own OAuth app/API key.
- Your users' credentials live in Composio's service; self-hosting of the platform is not documented in sources read: unknown.
- Toolkit counts differ across pages; verify the specific app and action you need.
- Docs are in flux (REST v3.0 legacy; Composio Platform vs "For You" product split).

## Run it locally?
The SDKs and CLI install locally (`pip install composio`, `npm install @composio/core`) but need a `COMPOSIO_API_KEY` and call Composio's hosted service. No self-hosted platform found.

## Pricing
Checked 2026-12-08 · pricing page: https://composio.dev/pricing (SDK/developer plans: https://composio.dev/pricing/platform; the "For You" seat plans are at https://composio.dev/pricing/for-you)
Licence: SDKs open-source MIT (free); the hosted service is proprietary - priced below. The page also offers BYOC (own cloud) only on Enterprise. Model tokens billed at L7.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| tool call | one tool execution: "Each tool execution counts once, however it runs: your own OAuth app, an API key, an MCP server, a custom tool, or a Composio-managed app. Meta tools such as tool search are free." | Pro: "100K / month included then $0.0003 per call" = $0.30 / 1,000 calls; Hobby: 100K / month hard cap | per call | VERIFIED | https://composio.dev/pricing/platform (2026-12-08) |
| shared-connection tool call | reuse of one connected account by other users via access control | 1K / month inside the 100K, then "+$0.0003 per call" | per call | VERIFIED | same |
| direct execution | running a tool outside a Session | 10K / month inside the 100K, then "+$0.0001 per call" | per call | VERIFIED | same |
| proxy execute | calling an unwrapped API endpoint with Composio auth | 1K / month inside the 100K, then "+$0.0002 per call" | per call | VERIFIED | same |
| sandbox execution | tool calls inside Composio's sandbox runtime | 10K / month inside the 100K, then "+$0.0001 per call" | per call | VERIFIED | same |
| trigger event | event delivered to your webhook | 50K / month, then "$0.003 per event" | per event delivered, "not per poll" | VERIFIED | same |
| Composio-managed app connection | each additional connected account | 1K included, then "$0.10 per account, once" | once per account | VERIFIED | same |
| Firewall tokens | tokens read by plain-English policy checks | "$0.50 per 1M tokens" (Pro add-on) | per token | VERIFIED | same |
| Instant tools / Google Maps | provider-priced tools paid in credits | Google Maps "From $0.01 / call", charged "from the first call, outside the included 20K"; other Instant tools "Provider usage is priced separately per tool" | per call | VERIFIED | same, and https://composio.dev/pricing (2026-12-08) |
**Plans (platform):** Hobby $0 (no card; 100,000 tool calls/mo, 50,000 trigger events, 3 team members, "$2 in credits"); Pro "$29/ mo" ("$29 of included usage credit", unlimited members); Enterprise custom (committed volume, SSO, SCIM, customer-managed keys, MSA, DPA, BAA, SLA). VERIFIED. Seat plan "For You": Free $0 (10,000 tool calls/month, up to 3 members); Standard "$18 per seat / mo." marked "Coming soon", 10,000 tool calls per seat then "$0.005 per call".
**Modifiers:** add-ons on Pro: white-labeling "+$0.30 per connection, once"; IP allowlist "+$0.0001 per call"; ZDR "+$0.0001 per call"; BAA "+$0.0003 per call" (a BAA add-on doubles the $0.0003 call rate to $0.0006, CALCULATED). Meta tools (tool search) are free.
**Free tier and credits:** Hobby is "hard-capped, needs no credit card, and never produces a surprise bill ... When you reach a cap, usage pauses until the next month or until you upgrade." Up to 20,000 of the 100,000 calls can use Composio-managed apps. "Unused credit expires at the end of each billing month and does not roll over." $2 Hobby credit is one-time for Instant tools.
**Tier gates:** Pro: spend caps, paid add-ons, audit logs (Hobby: last 30 days), unlimited members, 10,000 requests/min API rate limit (Hobby 2,000). Enterprise: SSO, SCIM, customer-managed keys, BAA/DPA included, BYOC, SLA. Firewall, ZDR, BAA, IP allowlist cost extra on Pro.
**Limits that act like prices:** API requests per minute: Hobby 2,000, Pro 10,000; Hobby 100K calls hard cap; free per-app connection linking up to 10 accounts per app on every plan (For You FAQ).
**Idle / hidden costs:** no idle billing. Hidden: trigger events ($0.003 each - 10x a tool call), per-connection charges, per-call add-ons that apply to every call once enabled, Google Maps/Instant tool provider fees outside the call allowance.
**Price history (last 12 months):** pricing model CHANGED between 2026-05-31 and 2026-09-08 (VERIFIED-ARCHIVE, raw snapshots of https://composio.dev/pricing read as text on 2026-12-08; the snapshot requested for 2026-09-04 was empty, so the 2026-09-08 one is used).
- 2025-12-07 baseline | three plans: "Totally Free" "$0 / month" "20k tool calls/mo" (community support, "NO USAGE BASED"); "Ridiculously Cheap" "$29 / month" "200k tool calls/mo", "$0.299/1K additional calls", email support; "Serious Business" "$229 / month" "2M tool calls/mo", "$0.249/1K additional calls", Slack support; Enterprise custom | http://web.archive.org/web/20251207065817/https://composio.dev/pricing
- 2026-03-01 and 2026-05-31 | unchanged: Free $0 / 20K tool calls; $29 / 200K, "$0.299/1K ADDITIONAL CALLS"; $229 / 2M, "$0.249/1K ADDITIONAL CALLS" | http://web.archive.org/web/20260301003424/https://composio.dev/pricing , http://web.archive.org/web/20260531043303/https://composio.dev/pricing
- between 2026-05-31 and 2026-09-08 | Free tier 20K -> "100K tool calls a month" (plus "50K triggers, and 3 team members"; "usage pauses" at the cap); Pro stays "$29 a month" but now "includes usage credit that resets every month with no rollover" and bills on a rate card instead of 200K calls at "$0.299/1K": Composio-managed apps "20K free tool calls a month, then ... $0.0002 per tool call" (= $0.20 / 1K, CALCULATED), shared-connection calls "first 1K ... free, then $0.0003 per tool call", triggers "50K a month free, then $0.003 per trigger event", extra Composio-managed connections "$0.10 per connection", BAA add-on "$0.0003-per-tool-call", "1M tokens free each month, then $3.75 per million"; the $229 / 2M-calls plan ("$0.249/1K") is no longer listed (Enterprise custom instead); "No per-seat pricing" | http://web.archive.org/web/20260908235526/https://composio.dev/pricing
- between 2026-09-08 and 2026-12-08 | no snapshot after 2026-09-08 was read; the current page (table above) shows the same structure ($29 Pro, 100K free, $0.0003 / call overage, $0.003 / trigger event, $0.10 / connection), plus the seat plan "For You" (Standard "$18 per seat / mo." marked "Coming soon") - whether "For You" existed on 2026-09-08 was not checked.

## Sources
1. https://raw.githubusercontent.com/ComposioHQ/composio/main/README.md, accessed 2026-12-08
2. https://raw.githubusercontent.com/ComposioHQ/composio/main/LICENSE, accessed 2026-12-08
3. https://docs.composio.dev/llms.txt, accessed 2026-12-08
4. https://composio.dev/pricing.md, accessed 2026-12-08
5. https://composio.dev/pricing/platform (fetched with Accept: text/markdown), accessed 2026-12-08
6. https://composio.dev/pricing (For You plans), accessed 2026-12-08
7. Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251207065817/https://composio.dev/pricing ; http://web.archive.org/web/20260301003424/https://composio.dev/pricing ; http://web.archive.org/web/20260531043303/https://composio.dev/pricing ; http://web.archive.org/web/20260908235526/https://composio.dev/pricing
