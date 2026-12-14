---
title: LibreChat
layer: L1
also_layers: []
role: app
operated_by: self-hosted
license: open-source (MIT)
maturity: GA (v0.8.9 listed on releases page, marked pre-release; source https://github.com/danny-avila/LibreChat/releases, accessed 2026-12-08)
vendor: ClickHouse
---
# LibreChat

LibreChat is a self-hosted AI chat platform that puts many model providers behind one multi-user interface (OAuth2, LDAP, email login, admin panel). It was created by Danny Avila, and **ClickHouse announced it had acquired LibreChat**, bringing Avila and the team in-house, with a promise of continued open-source investment. It is not an inference engine: it calls external APIs or local backends such as Ollama. The repo is now shown under the LibreChat-AI GitHub org.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: provider APIs ([Anthropic](anthropic-api.md), [OpenAI](openai-api.md), [Gemini](gemini-api.md), Bedrock, Azure), [OpenRouter](openrouter.md), [Ollama](ollama.md), any [OpenAI-compatible endpoint](openai-compatible-api.md)
- Deploys to: Docker Compose, Helm, source (Node/bun), Railway/Sealos buttons
- Speaks: [MCP](mcp.md)
- Alternatives (same layer): [Open WebUI](open-webui.md), [AnythingLLM](anythingllm.md), [Jan](jan.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Providers | Anthropic, AWS Bedrock, OpenAI (incl. Responses API), Azure OpenAI, Google/Vertex, plus Ollama, Groq, Mistral, OpenRouter, DeepSeek and custom OpenAI-compatible endpoints | VERIFIED | https://github.com/danny-avila/LibreChat (2026-12-08) |
| Agents | Agent Builder with versioning, subagents and handoffs (up to 10), Marketplace, sharing roles, max steps default 50, OpenAI-compatible Agents API | VERIFIED | https://www.librechat.ai/docs/features/agents (2026-12-08) |
| Agent tools | Code execution, web search, file search (needs RAG API), artifacts, MCP, OpenAPI Actions, skills, memory | VERIFIED | https://www.librechat.ai/docs/features/agents (2026-12-08) |
| MCP | UI-created servers use Streamable HTTP or SSE; stdio servers must be defined in `librechat.yaml` | VERIFIED | https://www.librechat.ai/docs/features/mcp (2026-12-08) |
| Code interpreter | Sandboxed multi-language, "powered by ClickHouse/code-interpreter" | VERIFIED | https://github.com/danny-avila/LibreChat (2026-12-08) |
| Auth and admin | OAuth2, LDAP, email, passkeys (v0.8.9), admin panel for users/groups/roles | VERIFIED | same README (2026-12-08) |
| License | MIT, "Copyright (c) 2026 LibreChat" | VERIFIED | https://raw.githubusercontent.com/danny-avila/LibreChat/main/LICENSE (2026-12-08) |
| Ownership | ClickHouse acquires LibreChat; dateline 2025-11-04 but page metadata shows 2026-07-28, so the date is unclear | VERIFIED (fact), date UNVERIFIED | https://clickhouse.com/blog/clickhouse-acquires-librechat (2026-12-08) |

## Limits and gotchas
- Needs a database and, for file search, a separate RAG API service; no embedded model engine.
- Some agent features are marked experimental or beta in the README (agent plugins, channels, SDK-backed agents).
- Release status is unclear: v0.8.9 appeared as "Pre-release" on the releases page.
- Governance now sits with a commercial owner; the MIT licence on the existing code is unchanged.

## Run it locally?
Yes, via `docker compose` with MongoDB; pair it with a local Ollama or llama.cpp endpoint for a fully local setup.

## Pricing
Checked 2026-12-08 · pricing page: none found (https://www.librechat.ai/pricing returned HTTP 404)

Software: free and open source, MIT (GitHub licence API reports `MIT` for danny-avila/LibreChat, 2026-12-08). No hosted or paid enterprise edition found on https://www.librechat.ai (banner: "LibreChat is joining ClickHouse to power the open-source Agentic Data Stack" — a future pricing change is possible; none published). You self-host; you pay your own server plus the model API ([OpenAI API](openai-api.md), [Anthropic API](anthropic-api.md), [OpenRouter](openrouter.md)) or local models ([Ollama](ollama.md), [vLLM](vllm.md)).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Software licence | the LibreChat server/UI | $0 (MIT) | n/a | VERIFIED | https://api.github.com/repos/danny-avila/LibreChat/license 2026-12-08 |
| Model tokens (provider's meter) | chats, agents, artifacts | provider's rates | provider's | n/a | see L7 |
| Your hosting | VM/containers + MongoDB (+ search/RAG services) | your cloud's rates | per hour | n/a | see L9/L10 pages |

**Modifiers:** none from LibreChat.
**Free tier and credits:** all free; no credits.
**Tier gates:** none found (no tiers; multi-user, auth options all in the open source).
**Limits that act like prices:** none from LibreChat; provider rate limits.
**Idle / hidden costs:** server and database run 24/7 on your infrastructure even when idle; RAG embeddings billed by the embeddings provider.
**Price history (last 12 months):** not checked (no pricing page exists).

**Scenarios (CALCULATED):** S1-S3: software free; cost = model API tokens (see L7) + your host. S4: $0 software ×10 users + API tokens 10 × (2M in + 200k out) + one S3 agent at provider rates; no seat price.

## Sources
- https://www.librechat.ai (2026-12-08)
- https://api.github.com/repos/danny-avila/LibreChat/license (2026-12-08)
- https://github.com/danny-avila/LibreChat (accessed 2026-12-08)
- https://raw.githubusercontent.com/danny-avila/LibreChat/main/LICENSE
- https://www.librechat.ai/docs/features/agents
- https://www.librechat.ai/docs/features/mcp
- https://clickhouse.com/blog/clickhouse-acquires-librechat
- https://github.com/danny-avila/LibreChat/releases
