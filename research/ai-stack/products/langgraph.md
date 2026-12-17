---
title: LangGraph
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (MIT)
maturity: GA
vendor: LangChain
---
# LangGraph
LangGraph is a low-level orchestration library for building long-running, stateful agents as graphs (nodes, edges, shared state). Developers import it in Python or JavaScript/TypeScript and run it inside their own process. It was built by LangChain Inc. but works without LangChain. It is not the hosted service that runs graphs for you (see [LangGraph Platform](langgraph-platform.md), now called LangSmith Deployment / Agent Server) and not the tracing product ([LangSmith](langsmith.md)). Maturity: GA — 1.0.0 shipped 2025-10-17 and the 1.x line is still released weekly in December 2026 (PyPI, accessed 2026-12-08).

## Where it sits
- Layer: [L3 Orchestration framework](../layers/l3-orchestration-framework.md)
- Runs on: model APIs ([L7](../layers/l7-model-api-gateway.md)) via LangChain chat-model integrations; checkpoint databases (Postgres, SQLite)
- Deploys to: your own process/container, or [LangGraph Platform](langgraph-platform.md) (L6)
- Speaks: [MCP](mcp.md) (via LangChain), [A2A](a2a.md) (only on Agent Server)
- Alternatives (same layer): [LangChain](langchain.md) (higher-level, built on LangGraph), [OpenAI Agents SDK](openai-agents-sdk.md), [Google ADK](google-adk.md), [CrewAI](crewai.md), [Pydantic AI](pydantic-ai.md), [Mastra](mastra.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | Python (`langgraph`) and JS/TS (`@langchain/langgraph`) | VERIFIED | https://github.com/langchain-ai/langgraph (README), accessed 2026-12-08 |
| Latest stable version | Python 1.2.25, released 2026-12-01 (needs Python >=3.10); JS package 1.7.7 on npm (release date unknown) | VERIFIED | https://pypi.org/pypi/langgraph/json ; https://registry.npmjs.org/@langchain/langgraph/latest , accessed 2026-12-08 |
| License | MIT | VERIFIED | https://github.com/langchain-ai/langgraph (repo license metadata), accessed 2026-12-08 |
| Model-agnostic | The library itself has no model dependency; models come through LangChain integrations (OpenAI, Anthropic, Google and others) | VERIFIED | https://docs.langchain.com/oss/python/langchain/overview.md , accessed 2026-12-08 |
| State / persistence | Checkpointers save thread state (in-memory, `SqliteSaver`, `PostgresSaver`); stores hold cross-thread long-term memory; durable execution resumes after failure | VERIFIED | https://docs.langchain.com/oss/python/langgraph/persistence.md , accessed 2026-12-08 |
| Human-in-the-loop | `interrupt()` pauses a node and surfaces a JSON payload; the run resumes with `Command`; needs a checkpointer and a `thread_id` | VERIFIED | https://docs.langchain.com/oss/python/langgraph/interrupts.md , accessed 2026-12-08 |
| Multi-agent pattern | Graphs and subgraphs; the LangChain docs describe two patterns, subagents (main agent calls subagents as tools) and handoffs (state-driven agent switching). Supervisor/swarm helper libraries exist as separate packages: not checked here | VERIFIED (patterns); UNVERIFIED (supervisor/swarm packages) | https://docs.langchain.com/oss/python/langchain/multi-agent.md , accessed 2026-12-08 |
| MCP support | Through LangChain: since langchain v1.4.0 an `MCPAdapter` (built on FastMCP) replaces the separate `langchain-mcp-adapters`; stdio and Streamable HTTP | VERIFIED | https://docs.langchain.com/oss/python/langchain/mcp.md , accessed 2026-12-08 |
| A2A support | Not in the library. Agent Server (the runtime/platform) exposes `/a2a/{assistant_id}` | VERIFIED | https://docs.langchain.com/langsmith/server-a2a.md , accessed 2026-12-08 |
| Tracing | Debug and trace via LangSmith (separate product); no built-in OpenTelemetry claim checked | VERIFIED (LangSmith link) | https://github.com/langchain-ai/langgraph (README), accessed 2026-12-08 |

## Limits and gotchas
- Low-level by design: you write the graph yourself. For a ready-made agent loop LangChain's `create_agent` (built on LangGraph) or Deep Agents is the intended starting point.
- Persistence needs a checkpointer you configure; the in-memory saver loses state on restart. `PostgresSaver` stores `thread_id` in a length-limited column.
- Hosting features (Studio, A2A endpoint, managed persistence) belong to Agent Server / LangSmith Deployment, which is a separate (L6) product.
- Frequent releases (roughly weekly patch releases); pin versions.
- Naming has moved: the platform was LangGraph Platform, now LangSmith Deployment; the library name did not change.

## Run it locally?
Yes. `pip install -U langgraph` (or `npm install @langchain/langgraph`), compile a graph with `InMemorySaver` or `SqliteSaver`, and call a local or remote model through a LangChain chat-model package. No server is required.

## Pricing
Checked 2026-12-08 · pricing page: none (free open-source library; no vendor price list)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Framework library (install and run in your own process) | none - nothing metered | $0 - MIT | n/a | VERIFIED | https://api.github.com/repos/langchain-ai/langgraph/license (2026-12-08) |
| Model tokens (called through this framework) | LLM calls | billed by the model vendor, see [OpenAI API](openai-api.md) | per token | n/a | linked page |
| Hosted LangGraph Platform | managed agent deployment | see [LangGraph Platform](langgraph-platform.md) | see that page | n/a | linked page |
**Modifiers:** none from the framework; batch / cache / long-context / priority modifiers belong to the model provider (billed at L7).
**Free tier and credits:** the whole library is free (MIT); no credits, no expiry.
**Tier gates:** none in the library.
**Limits that act like prices:** none from the library; rate limits are the model provider's.
**Idle / hidden costs:** the library is free; the managed runtime is [LangGraph Platform](langgraph-platform.md) and tracing is [LangSmith](langsmith.md) (each priced on its own page).
**Price history (last 12 months):** no price to track (free software); Wayback not checked (API unreachable from this host, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free software; model tokens billed at L7).

## Sources
- https://github.com/langchain-ai/langgraph (README, license, stars/activity), accessed 2026-12-08
- https://pypi.org/project/langgraph/ (JSON API), accessed 2026-12-08
- https://docs.langchain.com/oss/python/langgraph/persistence.md , accessed 2026-12-08
- https://docs.langchain.com/oss/python/langgraph/interrupts.md , accessed 2026-12-08
- https://docs.langchain.com/langsmith/server-a2a.md , accessed 2026-12-08
- https://docs.langchain.com/oss/python/langchain/multi-agent.md , accessed 2026-12-08
1. https://api.github.com/repos/langchain-ai/langgraph/license (2026-12-08)
