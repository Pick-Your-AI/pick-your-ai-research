---
title: Agno
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (Apache-2.0)
maturity: GA
vendor: agno-agi
---
# Agno
Agno (formerly Phidata) is an open-source Python framework for building agents, teams of agents and workflows, plus "AgentOS", a FastAPI-based runtime that serves them as an API and MCP server with sessions, auth, approvals and scheduling. Developers import the SDK to build the agent loop; platform teams self-host AgentOS next to their own Postgres. The repo README now markets Agno as a "self-managing agent platform" and adds a "Company OS" layer on top (projects, tasks, routines); this page covers the L3 SDK and its self-hosted runtime. The `os.agno.com` UI is a separate control interface.

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Runs on: Python; AgentOS is a FastAPI app; PostgreSQL storage in the official templates; model APIs at [L7](../layers/l7-model-api-gateway.md)
- Deploys to: self-hosted via templates for Docker, Railway, AWS, GCP, Azure, Fly.io, Render, Modal, Helm (README)
- Speaks: [MCP](mcp.md) (client via `MCPTools`, and AgentOS as MCP server), [A2A](a2a.md) (serve and client)
- Alternatives (same layer): [CrewAI](crewai.md), [Pydantic AI](pydantic-ai.md), [LangGraph](langgraph.md), [OpenAI Agents SDK](openai-agents-sdk.md), [Letta](letta.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | Python | VERIFIED | https://github.com/agno-agi/agno (2026-12-08) |
| Rename | Repo previously `phidatahq/phidata` (`phi.*` imports); v1.0.0 published 2025-01-30 is described as "a major refactor to be coupled with the launch of Agno" (`phi.model.x` to `agno.models.x`) | VERIFIED | https://github.com/agno-agi/agno/releases/tag/v1.0.0 (2026-12-08) |
| Building blocks | Agents, teams (delegation), workflows (routing, conditions, loops, parallel steps), memory, knowledge, tools, human approval, durable background execution | VERIFIED | https://github.com/agno-agi/agno (README, 2026-12-08) |
| AgentOS runtime | Yes: docs describe it as the "FastAPI runtime that serves your agents, teams, and workflows"; self-hosted in your cloud; local REST API with persistent sessions; auth, RBAC, resume/replay | VERIFIED | https://docs.agno.com/agent-os/overview ; https://docs.agno.com/agent-os/run-your-os (via llms.txt, 2026-12-08) |
| Model-agnostic | README mentions building with Agno, Claude Agent or Codex SDKs; the provider list was not read | UNVERIFIED | https://github.com/agno-agi/agno (2026-12-08) |
| MCP support | Client: `MCPTools`, with elicitation (`elicitation_handler`) and opt-in MCP Tasks added in v3.3.1; server: AgentOS exposes an MCP server, sign-in via `AgentOSAuth` | VERIFIED | https://github.com/agno-agi/agno/releases/tag/v3.3.1 (2026-12-08) |
| A2A support | AgentOS A2A interface exposes agents; first-party `A2AClient` calls remote A2A agents (REST or JSON-RPC) | VERIFIED | https://docs.agno.com/llms.txt entries "A2A" and "A2A Client" (2026-12-08) |
| State / persistence | Database-backed sessions and memory (PostgreSQL in templates); durable queue for background jobs | VERIFIED | https://github.com/agno-agi/agno (README, 2026-12-08) |
| Tracing | OpenTelemetry traces, stored in a configured database or exported to observability backends | VERIFIED | https://docs.agno.com/tracing/overview (listed in llms.txt, 2026-12-08) |
| Latest stable version | v3.3.1, published 2026-12-07 | VERIFIED | https://github.com/agno-agi/agno/releases/tag/v3.3.1 (2026-12-08) |

## Limits and gotchas
- Scope creep: the README leads with "self-managing agent platform", Company OS, Slack proactive agents and a hosted UI. Only the SDK and AgentOS runtime are L3; do not treat "Company OS" features as framework basics.
- v3.3.1 itself pinned OpenTelemetry below 1.46 because newer versions broke fresh AgentOS installs (HTTP 500 on every route), a sign of fast-moving dependency coupling.
- Major versions moved quickly (v1.0.0 Jan 2025, v3.3.1 Dec 2026); check migration notes between majors. The v2.0.0 date was not confirmed.
- The AgentOS UI at os.agno.com is a hosted control surface; the page does not rate its terms.

## Run it locally?
Yes. `pip install agno`, build an agent, serve it with AgentOS (FastAPI, uvicorn) and a local Postgres or SQLite-style database; the README points to a Docker template for a full local platform.

## Pricing
Checked 2026-12-08 · pricing page: https://www.agno.com/pricing
Software: Agno SDK + AgentOS runtime are free and open source (Apache-2.0). Only the hosted control plane (os.agno.com) is priced. Model tokens are billed at L7.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Runtime / serving agents | running AgentOS yourself | "$0/month"; "serving your agents costs nothing on any plan" | n/a, self-hosted in your VPC | VERIFIED | https://www.agno.com/pricing (2026-12-08) |
| Pro plan base | control plane pointed at a live AgentOS: 3 team seats + 1 live connection | "$150/month" | monthly | VERIFIED | https://www.agno.com/pricing (2026-12-08) |
| Extra team seat | a person who builds/operates in the control plane | "$30/mo per additional seat" | per seat per month | VERIFIED | same |
| Extra live connection | a deployed AgentOS URL connected to the control plane | "$95/mo per additional live connection" | per connection per month | VERIFIED | same |
| SAML SSO add-on (Pro) | SSO | "$300/mo add-on" | monthly | VERIFIED | same |
| Enterprise | end-user identity, custom RBAC | contact sales (no price shown) | n/a | VERIFIED | same |

**Modifiers:** none metered. FAQ: "There are no per-event fees, no token fees and no egress fees. You pay for seats and live connections. Monitoring, retention, knowledge and everything else inside a connection is unmetered."
**Free tier and credits:** Free plan "connects the control plane to AgentOS instances on your own machine". Pro has a "14-day free trial".
**Tier gates:** a live (non-local) connection requires Pro; SAML SSO is a $300/mo add-on on Pro, included on Enterprise; custom RBAC with per-resource scoping and end-user management are Enterprise.
**Limits that act like prices:** seats (3 included) and live connections (1 included) are the effective caps; "usage inside a connection stays unlimited".
**Idle / hidden costs:** data lives in your own database/VPC ("Agno never holds a copy of your data"), so you pay your own hosting/Postgres cost; nothing is billed by Agno for idle.
**Price history (last 12 months):** prices unchanged; included seats fell from 4 to 3 (VERIFIED-ARCHIVE, raw snapshots of https://www.agno.com/pricing read as text on 2026-12-08; the page changed often in the archive - 24 distinct digests 2025-12-10 to 2026-11-25 per an earlier CDX query - but the price lines did not).
- 2025-12-10 | plan "Starter $150/mo" ("For managing production systems"): "Control Plane for live AgentOS", "1 live connection", "4 total seats included", add-ons "$30/mo per seat", "$95/mo per live connection"; Free = open source | http://web.archive.org/web/20251210060127/https://www.agno.com/pricing
- 2026-02-25 and 2026-06-05 | same $150/mo, 1 live connection, "4 total seats included", "$30/mo per seat", "$95/mo per live connection"; the plan is now labelled "Pro" in the page text (the structured data still says "Starter") | http://web.archive.org/web/20260225080617/https://www.agno.com/pricing , http://web.archive.org/web/20260605231107/https://www.agno.com/pricing
- between 2026-06-05 and 2026-09-01 | "4 total seats included" -> "three team seats and one live connection for $150 per month" (same as today's page); "Extra seats are $30 per month each", "Each additional connection is $95 per month" unchanged; title "Free Runtime, $150 for the Control Plane" | http://web.archive.org/web/20260901165226/https://www.agno.com/pricing
- The $300/mo SAML SSO add-on in the table above was not found in the snapshots' text (not dated).

## Sources
- https://github.com/agno-agi/agno (README), accessed 2026-12-08, primary
- https://raw.githubusercontent.com/agno-agi/agno/main/LICENSE (Apache License 2.0), accessed 2026-12-08
- https://github.com/agno-agi/agno/releases/tag/v3.3.1 , accessed 2026-12-08
- https://github.com/agno-agi/agno/releases/tag/v1.0.0 , accessed 2026-12-08
- https://docs.agno.com/llms.txt (index of AgentOS, A2A, tracing pages), accessed 2026-12-08
- Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251210060127/https://www.agno.com/pricing ; http://web.archive.org/web/20260225080617/https://www.agno.com/pricing ; http://web.archive.org/web/20260605231107/https://www.agno.com/pricing ; http://web.archive.org/web/20260901165226/https://www.agno.com/pricing
