---
title: Dify
layer: L3
also_layers: [L1]
role: sdk-framework
operated_by: hybrid
license: source-available (Dify Open Source License: modified Apache-2.0 with multi-tenant and logo/copyright conditions)
maturity: GA
vendor: LangGenius
---
# Dify
Dify is an LLM application development platform from LangGenius. It combines a visual workflow canvas, RAG pipeline, agents, model management and observability integrations, and publishes the result as an app or API. Teams self-host it with Docker or use the vendor's Dify Cloud. It is a builder, not a library you import, and it also ships a finished console UI, hence L1 as a secondary layer.

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md); also [L1 Application](../layers/l1-application.md) (ships its own console and published chat apps)
- Runs on: Docker Compose self-host; model providers at [L7](../layers/l7-model-api-gateway.md)
- Deploys to: self-hosted, or Dify Cloud (cloud.dify.ai; plain text)
- Speaks: [MCP](mcp.md) (agents can connect MCP servers)
- Alternatives (same layer): [n8n](n8n.md), [Langflow](langflow.md)

operated_by is `hybrid`: the repo is self-hostable and the same company runs Dify Cloud.

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| How you build | Visual canvas for workflows; agents can be described and generated; code via API/plugins. | VERIFIED | https://github.com/langgenius/dify (README, 2026-12-08) |
| Model-agnostic | "Model management" across providers; specific provider list not read — unknown. | VERIFIED (feature); unknown (list) | https://github.com/langgenius/dify (2026-12-08) |
| MCP | README says agents can connect tools from Dify Marketplace, MCP servers, or your own APIs. Exposing Dify apps as an MCP server: unknown. | VERIFIED | https://github.com/langgenius/dify (2026-12-08) |
| A2A | Unknown. | UNVERIFIED | — |
| RAG / state | Built-in RAG pipeline (document ingestion to retrieval, PDF/PPT text extraction). | VERIFIED | https://github.com/langgenius/dify (2026-12-08) |
| Multi-agent pattern | Agents run in their own sandbox and can be a chat app or a step in a workflow; no named multi-agent graph pattern read. | VERIFIED | https://github.com/langgenius/dify (2026-12-08) |
| Observability | Integrations listed: Opik, Langfuse, Arize Phoenix. | VERIFIED | https://github.com/langgenius/dify (2026-12-08) |
| Licence | Modified Apache-2.0. A commercial licence is needed for (a) operating a multi-tenant environment (one tenant = one workspace) and (b) removing or changing the logo/copyright in the frontend (`web/`). | VERIFIED | https://github.com/langgenius/dify/blob/main/LICENSE (2026-12-08) |
| Latest version | v1.20.0, released 2026-11-18 (top entry of the releases feed; stable vs prerelease flag not checked). | VERIFIED | https://github.com/langgenius/dify/releases.atom (2026-12-08) |

## Limits and gotchas
- Not plain Apache-2.0 and not OSI-approved as written: building a multi-tenant SaaS on it needs written authorisation or a commercial licence. Contributors also agree the producer may change the licence.
- "Plugins" were requested as a topic; this pass did not read plugin docs, so plugin architecture is unknown.
- The README mentions a local sandbox auth token in setup, so the stack runs several services; budget for that.
- Docs site (docs.dify.ai) was not fetched; feature depth beyond the README is UNVERIFIED.

## Run it locally?
Yes: Docker Compose from the repo; the README setup step edits `.env`, including `DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN`. Multi-tenant use is restricted by the licence.

## Pricing
Checked 2026-12-08 · pricing page: https://dify.ai/pricing
Software: Dify Community Edition is free but source-available under the Dify Open Source License (modified Apache-2.0). Priced offering: Dify Cloud (per workspace) and Enterprise. Model tokens are billed at L7 (or by Dify via message credits).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Workspace plan: Professional | one team workspace, 3 members, 50 apps | "$59 per workspace / month" (monthly toggle); "$590 per workspace / year" (annual, "Save 17%") | per workspace | VERIFIED | https://dify.ai/pricing (2026-12-08) |
| Workspace plan: Team | one workspace, 50 members, 200 apps | "$159 per workspace / month"; "$1590 per workspace / year" | per workspace | VERIFIED | same |
| Message credits | hosted model calls made through Dify's bundled providers (OpenAI, Anthropic, Gemini, xAI, Tongyi) | Sandbox "200 message credits"; Professional "5,000 message credits / month"; Team "10,000 message credits / month". Credit-per-model table not on the page ("Credits are consumed based on the model type") | monthly; per-model credit cost UNVERIFIED | VERIFIED (allowance) / UNVERIFIED (credit cost) | same |
| Trigger events | workflow runs started by Plugin, Schedule or Webhook triggers | Sandbox "3,000 Trigger Events"; Professional "20,000 Trigger Events / month"; Team "Unlimited Trigger Events" | per event | VERIFIED | same |
| Knowledge storage / documents | RAG index capacity | 50MB / 5GB / 20GB; 50 / 500 / 1,000 documents (Sandbox / Pro / Team) | hard cap: "new documents will not be uploaded" | VERIFIED | same |
| Knowledge request rate | RAG retrieval calls | "10 Knowledge Request/min" / "100 ... Rate Limit/min" / "1,000 ... Rate Limit/min" | per minute | VERIFIED | same |
| API calls | calls to the Dify app API | Sandbox "5,000 API Rate Limit/month"; Pro and Team "No Dify API Rate Limit" | monthly (Sandbox) | VERIFIED | same |
| Enterprise | multi-workspace, SLAs, commercial licence | "Custom" / "Contact Sales" | n/a | VERIFIED | same |

**Modifiers:** annual billing saves 17% (page: "Bill Annually Save 17%"); "Prices exclude applicable taxes". Bring-your-own key: "Once they're used up, you can switch to your own API key." Page banner: "We're updating Dify Cloud plan features and limits starting December 14." (details not read; numbers above may change then).
**Free tier and credits:** Sandbox is Free: 200 message credits (not stated as monthly), 1 member, 5 apps, 30-day log history.
**Tier gates:** Multiple workspaces, enterprise management, negotiated SLAs, advanced security and "Commercial License Authorization" are Enterprise-only. Priority/faster workflow execution on Professional, "Top Priority Document Processing" / "Priority Workflow Execution" on Team. 30-day logs on Sandbox vs "Unlimited Log History".
**Limits that act like prices:** members (1/3/50), apps (5/50/200), annotation quota (10/2,000/5,000), knowledge storage hard caps, Sandbox API cap 5,000/month. Licence: "Multi-tenant service: Unless explicitly authorized by Dify in writing, you may not use the Dify source code to operate a multi-tenant environment. ... one tenant corresponds to one workspace." and "LOGO and copyright information: In the process of using Dify's frontend, you may not remove or modify the LOGO or copyright information in the Dify console or applications." (https://raw.githubusercontent.com/langgenius/dify/main/LICENSE, 2026-12-08). Self-hosting to resell workspaces, or white-labelling the UI, therefore needs a commercial licence (Enterprise).
**Idle / hidden costs:** Cloud has no idle meter beyond the flat plan fee. Self-hosted: you pay your own infra. Model usage beyond message credits is billed by your own provider key.
**Price history (last 12 months):** no change found (VERIFIED-ARCHIVE: raw Wayback snapshots 2025-12-15, 2026-03-04, 2026-06-08 and 2026-09-03 of https://dify.ai/pricing show the same rates: Professional "$59 per workspace/month" ("$590" per year, struck-through list "$590" then "$59" monthly equivalent) and "$590 per workspace / year"; Team "$159 per workspace/month" and "$1590 per workspace / year"; message credits Sandbox "200 message credits", Professional "5,000 message credits/month", Team "10,000 message credits/month"; Sandbox "30 Days Log History", "5,000 API Rate Limit/month"; Professional "20,000 Trigger Events/month"). Current page announces plan feature/limit changes from 2026-12-14 (after the last snapshot, so not visible here). Snapshots: http://web.archive.org/web/20251215205359/https://dify.ai/pricing , http://web.archive.org/web/20260304090531/https://dify.ai/pricing , http://web.archive.org/web/20260608090257/https://dify.ai/pricing , http://web.archive.org/web/20260903071254/https://dify.ai/pricing

**Scenarios (CALCULATED; tokens excluded):** Dify does not meter per session; the credit cost per model call is not published on the page, so per-credit scenarios are UNVERIFIED.
- S1: n/a per session in dollars; if BYOK the session is not metered by Dify (within API limits). One session ≈ 1 workflow run (if webhook-triggered = 1 trigger event of 20,000/month on Professional).
- S2: n/a (retrieval limited by plan rate: 2,000 queries ≤ 100/min on Professional; 1M-vector index size not stated, 5GB cap).
- S3: 6,000 sessions/month; if all trigger-started, 6,000 < 20,000 events on Professional → Professional $59/month ($590/year ÷ 12 = $49.17/month annual). Assumes BYOK.
- S4: 10 people + hosted agent → Team plan (50 members): $159/month ($1590/12 = $132.50/month annual). Professional's 3-member cap is too small.

## Sources
- https://dify.ai/pricing (accessed 2026-12-08)
- https://raw.githubusercontent.com/langgenius/dify/main/LICENSE (accessed 2026-12-08)
- https://github.com/langgenius/dify (README; 2026-12-08)
- https://github.com/langgenius/dify/blob/main/LICENSE (2026-12-08)
- https://github.com/langgenius/dify/releases.atom (2026-12-08)
- https://docs.dify.ai/ (not fetched)
- Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251215205359/https://dify.ai/pricing ; http://web.archive.org/web/20260304090531/https://dify.ai/pricing ; http://web.archive.org/web/20260608090257/https://dify.ai/pricing ; http://web.archive.org/web/20260903071254/https://dify.ai/pricing
