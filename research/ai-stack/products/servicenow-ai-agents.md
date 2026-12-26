---
title: ServiceNow AI Agents
layer: L1
also_layers: []
role: app
operated_by: provider-managed  # ServiceNow (SaaS)
license: proprietary
maturity: unknown (no primary doc could be read on 2026-12-08)
vendor: ServiceNow
l6_test: unresolved
---
# ServiceNow AI Agents (stub)
Stub page. ServiceNow offers AI agents inside its workflow platform (the research plan names AI Agent Studio, AI Agent Orchestrator and AI Control Tower). On 2026-12-08 the primary documentation could not be read: https://www.servicenow.com/docs/ returned only an 8 KB JavaScript shell, a docs-bundle URL returned the same shell, and https://www.servicenow.com/products/ai-agents.html returned HTTP 403. Per the rules this is UNVERIFIED, not "unsupported". Nothing below is a capability claim.

## Where it sits
- Layer: provisional [L1 Application](../layers/l1-application.md) (enterprise suite), possibly [L6](../layers/l6-managed-agent-platform.md) if customers can build and invoke their own agents by API. Unresolved.
- Alternatives if L6: [Salesforce Agentforce](agentforce.md), [watsonx Orchestrate](watsonx-orchestrate.md), [Copilot Studio](copilot-studio.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | unresolved | no primary doc read | servicenow.com/docs (shell only), 2026-12-08 |
| T2 agent lifecycle as service resource | unresolved | no primary doc read | same |
| T3 agent-ops facility beyond inference | unresolved | no primary doc read | same |

Verdict: unresolved

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| All fields (deploy unit, frameworks, sessions, memory, identity, MCP, observability, A2A, pricing, regions) | unknown | UNVERIFIED | - |

## Limits and gotchas
- Docs site is client-rendered; a browser-capable fetch or the product's REST API reference is needed.
- Product names (AI Agent Studio, Orchestrator, Control Tower) come from the research plan and are not confirmed here.

## Run it locally?
Unknown; presumed SaaS (and customer-hosted instances), not checked.

## Pricing
Checked 2026-12-08 · pricing page: none public. https://www.servicenow.com/products/ai-agents.html returned 403 / stream errors to automated fetch; the 2026-11-20 Wayback copy (https://web.archive.org/web/20261120205404/https://www.servicenow.com/products/ai-agents.html, VERIFIED-ARCHIVE) contains no price or assist wording. Everything below is SECONDARY via a web search on 2026-12-08 and must be confirmed with ServiceNow sales.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Assist ("Now Assist" consumption unit) | each generative-AI interaction or agent task; "More complex generative AI interactions eat up more assists" | contact sales - no list price per assist found | extra "assist packs" can be bought | SECONDARY | https://www.servicenow.com/community/upgrades-and-patching-forum/servicenow-ai-native-licensing-in-2026-a-practical-guide-to/m-p/3565858 (2026-12-08, search snippet only) |
| User licence tier (2026 model) | users licensed on Foundation / Advanced / Prime ("task-based assistance", "agentic workflows", "autonomous AI agents"); "users are still licensed, but AI usage runs on consumption" | contact sales | per user, contract | SECONDARY | same search results (Constellation Research and community posts), 2026-12-08 |
| Legacy Pro Plus SKU | per-seat add-on with a set number of assists per seat | uplift vs Pro quoted as 60% (one source) or 25-40% (partner blog) - conflicting, no dollar figure | per seat | SECONDARY / UNVERIFIED | https://www.constellationr.com/insights/news/servicenow-cfo-outlines-method-pro-plus-sku-pricing (2026-12-08) |
| Example allotment | one community poster: AI Starter Pack, 25 ITSM Pro Plus users, "6000 Assist per user (150K assists in total)" | not a price; single anonymous account, possibly outdated | n/a | UNVERIFIED | community search result (2026-12-08) |

**Modifiers:** none published; assist weight per action varies by action complexity (SECONDARY).
**Free tier and credits:** none found; a free Personal Developer Instance exists for builders but its AI entitlement was not verified.
**Tier gates:** Per secondary reports, as of 2026-04-09 five legacy packages (Standard, Pro, Pro Plus, Enterprise, Enterprise Plus) were replaced by Foundation / Advanced / Prime, with Now Assist, AI Control Tower and Workflow Data Fabric in every tier (SECONDARY, unconfirmed).
**Limits that act like prices:** assist allowance per licensed user; beyond it "you can buy more capacity" (extra packs); behaviour at zero not documented in sources read.
**Idle / hidden costs:** requires the underlying ServiceNow platform subscription (ITSM etc.) - not priced here; token costs of the LLM are folded into assists, not billed separately (UNVERIFIED).
**Price history (last 12 months):** structure change April 2026 (Pro Plus add-on to AI-native tiers) per SECONDARY reports; Wayback 2025-11-28 snapshot exists (https://web.archive.org/web/20251128215308/https://www.servicenow.com/products/ai-agents.html) but was not read; no dollar history available.

## Sources
- https://web.archive.org/web/20261120205404/https://www.servicenow.com/products/ai-agents.html (snapshot 2026-11-20)
- https://www.servicenow.com/community/upgrades-and-patching-forum/servicenow-ai-native-licensing-in-2026-a-practical-guide-to/m-p/3565858 (2026-12-08, SECONDARY)
- https://www.constellationr.com/insights/news/servicenow-cfo-outlines-method-pro-plus-sku-pricing (2026-12-08, SECONDARY)
- https://www.servicenow.com/docs/ (fetched 2026-12-08; JS shell, no content)
- https://www.servicenow.com/products/ai-agents.html (HTTP 403, 2026-12-08)
