---
title: OpenAI Agents API
layer: L6
also_layers: []
role: managed-platform
operated_by: provider-managed  # OpenAI (hosted); Bedrock Managed Agents is an AWS service built on it
license: proprietary (hosted service)
maturity: beta (header OpenAI-Beta: agents=v1; docs read 2026-12-08; GA date unknown)
vendor: OpenAI
l6_test: met
---
# OpenAI Agents API
The Agents API is an OpenAI-operated service that runs the Codex harness as a managed agent. You send tasks to a durable session; OpenAI runs the model and tool loop, keeps session state, compacts context and recovers failures. The sandbox can be OpenAI-hosted, self-hosted (you connect an executor) or absent. It is the hosted-agent product that replaced the retired Agent Builder (see [OpenAI AgentKit](openai-agentkit.md)). It is not the [OpenAI Agents SDK](openai-agents-sdk.md) (library in your app, L3) and not the Responses API ([Responses API](openai-responses-api.md), L7). This page was added because the research plan did not list it; found while checking AgentKit.

## Where it sits
- Layer: [L6 Managed agent platform](../layers/l6-managed-agent-platform.md)
- Runs on: [OpenAI API](openai-api.md), [GPT models](gpt-models.md)
- Deploys to: OpenAI-hosted sandbox, your own sandbox/executor (laptop, Docker, AWS Lambda), or no sandbox
- Speaks: [MCP](mcp.md), function tools, streaming events, webhooks
- Alternatives (same layer): [Claude Managed Agents](claude-managed-agents.md), [Bedrock AgentCore](bedrock-agentcore.md), [Azure AI Foundry Agent Service](azure-ai-foundry-agent-service.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | "OpenAI runs the agent harness"; "The Agents API gives your application access to the Codex harness through an OpenAI-managed API" | https://developers.openai.com/api/docs/guides/agents-api/architecture , .../overview (2026-12-08) |
| T2 agent lifecycle as service resource | met | Save an agent, pass `agent_id` when starting sessions; reference has create, retrieve, list, update, delete for agents. Agent versions: unknown | https://developers.openai.com/api/docs/guides/agents-api/configuration , https://developers.openai.com/api/reference/resources/beta/subresources/agents (2026-12-08) |
| T3 agent-ops facility beyond inference | met | durable sessions, session items, traces exportable as OTLP JSON, webhooks, MCP/tool execution | https://developers.openai.com/api/docs/guides/agents-api/observability (2026-12-08) |

Verdict: L6

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Declarative config (model, instructions, tools, MCP servers, multi_agent) inline or as a saved agent; not code | VERIFIED | https://developers.openai.com/api/docs/guides/agents-api/configuration (2026-12-08) |
| Frameworks accepted | None; it is OpenAI's own Codex harness | VERIFIED | https://developers.openai.com/api/docs/guides/agents-api/overview (2026-12-08) |
| Session isolation / length | Session is "a durable instance of an agent"; sandbox per session (`openai_hosted`), `self_hosted` or `none`. Max session length: unknown | VERIFIED (max: unknown) | https://developers.openai.com/api/docs/guides/agents-api/architecture (2026-12-08) |
| Tools | Bash and apply-patch (need an environment), web search, remote MCP, function tools handled by your app, programmatic tool calling, skills, subagents (`max_concurrent_subagents`) | VERIFIED | overview (2026-12-08) |
| Memory | Session state saved across turns; separate "history store" resources appear in the API reference; semantics not read | VERIFIED (history stores: unresolved) | https://developers.openai.com/api/reference/resources/beta/subresources/agents (2026-12-08) |
| Identity / auth | OpenAI API key; per-agent identity: unknown | VERIFIED (partly unknown) | overview (2026-12-08) |
| Observability | Event stream, session items list, tracing in dashboard, OTLP JSON export, token and cache accounting | VERIFIED | https://developers.openai.com/api/docs/guides/agents-api/observability (2026-12-08) |
| A2A | unknown | UNVERIFIED | - |
| Pricing unit | Tokens at the model's API rates, tools at standard rates, OpenAI-hosted sandboxes at standard container rates; no separate agent fee stated | VERIFIED | overview (2026-12-08) |
| Regions | Data residency in the United States only; no ZDR | VERIFIED | overview (2026-12-08) |

## Limits and gotchas
- Beta header `OpenAI-Beta: agents=v1`; the SDK path is `client.beta.agents`.
- No Zero Data Retention, even with a self-hosted sandbox; US data residency only.
- Function tools need a live handler in your app; if it is down the agent waits.
- A session, an SDK session, a Responses conversation and a sandbox are separate resources to clean up.

## Run it locally?
No for the harness (OpenAI-hosted). The sandbox can run on your side (self-hosted executor), so tools run locally while the loop stays at OpenAI.

## Pricing
Checked 2026-12-08 · pricing page: https://developers.openai.com/api/docs/pricing (same content as https://platform.openai.com/docs/pricing). Region: US list price. The Agents API has no agent or session fee of its own. Quote (overview page): "Model usage is billed at the selected model's API rates. OpenAI tools use their standard rates, and OpenAI-hosted sandboxes use standard container rates."
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Input / cached input / output tokens | model inference in the session; also tokens of built-in tools ("Tokens used for built-in tools are billed at the chosen model's per-token rates") | gpt-6.2-sol (mid model): $2.00 in, $0.10 cached, $10.00 out per 1M tokens; flagship gpt-6.2-astra: see [OpenAI API](openai-api.md) | per token | VERIFIED | pricing page (2026-12-08) |
| Containers "Hosted Shell and Code Interpreter" | OpenAI-hosted sandbox for bash / code | "1 GB $0.03, 4 GB $0.12, 16 GB $0.48, 64 GB $1.92 per 20-minute session per container" | "Eligible container sessions will be billed by the minute, with a 5-minute minimum per session." | VERIFIED | pricing page (2026-12-08) |
| Web search | each search call | "$10.00 / 1k calls" + "Search content tokens billed at model rates"; web search preview, other models: $25.00 / 1k calls, content tokens free | per call | VERIFIED | pricing page (2026-12-08) |
| File search storage | vector store size | "$0.10 / GB per day", "1 GB free" | per GB-day | VERIFIED | pricing page (2026-12-08) |
| File search tool call | each retrieval | "$2.50 / 1k calls"; "File search tool call pricing applies to the Responses API only." | per call | VERIFIED (Agents API applicability unresolved) | pricing page (2026-12-08) |
| Computer use | UI-driving tool | no per-call fee found on the pricing page; tokens only (screenshots as image input at model rates) | per token | UNVERIFIED (absence only) | pricing page (2026-12-08) |
| ChatKit upload storage (Agent Kit) | uploaded files/images | "$0.10 / GB-day", "1 GB free" per account per month | per GB-day | VERIFIED | pricing page (2026-12-08) |

**Modifiers:** Short vs long context (272K input tokens boundary; long-context rates are higher, e.g. gpt-6.2-astra $8 to $16 in, see OpenAI API page). Cache writes (30m / 12h) priced separately on gpt-6.2-sol: $2.50 / $5.00 per 1M. Batch/Flex/Priority tiers exist on the pricing page; not read in detail here (UNVERIFIED for this product). Agent Kit/Agents API availability of those tiers: unknown. OpenAI models on Amazon Bedrock / Azure are billed by those services.
**Free tier and credits:** 1 GB free file-search storage, 1 GB free ChatKit storage per account per month. Credits: not stated on the page.
**Tier gates:** no ZDR, US data residency only (see Limits above). Usage-tier rate limits: not read (UNVERIFIED).
**Limits that act like prices:** container minimum "5-minute minimum per session"; rate limits per usage tier not checked.
**Idle / hidden costs:** Containers bill wall-clock minutes with a 5-minute minimum; whether a session paused between turns keeps billing is not stated (UNVERIFIED). Search content tokens add to the $10/1k search fee. File-search storage bills every day vectors exist, even unused. Cleanup of sessions/sandboxes is yours (see Limits above).
**Price history (last 12 months):** the platform.openai.com snapshot nearest 2025-12-08 (http://web.archive.org/web/20251209122507/https://platform.openai.com/docs/pricing) is a JavaScript shell with no prices. Using https://openai.com/api/pricing/ instead (VERIFIED-ARCHIVE): 2025-12-11 | flagship GPT-5.1 $1.250 in / $0.125 cached / $10.000 out per 1M | http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/ -> 2026-03-08 | flagship GPT-5.4 $2.50 / $0.25 / $15.00 per 1M | http://web.archive.org/web/20260308192816/https://openai.com/api/pricing/ . The model lineup has changed since; snapshots 2026-06-10 and 2026-09-09 contain no rendered prices (not determinable).

**Scenarios** (gpt-6.2-sol $2 in / $0.10 cached / $10 out per 1M; CALCULATED):
- S1: tokens 60,000×$2/1M + 8,000×$10/1M = $0.12 + $0.08 = $0.20. Container: assume 4 GB tier (smallest tier ≥2 GB; no vCPU meter), $0.12 per 20 min, pro-rated by the minute (assumption): 10 × $0.12/20 = $0.06 (above the 5-minute minimum; active-only is not defined for containers, so wall-clock only). Total $0.26. If all 20 calls were web searches: +20×$10/1000 = +$0.20 (plus search content tokens, not counted).
- S2: 500k×$2/1M + 500k×$0.10/1M + 100k×$10/1M = $1.00 + $0.05 + $1.00 = $2.05. Add $2.50 per 1,000 file-search calls (+$0.0025 per call) and $0.10 per GB-day above 1 GB stored; neither sized by the scenario.
- S3: containers 1,000 h × 60 × ($0.12/20) = 60,000 × $0.006 = $360; tokens 360M×$2/1M + 48M×$10/1M = $720 + $480 = $1,200. Total $1,560. If all 120,000 tool calls were web searches: +120×$10 = +$1,200.
- S4: no seats. 20M×$2/1M + 2M×$10/1M = $60, plus S3 $1,560 = $1,620.

## Sources
- https://developers.openai.com/api/docs/pricing (VERIFIED, 2026-12-08; Pricing section)
- http://web.archive.org/web/20251209122507/https://platform.openai.com/docs/pricing (Wayback, price history)
- http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/ (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260308192816/https://openai.com/api/pricing/ (Wayback, accessed 2026-12-08)
- https://developers.openai.com/api/docs/guides/agents (VERIFIED, 2026-12-08)
- https://developers.openai.com/api/docs/guides/agents-api/overview (VERIFIED, 2026-12-08)
- https://developers.openai.com/api/docs/guides/agents-api/architecture (VERIFIED, 2026-12-08)
- https://developers.openai.com/api/docs/guides/agents-api/configuration (VERIFIED, 2026-12-08)
- https://developers.openai.com/api/docs/guides/agents-api/observability (VERIFIED, 2026-12-08)
- https://developers.openai.com/api/reference/resources/beta/subresources/agents (VERIFIED, 2026-12-08)
