---
title: LlamaIndex
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (MIT)
maturity: GA
vendor: run-llama
---
# LlamaIndex
LlamaIndex is an open-source Python framework (with a separate TypeScript port) for building RAG pipelines and agentic applications: data loaders, node parsers, indexes, retrievers, query engines, agents, and an event-driven Workflows engine (including the multi-agent `AgentWorkflow`). It has 300+ integration packages for LLMs, embeddings and vector stores. It is a library you import; the company's hosted products (LlamaParse / LlamaCloud: parsing, extraction, indexing, deployed document agents) are separate services and are not L3.

**Status note (as of 2026-12-08):** the repo README says the company's primary focus has shifted to LlamaParse (document parsing/extraction), while the OSS framework "is still available as an open toolkit". The repo is still actively pushed (last push 2026-12-08), but releases have slowed: v0.14.22 on 2026-05-14, then v0.14.23 on 2026-06-24, v0.14.24 on 2026-08-19, v0.14.25 on 2026-09-21, v0.14.26 on 2026-11-13. The repo description is now "the document processing platform for AI". Maturity: GA (still 0.x versioned, so the API has no 1.0 stability promise).

## Where it sits
- Layer: [L3 Orchestration framework](../layers/l3-orchestration-framework.md)
- Runs on: model APIs ([L7](../layers/l7-model-api-gateway.md)), vector stores ([Qdrant](qdrant.md), [Pinecone](pinecone.md), [Chroma](chroma.md) and others at L5)
- Deploys to: any Python host; LlamaAgents / LlamaCloud (company-hosted, L6-like, not covered here)
- Speaks: [MCP](mcp.md)
- Alternatives (same layer): [LangChain](langchain.md), [Haystack](haystack.md), [LangGraph](langgraph.md), [DSPy](dspy.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | Python (`llama-index`, `llama-index-core`); TypeScript port exists as a separate project (not checked in detail) | VERIFIED (Python) / UNVERIFIED (TS) | https://github.com/run-llama/llama_index (README), accessed 2026-12-08 |
| Latest stable version | `llama-index` 0.14.26, released 2026-11-13 (Python >=3.11) | VERIFIED | https://pypi.org/pypi/llama-index/json ; https://api.github.com/repos/run-llama/llama_index/releases , accessed 2026-12-08 |
| License | MIT | VERIFIED | https://github.com/run-llama/llama_index (repo license metadata), accessed 2026-12-08 |
| Model-agnostic | Starter package plus 300+ integration packages for "your preferred LLM, embedding, and vector store providers" (`llama_index.llms.openai` etc.) | VERIFIED | https://github.com/run-llama/llama_index (README), accessed 2026-12-08 |
| RAG pipeline | Core purpose; loaders, indexes, retrievers, query engines; the hosted LlamaParse "Index" does ingest and RAG as a service | VERIFIED | https://github.com/run-llama/llama_index (README), accessed 2026-12-08 |
| Agent workflows / multi-agent | Workflows: event-driven, step-based, async-first; a step receives an event and returns an event. `AgentWorkflow` is the multi-agent layer built on it (details not re-read) | VERIFIED (Workflows) / UNVERIFIED (AgentWorkflow details) | https://developers.llamaindex.ai/python/llamaagents/workflows/ , accessed 2026-12-08 |
| MCP support | A dedicated MCP module guide in the framework docs covers using MCP servers from agentic workflows | VERIFIED | https://developers.llamaindex.ai/python/framework/module_guides/mcp/ , accessed 2026-12-08 |
| A2A support | unknown (no page found in the docs index) | UNVERIFIED | https://developers.llamaindex.ai/llms.txt , accessed 2026-12-08 |
| State / persistence | Workflow shared state and human-in-the-loop events are documented; the docs nav also lists a "durable" page whose details I did not read | VERIFIED (state, HITL) / UNVERIFIED (durability) | https://developers.llamaindex.ai/python/llamaagents/workflows/ , accessed 2026-12-08 |
| Tracing | Callbacks and an Observability module guide exist in docs | VERIFIED (pages exist) | https://developers.llamaindex.ai/llms.txt , accessed 2026-12-08 |

## Limits and gotchas
- Direction risk: the maintainers say the framework is no longer the company's main focus; expect slower releases (a 0.14.x release roughly every 1–2 months in 2026) and check integration packages are current before depending on them.
- Version 0.x with a very large split-package surface (core vs integrations); imports with `core` mean core, without mean an integration.
- LlamaParse, LlamaCloud and "LlamaAgents" deployment are paid hosted services run by the company; do not count them as part of the OSS framework.
- Workflows are async-first; you need an async entry point.

## Run it locally?
Yes. `pip install llama-index`, or `llama-index-core` plus the integrations you need. It works with local models (for example through [Ollama](ollama.md)) and local vector stores; no account is needed unless you call LlamaParse.

## Pricing
Checked 2026-12-08 · pricing page: https://developers.llamaindex.ai/python/cloud/general/pricing/ (markdown: .../pricing/index.md); billing/plans: https://developers.llamaindex.ai/python/cloud/general/billing/
Software: LlamaIndex framework is free and open source (MIT). Priced offering: LlamaCloud / LlamaParse (hosted Parse, Extract, Classify, Split, Index), billed in credits. Model tokens in your own framework code are billed at L7.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Credit | unit of account for every LlamaCloud product | "Credits cost $1.50 per 1,000 on Pay as you go and $1.25 per 1,000 on Pro. Enterprise rates are set by contract." | bought in packs of 10,000-1,000,000 | VERIFIED | pricing page (2026-12-08) |
| Parse page (v2 tiers) | document parsing per page | Fast 1; Cost-effective 3; Agentic 10; Agentic Plus 25 credits per page (+5 credits/page high-effort confidence scores) | per page; spreadsheet "1 credit per 20,000 non-empty cells ... minimum of 1 credit per sheet"; audio "3 credits per minute" | VERIFIED | same |
| Indexing: exported page | pages written to an index | "Exported page 2 per page" | per page, on top of parse and storage | VERIFIED | same |
| Indexing: retrieval query | one vector/RAG retrieval | "Retrieval query 1 per query" | per query | VERIFIED | same |
| Indexing: chat turn | LlamaCloud-hosted chat turn | "Chat turn 100 per turn" | per turn | VERIFIED | same |
| Retained file storage | stored files without expiry | "100 per GB per day (0.1 per MB)", snapshotted once a day | per GB-day; ephemeral files not charged | VERIFIED | same |
| Extract (v2) | structured extraction per page = extract tier + parse tier | Agentic Plus 50+10=60; Agentic 15+10=25; Cost-effective 5+3=8; Turbo 35 credits/page; Max effort "varies by document, starting at the Agentic Plus rate" | per page; text files "one page per 600 tokens" | VERIFIED | same |
| Split / Classify | split or classify a document | Split default 3 + Fast parse 1 = 4 credits/page; Classify Fast 1, Multimodal 2 credits/page | per page | VERIFIED | same |
| Plan fee | subscription | Pay as you go "$0/mo"; Pro "$500/mo"; Enterprise "Contact sales" | monthly | VERIFIED | https://developers.llamaindex.ai/python/cloud/general/billing/ (2026-12-08) |

**Modifiers:** Caching: "Parsed files are cached for 48 hours. Re-parsing the same file within that window is free." Extract-only pricing when a file was already parsed. Pro credits are cheaper ($1.25 vs $1.50 per 1,000). Parse v1 modes with named LVMs cost 6-150 credits/page (e.g. "openai-gpt-5 150", "Use your own API key 1").
**Free tier and credits:** Pay as you go includes "10,000 free" monthly credits; "Monthly credits reset each month, and unused monthly credits don't carry over." Pro includes "400,000" monthly credits. "Credits you buy expire one year after purchase."
**Tier gates:** Pro: 20 concurrent Parse/Extract jobs vs 5, 100,000 files / 100 GB vs 50,000 files / 50 GB stored per project, priority support; Enterprise: 100 concurrent jobs, unlimited storage, Usage Tags (Enterprise), dedicated support. "API request-rate limits are the same on every plan."
**Limits that act like prices:** when credits hit zero on Pay as you go new jobs pause (HTTP 402 "You've exceeded the maximum number of credits for your plan."); auto-reload ceilings "Up to $20,000/mo" (Pay as you go) / "$1,000,000/mo" (Pro); stored-file caps return 402 at the limit. "Starter is no longer offered to new customers."
**Idle / hidden costs:** retained storage bills daily even with no use (100 credits/GB/day = $0.15/GB/day at $1.50/1,000 → CALCULATED $4.50/GB-month); indexing pages are charged on top of parsing ("These charges are on top of parsing and document storage costs"). "Keep going, bill me for extra usage" (Starter only) has "no monthly spending cap".
**Price history (last 12 months):** not checked (page moved docs domain; CDX not run).

**Scenarios (CALCULATED; LlamaCloud retrieval only; tokens excluded; assumption: each vector query = 1 retrieval query = 1 credit; corpus parsing/indexing cost excluded unless noted):**
- S1: 20 queries × 1 credit = 20 credits × $1.50 / 1,000 = $0.030 (Pay as you go); $0.025 on Pro ($1.25/1,000).
- S2: 2,000 queries × 1 credit = 2,000 credits = $3.00 (PAYG) / $2.50 (Pro); plus retained storage of the 1 GB index source: 100 credits × 30 days = 3,000 credits = $4.50/month (PAYG). Initial parse/index of the 1 GB corpus not priced (page count unknown). Lead review: these are marginal prices. The actual bill is $0, because 2,000 + 3,000 = 5,000 credits is under the 10,000 free monthly credits (CALCULATED).
- S3: 6,000 sessions × 20 queries = 120,000 credits. PAYG: (120,000 − 10,000 free) × $1.50 / 1,000 = $165.00/month; Pro: $500/month flat (400,000 credits included, 120,000 used), so PAYG is cheaper. Lead review: if the 1 GB index from S2 is retained, add 3,000 storage credits: (123,000 − 10,000) × $1.50 / 1,000 = $169.50/month (CALCULATED). The compare page uses this figure.
- S4: seats not metered, so same as S3 = $165.00/month (PAYG).

## Sources
- https://developers.llamaindex.ai/python/cloud/general/pricing/ (accessed 2026-12-08)
- https://developers.llamaindex.ai/python/cloud/general/billing/ (accessed 2026-12-08)
- https://github.com/run-llama/llama_index (README, license, activity), accessed 2026-12-08
- https://pypi.org/project/llama-index/ (JSON API), accessed 2026-12-08
- https://api.github.com/repos/run-llama/llama_index/releases , accessed 2026-12-08
- https://developers.llamaindex.ai/python/llamaagents/workflows/ , accessed 2026-12-08
- https://developers.llamaindex.ai/python/framework/module_guides/mcp/ , accessed 2026-12-08
- https://developers.llamaindex.ai/llms.txt , accessed 2026-12-08
