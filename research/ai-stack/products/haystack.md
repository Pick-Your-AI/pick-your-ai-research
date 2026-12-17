---
title: Haystack
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (Apache-2.0)
maturity: GA
vendor: deepset
---
# Haystack
Haystack is deepset's open-source Python framework for building LLM applications as explicit, modular pipelines (components connected into a graph, with branches and loops) and as agents (an `Agent` component that runs a tool-calling loop). It is used for RAG, semantic search, question answering and tool-using agents where the developer wants control over retrieval, routing, memory and generation. It is a library you import, not the hosted service: deepset's commercial offerings (the deepset AI Platform and "Haystack Enterprise Starter" support and templates) are separate products, mentioned only; I did not read their documentation.

**Version note:** the research plan expected 2.x. As of 2026-12-08 PyPI `haystack-ai` is at 3.5.0 (released 2026-11-10). 3.0.0 was published 2026-07-20, and a 2.x maintenance line continues in parallel (v2.31.1 on 2026-11-03). What changed in 3.0 I did not read; check the release notes before upgrading.

## Where it sits
- Layer: [L3 Orchestration framework](../layers/l3-orchestration-framework.md)
- Runs on: model APIs ([L7](../layers/l7-model-api-gateway.md)), local servers, document stores and vector DBs (L5, e.g. [Qdrant](qdrant.md), [Weaviate](weaviate.md), [pgvector](pgvector.md))
- Deploys to: any Python host; Hayhooks (separate project) serves pipelines/agents as REST or MCP servers
- Speaks: [MCP](mcp.md) (client via the `mcp-haystack` integration; server via Hayhooks), [OpenAI-compatible API](openai-compatible-api.md) (Hayhooks chat-completion endpoints)
- Alternatives (same layer): [LangChain](langchain.md), [LlamaIndex](llamaindex.md), [LangGraph](langgraph.md), [DSPy](dspy.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | Python only | VERIFIED | https://github.com/deepset-ai/haystack (README), accessed 2026-12-08 |
| Latest stable version | `haystack-ai` 3.5.0, released 2026-11-10 (Python >=3.11); 2.31.1 on the 2.x line, 2026-11-03 | VERIFIED | https://pypi.org/pypi/haystack-ai/json ; https://api.github.com/repos/deepset-ai/haystack/releases , accessed 2026-12-08 |
| License | Apache-2.0 | VERIFIED | https://github.com/deepset-ai/haystack (repo license metadata), accessed 2026-12-08 |
| Model-agnostic | Components for many model/vector-DB providers; integrations live in a separate `haystack-core-integrations` repo. Exact provider list not enumerated here | VERIFIED (design) | https://github.com/deepset-ai/haystack (README), accessed 2026-12-08 |
| Pipelines / agents | One `Pipeline` runs sync or async and streams; loops, branches and conditionals supported. `Agent` runs concurrent tool calls | VERIFIED | https://github.com/deepset-ai/haystack (README), accessed 2026-12-08 |
| MCP support | `mcp-haystack` 3.0.0 integration package (released 2026-12-08, Apache-2.0); Hayhooks exposes pipelines/agents as MCP servers | VERIFIED | https://pypi.org/pypi/mcp-haystack/json ; https://github.com/deepset-ai/haystack (README), accessed 2026-12-08 |
| A2A support | unknown (nothing found in the sources read) | UNVERIFIED | https://github.com/deepset-ai/haystack (README), accessed 2026-12-08 |
| State / persistence | The README mentions breakpoints for debugging; the Agent docs describe hooks and streaming callbacks. Durable checkpoint/resume semantics not checked | UNVERIFIED | https://docs.haystack.deepset.ai/docs/agent , accessed 2026-12-08 |
| Multi-agent pattern | Not checked; agents are built from the `Agent` component and can be nested in pipelines | UNVERIFIED | https://docs.haystack.deepset.ai/docs/agent , accessed 2026-12-08 |
| Tracing | Not confirmed from the sources read (README calls pipelines "transparent and traceable") | MARKETING | https://github.com/deepset-ai/haystack (README), accessed 2026-12-08 |

## Limits and gotchas
- Major-version churn: 2.x (2024-03 onward) to 3.x (2026-07); two lines are maintained together, so tutorials may target either. Read the 3.0 migration notes.
- The core repo ships pipelines/agents; most provider integrations are separate packages with their own versions.
- Python-only; no JS/TS port.
- Commercial features (deepset AI Platform, Enterprise Starter) are not part of the open-source package.

## Run it locally?
Yes. `pip install haystack-ai`, then build a `Pipeline` with an in-memory document store and a model component pointing at a hosted or local model (e.g. [Ollama](ollama.md)). Hayhooks can serve it over HTTP or MCP.

## Pricing
Checked 2026-12-08 · pricing page: https://www.deepset.ai/pricing
Software: Haystack is free and open source (Apache-2.0). Priced offering: deepset AI Platform (hosted), plans "Studio" (free) and "Enterprise" (contact sales). Model tokens are billed at L7.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Pipeline hours | uptime of deployed pipelines on deepset cloud (page also words it "100 credits in uptime") | Studio: "100 pipeline hours" (free); Enterprise: "Custom" | hours, billing/rounding granularity not stated | VERIFIED | https://www.deepset.ai/pricing (2026-12-08) |
| Files | documents indexed | Studio "50 files (max 10MB per file)"; Enterprise "Unlimited files (no size limit)" | per file cap | VERIFIED | same |
| Development pipelines | pipelines in dev | Studio "2 development pipelines"; Enterprise "Unlimited" | cap | VERIFIED | same |
| Production (high availability) pipelines | production pipelines | Enterprise only: "Unlimited production (high availability) pipelines" | contact sales | VERIFIED | same |
| Enterprise price | | "Custom" / "contact us" | n/a | VERIFIED | same |

**Modifiers:** none published (contact sales).
**Free tier and credits:** Studio "sign up for free": 1 workspace, 1 user, 100 pipeline hours, 50 files, 2 development pipelines, cloud deployment "Limited to 100 credits in uptime", "Community support on Discord". Expiry not stated.
**Tier gates:** SSO, role-based access control, dedicated infrastructure, flexible/custom deployment ("Upon request"), production HA pipelines, unlimited users/workspaces, dedicated account team are Enterprise only.
**Limits that act like prices:** Studio hard caps: 1 user, 100 pipeline hours, 50 files; search history 14 days on Studio vs unlimited on Enterprise (as read from the comparison table).
**Idle / hidden costs:** a deployed pipeline consumes pipeline hours while up (the Studio cap is "100 credits in uptime"); whether an idle deployed pipeline still counts was not stated.
**Price history (last 12 months):** no change found (VERIFIED-ARCHIVE, raw snapshots of https://www.deepset.ai/pricing dated 2025-12-17, 2026-05-14 and 2026-11-02 read as text on 2026-12-08; no distinct snapshots exist near 2026-03-08 and 2026-06-08, the 2026-05-14 one was the closest to both). All three show Studio "$0 sign up for free", "1 workspace", "1 user", "100 pipeline ...", "Community support on Discord", and Enterprise "Custom contact us" with "Unlimited workspaces", "Unlimited users", "Unlimited files (no size limit)". The Haystack framework itself is free open-source software (see above). Navigation changes only: by 2026-05-14 the menu lists "Haystack Enterprise Starter" and "Haystack Enterprise Platform"; by 2026-11-02 the page title is "Haystack Enterprise Platform"; no prices are attached to those. Snapshots: http://web.archive.org/web/20251217025958/https://www.deepset.ai/pricing , http://web.archive.org/web/20260514005651/https://www.deepset.ai/pricing , http://web.archive.org/web/20261102050710/https://www.deepset.ai/pricing

**Scenarios:** S1-S4 = n/a with the open-source library (free software; model tokens billed at L7). For the hosted platform: Studio is free and its 100 pipeline hours cap < 720 h (S3 24/7) and 1 user (S4), so S3/S4 require Enterprise = "contact sales" (no price; UNVERIFIED). S1 (10 minutes ≈ 0.17 pipeline hour, CALCULATED 10/60) fits within Studio; S2: 1M-vector index with only 50 files at 10MB max = 500 MB of source files cap, so unclear (n/a).

## Sources
- https://www.deepset.ai/pricing (accessed 2026-12-08)
- https://github.com/deepset-ai/haystack (README, license), accessed 2026-12-08
- https://pypi.org/project/haystack-ai/ (JSON API), accessed 2026-12-08
- https://api.github.com/repos/deepset-ai/haystack/releases , accessed 2026-12-08
- https://pypi.org/project/mcp-haystack/ , accessed 2026-12-08
- https://docs.haystack.deepset.ai/docs/agent , accessed 2026-12-08
- Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251217025958/https://www.deepset.ai/pricing ; http://web.archive.org/web/20260514005651/https://www.deepset.ai/pricing ; http://web.archive.org/web/20261102050710/https://www.deepset.ai/pricing
