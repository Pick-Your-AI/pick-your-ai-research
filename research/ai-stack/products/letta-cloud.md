---
title: Letta Cloud
layer: L6
also_layers: []
role: managed-platform
operated_by: hybrid
license: proprietary hosted service; Letta Code harness open-source (licence not re-read)
maturity: Live paid service, no beta label seen (docs and pricing read 2026-12-08)
vendor: Letta
l6_test: met
---
# Letta Cloud
Letta Cloud is the hosted backend of Letta, run by Letta. Agents are persistent server-side resources with ids; memory and conversation state live in Letta Cloud, and the agent's tools run in a managed cloud sandbox (or on a computer you connect). You use it from the web app (chat.letta.com), the Letta Code CLI, or the Letta Agent SDK with `backend: "cloud"`. It is NOT the open-source agent framework/server of [Letta](letta.md) (L3); note that current docs have moved to the "Letta Code" harness and a self-hosted "App Server", so older MemGPT-era Letta server docs and REST examples may no longer match.

## Where it sits
- Layer: [L6 Managed agent platform](../layers/l6-managed-agent-platform.md)
- Runs on: Letta-managed cloud sandboxes; LLMs from API providers (Anthropic, OpenAI, Gemini, Bedrock, etc.) or bring-your-own keys
- Deploys to / hosts: agents created through the SDK or CLI
- Speaks: MCP ([MCP](mcp.md)), ACP, Slack/GitHub integrations
- Alternatives (same layer): [Claude Managed Agents](claude-managed-agents.md), [Bedrock AgentCore](bedrock-agentcore.md), [LangSmith Deployment](langgraph-platform.md)

## L6 test
Applies to the Letta Cloud backend (the self-hosted App Server is the alternative).

| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | Cloud agents execute "in a cloud sandbox"; "the sandbox is where the agent's tools run, while its memory and conversation state remain hosted in Letta Cloud" | https://docs.letta.com/platform/cloud-agents/index.md (2026-12-08) |
| T2 agent lifecycle as service resource | met | `createAgent()` returns an agent id; `client.agents.list/retrieve/update/delete`; sessions resumed by id | https://docs.letta.com/agent-sdk/agents/index.md (2026-12-08) |
| T3 agent-ops facility beyond inference | met | memory blocks and MemFS, conversations, schedules, secrets, tool execution in sandbox | https://docs.letta.com/llms.txt (2026-12-08) |

Verdict: L6

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Not code: you create an agent (model, persona/human memory, skills, base tools) via API; you write the client app. Tools run in the sandbox | VERIFIED | https://docs.letta.com/agent-sdk/agents/index.md (2026-12-08) |
| Frameworks accepted | Letta's own harness only; no bring-your-own-framework path seen | VERIFIED (absence in docs index; not proof) | https://docs.letta.com/llms.txt (2026-12-08) |
| Session isolation | Hundreds or thousands of parallel conversations, "each in its own isolated computer"; conversations are threads on one agent | VERIFIED (vendor doc) | https://docs.letta.com/platform/cloud-agents/index.md (2026-12-08) |
| Memory | Memory blocks, git-versioned MemFS, shared memory across conversations, background "dreaming"; storage per memory repository 5 MiB (Free), 50 MiB (Pro) | VERIFIED | https://docs.letta.com/llms.txt , https://www.letta.com/pricing (2026-12-08) |
| Identity / auth | Agent ids; API key; Enterprise has RBAC and SAML/OIDC SSO; secrets store for agents | VERIFIED | https://www.letta.com/pricing (2026-12-08) |
| Tool gateway / MCP | MCP supported (remote MCP tools execute at the MCP provider, no Letta credit cost) | VERIFIED | https://www.letta.com/pricing (2026-12-08) |
| Observability / A2A | Usage dashboard seen; tracing and A2A not found: unknown | UNVERIFIED | https://www.letta.com/pricing (2026-12-08) |
| Pricing unit | Free $0 (3 stateful agents, BYOK); Pro $20/month incl. $20 credits (20 agents); Teams Pro $20/seat/month; Enterprise custom. Credits: 1,000 = $1; sandbox $0.24 / $0.47 / $0.70 per running hour (Regular / Large / Xlarge); server-side tool CPU $0.00015/s | VERIFIED | https://www.letta.com/pricing (2026-12-08) |

## Limits and gotchas
- Pricing is per-seat plus credits, with a cap on number of stateful agents per plan, unlike per-execution platforms.
- Heavy coding or computer-use agents consume credits quickly; docs estimate ~$100/month or more for casual coding use.
- `systemPrompt` and `disallowedTools` can only be set at agent creation.
- Regions and compliance certifications: unknown (not read).
- The docs target "Letta Code"-style agents (coding and personal assistants); fit for generic backend agent workloads is not documented beyond the Agent SDK.

## Run it locally?
Yes, via the open-source Letta Code CLI local runtime (state stays on-device, no Letta account needed) or the self-hosted Letta App Server for an always-on host. That is the self-hosted alternative, not Letta Cloud.

## Pricing
Checked 2026-12-08 · pricing page: https://www.letta.com/pricing (redirects to the docs pricing page). Region: not stated (US list USD). Letta uses credits: "1,000 credits = $1."
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Cloud sandbox runtime (Regular / Large / Xlarge) | remote sandbox the agent's tools run in | "$0.24 / $0.47 / $0.70 Price per running hour" | "Runtime is prorated by running time, with no included free runtime allowance. Stopped sandbox storage is not charged." vCPU/GB per size: not read | VERIFIED | pricing page |
| Server-side tool CPU time | tools executed on the Letta API | "$0.00015/sec" | per second | VERIFIED | pricing page |
| Web search / fetch tools | search tool calls | "Letta built-in tools are free, with the exception of web search/fetch tools." Price not stated | unknown | UNVERIFIED | pricing page |
| Model requests (Letta-hosted models) | tokens | "Model requests consume credits at a rate depending on model API pricing." Per-model table at chat.letta.com/preferences/models not loaded; markup over provider list price: unknown | per token | UNVERIFIED | pricing page |
| Model requests with your own key | tokens | "usage goes directly through your provider account instead of consuming Letta credits" (BYOK on all plans) | n/a | VERIFIED | pricing page |
| Remote MCP tools / client-side tools | tool calls | "do not have a credit cost" / "run on your machine, so they do not incur a credit cost" | n/a | VERIFIED | pricing page |
| Plans (seats and agent cap) | subscription | Free $0 (up to 3 stateful agents, 5 MiB per memory repository); Pro "$20/month" with "$20/month in credits", up to 20 stateful agents, 50 MiB; Teams Pro "$20 /seat/month"; Enterprise custom, contact us | per month / per seat | VERIFIED | pricing page |

**Modifiers:** none stated (no batch, cache, priority or region price). Memory: no per-record or per-retrieval meter; storage limited per memory repository (5 MiB Free, 50 MiB Pro).
**Free tier and credits:** Free plan has no included model usage ("bring your own API keys or an external coding plan, or purchase credits"); Pro includes $20/month credits (expiry/rollover not stated: UNVERIFIED). "Free accounts can purchase and use runtime credits without Pro."
**Tier gates:** adding members needs Teams Pro; RBAC, SAML/OIDC SSO, dedicated support, volume pricing: Enterprise (contact us). Stateful agent caps: 3 / 20 (Free / Pro).
**Limits that act like prices:** Pro credits are a $20 allowance; "When your included credits run out, you can keep going by purchasing more credits or enabling auto top-up". Agent caps (3 / 20). Docs estimate: casual coding "~$100/mo+", power users "$200+/mo".
**Idle / hidden costs:** Sandbox idle: billed only "per running hour"; stopped sandbox storage free. Whether an idle but running sandbox stops automatically: not stated. Quote: "Runtime is prorated by running time, with no included free runtime allowance." No minimum billable unit found. Web search fee unpublished.
**Price history (last 12 months):** (clerk price-platforms-h2, VERIFIED-ARCHIVE text, 2026-12-08; dates are brackets, not pinned)
| date | change | source |
|---|---|---|
| 2025-12-06 (baseline) | plans Free / Pro / Enterprise; "Pro $20 / month / 20,000 monthly credits" | http://web.archive.org/web/20251206025752/https://www.letta.com/pricing |
| by 2026-02-18 | Pro becomes "$20 / month / $20 of monthly API credits"; new "Max $200 / month" plan | http://web.archive.org/web/20260218152358/https://www.letta.com/pricing |
| by 2026-04-21 | adds "Max Lite $100 / month", "API Plan $20 / month", "$0.10 / active agent / mo", "$0.00015 / sec tool execution" ("Server-side tools on the Letta API incur a credit cost for CPU time"); "Pay-as-you-go pricing for additional models or overage" | http://web.archive.org/web/20260421103310/https://www.letta.com/pricing |
Later snapshots (2026-06-26, 2026-08-04, 2026-10-26) not compared.

**Scenarios** (tokens via BYOK with Claude Sonnet 5.5 as read 2026-12-08: $2 in / $10 out / $0.10 cache-read per MTok, billed by Anthropic not Letta; Letta-hosted model credit rates unknown; CALCULATED):
- S1: tokens 60,000×$2/1M + 8,000×$10/1M = $0.20. Sandbox Regular $0.24/h: wall-clock (10/60)×0.24 = $0.040; running-only 20% (2/60)×0.24 = $0.008. Server-side tool CPU, assuming 1 s per call: 20×1×$0.00015 = $0.003. Total $0.243 wall-clock / $0.211 active-only. If all 20 were web searches: price unpublished, no figure.
- S2: 500k×$2/1M + 500k×$0.10/1M + 100k×$10/1M = $2.05 (BYOK). Retrieval meter: none. Platform: n/a.
- S3: sandbox 1,000 h×$0.24 = $240 (active-only 200 h: $48); tool CPU 120,000×1 s×$0.00015 = $18 (1 s per call is an assumption); tokens 360M×$2/1M + 48M×$10/1M = $1,200 (BYOK). Letta credits needed $258 (Pro's $20 fee supplies $20 of them, so Pro or Free costs the same). Total $258 + $1,200 = $1,458 ($66 + $1,200 = $1,266 active-only).
- S4: 10 Teams Pro seats 10×$20 = $200; tokens 20M×$2/1M + 2M×$10/1M = $60 (BYOK); plus S3 $1,458 = $1,718. If the seat plans' $20 credits apply to the shared agent's $258 credits, subtract up to $200 (not confirmed: UNVERIFIED).

## Sources
- https://www.letta.com/pricing (VERIFIED, 2026-12-08; Pricing section)
- http://web.archive.org/web/20251206025752/https://www.letta.com/pricing (Wayback, price history)
- https://docs.letta.com/ (VERIFIED, 2026-12-08)
- https://www.letta.com/pricing (VERIFIED; redirect to docs pricing content, 2026-12-08)
- https://docs.letta.com/platform/cloud-agents/index.md (VERIFIED, 2026-12-08)
- https://docs.letta.com/agent-sdk/agents/index.md (VERIFIED, 2026-12-08)
- https://docs.letta.com/llms.txt (VERIFIED, 2026-12-08)
