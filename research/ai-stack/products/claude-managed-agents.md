---
title: Claude Managed Agents
layer: L6
also_layers: []
role: managed-platform
operated_by: hybrid  # Anthropic (Claude API); also offered on Amazon Bedrock, Claude Platform on AWS, Claude Models on Google Cloud; a self-hosted variant exists
license: proprietary (hosted service)
maturity: beta (header managed-agents-2026-04-01; docs read 2026-12-08)
vendor: Anthropic
l6_test: met
---
# Claude Managed Agents
Claude Managed Agents is an Anthropic-operated service that runs Claude as an autonomous agent inside a managed sandbox. You create an agent (a versioned config), an environment and a session through the API, then send events and stream results. Anthropic runs the agent loop, tool execution and sandbox. It is not the [Claude Agent SDK](claude-agent-sdk.md) (a library you host yourself, L3) and not the plain Messages API ([Anthropic API](anthropic-api.md), L7, where you write the loop). It is also not [Claude Code](claude-code.md), an end-user app.

## Where it sits
- Layer: [L6 Managed agent platform](../layers/l6-managed-agent-platform.md)
- Runs on: [Anthropic API](anthropic-api.md) / [Claude models](claude-models.md)
- Deploys to: Anthropic cloud sandbox, or a customer self-hosted sandbox, or the whole service self-hosted
- Speaks: [MCP](mcp.md) (tools), HTTPS/SSE events
- Alternatives (same layer): [Bedrock AgentCore](bedrock-agentcore.md), [Azure AI Foundry Agent Service](azure-ai-foundry-agent-service.md), [Gemini Enterprise Agent Runtime](gemini-enterprise-agent-runtime.md), [Letta Cloud](letta-cloud.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | "Pre-built, configurable agent harness that runs in managed infrastructure"; runs bash, files, web, MCP in a sandbox | https://platform.claude.com/docs/en/managed-agents/overview (2026-12-08) |
| T2 agent lifecycle as service resource | met | Agent is "a reusable, versioned configuration"; create once, reference by ID; `version` increments on update; `archived_at` field; endpoints /v1/agents, /v1/sessions, /v1/environments | https://platform.claude.com/docs/en/managed-agents/agent-setup (2026-12-08) |
| T3 agent-ops facility beyond inference | met | server-side session event history, memory stores, vaults for MCP credentials, built-in tools | overview and memory pages (2026-12-08) |

Verdict: L6

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Declarative config (model, system prompt, tools, MCP servers, skills), not a code container. Agent plus Environment plus Session plus Events. | VERIFIED | https://platform.claude.com/docs/en/managed-agents/overview (2026-12-08) |
| Frameworks accepted | None; it is Anthropic's own harness running Claude models only (listed models include Claude 4.x and 5.x ids) | VERIFIED | same (2026-12-08) |
| Session isolation / length | Each session runs in an environment (cloud sandbox or self-hosted sandbox); described as running "minutes or hours"; resumable after pauses. Maximum session length: unknown | VERIFIED (max: unknown) | same (2026-12-08) |
| Built-in tools | Bash, file ops (read/write/edit/glob/grep), web search and fetch (domain allow/blocklist), MCP servers | VERIFIED | same (2026-12-08) |
| Memory | Memory stores persist across sessions; separate beta header `agent-memory-2026-07-22` on the Claude API | VERIFIED | https://platform.claude.com/docs/en/managed-agents/memory (2026-12-08) |
| Identity / auth | API key; vaults hold OAuth credentials for MCP servers (`vault_ids` at session creation), Anthropic refreshes tokens | VERIFIED | https://platform.claude.com/docs/en/managed-agents/sessions (2026-12-08) |
| Observability / multi-agent | Event stream with span events (e.g. outcome evaluation); multiagent orchestration config on agents; A2A support: unknown | VERIFIED | https://platform.claude.com/docs/en/managed-agents/reference (2026-12-08) |
| Pricing unit | Tokens at normal model rates plus $0.08 per session-hour, counted only while status is `running` (idle time free); replaces container-hour billing. Bedrock: AWS bills instead | VERIFIED | https://platform.claude.com/docs/en/about-claude/pricing (2026-12-08) |
| Regions | Agents can pin `inference_geo`; full region list: unknown | VERIFIED | https://platform.claude.com/docs/en/managed-agents/sessions (2026-12-08) |

## Limits and gotchas
- Beta: "Anthropic might refine behaviors between releases." All endpoints need header `managed-agents-2026-04-01`; MCP tunnels and "dreaming" are a more limited research preview.
- Not eligible for Zero Data Retention (except self-hosted) or HIPAA BAA; transcripts persist until you delete them.
- Rate limits per organization: 300 create requests/min, 1,200 read requests/min.
- Differences exist on Bedrock / AWS / Google Cloud variants; memory stores cannot attach to self-hosted-environment sessions on Claude Platform on AWS.

## Run it locally?
Partly. Self-hosted sandboxes run tool execution on your infrastructure, and a "self-hosted Claude Managed Agents" option runs the whole service yourself (pricing via Anthropic account team). The default is the Anthropic-hosted service.

## Pricing
Checked 2026-12-08 · pricing page: https://platform.claude.com/docs/en/about-claude/pricing (section "Claude Managed Agents pricing"). Region: US list price, `inference_geo` global.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Session runtime (SKU "Session runtime") | sandbox + harness time while the agent loop is working (replaces container-hour billing) | "$0.08 USD per session-hour"; metering: "`running` status duration" | "Runtime is measured to the millisecond"; no minimum found | VERIFIED | pricing page (2026-12-08) |
| Input / output tokens | model inference inside the session, on the same invoice | "All tokens consumed by a Claude Managed Agents session are billed at the rates shown in Model pricing." Claude Sonnet 5.5: $2 in / $10 out per MTok; Claude Opus 5.5: $4 in / $20 out per MTok. Models: see [Anthropic API](anthropic-api.md) | per token | VERIFIED | pricing page (2026-12-08) |
| Web search in session | search tool calls | "Web search triggered inside a session incurs the standard $10 USD per 1,000 searches." | per search | VERIFIED | pricing page (2026-12-08) |
| Memory stores | persistent memory across sessions | no separate memory meter found on the pricing page (memory page loaded, no price text found) | n/a | UNVERIFIED (absence only) | pricing page, memory docs (2026-12-08) |

**Modifiers:** "Prompt caching multipliers apply identically" (5-min write 1.25x, 1-hour write 2x, read 0.05x for Sonnet 5.5 and Opus 5.5 = $0.10 / $0.20 per MTok). Fast mode premium applies when `model.speed` is "fast" (Opus 5.5 fast: $8 in / $40 out per MTok). Data residency: `inference_geo` "us" bills tokens at 1.1x. Batch API discount does NOT apply ("Sessions are stateful and interactive. There is no batch mode."). Partner clouds: not available except Amazon Bedrock, where "AWS bills Claude Managed Agents usage, and the rates in this section don't apply"; on Claude Platform on AWS / Google Cloud charges convert to Claude Consumption Units at $0.01 per CCU.
**Free tier and credits:** none stated for Managed Agents on the pricing page.
**Tier gates:** self-hosted Claude Managed Agents: "contact your Anthropic account team" (contact sales). Not ZDR/HIPAA eligible (see Limits above).
**Limits that act like prices:** org rate limits 300 create/min, 1,200 read/min (see Limits above). Usage-tier limits for the underlying model API are not restated here.
**Idle / hidden costs:** Idle is NOT billed. Quote: "Time spent `idle` (waiting for your next message or a tool confirmation), `rescheduling`, or `terminated` does not count toward runtime." No separate container-hour: "You are not separately billed for container hours on top of session runtime." Hidden: web search $10/1,000; browser-use toolset adds about 6,600 input tokens per request; transcripts persist until deleted (storage price: not stated).
**Price history (last 12 months):** (read by the area lead 2026-12-08; VERIFIED-ARCHIVE) session runtime rate unchanged: "Session runtime $0.08 per session-hour" in the 2026-06-08 and 2026-09-09 snapshots and on the live page. One rule changed: both snapshots said "Cloud platform pricing: Not available on partner-operated cloud platforms"; the live page says "Not available on partner-operated cloud platforms, except Amazon Bedrock. There, AWS bills sessions, and the Claude Managed Agents rates on this page don't apply" (change between 2026-09-09 and 2026-12-08). Snapshots: http://web.archive.org/web/20260608233204/https://platform.claude.com/docs/en/about-claude/pricing , http://web.archive.org/web/20260909000250/https://platform.claude.com/docs/en/about-claude/pricing . The 2025-12-09 snapshot (http://web.archive.org/web/20251209001552/https://platform.claude.com/docs/en/about-claude/pricing) predates the product (beta 2026-04-01).

**Scenarios** (Claude Sonnet 5.5, $2 in / $10 out / $0.10 cache-read per MTok; CALCULATED):
- S1: tokens 60,000×$2/1M + 8,000×$10/1M = $0.12 + $0.08 = $0.20. Runtime wall-clock 10 min: (10/60)×$0.08 = $0.0133; running-only at 20% (2 min): (2/60)×$0.08 = $0.0027. Total $0.213 wall-clock / $0.203 active-only. If all 20 tool calls were web searches: +20×$0.01 = +$0.20.
- S2: 500k×$2/1M + 500k×$0.10/1M + 100k×$10/1M = $1.00 + $0.05 + $1.00 = $2.05. No retrieval meter; runtime n/a (not session-based; add $0.08 per running hour if run in a session).
- S3: runtime 1,000 session-hours×$0.08 = $80 (active-only 20%: 200 h×$0.08 = $16); tokens 360M×$2/1M + 48M×$10/1M = $720 + $480 = $1,200. Total $1,280 (or $1,216 active-only). Tool calls (120,000) cost nothing extra unless they are web searches (120,000/1,000×$10 = +$1,200).
- S4: no seats. 20M×$2/1M + 2M×$10/1M = $40 + $20 = $60, plus S3 $1,280 = $1,340 (active-only $1,276). Chat app and coding agent seats are outside this product.

## Sources
- https://platform.claude.com/docs/en/managed-agents/overview (VERIFIED, 2026-12-08)
- https://platform.claude.com/docs/en/managed-agents/agent-setup (VERIFIED, 2026-12-08)
- https://platform.claude.com/docs/en/managed-agents/sessions (VERIFIED, 2026-12-08)
- https://platform.claude.com/docs/en/managed-agents/memory (VERIFIED, 2026-12-08)
- https://platform.claude.com/docs/en/managed-agents/reference (VERIFIED, 2026-12-08)
- https://platform.claude.com/docs/en/about-claude/pricing (VERIFIED, 2026-12-08; Pricing section)
- http://web.archive.org/web/20251209001552/https://platform.claude.com/docs/en/about-claude/pricing (Wayback, price history)
