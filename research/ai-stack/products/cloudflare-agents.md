---
title: Cloudflare Agents
layer: L3
also_layers: [L5]
role: sdk-framework
operated_by: hybrid
license: SDK open-source (github.com/cloudflare/agents, licence not re-read); hosting is a paid Cloudflare service
maturity: GA SDK with experimental parts (Pi Durable, Think, other harnesses marked Experimental); docs updated 2026-10-29 / 2026-12-08
vendor: Cloudflare
l6_test: boundary
---
# Cloudflare Agents
Cloudflare Agents is an SDK (the `agents` npm package) plus a docs-described pattern for building and hosting AI agents on Cloudflare Workers and Durable Objects. Each agent is a Durable Object instance with its own SQL storage, WebSocket connections, scheduler and MCP client; routing sends each request to the right instance. Cloudflare runs the infrastructure, you write TypeScript and deploy it as a Worker. It is NOT a separate agent-management service with its own agent create/list/delete API: the deployable unit is a Worker script, billed as Workers and Durable Objects.

## Where it sits
- Layer: [L3 Orchestration framework](../layers/l3-orchestration-framework.md) (SDK and agent loop "harnesses"), running on the generic serverless execution of [L5 Tools and services](../layers/l5-tools-services.md) (Durable Objects, Workers).
- Runs on: Cloudflare Workers + Durable Objects (the global network)
- Speaks: [MCP](mcp.md) (client and server hosting); models via Workers AI, AI SDK, Pi AI; Cloudflare's gateway is [Cloudflare AI Gateway](cloudflare-ai-gateway.md)
- Alternatives (same layer): [Vercel AI SDK](vercel-ai-sdk.md), [Mastra](mastra.md), [OpenAI Agents SDK](openai-agents-sdk.md); L6 neighbours it is not: [Bedrock AgentCore](bedrock-agentcore.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | unresolved (leans not met) | Docs: "Each agent is a Durable Object"; Durable Objects are a general actor primitive that Agents adds a Lifecycle to. Limits page: Agents "inherit" Workers/Durable Objects limits; "max definitions" 250,000+ and 500 scripts per account | https://developers.cloudflare.com/agents/ , https://developers.cloudflare.com/agents/platform/limits/ (2026-12-08) |
| T2 agent lifecycle as service resource | not met (no evidence found) | Deploy is a Worker deploy ("Deploy once and Cloudflare runs your agents"); agents are addressed by routing (name/id) but no agent-resource create/version/delete API appeared in the docs index | https://developers.cloudflare.com/agents/ (2026-12-08) |
| T3 agent-ops facility beyond inference | met | State, Sessions, Scheduler, WebSockets, MCP, tracing/diagnostics channels, agent authentication/routing pages | https://developers.cloudflare.com/agents/ (2026-12-08) |

Verdict: boundary. A framework (L3) running on a generic serverless/actor platform (L5); the agent-specific parts are SDK capabilities, not a separately managed agent resource.

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | TypeScript code (Agent class, a preset Durable Object) deployed as a Worker | VERIFIED | https://developers.cloudflare.com/agents/ (2026-12-08) |
| Frameworks accepted | Own Agent class and "harnesses": Pi (durable agent loop), OpenCode, Think; Claude Code, Codex, others listed Experimental; Vercel AI SDK integration | VERIFIED | https://developers.cloudflare.com/agents/ (2026-12-08) |
| Session isolation / state | One Durable Object per agent, local SQL storage; up to 10 GB state per agent on Workers Paid | VERIFIED | https://developers.cloudflare.com/agents/platform/limits/ (2026-12-08) |
| Scheduling / durability | Scheduler, alarms, queues, "durable execution with fibers"; Pi run continues after eviction | VERIFIED | https://developers.cloudflare.com/agents/ (2026-12-08) |
| Tool gateway / MCP | MCP client manager; host remote MCP servers (McpAgent is marked deprecated in favour of an MCP Server API); workspace, sandbox, browser, web fetch/search, payments | VERIFIED | https://developers.cloudflare.com/agents/ (2026-12-08) |
| Identity / auth | Authentication and routing pages, MCP authorization; per-agent durable identity | VERIFIED (index) | https://developers.cloudflare.com/agents/ (2026-12-08) |
| Observability | Structured agent events, tracing, diagnostics channels | VERIFIED | https://developers.cloudflare.com/agents/ (2026-12-08) |
| A2A | Not found in docs index; unknown | UNVERIFIED | https://developers.cloudflare.com/agents/ (2026-12-08) |
| Pricing unit | Durable Objects: requests (1M/month included, +$0.15/M), duration in GB-s (400,000/month included, +$12.50/M GB-s, billed at 128 MB), SQLite rows read/written and stored GB-month; plus Workers requests and model usage. Idle hibernation-eligible objects are not billed for duration | VERIFIED | https://developers.cloudflare.com/durable-objects/platform/pricing/ (2026-12-08) |

## Limits and gotchas
- Compute time per agent is 30 s, refreshed per HTTP request, scheduled task or WebSocket message; wall-clock per step is unlimited.
- 8 MB max per stored SQLite row/value; 10 GB per agent on Workers Paid.
- Pi Durable and several harnesses are labelled Experimental; the SDK pins one Pi minor version per release.
- Regions: global network; data location controls were not read (unknown).
- Costs are Workers/DO line items, so no single "per agent" price exists.

## Run it locally?
Yes, in principle: the docs include a "Testing your Agents" page and Workers can be run locally with Cloudflare's tooling; not re-verified this session. Production hosting is Cloudflare only.

## Pricing
Checked 2026-12-08 · pricing page: https://developers.cloudflare.com/durable-objects/platform/pricing/ (and https://developers.cloudflare.com/workers/platform/pricing/)
Software: Agents SDK is open source (licence not re-read); hosting is billed as Workers + Durable Objects (SQLite-backed). Prices are US list. Model tokens are billed at L7.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| DO requests | HTTP requests, RPC sessions, WebSocket messages, alarm invocations to an agent | Paid: "1 million / month, + $0.15/million" | usage over allowance rounded up to next billable unit (docs: 500,000 GB-s rounds to 1,000,000) | VERIFIED | https://developers.cloudflare.com/durable-objects/platform/pricing/ (2026-12-08) |
| DO duration | wall-clock time an agent object is active or idle-but-unable-to-hibernate, at a fixed 128 MB | "400,000 GB-s / month, + $12.50/million GB-s" | 128 MB billed regardless of use; shared across concurrent requests on one object | VERIFIED | same |
| SQLite rows read | agent state reads | "First 25 billion / month included + $0.001 / million rows" | per row | VERIFIED | same |
| SQLite rows written | agent state writes (deletes and setAlarm count as writes) | "First 50 million / month included + $1.00 / million rows" | per row | VERIFIED | same |
| SQL stored data | agent state at rest | "5 GB-month, + $0.20/ GB-month" | until data is removed | VERIFIED | same |
| Worker requests | inbound requests to the Worker that routes to the agent | Standard: "10 million included per month +$0.30 per additional million" | per request | VERIFIED | https://developers.cloudflare.com/workers/platform/pricing/ (2026-12-08) |
| Worker CPU time | CPU ms executed by the Worker | "30 million CPU milliseconds included per month +$0.02 per additional million CPU milliseconds" | no charge for duration | VERIFIED | same |
| Account minimum | Workers Paid subscription | "minimum charge of $5 USD per month for an account" | monthly | VERIFIED | same |

**Modifiers:** WebSocket messages into a DO are billed at a 20:1 ratio ("100 WebSocket incoming messages would be charged as 5 requests"); outgoing messages free. WebSocket Hibernation API avoids duration charges while idle. Key-value-backed DOs (legacy, existing accounts only): $0.20/M read units, $1.00/M write units. Workers Caching: cache hits count as requests but use no CPU.
**Free tier and credits:** Workers Free: DO "100,000 / day" requests, "13,000 GB-s / day" duration, 5M rows read/day, 100,000 rows written/day, 5 GB storage; Workers 100,000 requests/day, 10 ms CPU per invocation. "If you exceed any one of the free tier limits, further operations of that type will fail with an error." Daily limits reset 00:00 UTC.
**Tier gates:** Workers Free plan can only use SQLite-backed DOs; Enterprise usage model per contract. No separate "Agents" plan.
**Limits that act like prices:** Free plan hard caps (above). Spend limits: "Set a Durable Objects spending limit for requests, duration, and storage operations after included usage. Stored data charges are excluded and can continue during a pause." Workers spending limit can "interrupt every Worker on your account". Agents inherit Workers/DO limits (30 s compute per request, 10 GB state per agent on Paid).
**Idle / hidden costs:** idle objects that cannot hibernate keep billing duration; "Pending I/O operations keep an object in memory for up to 15 minutes each." Stored data bills until removed; an empty SQLite DB ≈ 12 KB. "There are no additional charges for data transfer (egress) or throughput (bandwidth)." Workers AI / AI Gateway / browser / sandbox are separate meters (not read here).
**Price history (last 12 months):** 2026-01 (target 2026-01-07): SQLite-backed DO storage billing enabled (new stored-data and rows read/written charges) - page text "Storage billing for SQLite-backed Durable Objects will be enabled in January 2026, with a target date of January 7, 2026"; source https://developers.cloudflare.com/changelog/post/2025-12-12-durable-objects-sqlite-storage-billing/ (cited by the pricing page; not fetched). Other changes: not checked.

**Scenarios (CALCULATED, tokens excluded; assumptions: S1 = 1 Durable Object active 10 min + 21 requests; one Worker request per DO request; Worker CPU ignored; marginal rates, allowances ignored unless stated):**
- S1: duration 600 s × 128 MB / 1 GB (the docs' own conversion, = 0.125 GB) = 75 GB-s × $12.50 / 1,000,000 = $0.00094; DO requests 21 × $0.15 / 1M = $0.0000032; Worker requests 21 × $0.30 / 1M = $0.0000063. ≈ $0.00094 per session.
- S2: n/a (Durable Objects are not a vector index; Cloudflare Vectorize is a separate product).
- S3: 6,000 sessions × 600 s = 3,600,000 s × 0.125 GB = 450,000 GB-s; minus 400,000 included = 50,000, rounded up to 1,000,000 units → $12.50; requests 6,000 × 21 = 126,000 (< 1M included) → $0; Worker requests 126,000 (< 10M included) → $0; plus $5 account minimum = $17.50/month. Without allowances: 450,000 × $12.50/1M = $5.63. Assumes sessions do not overlap on one object.
- S4: seats not metered, so same as S3 = $17.50/month (plus L7 tokens).

## Sources
- https://developers.cloudflare.com/agents/ (VERIFIED, 2026-12-08)
- https://developers.cloudflare.com/agents/platform/limits/ (VERIFIED, 2026-12-08)
- https://developers.cloudflare.com/durable-objects/platform/pricing/ (VERIFIED, 2026-12-08)
- https://github.com/cloudflare/agents (not fetched; UNVERIFIED this session)
