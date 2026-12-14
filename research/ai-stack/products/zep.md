---
title: Zep
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: Zep Cloud proprietary; Graphiti open-source (Apache-2.0); Zep Community Edition deprecated
maturity: GA (Zep Cloud, per README 2026-12-08); Community Edition reported deprecated (UNVERIFIED: help.getzep.com/ce-deprecation-notice returned 404 on 2026-12-08)
vendor: Zep AI (getzep)
---
# Zep
Zep is a hosted memory / context service for AI agents. It builds temporal context graphs from chat messages and business data and returns relevant context to an agent at query time; agents reach it through the Zep SDKs or MCP. Zep AI (the `getzep` GitHub org) runs Zep Cloud. The same company publishes Graphiti, the open-source temporal-knowledge-graph framework that underlies Zep; you can self-host Graphiti, but not the Zep service (hence `hybrid`). The old self-hostable Zep Community Edition is deprecated. Zep is NOT an LLM, a vector database ([pgvector](pgvector.md), [Qdrant](qdrant.md) sit on the same layer) or an agent framework; it is a memory layer, comparable to [Mem0](mem0.md) (and functionally to the memory built into the L3 framework [Letta](letta.md)).

## Where it sits
- Layer: [L5 Tools and supporting services](../layers/l5-tools-services.md) (memory store)
- Used by: agents built with [LangGraph](langgraph.md), [OpenAI Agents SDK](openai-agents-sdk.md) and others (the `getzep/zep` repo has example agents for these)
- Speaks: [MCP](mcp.md), REST/SDKs (Python, TypeScript, Go)
- Alternatives (same layer): [Mem0](mem0.md). (Letta's memory is part of an L3 framework, [Letta](letta.md), so it is a neighbour, not a same-layer alternative.)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Product definition | README: "enterprise context layer for reliable agents"; parts: Context Lake (governed Context Graphs from business data) and Zep Agent Skills (skills built from agent tasks) | VERIFIED (vendor README; claims are positioning) | https://raw.githubusercontent.com/getzep/zep/main/README.md, 2026-12-08 |
| The `getzep/zep` repo | States it is "not Zep's product or service": example code, harnesses, integrations for Zep Cloud | VERIFIED | https://raw.githubusercontent.com/getzep/zep/main/README.md, 2026-12-08 |
| SDKs | `pip install zep-cloud`; `npm install @getzep/zep-cloud`; `go get github.com/getzep/zep-go/v4` | VERIFIED | same README, 2026-12-08 |
| Graphiti engine | Framework for temporal context graphs: each fact has a validity window; incremental updates; hybrid retrieval (semantic + keyword + graph traversal); paper arXiv 2501.13956 | VERIFIED | https://raw.githubusercontent.com/getzep/graphiti/main/README.md, 2026-12-08 |
| Licence (Graphiti) | Apache License 2.0 (LICENSE file header) | VERIFIED | https://raw.githubusercontent.com/getzep/graphiti/main/LICENSE, 2026-12-08 |
| Community Edition | Zep's help centre and search results say CE is no longer supported and point to Zep Cloud or Graphiti; code kept as legacy. Page body is JS-rendered; read via search summary only, and the URL returned HTTP 404 in the area URL check later on 2026-12-08, so no primary source currently backs this row | UNVERIFIED (was SECONDARY; source now 404) | https://help.getzep.com/ce-deprecation-notice (404 on 2026-12-08) |
| MCP | README says agents connect via MCP; docs describe a hosted "Context MCP Server" (naming unsettled: pricing still says "Memory MCP Server seats"); the older Go MCP server is unmaintained; Graphiti ships its own MCP server. Official | SECONDARY (search summary) | https://help.getzep.com/faq ; https://github.com/getzep/graphiti, 2026-12-08 |
| Free tier | A free tier exists per Zep FAQ; credit counts conflict across third parties (1,000 vs 10,000 credits/month); paid prices unconfirmed | UNVERIFIED (numbers) | https://help.getzep.com/v3/faq, 2026-12-08 |
| OTel / tracing | Not a tracing tool: n/a | n/a | n/a |

## Limits and gotchas
- Zep Cloud cannot be self-hosted; self-hosting means running Graphiti yourself plus a graph database and an LLM for extraction (backends not checked here).
- Do not confuse the `getzep/zep` repo (examples) with the service, or with deprecated CE.
- Pricing and credit allowances not verified; do not rely on third-party figures.
- Zep's own positioning changed from "memory" to "context layer"; features (Context Lake, Agent Skills) are marketing-level until docs are read.

## Run it locally?
Zep Cloud: no. Graphiti: yes, as a Python library with a graph database (see its README for supported databases and LLM providers; not enumerated here). CE is deprecated and should not be started new.

## Pricing
Checked 2026-12-08 · pricing page: https://www.getzep.com/pricing/ . Graphiti (the open-source engine) is free under Apache-2.0; Zep Cloud is the paid service below. The pricing page says: "Self-serve plans are credit based."

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Credit (per Episode) | writing data into memory / the graph (Episode = a message or data chunk you send) | "1 credit per Episode up to 350 bytes; +1 credit per additional 350 bytes (or part)". Credits: Flex "$25 / 10,000 credits"; Flex Plus "$75 / 40,000 credits" | size-based; Episodes of 700 bytes cost 2 credits | VERIFIED | https://www.getzep.com/pricing/ (2026-12-08) |
| Webhook invocation | outbound webhook calls "where available" | "1/8 of a credit" each | per invocation | VERIFIED | same (2026-12-08) |
| Retrieval, storage, threads, users, graph storage | reading context, holding data | "0 credits for retrieval, storage, threads, users, and graph storage"; "Memory, retrieval, storage, and users are unmetered." | n/a | VERIFIED | same (2026-12-08) |
| Plan fee | subscription | Flex "$125 / month" (50,000 credits included); Flex Plus "$375 / month" (200,000 credits included); Enterprise "Custom" ("contact sales") | monthly; annual saves 17% (page toggle "Save 17%") | VERIFIED | same (2026-12-08) |

**Modifiers:** Annual billing "Save 17%". Auto top-up when the balance drops below 20%: Flex adds "10,000 credits ($25)", Flex Plus "40,000 credits ($75)". Rollover: Flex 30 days, Flex Plus 60 days, "Free plan credits do not roll over." Deployment options Cloud, Cloud + BYOK keys, BYOC (Enterprise).
**Free tier and credits:** "Prototyping? Start free with 10,000 credits a month. Limits apply." (Free trial credits 10,000/mo on the compare table). "Agent Skills is free on every plan, including Free, until January 4, 2027" (price after that not stated).
**Tier gates:** Flex: 600 requests per minute, 5 projects, 5 Context MCP Server seats, 10 custom entity & edge types, API logs 1 day, community support. Flex Plus: 1,000 requests per minute, 10 projects, 15 MCP seats, 20 custom types, observations, custom extraction instructions, webhooks, analytics, API logs 7 days, priority support. Enterprise: guaranteed rate limits with SLA, unlimited projects, SSO & SCIM, SOC 2 Type II and HIPAA BAA, audit logs, API logs 1 year, BYOC, dedicated account manager. (Table rows with "-" for lower tiers were not cell-resolved; SOC 2 / HIPAA / SSO read as Enterprise-only from the Enterprise card: UNVERIFIED for Flex.)
**Limits that act like prices:** requests per minute 600 (Flex) / 1,000 (Flex Plus) are an upgrade driver; projects 5 / 10; MCP seats 5 / 15 (this is the only per-person-like cap).
**Idle / hidden costs:** plan fee is charged monthly regardless of use; Episode credits scale with size (a 3.5 kB Episode = 10 credits); auto top-up adds $25 / $75 automatically when balance falls below 20%.
**Price history (last 12 months):** changed. Wayback snapshot 2025-12-25 (https://web.archive.org/web/20251225045943/https://www.getzep.com/pricing/): Flex Plan "$25 /month", "20,000 credits included. Then $25 / 20,000 credits.", "Auto-topup at 20% (+20,000 Credits)", "5 Projects", "Start for Free: Get 1,000 Credits a Month Free", unused credits "roll over for up to 60 days". Today (2026-12-08): Flex "$125 / month", "50,000 credits included. Then $25 / 10,000 credits.", free "10,000 credits a month", rollover 30 days, and a new Flex Plus tier at $375/month. Effects (CALCULATED): included credits per dollar fell from 800 ($25 for 20,000) to 400 ($125 for 50,000); overage rose from $1.25 to $2.50 per 1,000 credits ($25/20,000 vs $25/10,000); free allowance rose from 1,000 to 10,000 credits.

### Worked scenarios (memory store; model tokens excluded)
Assumption: each memory add = one Episode of up to 350 bytes = 1 credit (700 bytes = 2 credits).
- S1 (20 tool calls = 20 retrievals): 0 credits = $0 (Free plan, 10,000 credits/month). CALCULATED.
- S2 (2,000 retrievals): 0 credits = $0. CALCULATED.
- S3 (120,000 retrievals + 6,000 adds): 6,000 adds x 1 credit = 6,000 credits (12,000 at 700 bytes); retrievals 0. Free plan covers 6,000 but not 12,000 credits; Flex $125/month covers either (50,000 included). Retrieval rate: 120,000 per month = 2.8 requests/min average, under 600/min. CALCULATED.
- S4 (10 seats + S3): no per-seat price; "Context MCP Server seats": Flex 5, Flex Plus 15. If all 10 people use the MCP server: Flex Plus $375/month (CALCULATED from page); if not: Flex $125 or Free. 

## Sources
1. https://raw.githubusercontent.com/getzep/zep/main/README.md, accessed 2026-12-08
2. https://raw.githubusercontent.com/getzep/graphiti/main/README.md, accessed 2026-12-08
3. https://raw.githubusercontent.com/getzep/graphiti/main/LICENSE, accessed 2026-12-08
4. https://help.getzep.com/ce-deprecation-notice, accessed 2026-12-08
5. https://help.getzep.com/v3/faq, accessed 2026-12-08
6. https://www.getzep.com/pricing/ , accessed 2026-12-08 (pricing section above)
