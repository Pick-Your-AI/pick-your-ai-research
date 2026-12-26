---
title: CrewAI
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (MIT)
maturity: GA
vendor: CrewAI
---
# CrewAI
CrewAI is an open-source Python framework for building multi-agent workflows. Developers import it to define role-based agents (role, goal, backstory), give them tasks and tools, and run them as a "Crew"; or they wire steps into an event-driven "Flow" that can embed single LLM calls and Crews. It is a library, not a hosted service: the company's commercial control plane (CrewAI AMP) is a separate product ([CrewAI AMP](crewai-amp.md)).

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Runs on: Python 3.10-3.13 (pyproject `requires-python >=3.10, <3.14`); calls model APIs at [L7](../layers/l7-model-api-gateway.md)
- Deploys to: self-hosted anywhere Python runs; vendor cloud is [CrewAI AMP](crewai-amp.md) (L6)
- Speaks: [MCP](mcp.md) (client), [A2A](a2a.md) (client and server)
- Alternatives (same layer): [LangGraph](langgraph.md), [Agno](agno.md), [AutoGen](autogen.md), [OpenAI Agents SDK](openai-agents-sdk.md), [Pydantic AI](pydantic-ai.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | Python only | VERIFIED | https://github.com/crewAIInc/crewAI (2026-12-08) |
| Two orchestration modes | Crews = autonomous role-based agent collaboration; Flows = event-driven workflow control (`@start`, `@listen`) with shared state, conditions, loops, branching, and embedded Crews | VERIFIED | https://github.com/crewAIInc/crewAI ; https://docs.crewai.com/en/concepts/flows (2026-12-08) |
| Model-agnostic | "multiple LLM providers through provider native SDKs" (OpenAI, Anthropic, Google named); `openai` is a core dependency; full provider list not checked | VERIFIED | https://docs.crewai.com/en/concepts/llms (2026-12-08) |
| MCP support | Client: `mcps=[...]` field on Agent; stdio, streamable HTTP and SSE transports; tool filters. Adapter supports MCP tools only, not prompts/resources | VERIFIED | https://docs.crewai.com/en/mcp/overview (2026-12-08) |
| A2A support | First-class: `A2AClientConfig` delegates to remote A2A agents (agent-card URL); `A2AServerConfig` exposes a CrewAI agent as an A2A server; needs `crewai[a2a]`; JSON-RPC, gRPC, HTTP+JSON transports | VERIFIED | https://docs.crewai.com/en/learn/a2a-agent-delegation (2026-12-08) |
| State / persistence | Flow state is managed and shared between steps (each flow state gets an ID); durable storage options not checked here | VERIFIED (state) / UNVERIFIED (durability) | https://docs.crewai.com/en/concepts/flows (2026-12-08) |
| Multi-agent pattern | Role-based crews with task delegation; Flows orchestrate crews | VERIFIED | https://github.com/crewAIInc/crewAI (2026-12-08) |
| Tracing / observability | Core deps include OpenTelemetry API/SDK/OTLP exporter; AMP adds a hosted tracing control plane | VERIFIED | https://github.com/crewAIInc/crewAI/blob/main/lib/crewai/pyproject.toml (2026-12-08) |
| Latest stable version | 1.15.50, published 2026-12-04 (not a pre-release) | VERIFIED | https://github.com/crewAIInc/crewAI/releases/tag/1.15.50 (2026-12-08) |

## Limits and gotchas
- Independence from LangChain: the first ~2.5 KB of `lib/crewai/pyproject.toml` (core dependency list) shows no `langchain` entry; I did not read the full file or run a dependency resolver, so treat as likely, not fully confirmed.
- `crewai.a2a.config.A2AConfig` is deprecated and slated for removal in v2.0.0; use `A2AClientConfig` / `A2AServerConfig` (docs, 2026-12-08).
- Release cadence is very fast (1.15.50 by Dec 2026); pin versions. Dependencies carry tight caps (e.g. `instructor<1.16`, `pydantic<2.13`), which can conflict with other libraries in one environment.
- The framework includes opt-out telemetry (README has a Telemetry section); read it before use in regulated settings.
- Hosted deployment, governance and managed tracing belong to the commercial AMP suite, not the MIT library.

## Run it locally?
Yes. `pip install crewai` (or `uv`), set a model provider key or point at a local model, and run a Crew or Flow in-process. Scaffold CLI (`crewai create`) ships in the `crewai-cli` dependency.

## Pricing
Checked 2026-12-08 · pricing page: none (free open-source library; no vendor price list)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Framework library (install and run in your own process) | none - nothing metered | $0 - MIT | n/a | VERIFIED | https://api.github.com/repos/crewAIInc/crewAI/license (2026-12-08) |
| Model tokens (called through this framework) | LLM calls | billed by the model vendor, see [Anthropic API](anthropic-api.md) | per token | n/a | linked page |
| Hosted CrewAI AMP | managed deployment | see [CrewAI AMP](crewai-amp.md) | see that page | n/a | linked page |
**Modifiers:** none in the library; hosted tiers are documented on [CrewAI AMP](crewai-amp.md), not here.
**Free tier and credits:** the whole library is free (MIT); no credits, no expiry.
**Tier gates:** none in the library.
**Limits that act like prices:** none from the library; rate limits are the model provider's.
**Idle / hidden costs:** crews multiply LLM calls (one or more per agent task). The managed cloud is a separate product, priced on [CrewAI AMP](crewai-amp.md).
**Price history (last 12 months):** no price to track (free software); Wayback not checked (API unreachable from this host, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free software; model tokens billed at L7).

## Sources
- https://github.com/crewAIInc/crewAI (README, accessed 2026-12-08) — VERIFIED, primary
- https://raw.githubusercontent.com/crewAIInc/crewAI/main/LICENSE (MIT text, "Copyright (c) 2025 crewAI, Inc."; README badge MIT) — accessed 2026-12-08
- https://github.com/crewAIInc/crewAI/releases/tag/1.15.50 — accessed 2026-12-08
- https://docs.crewai.com/en/mcp/overview — accessed 2026-12-08
- https://docs.crewai.com/en/learn/a2a-agent-delegation — accessed 2026-12-08
- https://docs.crewai.com/en/concepts/flows — accessed 2026-12-08
1. https://api.github.com/repos/crewAIInc/crewAI/license (2026-12-08)
