---
title: LangChain
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (MIT)
maturity: GA
vendor: LangChain
---
# LangChain
LangChain is an open-source framework (Python and JS/TS) for building agents and LLM applications from interoperable components: chat and embedding models, tools, retrievers, vector stores and middleware. Its current centre is `create_agent`, a minimal agent harness (model + tools + prompt + middleware) that loops the model over tool calls. It is used by developers who want a ready agent loop with a large integration catalogue. It is not the hosted deployment service (L6), not the tracing product ([LangSmith](langsmith.md), L5), and not the lower-level graph engine ([LangGraph](langgraph.md)). Maturity: GA; 1.0.0 was published on PyPI 2025-10-17 and the 1.x line was still active in December 2026.

## Where it sits
- Layer: [L3 Orchestration framework](../layers/l3-orchestration-framework.md)
- Runs on: model APIs ([L7](../layers/l7-model-api-gateway.md)) through per-provider packages (`langchain-openai` etc.); vector stores at L5
- Deploys to: any Python/Node host; or LangSmith Deployment ([LangGraph Platform](langgraph-platform.md), L6)
- Speaks: [MCP](mcp.md), provider tool calling ([function calling](function-calling.md))
- Alternatives (same layer): [LangGraph](langgraph.md) (lower level), [OpenAI Agents SDK](openai-agents-sdk.md), [Pydantic AI](pydantic-ai.md), [LlamaIndex](llamaindex.md), [Haystack](haystack.md), [Mastra](mastra.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | Python (`langchain`) and JS/TS (`langchain` on npm; LangChain.js is a separate repo) | VERIFIED | https://docs.langchain.com/oss/python/langchain/overview.md , accessed 2026-12-08 |
| Latest stable version | `langchain` 1.5.2, released 2026-11-18 (needs Python >=3.11); 1.5.3 dev pre-releases tagged 2026-12-04/08; 1.0.0 on 2025-10-17; companion packages (`langchain-core` 1.9.2, `langchain-openai` 1.8.8) release separately | VERIFIED | https://pypi.org/pypi/langchain/json ; https://api.github.com/repos/langchain-ai/langchain/releases , accessed 2026-12-08 |
| License | MIT | VERIFIED | https://github.com/langchain-ai/langchain (repo license metadata), accessed 2026-12-08 |
| Model-agnostic | `model="provider:name"` strings; docs list OpenAI, Anthropic, Google "and more" via integration packages | VERIFIED | https://docs.langchain.com/oss/python/langchain/overview.md , accessed 2026-12-08 |
| MCP support | `MCPAdapter` (built on FastMCP) in langchain from v1.4.0; stdio script paths and Streamable HTTP URLs. Replaces the older `langchain-mcp-adapters` package | VERIFIED | https://docs.langchain.com/oss/python/langchain/mcp.md , accessed 2026-12-08 |
| A2A support | Not found in the LangChain library docs; an A2A endpoint exists on Agent Server (deployment product) | VERIFIED (Agent Server) / UNVERIFIED (library) | https://docs.langchain.com/langsmith/server-a2a.md , accessed 2026-12-08 |
| State / persistence | `AgentState` typed dict holds messages and custom fields; middleware hooks (`before_model`, `after_model`) update it. Durable checkpointing is a LangGraph feature | VERIFIED | https://docs.langchain.com/oss/python/langchain/agents.md , accessed 2026-12-08 |
| Multi-agent pattern | Two documented patterns: subagents (main agent calls subagents as tools) and handoffs (state-driven switching) | VERIFIED | https://docs.langchain.com/oss/python/langchain/multi-agent.md , accessed 2026-12-08 |
| Tracing | Via LangSmith (separate product, works with any of the frameworks) | VERIFIED | https://docs.langchain.com/oss/python/langchain/overview.md , accessed 2026-12-08 |

## Limits and gotchas
- Relation to LangGraph: LangChain's agents are described as the higher-level harness and LangGraph as "our low-level orchestration framework". the research plan's claim that `create_agent` is built on LangGraph is consistent with the docs' structure (Deep Agents is built on LangChain agents) but I did not find the sentence in the pages read: UNVERIFIED here.
- LangChain 0.x to 1.0 changed the surface (`create_agent` and middleware replaced older agent helpers); old tutorials break. The integration catalogue is split into many packages that version separately.
- Repo description reads "The agent engineering platform"; the company also sells LangSmith, which is a different product and layer.
- Docs examples contain model names I could not confirm exist; take model ids from the provider, not the docs.

## Run it locally?
Yes. `pip install -U langchain "langchain[openai]"` (or another provider extra). Point a chat model at a local server such as [Ollama](ollama.md) or [vLLM](vllm.md) through its provider package or an OpenAI-compatible URL.

## Pricing
Checked 2026-12-08 · pricing page: none (free open-source library; no vendor price list)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Framework library (install and run in your own process) | none - nothing metered | $0 - MIT | n/a | VERIFIED | https://api.github.com/repos/langchain-ai/langchain/license (2026-12-08) |
| Model tokens (called through this framework) | LLM calls | billed by the model vendor, see [OpenAI API](openai-api.md) | per token | n/a | linked page |
| LangSmith tracing / evals (optional) | observability | see [LangSmith](langsmith.md) | see that page | n/a | linked page |
**Modifiers:** none from the framework; batch / cache / long-context / priority modifiers belong to the model provider (billed at L7).
**Free tier and credits:** the whole library is free (MIT); no credits, no expiry.
**Tier gates:** none in the library.
**Limits that act like prices:** none from the library; rate limits are the model provider's.
**Idle / hidden costs:** LangSmith tracing is optional but easy to switch on; its billing is on [LangSmith](langsmith.md).
**Price history (last 12 months):** no price to track (free software); Wayback not checked (API unreachable from this host, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free software; model tokens billed at L7).

## Sources
- https://github.com/langchain-ai/langchain (README, license), accessed 2026-12-08
- https://pypi.org/project/langchain/ (JSON API), accessed 2026-12-08
- https://docs.langchain.com/oss/python/langchain/overview.md , accessed 2026-12-08
- https://docs.langchain.com/oss/python/langchain/agents.md , accessed 2026-12-08
- https://docs.langchain.com/oss/python/langchain/mcp.md , accessed 2026-12-08
- https://docs.langchain.com/oss/python/langchain/multi-agent.md , accessed 2026-12-08
1. https://api.github.com/repos/langchain-ai/langchain/license (2026-12-08)
