---
title: Llama Stack (now OGX)
layer: L3
also_layers: [L7]
role: sdk-framework
operated_by: self-hosted
license: open-source (MIT)
maturity: GA
vendor: ogx-ai (formerly Meta Llama Stack project)
---
# Llama Stack (now OGX)
**Renamed.** The project that started as Meta's Llama Stack is now called **OGX** ("Open GenAI Stack"). The GitHub repo moved to `ogx-ai/ogx` (the old `llamastack/llama-stack` name is where PyPI's `llama-stack` still points), the PyPI package is `ogx`, and the docs are at ogx-ai.github.io. The README says "Llama Stack is now OGX" and the announcement says the mission changed from a Llama-anchored API standard to a model-agnostic, multi-SDK, production-grade server. The slug stays `llama-stack` in this wiki. The rename date is unknown to me (the README does not give it); PyPI `llama-stack` last released 0.7.3 on 2026-07-27 and `ogx` 2.0.0 followed on 2026-11-26.

It is a self-hosted server you run, not a library you import into your loop: one HTTP server that exposes OpenAI-compatible Chat Completions, Embeddings, Responses, Vector Stores/Files and Batches APIs, with pluggable providers behind them (for example Ollama, vLLM, Bedrock). Its Responses API runs the agent loop (planning, tool calls, MCP tools, built-in file-search RAG) on the server, which is why it sits at L3.

## Where it sits
- Layer: [L3 Orchestration framework](../layers/l3-orchestration-framework.md) (server-side agent loop via the Responses API)
- Also layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md). The inference front-end (OpenAI/Anthropic/Google-style endpoints routed to many backends) is a gateway function distinct from the agent loop, so I record both layers. The announcement itself says OGX "isn't an inference server" and routes to backends.
- Runs on: [vLLM](vllm.md), [Ollama](ollama.md), [Amazon Bedrock](amazon-bedrock.md) and other providers
- Speaks: [OpenAI-compatible API](openai-compatible-api.md), [MCP](mcp.md)
- Alternatives (same layer, L3): [Letta](letta.md) (another self-hosted agent server), [OpenAI Agents SDK](openai-agents-sdk.md), [LangGraph](langgraph.md)
- Peers of its L7 gateway component (different layer, listed for orientation only): [LiteLLM](litellm.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | Server in Python (3.13+ for `ogx` 2.0.0); official client SDKs for Python (`ogx_client`) and TypeScript (`ogx-client`); any OpenAI/Anthropic/Google client works | VERIFIED | https://github.com/ogx-ai/ogx (README) ; https://pypi.org/pypi/ogx/json , accessed 2026-12-08 |
| Latest stable version | `ogx` / GitHub release v2.0.0, 2026-11-26. Earlier GitHub releases: v1.5.0 (2026-10-09), v1.4.2 (2026-10-30). Old `llama-stack` PyPI: 0.7.3 (2026-07-27) | VERIFIED | https://api.github.com/repos/ogx-ai/ogx/releases ; https://pypi.org/pypi/ogx/json , accessed 2026-12-08 |
| License | MIT | VERIFIED | https://github.com/ogx-ai/ogx (repo license metadata), accessed 2026-12-08 |
| Model-agnostic | Pluggable providers; "swap between Llama, GPT, Gemini, Mistral, or any model without changing your application code" (provider list on the docs site, not enumerated here) | VERIFIED | https://github.com/ogx-ai/ogx (README), accessed 2026-12-08 |
| Agent loop | Responses API: server-side tool calling, MCP server integration and file search (RAG) in one call; passes the Open Responses conformance suite per the README | VERIFIED (README) | https://github.com/ogx-ai/ogx (README), accessed 2026-12-08 |
| MCP support | MCP server integration inside the Responses API | VERIFIED | https://github.com/ogx-ai/ogx (README), accessed 2026-12-08 |
| A2A support | unknown (none mentioned in README) | UNVERIFIED | https://github.com/ogx-ai/ogx (README), accessed 2026-12-08 |
| State / persistence | Vector stores and files endpoints, batches; conversation/response storage details not read | VERIFIED (vector stores, files) / UNVERIFIED (response state) | https://github.com/ogx-ai/ogx (README), accessed 2026-12-08 |
| Multi-agent / tracing | Not described in the README; the old Agents/Safety APIs of Llama Stack 0.x are not mentioned there either (UNVERIFIED whether still present). Multi-SDK: Anthropic `/v1/messages` and Google GenAI `/v1alpha/interactions` | VERIFIED (multi-SDK) / UNVERIFIED (rest) | https://ogx-ai.github.io/blog/from-llama-stack-to-ogx , accessed 2026-12-08 |

## Limits and gotchas
- The research plan expected Agents/Inference/Safety/VectorIO APIs. The 2026 README instead lists Responses, Chat Completions, Vector Stores and Skills (`/v1alpha/skills`, alpha). Do not assume the 0.x API set.
- Rename churn: package, import paths (the rename touched 1,696 files), repo and docs URLs all changed; old tutorials say `llama stack run`, new README uses `ogx go`. Major version jumped to 2.0.0 within months.
- Requires Python 3.13+ for `ogx` 2.0.0.
- It is a server: running it means operating a service, a provider config, and the backends behind it.
- Maintenance: very active (repo pushed 2026-12-08, about 8.5k stars), no longer tied to Meta in the name; whether Meta still sponsors it is unknown.

## Run it locally?
Yes. `uv pip install ogx` then `uv run ogx go` auto-detects providers from the environment; a local Ollama or vLLM backend works. Point any OpenAI client at `http://localhost:8321/v1` (README example).

## Pricing
Checked 2026-12-08 · pricing page: none (free open-source library; no vendor price list)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Framework library (install and run in your own process) | none - nothing metered | $0 - MIT | n/a | VERIFIED | https://api.github.com/repos/meta-llama/llama-stack/license (2026-12-08) |
| Inference / vector / safety providers you plug in | model and storage | billed by whichever provider or GPU host you configure | n/a | UNVERIFIED | - |
**Modifiers:** none from the framework; batch / cache / long-context / priority modifiers belong to the model provider (billed at L7).
**Free tier and credits:** the whole library is free (MIT); no credits, no expiry.
**Tier gates:** none in the library.
**Limits that act like prices:** none from the library; rate limits are the model provider's.
**Idle / hidden costs:** Llama Stack is a server you run yourself, so the cost is the hardware or the remote providers it fronts.
**Price history (last 12 months):** no price to track (free software); Wayback not checked (API unreachable from this host, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free software; model tokens billed at L7).

## Sources
- https://github.com/ogx-ai/ogx (README, license, activity), accessed 2026-12-08
- https://ogx-ai.github.io/blog/from-llama-stack-to-ogx (rename announcement), accessed 2026-12-08
- https://pypi.org/project/ogx/ and https://pypi.org/project/llama-stack/ , accessed 2026-12-08
- https://api.github.com/repos/ogx-ai/ogx/releases , accessed 2026-12-08
1. https://api.github.com/repos/meta-llama/llama-stack/license (2026-12-08)
