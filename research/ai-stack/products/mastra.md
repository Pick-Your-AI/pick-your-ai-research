---
title: Mastra
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (Apache-2.0 core; `ee/` directories under a separate license)
maturity: GA
vendor: Kepler Software, Inc. (Mastra)
---
# Mastra
Mastra is an open-source TypeScript framework for building AI agents and applications. Developers use it to define agents (LLM plus tools in a loop), graph-based workflows, memory, evals and tracing, then embed it in a React/Next.js/Node app or run it as a standalone server. It is a library plus a dev server, not a hosted platform; the company also offers a cloud service (Mastra Cloud), which is a separate product and not covered here.

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Runs on: Node.js / TypeScript; model APIs at [L7](../layers/l7-model-api-gateway.md)
- Deploys to: standalone server or inside existing Node/Next.js apps (README); vendor cloud is a separate product (plain text: Mastra Cloud)
- Speaks: [MCP](mcp.md) (author servers; client usage in docs), [A2A](a2a.md), ACP
- Alternatives (same layer): [Vercel AI SDK](vercel-ai-sdk.md), [LangGraph](langgraph.md) (JS), [Pydantic AI](pydantic-ai.md) (Python), [OpenAI Agents SDK](openai-agents-sdk.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | TypeScript (npm packages under `@mastra/*`) | VERIFIED | https://github.com/mastra-ai/mastra (2026-12-08) |
| Model-agnostic | "Model routing": 40+ providers behind one interface (OpenAI, Anthropic, Gemini named); scaffold asks for openai, anthropic, google or xai | VERIFIED | https://github.com/mastra-ai/mastra (README, 2026-12-08) |
| Agents and workflows | Agents loop over tools until a final answer or stop condition; workflows are a graph engine (`.then()`, `.branch()`, `.parallel()`) | VERIFIED | https://github.com/mastra-ai/mastra (README, 2026-12-08) |
| State / persistence | Storage remembers execution state; suspend and resume for human-in-the-loop; memory types: message history, semantic recall, working memory, observational memory | VERIFIED | https://mastra.ai/llms.txt ; README (2026-12-08) |
| MCP support | Author MCP servers exposing agents, tools and resources; docs section "tools-mcp/mcp-overview" | VERIFIED | https://github.com/mastra-ai/mastra (README, 2026-12-08) |
| A2A support | Docs index lists an A2A connections page and says agents connect via "MCP, A2A, and ACP"; page body not read | VERIFIED (listed) | https://mastra.ai/llms.txt (2026-12-08) |
| Evals | Model-graded, rule-based and programmatic scorers for agents and workflows | VERIFIED | https://mastra.ai/llms.txt (2026-12-08) |
| Tracing / observability | Hierarchical spans across agents, workflows, tools and model calls; metrics docs | VERIFIED | https://mastra.ai/llms.txt (2026-12-08) |
| UI integration | Works with Vercel AI SDK UI and CopilotKit | VERIFIED | https://github.com/mastra-ai/mastra (README, 2026-12-08) |
| Latest stable version | `@mastra/core@1.87.0`, release "December 2, 2026", published 2026-12-03 (not a pre-release). Date of 1.0.0: unknown (lookup returned 404) | VERIFIED (latest) / UNVERIFIED (1.0 date) | https://github.com/mastra-ai/mastra/releases (2026-12-08) |

## Limits and gotchas
- Licence is not purely Apache-2.0: the repo's `LICENSE.md` says content under any directory named `ee/` (for example `@mastra/core/auth/ee`, `@mastra/core/agent-builder/ee`, `@mastra/editor/ee`) falls under a separate `ee/LICENSE`; everything else is Apache-2.0, copyright Kepler Software, Inc. I did not read `ee/LICENSE`; check it before relying on enterprise-edition features.
- TypeScript only; no Python SDK.
- Monorepo with many packages and a very fast release cadence (1.87 by Dec 2026); pin versions per package.
- Hosted deployment and managed observability are vendor-cloud products; whether features differ from self-hosted was not checked.

## Run it locally?
Yes. `npm create mastra@latest`, choose a provider and key, and run the dev server locally. Storage options for memory/workflow state are configurable; defaults not checked.

## Pricing
Checked 2026-12-08 · pricing page: https://mastra.ai/pricing
Software: Mastra framework is free and open source (Apache-2.0 core; `ee/` directories under a separate licence). Priced offering: Mastra Platform (cloud hosting; "Prices per workspace, each month."). Model tokens are billed at L7.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Compute: memory | memory held by Serverless projects and sandboxes (running agents) | Free "360 GB-hours"; Starter "720 GB-hours"; Team "3.6K GB-hours"; "then $0.25 / GB-hour" | per GB-hour | VERIFIED | https://mastra.ai/pricing (2026-12-08) |
| Compute: vCPU | CPU of Serverless projects and sandboxes | Free "40 vCPU-hours"; Starter "100 vCPU-hours"; Team "400 vCPU-hours"; "then $0.25 / vCPU-hour" | per vCPU-hour | VERIFIED | same |
| Connections | "Connect" meter (concurrent connections) | Free "5 connections"; Starter "10"; Team "50"; "then $0.50 / connection" | per connection | VERIFIED (what a "connection" is: UNVERIFIED) | same |
| Egress | data out, "Shared after each project's own egress" | Free "10 GB"; Starter "25 GB"; Team "50 GB"; "then $0.10 / GB" | per GB | VERIFIED | same |
| Observability events | traces/events recorded | Free "100K"; Starter "250K"; Team "10M"; "then $10 / 100K events" | per 100K events | VERIFIED | same |
| Plan fee | subscription | Free "/ month"; Starter "$25 / month"; Team "$250 / month"; Enterprise "Custom" | per workspace per month | VERIFIED | same |
| Additional projects | extra dedicated projects | "Additional projects at the sizes below" (Small/Medium/Large); prices not extractable from the page text | per project | UNVERIFIED | same |

**Modifiers:** none published (no batch/region modifiers). Unlimited agents, users, deploys on every plan.
**Free tier and credits:** Free plan: unlimited agents/users/deployments, 360 GB-hours, 40 vCPU-hours, 100K observability events, 10 GB shared egress, 5 connections. No expiry stated.
**Tier gates:** Starter: "1 small dedicated project", "Usage alerts"; Team: "2 medium dedicated projects", "SOC 2 report"; Enterprise: "RBAC", "SSO", "Audit logs", "Custom connections", "Dedicated Support"; Static IP and OIDC rows shown "Not included" on Free/Starter/Team.
**Limits that act like prices:** allowances above; connections 5/10/50.
**Idle / hidden costs:** compute is billed in GB-hours/vCPU-hours (whether idle sandboxes keep billing was not stated); egress after the allowance; observability events beyond allowance at $10 / 100K.
**Price history (last 12 months):** (VERIFIED-ARCHIVE, raw snapshots of https://mastra.ai/pricing read as text on 2026-12-08; no snapshot exists near 2026-06-08).
- 2025-12-11 and 2026-04-01 | no platform prices published: the page says "Free to start. Pricing launches Q1 2026" (both snapshots still carry this sentence) | http://web.archive.org/web/20251211185507/https://mastra.ai/pricing , http://web.archive.org/web/20260401133259/https://mastra.ai/pricing
- 2026-09-08 | first priced page in the archive: plans "Starter Free for everyone $0 / month" (observability "100K events + $10/100K", "CPU time 24 CPU hours + $0.35/hr", "Data retention 15 days", egress "10GB then $0.10/GB") and "Teams For growing teams $250 / month" ("1M events + $8/100K", "250 CPU hours + $0.25/hr", "Data retention 6 months", "100GB then $0.10/GB"); "Persistent Server (24/7 Uptime) $100/project"; add-on "$0.00008/sec"; Gateway "Market Rate + 5.5%"; memory tokens "100,000 then $10/1M" (Starter) / "1M then $10/1M" (Teams); Enterprise custom | http://web.archive.org/web/20260908232446/https://mastra.ai/pricing
- between 2026-09-08 and 2026-12-08 (no snapshot in between) | structure differs from today's page above: plans Free / Starter "$25 / month" / Team "$250 / month" (a $25 tier is not on the 2026-09-08 page); compute metered as GB-hours and vCPU-hours "then $0.25 / GB-hour" and "then $0.25 / vCPU-hour" instead of "CPU hours + $0.35/hr" (Starter) / "$0.25/hr" (Teams); Team observability allowance 1M events + "$8/100K" -> "10M" + "$10 / 100K events"; "Connections" meter appears. Team $250 and Free-plan egress 10 GB and 100K events and "$0.10 / GB" unchanged. Which date each change took effect is unknown.

**Scenarios (CALCULATED; tokens excluded; assumptions: S1 sandbox/serverless project at 1 vCPU / 2 GiB for 10 min, 41 observability events per session, egress and connections ignored; marginal rates beyond allowance):**
- S1: memory 2 GB × (10/60) h = 0.333 GB-h × $0.25 = $0.0833; vCPU 1 × (10/60) = 0.1667 vCPU-h × $0.25 = $0.0417; events 41 × $10 / 100,000 = $0.0041. ≈ $0.129.
- S2: n/a (Mastra Platform does not meter retrieval queries).
- S3: 1,000 session-hours → memory 2,000 GB-h, vCPU 1,000 vCPU-h; events 6,000 × 41 = 246,000. Starter: $25 + (2,000 − 720) × $0.25 + (1,000 − 100) × $0.25 = $25 + $320 + $225 = $570 (events 246,000 < 250K incl.). Team: $250 + (2,000 − 3,600 < 0 → $0) + (1,000 − 400) × $0.25 = $250 + $150 = $400 (events < 10M). Cheapest: Team $400/month. (If agent held up 24/7 for 720 h at 1 vCPU/2 GiB: memory 1,440 GB-h, vCPU 720 vCPU-h → Team $250 + $0 + (720 − 400) × $0.25 = $330.)
- S4: seats unlimited and free, so S4 = S3 = $400/month on Team.

## Sources
- https://mastra.ai/pricing (accessed 2026-12-08)
- https://github.com/mastra-ai/mastra (README), accessed 2026-12-08, primary
- https://raw.githubusercontent.com/mastra-ai/mastra/main/LICENSE.md , accessed 2026-12-08
- https://api.github.com/repos/mastra-ai/mastra/releases/latest (tag `@mastra/core@1.87.0`), accessed 2026-12-08
- https://mastra.ai/llms.txt (docs index), accessed 2026-12-08
- Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251211185507/https://mastra.ai/pricing ; http://web.archive.org/web/20260401133259/https://mastra.ai/pricing ; http://web.archive.org/web/20260908232446/https://mastra.ai/pricing
