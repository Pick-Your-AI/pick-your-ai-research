---
title: Pydantic AI
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (MIT)
maturity: GA
vendor: Pydantic Services Inc.
---
# Pydantic AI
Pydantic AI is a Python agent framework from the team behind Pydantic. Developers define typed agents (dependencies, structured outputs validated by Pydantic), register tools, and run them against any of many model providers. It is a library, not a service: tracing goes to Pydantic Logfire (a separate commercial observability product) or any OpenTelemetry backend, and durability is bolted on through workflow engines.

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Runs on: Python 3.11+ (install docs); model APIs at [L7](../layers/l7-model-api-gateway.md)
- Deploys to: self-hosted; durable execution via [Temporal](temporal.md), DBOS, Prefect, Restate, Hatchet and others
- Speaks: [MCP](mcp.md) (client); [A2A](a2a.md) not confirmed from the docs index I read
- Alternatives (same layer): [OpenAI Agents SDK](openai-agents-sdk.md), [Agno](agno.md), [CrewAI](crewai.md), [LangGraph](langgraph.md), [Mastra](mastra.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | Python | VERIFIED | https://github.com/pydantic/pydantic-ai (2026-12-08) |
| Model-agnostic | "switch between OpenAI, Anthropic, Gemini, Amazon Bedrock, Google Vertex AI, Azure OpenAI and local models by changing one string"; also Hugging Face inference providers; separate Pydantic AI Gateway (hosted router, own layer L7) | VERIFIED | https://pydantic.dev/docs/ai/models/overview/index.md via https://ai.pydantic.dev/llms.txt (2026-12-08) |
| Typed agents | Pydantic-validated structured outputs and typed dependencies; README example uses a typed "bank support agent" | VERIFIED | https://github.com/pydantic/pydantic-ai (README, 2026-12-08) |
| MCP support | Client: `pydantic_ai.capabilities.MCP('https://.../mcp')`; MCP calls covered by timeouts and durable engines. Serving agents as an MCP server: not checked | VERIFIED (client) | https://github.com/pydantic/pydantic-ai (README, 2026-12-08) |
| A2A support | UNVERIFIED: no A2A page appears in the docs index (llms.txt) I read; I remember a separate FastA2A package but did not confirm it | UNVERIFIED | https://ai.pydantic.dev/llms.txt (2026-12-08) |
| State / persistence | Store a `Conversation` in your own database, use the Harness for persistence and memory, or use durable execution | VERIFIED | https://pydantic.dev/docs/ai/core-concepts/persistence/index.md (index entry, 2026-12-08) |
| Durable execution | Docs cover Temporal, DBOS, Prefect, Restate, Hatchet, AWS Lambda durable functions, Azure Durable Task, Airflow, Absurd; Temporal runs model requests and tool calls as activities | VERIFIED | https://pydantic.dev/docs/ai/capabilities/durable_execution/overview/index.md (index entry, 2026-12-08) |
| Guardrails and compaction | Harness guardrails: input, output and tool-call guardrails (block, redact, retry, require approval) with built-in secret and PII detectors; compaction: provider-native (OpenAI, Anthropic) or trim/summarize history on any model | VERIFIED (docs index entries) | https://pydantic.dev/docs/ai/harness/guardrails/index.md , https://pydantic.dev/docs/ai/capabilities/compaction/index.md via https://ai.pydantic.dev/llms.txt (2026-12-08, area lead) |
| Tracing | Pydantic Logfire or any OpenTelemetry backend: model requests, tool calls, token usage; `logfire.instrument_pydantic_ai()` | VERIFIED | https://pydantic.dev/docs/ai/integrations/logfire/index.md (index entry) ; README (2026-12-08) |
| Versions | v1.0.0 published 2025-09-05; v2.0.0 published 2026-06-23; latest stable v2.79.0, published 2026-12-04 (not a pre-release) | VERIFIED | https://github.com/pydantic/pydantic-ai/releases/tag/v2.79.0 (2026-12-08) |

## Limits and gotchas
- V2 is out (a V1 to V2 migration map exists in the docs, covering renamed and removed APIs and default changes); code or tutorials written for V1 may break.
- Logfire and the Pydantic AI Gateway are commercial products from the same company; the framework works without them.
- Multi-agent patterns are code-level (agent calls agent, delegation via tools), not a built-in role/crew abstraction; check docs for graph support.
- The docs were not read page by page; this page rests on the README, the docs index (llms.txt) and release metadata.

## Run it locally?
Yes. `pip install pydantic-ai` (or `pydantic-ai-slim` with extras for only the providers you need), set a provider key or point at a local model server, and run `agent.run_sync(...)`.

## Pricing
Checked 2026-12-08 · pricing page: https://pydantic.dev/pricing (Logfire only)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Framework library (install and run in your own process) | none - nothing metered | $0 - MIT | n/a | VERIFIED | https://api.github.com/repos/pydantic/pydantic-ai/license (2026-12-08) |
| Model tokens (called through this framework) | LLM calls | billed by the model vendor, see [Anthropic API](anthropic-api.md) | per token | n/a | linked page |
| Pydantic Logfire (optional observability): telemetry records | logs, spans and metrics ingested | Personal "10M telemetry records /month (hard-capped at $0)"; Team $49/mo incl. 10M records then "$2 per million additional records"; Growth $249/mo | per record | VERIFIED | https://pydantic.dev/pricing (2026-12-08) |
**Modifiers:** Logfire AI Gateway: "Access built-in providers with a 5% markup fee" (Team; 3% on Growth); bring-your-own-key has no markup.
**Free tier and credits:** Logfire: "$20 of free usage a month (10M records) on every plan"; Personal has 30-day retention, 3 projects, 1 seat + 2 read-only guests.
**Tier gates:** Logfire retention is 30 days on Personal/Team vs "Up to 90-day retention" on Growth; SSO, SCIM, self-hosting on Enterprise (custom, contact sales).
**Limits that act like prices:** Logfire Personal: "Once you hit the limit, ingestion pauses". Team: a spending cap is set by emailing accounts@pydantic.dev.
**Idle / hidden costs:** one agent run emits many records (spans per tool and LLM call); Logfire bills records, not agents ("No per-agent fees"). Extra Team seats "$25/extra seat".
**Price history (last 12 months):** no price to track (free software); Wayback not checked (API unreachable from this host, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free software; model tokens billed at L7).

## Sources
- https://github.com/pydantic/pydantic-ai (README), accessed 2026-12-08, primary
- https://raw.githubusercontent.com/pydantic/pydantic-ai/main/LICENSE (MIT, "Copyright (c) Pydantic Services Inc. 2024 to present"), accessed 2026-12-08
- https://github.com/pydantic/pydantic-ai/releases/tag/v2.79.0 , /v2.0.0 , /v1.0.0 , accessed 2026-12-08
- https://ai.pydantic.dev/llms.txt (docs index), accessed 2026-12-08
1. https://pydantic.dev/pricing (2026-12-08)
2. https://api.github.com/repos/pydantic/pydantic-ai/license (2026-12-08)
