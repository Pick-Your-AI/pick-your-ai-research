---
title: Open WebUI
layer: L1
also_layers: []
role: app
operated_by: self-hosted
license: "open-source (custom: Open WebUI License, BSD-3 clauses plus a branding-preservation clause)"
maturity: GA (docs reference 0.9.0 migration guide; source https://docs.openwebui.com/features/extensibility/plugin/migration/to-0.9.0, accessed 2026-12-08)
vendor: open-webui
---
# Open WebUI

Open WebUI is a self-hosted web chat interface for AI models, created by Timothy Jaeryang Baek and maintained under the open-webui GitHub org (copyright line "Open WebUI Inc."). It is **not an inference server**: it needs a backend, added as a connection (Ollama, an OpenAI-compatible API, or Open Responses). The one exception is the `:ollama` Docker tag, which bundles Ollama next to the UI.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: [Ollama](ollama.md), [llama.cpp](llama-cpp.md), [vLLM](vllm.md), [LiteLLM](litellm.md), any [OpenAI-compatible API](openai-compatible-api.md)
- Deploys to: Docker, pip/uvx, a desktop app (open-webui/desktop)
- Speaks: [MCP](mcp.md) (Streamable HTTP), OpenAPI tool servers, [ACP](agent-client-protocol.md) (README)
- Alternatives (same layer): [LibreChat](librechat.md), [AnythingLLM](anythingllm.md), [Jan](jan.md), [LM Studio](lm-studio.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Backend connections | Ollama, OpenAI-compatible APIs, Open Responses; docs list llama.cpp, vLLM, LM Studio, LiteLLM as backends | VERIFIED | https://docs.openwebui.com/getting-started/quick-start/connect-a-provider (2026-12-08) |
| Install | `pip install open-webui`, Docker (`:main`, `:slim`, `:cuda`, `:ollama`), desktop app; Python 3.12 | VERIFIED | https://github.com/open-webui/open-webui (2026-12-08) |
| Tools / Functions | Tools are model-facing abilities; Functions (pipes, filters) extend the platform and are admin-only; they run arbitrary Python | VERIFIED | https://docs.openwebui.com/features/extensibility/plugin (2026-12-08) |
| Pipelines | A separate open-webui/pipelines server exists; no dedicated docs page was found | UNVERIFIED | https://docs.openwebui.com/llms.txt (2026-12-08) |
| MCP | Native, Streamable HTTP only; admin-only; stdio/SSE via the `mcpo` proxy | VERIFIED | https://docs.openwebui.com/features/extensibility/mcp (2026-12-08) |
| RAG | Knowledge bases; default SentenceTransformers embeddings; hybrid BM25+vector; optional Qdrant/Milvus/pgvector (experimental) | VERIFIED | https://docs.openwebui.com/features/chat-conversations/rag (2026-12-08) |
| Web search | Search engine + page loader; many providers (SearXNG, Tavily, ...) | VERIFIED | https://docs.openwebui.com/features/chat-conversations/web-search (2026-12-08) |
| License | Clauses 1-3 are BSD-3; clause 4 forbids altering or removing "Open WebUI" branding, except for deployments of at most 50 end users per rolling 30 days, with written permission, or with an enterprise license | VERIFIED | https://raw.githubusercontent.com/open-webui/open-webui/main/LICENSE (2026-12-08) |

## Limits and gotchas
- Not OSI open source because of the branding clause; white-labeling beyond 50 users needs a licence. Earlier contributions remain under original licences (LICENSE_HISTORY, not read; the exact version of the change is UNVERIFIED).
- MCP is admin-only and Streamable-HTTP-only without `mcpo`.
- Functions execute arbitrary Python; install only trusted ones.
- Agent behaviour depends on the model supporting native function calling.

## Run it locally?
Yes. One `docker run` on port 3000 plus a local Ollama or llama.cpp server gives a fully offline stack; the `:ollama` image bundles both.

## Pricing
Checked 2026-12-08 · pricing page: none public (https://openwebui.com/pricing returned HTTP 404); enterprise terms: https://docs.openwebui.com/enterprise

Software: free to self-host under the "Open WebUI License" (BSD-3-style plus a branding clause). Clause 4, verbatim from https://raw.githubusercontent.com/open-webui/open-webui/main/LICENSE (2026-12-08): "licensees are strictly prohibited from altering, removing, obscuring, or replacing any "Open WebUI" branding ... except in the following circumstances: (i) deployments or distributions where the total number of end users ... does not exceed fifty (50) within any rolling thirty (30) day period; (ii) the licensee has obtained specific prior written permission from the copyright holder; or (iii) where the licensee has obtained a duly executed enterprise license expressly permitting such modification." So the price lever is branding and enterprise-only features, not seats. Enterprise price: contact sales. You also pay for model API ([OpenAI API](openai-api.md)) or local ([Ollama](ollama.md)).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Standard Use licence | internal use with original branding intact | "Free" ("Standard Use (Internal use with original branding exactly intact.)") | n/a | VERIFIED | https://docs.openwebui.com/enterprise 2026-12-08 |
| Enterprise licence | white-labeling, rebranding, modified branding, enterprise-exclusive offerings "like Terminals and Tether" | "Enterprise License Required"; price not published — contact sales | quote by "expected end user count (seats)" | VERIFIED (requirement) / UNVERIFIED (price) | https://docs.openwebui.com/enterprise 2026-12-08 |
| End users (branding threshold) | number of individual natural persons with direct access, rolling 30 days | ≤50 users: branding may be changed without enterprise licence | rolling 30-day window | VERIFIED | LICENSE clause 4(i), 2026-12-08 |
| Model tokens (provider's meter) | chats/tools via configured backends | provider's | provider's | n/a | see L7/L8 |

**Modifiers:** none (no usage meter). Enterprise sales page asks for work email and seat count.
**Free tier and credits:** whole software free in Standard Use.
**Tier gates:** enterprise licence required for white-label/rebrand beyond 50 users and for "enterprise-exclusive offerings like Terminals and Tether"; docs list enterprise "Support & SLAs", "Architecture & High Availability", "Sovereign AI Platform" (what each costs: contact sales). "Enterprise licenses ... are available exclusively to registered entities and organizations."
**Limits that act like prices:** the 50-user rolling-30-day branding threshold is the main one; no usage caps.
**Idle / hidden costs:** your own server, database (Redis/shared DB for scale-out per docs), and model API; none billed by Open WebUI for Standard Use.
**Price history (last 12 months):** not checked; licence text carries "Materials governed by prior licenses" language, so the branding clause was added to the licence at some earlier date (not verified when).

**Scenarios (CALCULATED):** S1-S3: software free; cost = model API tokens (see L7) or local. S4: 10 users < 50 → $0 software with branding intact + API tokens 10 × (2M in + 200k out) + one S3 agent at provider rates; enterprise licence = contact sales (only if rebranding/enterprise features).

## Sources
- https://docs.openwebui.com/enterprise (2026-12-08)
- https://raw.githubusercontent.com/open-webui/open-webui/main/LICENSE (2026-12-08)
- https://github.com/open-webui/open-webui (accessed 2026-12-08)
- https://raw.githubusercontent.com/open-webui/open-webui/main/LICENSE
- https://docs.openwebui.com/getting-started/quick-start/connect-a-provider
- https://docs.openwebui.com/features/extensibility/mcp
- https://docs.openwebui.com/features/extensibility/plugin
- https://docs.openwebui.com/features/chat-conversations/rag
