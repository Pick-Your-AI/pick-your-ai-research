---
title: Mem0
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: open-source (Apache-2.0) for the library and self-hosted server; Mem0 Platform is a proprietary managed service
maturity: GA (GitHub "latest" release shown is ts-v3.3.1, the Node SDK, published 2026-09-25; repo pushed 2026-12-08; Python release tag not checked)
vendor: mem0ai
---
# Mem0

Mem0 ("mem-zero") is a memory layer for AI assistants and agents: it extracts facts from conversations with an LLM, stores them, and retrieves relevant ones later by user, session or agent. It is developed by Mem0 (mem0ai). It comes as an open-source library (`pip install mem0ai` / `npm install mem0ai`), an open-source self-hosted server (Docker), and Mem0 Platform, a managed cloud service, so `operated_by: hybrid`. It is not a vector database: it needs an LLM and an embedding model and stores vectors in a vector store behind it (the README mentions hosted Qdrant vectors in a migration note). It is also not an agent framework. Name and status checked 2026-12-08: still Mem0, repo active, not archived.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md)
- Runs on: your Python/Node process, or a Docker Compose stack for the server; sits on top of a vector store such as [Qdrant](qdrant.md) and an LLM provider
- Deploys to: library, self-hosted server, Mem0 Platform (app.mem0.ai)
- Speaks: SDKs (Python, Node), CLI (`mem0`), REST via the server or platform; MCP not confirmed (see table)
- Alternatives (same layer, memory stores): [Zep](zep.md). Not alternatives: [Letta](letta.md) (an L3 framework with built-in memory) and the vector stores Mem0 runs on, such as [Chroma](chroma.md) or [pgvector](pgvector.md) (a different L5 sub-kind, used underneath).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Deployment modes | Three: Library (testing, prototyping), Self-Hosted Server (`cd server && docker compose up -d`, dashboard on port 3000, auth on by default), Cloud Platform (API keys). | VERIFIED | https://raw.githubusercontent.com/mem0ai/mem0/main/README.md (2026-12-08) |
| What it stores | Multi-level memory: user, session and agent state. April 2026 algorithm: single-pass ADD-only extraction (one LLM call, no update/delete), agent-generated facts stored, entity linking, temporal reasoning. | VERIFIED (features); benchmark scores MARKETING | https://raw.githubusercontent.com/mem0ai/mem0/main/README.md (2026-12-08) |
| Hybrid / keyword search | Retrieval fuses semantic, BM25 keyword and entity matching; `pip install mem0ai[nlp]` plus a spaCy model enables BM25 and entity extraction in the library. | VERIFIED | https://raw.githubusercontent.com/mem0ai/mem0/main/README.md (2026-12-08) |
| Models required | Needs an LLM (default `gpt-5-mini` from OpenAI) and an embedding model (default `text-embedding-3-small`); other providers supported per docs. | VERIFIED | https://raw.githubusercontent.com/mem0ai/mem0/main/README.md (2026-12-08) |
| Index types / vector store | Not defined by Mem0 itself; the vector store is configurable (list not read). The README says the benchmark scores come from the managed platform's proprietary optimizations "not available in the open-source SDK". | VERIFIED (statement), vector-store list UNVERIFIED | https://raw.githubusercontent.com/mem0ai/mem0/main/README.md (2026-12-08) |
| Licence | Apache-2.0 for the repository (GitHub SPDX). Platform terms not checked. | VERIFIED | https://api.github.com/repos/mem0ai/mem0 (2026-12-08) |
| Graph memory | Not described in the README passages read (they list entity linking instead). Treat graph memory as UNVERIFIED. | UNVERIFIED | https://docs.mem0.ai (2026-12-08) |
| MCP server | Official hosted MCP server at `https://mcp.mem0.ai` (requires a Mem0 Platform API key), documented for Claude Code, Cursor, Codex and Claude.ai custom connectors; a Claude Code plugin exposes a local `search_memories` MCP tool. A self-hosted OpenMemory MCP server could not be confirmed (guessed repo path 404) | VERIFIED (hosted, read by lead) / UNVERIFIED (OpenMemory) | https://docs.mem0.ai/llms.txt ; https://docs.mem0.ai/platform/mem0-mcp (2026-12-08) |
| Free tier / limits | Platform sign-up is offered; plan limits unknown. | UNVERIFIED | https://app.mem0.ai (2026-12-08) |

## Limits and gotchas
- Memory extraction calls an LLM on writes, so there is token cost and latency; the default model is a hosted OpenAI one.
- The README benchmark numbers (LoCoMo 92.5, LongMemEval 94.4) are vendor results on the managed platform; the README says open-source users should expect "directionally similar" results only.
- The April 2026 algorithm is ADD-only: memories accumulate and nothing is overwritten, so storage grows and contradictory facts can coexist; the README links a migration guide (OSS v2 to v3).
- Self-hosted auth is on by default; upgrading from older builds needs `ADMIN_API_KEY` or `AUTH_DISABLED=true` (local dev only).
- The README quickstart includes an "agent signup" CLI that mints a Platform API key; do not run it without the account owner's approval.

## Run it locally?
Yes. `pip install mem0ai` runs the library in your process (you still need an LLM and embedding provider; local models can be configured per the docs). The self-hosted server runs with Docker Compose from the repo's `server` directory.

## Pricing
Checked 2026-12-08 · pricing page: https://mem0.ai/pricing (JS-rendered; plan cards and numbers are mostly not in the HTML text, so the authoritative text used is the vendor's docs page https://docs.mem0.ai/platform/pricing, "the October 26, 2026 pricing change"). The open-source library and self-hosted server are free (Apache-2.0); you then pay your own LLM, embedding and vector-store bills. Prices below are Mem0 Platform. Model tokens are billed at L7 / by your provider.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Add request | storing a memory (LLM extraction + store) | Free plan: "10,000 adds ... a month" for the first 30 days (Mem0 pays model calls); then "connect your own LLM key ... 50,000 adds and 10,000 retrievals a month at no charge from Mem0". Beyond: "usage-based billing ... The rate is shown when you turn it on" (rate not published on pages read) | per add request; "Calls past the limit return an error until your limits reset next month" (unless usage billing on) | VERIFIED (limits) / UNVERIFIED (overage rate) | https://docs.mem0.ai/platform/pricing (2026-12-08) |
| Retrieval request | searching memories | Free: "1,000 retrievals a month" first 30 days; "10,000 retrievals" with your own key; overage as above (unpublished) | per request | VERIFIED / UNVERIFIED (overage rate) | same (2026-12-08) |
| Your own LLM calls (BYOK) | the model calls Mem0 makes to extract a memory, billed by your provider | "Our recommended models cost about $3.55 to $5.34 per 1,000 adds" (GPT-6 Luna, Claude Haiku 5.5, DeepSeek V4.1 Flash) | per add | VERIFIED (vendor estimate) | same (2026-12-08) |
| Legacy paid plans (no longer sold) | subscription | pricing page FAQ text (still in page HTML): "paid plans start at $19/month"; "Pro plan ($249/month) includes 500,000 add requests, 50,000 retrieval requests". Docs: "These plans are no longer sold to new accounts." | monthly | VERIFIED (text present) but conflicts with docs, treat as legacy | https://mem0.ai/pricing , https://docs.mem0.ai/platform/pricing (2026-12-08) |
| Enterprise | SSO, SLA, contract | "talk to us" (contact sales) | n/a | VERIFIED | https://docs.mem0.ai/platform/pricing (2026-12-08) |

**Modifiers:** Bring-your-own-key lifts free limits from 10,000 adds / 1,000 retrievals to 50,000 / 10,000 per month; usage-based billing needs a connected key and a monthly spending cap you set. Providers: OpenAI, Anthropic, Azure OpenAI, OpenRouter. Vercel Marketplace orgs are billed through Vercel and "can't use BYOK".
**Free tier and credits:** Free plan "permanently free" (pricing-page FAQ); for the first 30 days Mem0 pays the model calls; "If you signed up before October 26, 2026, you have until November 25, 2026." After 30 days without a key: "Your memories stay, and searches keep working up to 1,000 a month. New adds return an error until you connect a key."
**Tier gates:** Hobby/Free: 1 project (FAQ), community support; Graph memory, advanced analytics and "Dream (memory consolidation)" are listed as plan rows on the pricing page (which plans: not machine-readable, UNVERIFIED); SSO and SLA need Enterprise ("For SSO, an SLA or a contract, talk to us"). Plan changes "now go through our team".
**Limits that act like prices:** hard monthly caps on adds and retrievals with errors past the limit; usage-based billing stops when your cap is reached; emails at 50%, 80%, 100% of limits.
**Idle / hidden costs:** every add triggers LLM calls (about $3.55-$5.34 per 1,000 adds on your provider account with recommended models); removing your key resets limits and "Anything you used before removing it is still billed on your next invoice".
**Price history (last 12 months):** change on 2026-10-26: Starter, Growth and Pro plans closed to new accounts; free plan changed to 30-day Mem0-paid model calls then bring-your-own-key at 50,000 adds / 10,000 retrievals (source: https://docs.mem0.ai/platform/pricing, 2026-12-08; Wayback snapshot not fetched).

### Worked scenarios (memory store; model tokens excluded except the BYOK estimate shown separately)
- S1 (20 tool calls = 20 memory retrievals): within free limits: $0 (Mem0 side). CALCULATED.
- S2 (2,000 retrievals): within 10,000 free retrievals (with own key) or 1,000 (first 30 days: exceeds, needs key): $0 on Mem0. CALCULATED.
- S3 (120,000 retrievals + 6,000 adds per month): adds 6,000 < 50,000 free (with own key); retrievals 120,000 - 10,000 free = 110,000 overage at an unpublished usage-based rate: Mem0 bill n/a (UNVERIFIED rate, enterprise route). Your provider bill for the adds: 6 x ($3.55 to $5.34) = $21.30 to $32.04 per month (CALCULATED from the vendor estimate; model cost, L7).
- S4 (10 seats): no seat price found; same as S3.

## Sources
- https://mem0.ai/pricing (2026-12-08)
- https://docs.mem0.ai/platform/pricing (2026-12-08)
- https://docs.mem0.ai/llms.txt (2026-12-08)
- https://raw.githubusercontent.com/mem0ai/mem0/main/README.md (2026-12-08)
- https://api.github.com/repos/mem0ai/mem0 (licence, push date, 2026-12-08)
- https://api.github.com/repos/mem0ai/mem0/releases/latest (2026-12-08)
