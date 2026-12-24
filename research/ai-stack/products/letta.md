---
title: Letta
layer: L3
also_layers: [L1]
role: sdk-framework
operated_by: self-hosted
license: open-source (Apache-2.0)
maturity: GA
vendor: Letta
---
# Letta
Letta (formerly MemGPT) builds stateful agents with persistent, self-editing memory. As of December 2026 the product has changed shape: the `letta-ai/letta` repository README says the current source code lives in `letta-ai/letta-code` (agent harness, terminal UI, "App Server", channels, runtime used by desktop and web apps), and the older "Letta V1 API server" (the Python server with a REST API) is retired to an `archive` branch. Developers now either use the `letta` CLI, run a self-hosted App Server and call it from the Letta Agent SDK, or use Letta Cloud (separate L6 product, [Letta Cloud](letta-cloud.md)).

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md) (Agent SDK + self-hosted App Server)
- Also: [L1 Application](../layers/l1-application.md) for the `letta` terminal UI / desktop app, which is a finished end-user agent (area-lead placement, per placement rule 1)
- Runs on: Node (npm package `@letta-ai/letta-code`); model APIs, coding plans, local endpoints and gateways at [L7](../layers/l7-model-api-gateway.md)
- Deploys to: your own machine or an always-on server (self-hosted App Server); or [Letta Cloud](letta-cloud.md)
- Speaks: [MCP](mcp.md) (client in the Agent SDK; hosted Letta MCP server on Letta Cloud)
- Alternatives (same layer): [Agno](agno.md), [LangGraph](langgraph.md), [Claude Agent SDK](claude-agent-sdk.md); memory-only add-ons are L5 ([Mem0](mem0.md), [Zep](zep.md))

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Origin / rename | README: "Letta (f.k.a. MemGPT)"; the date of the rename was not confirmed from a primary source here | VERIFIED (rename) / UNVERIFIED (date) | https://github.com/letta-ai/letta (2026-12-08) |
| Repo status | `letta-ai/letta`: current source lives in `letta-ai/letta-code`; branch `archive` holds the "retired Letta V1 API server"; old tags and releases remain for reproducibility | VERIFIED | https://github.com/letta-ai/letta (README, 2026-12-08) |
| Languages | Letta Code installs from npm; Agent SDK is described for TypeScript applications. Whether a Python SDK still exists was not checked | VERIFIED (npm/TS) | https://github.com/letta-ai/letta (README, 2026-12-08) |
| Memory | Agents remember via memory blocks, "MemFS" and "dreaming" (docs "Memory" and "Creating agents" pages) | VERIFIED | https://docs.letta.com/llms.txt (2026-12-08) |
| Self-hosted server | `letta server` runs the App Server for local or self-hosted agents; clients connect over WebSocket channels through the Agent SDK. The older REST API belonged to the retired V1 server | VERIFIED | https://github.com/letta-ai/letta ; https://docs.letta.com/self-hosting/app-server/index.md (2026-12-08) |
| Model-agnostic | "API providers, coding plans, local endpoints, and gateways"; availability differs between local and signed-in (cloud) agents | VERIFIED | https://docs.letta.com/llms.txt (2026-12-08) |
| MCP support | Agent SDK sessions connect to stdio, HTTP and SSE MCP servers; Letta Cloud also offers a hosted Letta MCP server | VERIFIED | https://docs.letta.com/agent-sdk/mcp/index.md (listed in llms.txt, 2026-12-08) |
| A2A support | Not found in the docs index; unknown | UNVERIFIED | https://docs.letta.com/llms.txt (2026-12-08) |
| Agent Development Environment (ADE) | Not found in the current docs index; status unknown | UNVERIFIED | https://docs.letta.com/llms.txt (2026-12-08) |
| Tracing | Not found in the index; unknown | UNVERIFIED | https://docs.letta.com/llms.txt (2026-12-08) |
| Latest stable version | `letta-code` v0.34.98, published 2026-12-08; last release of the old `letta` Python server line 0.16.8, published 2026-05-14 | VERIFIED | https://github.com/letta-ai/letta-code/releases ; https://github.com/letta-ai/letta/releases (2026-12-08) |

## Limits and gotchas
- Naming is hazardous: "Letta" the old Python server + REST API (V1, retired) vs "Letta Code" (current, agent harness plus App Server) vs Letta Cloud. Tutorials and third-party integrations written for the V1 REST server may not work on the current runtime.
- The current product leans toward a coding-agent harness (terminal UI, desktop, channels) rather than a generic library; check whether it fits a plain "orchestrate-my-agents" use before choosing it over a pure SDK.
- Multi-agent patterns, ADE and tracing details were not verifiable from the pages read.
- Letta Cloud is a separate commercial layer (L6); local and cloud model availability differ.

## Run it locally?
Yes. `npm install -g @letta-ai/letta-code`, run `letta` for the terminal UI, or `letta server` for a self-hosted App Server; docs say no Letta account is required for self-hosting.

## Pricing
Checked 2026-12-08 · pricing page: none (free open-source library; no vendor price list)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Framework library (install and run in your own process) | none - nothing metered | $0 - Apache-2.0 | n/a | VERIFIED | https://api.github.com/repos/letta-ai/letta/license (2026-12-08) |
| Model tokens (called through this framework) | LLM calls | billed by the model vendor, see [OpenAI API](openai-api.md) | per token | n/a | linked page |
| Hosted Letta Cloud | managed stateful agents | see [Letta Cloud](letta-cloud.md) | see that page | n/a | linked page |
**Modifiers:** none from the framework; batch / cache / long-context / priority modifiers belong to the model provider (billed at L7).
**Free tier and credits:** the whole library is free (Apache-2.0); no credits, no expiry.
**Tier gates:** none in the library.
**Limits that act like prices:** none from the library; rate limits are the model provider's.
**Idle / hidden costs:** agents with memory blocks re-send memory in prompts, so memory size multiplies input tokens at L7 (inference from the design; not measured). Managed hosting is [Letta Cloud](letta-cloud.md).
**Price history (last 12 months):** no price to track (free software); Wayback not checked (API unreachable from this host, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free software; model tokens billed at L7).

## Sources
- https://github.com/letta-ai/letta (README, retired-V1 notice), accessed 2026-12-08, primary
- https://github.com/letta-ai/letta-code (LICENSE: Apache License 2.0; releases), accessed 2026-12-08
- https://github.com/letta-ai/letta/releases (latest 0.16.8), accessed 2026-12-08
- https://docs.letta.com/llms.txt (docs index), accessed 2026-12-08
1. https://api.github.com/repos/letta-ai/letta/license (2026-12-08)
