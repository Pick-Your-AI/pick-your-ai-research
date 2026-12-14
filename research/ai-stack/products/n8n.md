---
title: n8n
layer: L3
also_layers: [L1]
role: sdk-framework
operated_by: hybrid
license: source-available (Sustainable Use License v1.0, fair-code; not OSI open source; .ee files under n8n Enterprise License)
maturity: GA
vendor: n8n
---
# n8n
n8n is a fair-code workflow-automation platform with a visual canvas, 1500+ integrations and AI Agent nodes for building LLM agents inside workflows. Teams use it to wire models, tools and business systems together with optional JavaScript/Python code. It is source-available, not open source: the Sustainable Use License limits use to internal business or non-commercial purposes. It is also a finished, hosted-or-self-run product with a UI, so it spans L1.

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md) (main job: building the agent/workflow loop); also [L1 Application](../layers/l1-application.md) because it ships a complete editor/runner app, not just a library
- Runs on: Node.js server (self-hosted) or n8n Cloud (plain text, vendor-operated)
- Deploys to: self-host (Docker/npm) or n8n Cloud
- Speaks: [MCP](mcp.md) (client and server nodes); calls model providers at [L7](../layers/l7-model-api-gateway.md)
- Alternatives (same layer): [Dify](dify.md), [Langflow](langflow.md)

operated_by is `hybrid`: the same product is offered both self-hosted and as vendor-run n8n Cloud.

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| How you build | Visual canvas combined with JavaScript, Python and npm packages in code nodes. | VERIFIED | https://github.com/n8n-io/n8n (README, 2026-12-08) |
| Model-agnostic | README: connect to OpenAI, Anthropic, Google or open-source models and switch providers. | VERIFIED | https://github.com/n8n-io/n8n (2026-12-08) |
| AI Agent nodes | The AI nodes ship in the package `@n8n/n8n-nodes-langchain` (v3.6.0 on master), which contains `Agent` and `AgentTool` nodes and depends on `@langchain/core` and `@langchain/langgraph`; so the AI Agent node is built on LangChain JS. README also links an "AI & LangChain Guide". | VERIFIED | https://raw.githubusercontent.com/n8n-io/n8n/master/packages/@n8n/nodes-langchain/package.json (2026-12-08, checked by area lead) |
| MCP | Client and server: the same package ships `McpClient`, `McpClientTool` and `McpRegistryClientTool` nodes (call MCP servers) and an `McpTrigger` node (expose a workflow as an MCP server), plus an MCP OAuth2 credential type. | VERIFIED | https://raw.githubusercontent.com/n8n-io/n8n/master/packages/@n8n/nodes-langchain/package.json (2026-12-08) |
| A2A | Unknown. | UNVERIFIED | — |
| State / multi-agent | Multi-step workflows with human approvals and observability (README). Agent-to-agent pattern: workflow composition; specifics unknown. | MARKETING | https://github.com/n8n-io/n8n (2026-12-08) |
| Licence | Sustainable Use License v1.0: use/modify only for own internal business purposes or non-commercial/personal use; distribute only free of charge for non-commercial purposes. `.ee.` files need an Enterprise License. | VERIFIED | https://github.com/n8n-io/n8n/blob/master/LICENSE.md (2026-12-08) |
| Latest version | n8n@3.5.4, published 2026-12-07, not a prerelease. | VERIFIED | https://github.com/n8n-io/n8n/releases/latest (2026-12-08) |

## Limits and gotchas
- Not OSI open source. Reselling n8n or embedding it in a paid product you offer to others falls outside the stated limitations; check with counsel and the n8n docs on embedding.
- Enterprise features live in `.ee` files under a separate commercial licence.
- The README is vendor text; operational claims like "trust with real work" are MARKETING.
- Major version 3.x as of this date; workflow and node behaviour may differ from older tutorials.

## Run it locally?
Yes. n8n self-hosts via Docker or npm (README links the self-host path); the free self-hosted use is subject to the Sustainable Use License. Model API keys are still needed, or point nodes at a local server such as [Ollama](ollama.md) (capability to use Ollama not verified here).

## Pricing
Checked 2026-12-08 · pricing page: https://n8n.io/pricing/
Software: n8n Community Edition is free but source-available under the Sustainable Use License (fair-code). Quote: "You may use or modify the software only for your own internal business purposes or for non-commercial or personal use. You may distribute the software or provide it to others only if you do so free of charge for non-commercial purposes." (https://raw.githubusercontent.com/n8n-io/n8n/master/LICENSE.md, 2026-12-08). Reselling n8n as a hosted service therefore needs a commercial licence. Priced offering: n8n Cloud (hosted by n8n) and Business/Enterprise self-hosted licences. Currency on the page is EUR (€), not USD; no conversion applied.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Workflow execution | one complete run of a workflow, "regardless of complexity" | Starter "20€ /mo, billed annually" for "2.5K workflow executions"; Pro "50€ /mo, billed annually" for "10K workflow executions"; Business "667€ /mo, billed annually" for "40K workflow executions" (self-hosted only); Enterprise "Custom" | monthly quota; "An execution is a single run of your entire workflow. It doesn't matter how many steps are in the workflow or how much data it processes." | VERIFIED | https://n8n.io/pricing/ (2026-12-08) |
| Concurrent executions | parallel runs allowed | Starter "5 concurrent executions"; Pro "Up to 50"; Enterprise "200+" | cap | VERIFIED | same |
| Assistant credits (preview) | n8n's AI assistant usage | Starter "1,600/month"; Pro "Up to 9,600/month" | monthly | VERIFIED | same |
| Overage | executions above quota | "If you exceed your quota, rest assured your workflows will continue running without interruption, but overage charges may apply if you do not upgrade to the next usage tier." rate not published | UNVERIFIED rate | VERIFIED (text) | same |

**Modifiers:** monthly vs annual toggle: "Annually (Save 17%)" (monthly-billing prices not read). Startup plan: "Under 20 employees? ... get 50% off Business." Trial: "Trial limits: 1,000 executions, 5 concurrent executions, a 180-second execution timeout, and 1 team project"; Starter/Pro "No credit card required".
**Free tier and credits:** free trial (limits above); Community Edition self-hosted is free under the licence above.
**Tier gates:** Pro: 3 shared projects, admin roles, 7 days of insights, metric-based evaluations, workflow history. Business (self-hosted only): 6 shared projects, "SSO and LDAP", "Multiple environments", "Queue mode for scaling", "Version control using Git", 30 days of insights. Enterprise: "Unlimited shared projects", "200+ concurrent executions", "External secret store integration", "Log streaming", "Extended data retention", "Dedicated support with SLA", 365 days of insights. Gateway credits (AI models without API keys): not included on Enterprise column.
**Limits that act like prices:** executions per month and concurrent executions (5/50/200+); execution timeout (180 s on trial); saved-execution history is capped by count, storage and retention days ("Reaching a limit does not stop your workflows from running.").
**Idle / hidden costs:** "If it doesn't run, you don't pay" (executions only count when a workflow runs start to finish); no per-step or per-user charge; self-hosted Business licence still priced by execution volume.
**Price history (last 12 months):** plan prices did not change; AI-credit allowances did (VERIFIED-ARCHIVE, raw snapshots of https://n8n.io/pricing/ read as text on 2026-12-08; prices are in EUR on this page).
- 2025-12-09, 2026-03-11, 2026-06-11, 2026-09-08 | Starter "20€ /mo, billed annually" 2.5K workflow executions; Pro "50€ /mo, billed annually" 10K workflow executions (the 2026-03-11 snapshot reads "Custom number of w..." instead of "10K" for Pro - truncated in my extraction, not resolved); Business "667€ /mo, billed annually" 40K workflow executions; Business overage FAQ "4,000 EUR for extra buckets of 300,000 executions" - all identical in all four snapshots | http://web.archive.org/web/20251209063404/https://n8n.io/pricing/ , http://web.archive.org/web/20260311081920/https://n8n.io/pricing/ , http://web.archive.org/web/20260611132634/https://n8n.io/pricing/ , http://web.archive.org/web/20260908192214/https://n8n.io/pricing/
- between 2026-06-11 and 2026-09-08 | AI allowance meter renamed and enlarged: "50 AI Workflow Builder credits" (Starter), "150 AI Workflow Builder credits" (Pro) -> "2,300 AI credits/month" (Starter), "Up to 13,700 AI credits/month" (Pro; FAQ: "2,300 on Starter and 5,700 or 13,700" on Pro) | http://web.archive.org/web/20260908192214/https://n8n.io/pricing/
- between 2026-09-08 and 2026-12-08 | today's page (see the Assistant-credits row above) says Starter "1,600/month" and Pro "Up to 9,600/month", i.e. lower than the 2026-09-08 snapshot (2,300 / up to 13,700); date of this change unknown (no snapshot between)

**Scenarios (CALCULATED; model tokens excluded; assumption: one S1 session = 1 execution regardless of its ~41 steps):**
- S1: 1 execution; effective cost on Pro at full quota = €50 / 10,000 = €0.005 per execution (annual billing); Starter €20 / 2,500 = €0.008.
- S2: 2,000 questions = 2,000 executions (if 1 execution per question) → Starter €20/mo (2.5K quota).
- S3: 6,000 executions/month (200 × 30) exceeds Starter's 2.5K; Pro 10K covers it → €50/mo (billed annually); concurrency 5-50 sufficient (200 sessions/day × 10 min ≈ 1.4 average concurrent).
- S4: seats are not priced; 10 people add executions only if they trigger workflows (unknown) → S4 = S3 = €50/mo on Pro, 3 shared projects (a 10-person team may need Business, €667/mo, self-hosted only; not required by volume).

## Sources
- https://n8n.io/pricing/ (accessed 2026-12-08)
- https://raw.githubusercontent.com/n8n-io/n8n/master/LICENSE.md (accessed 2026-12-08)
- https://github.com/n8n-io/n8n (README; 2026-12-08)
- https://github.com/n8n-io/n8n/blob/master/LICENSE.md (2026-12-08)
- https://github.com/n8n-io/n8n/releases/latest (2026-12-08)
- https://raw.githubusercontent.com/n8n-io/n8n/master/packages/@n8n/nodes-langchain/package.json (AI/MCP node list and LangChain dependencies; 2026-12-08)
- https://docs.n8n.io/advanced-ai/ (fetch returned no readable text; UNVERIFIED)
- Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251209063404/https://n8n.io/pricing/ ; http://web.archive.org/web/20260311081920/https://n8n.io/pricing/ ; http://web.archive.org/web/20260611132634/https://n8n.io/pricing/ ; http://web.archive.org/web/20260908192214/https://n8n.io/pricing/
