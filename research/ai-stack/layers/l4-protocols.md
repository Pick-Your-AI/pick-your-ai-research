---
title: L4 Protocols / interop
layer: L4
---
# L4 Protocols / interop

L4 holds **specifications**: wire formats, message schemas and conventions that several independent products
implement. A protocol is not software you run; it is the agreement that lets an app (L1), an agent framework (L3),
a tool (L5) or a model API (L7) built by different vendors talk to each other. Pages on this layer use
`role: protocol`; their `vendor` is the steward (a foundation or the company that maintains the spec), and
`operated_by` is usually `hybrid` because the same spec is implemented by hosted services and by local or
self-hosted software.

## What belongs here and what does not
- Belongs: a published spec or de-facto wire format with at least two independent implementations (MCP, A2A,
  AG-UI, Agent Client Protocol, OpenAPI as a tool description format, the OpenAI-compatible HTTP API, OpenTelemetry
  GenAI semantic conventions).
- Does not belong: one vendor's API that nobody else implements (that is L7, e.g.
  [Anthropic API](../products/anthropic-api.md)); an SDK that implements a protocol (L3, or L5 for a server);
  a single MCP server (that is an L5 tool, e.g. [Playwright MCP](../products/playwright-mcp.md)).

### Boundary tests
1. *Could two unrelated vendors each ship a conforming implementation without asking the author?* If yes, L4.
2. *Is the thing a document (spec, schema), or a running process/service?* Documents are L4; processes are on
   the layer of their job.
3. MCP itself is L4. An MCP **server** is an L5 tool. An MCP **client** lives inside an L1 app (Claude apps,
   Cursor) or an L3 SDK. Rule 4 of the taxonomy: a single vendor's API becomes an L4 page only when others
   implement its wire format ([OpenAI-compatible API](../products/openai-compatible-api.md) is L4;
   [OpenAI API](../products/openai-api.md) the service is L7).

### Name collisions in this layer
"ACP" names three different things. Always use the full name:
- **Agent Client Protocol** (Zed; editor <-> coding agent) = [Agent Client Protocol](../products/agent-client-protocol.md).
- **Agentic Commerce Protocol** (OpenAI and Stripe; agent checkout) = [Agentic Commerce Protocol](../products/agentic-commerce-protocol.md).
- **Agent Communication Protocol** (IBM / BeeAI; agent <-> agent) = announced 2025-08-29 as merging into A2A (SECONDARY), see [A2A](../products/a2a.md).

## Sub-kinds
| sub-kind | connects | pages |
|---|---|---|
| agent <-> tool / context | model-driven app or agent to tools, data and prompts | [MCP](../products/mcp.md), [OpenAPI](../products/openapi.md), [Function calling schemas](../products/function-calling.md) |
| agent <-> agent | one agent delegating to another across vendors | [A2A](../products/a2a.md) |
| agent <-> UI | agent backend to a user-facing frontend (streamed events, generative UI) | [AG-UI](../products/ag-ui.md), MCP Apps (extension of MCP) |
| editor <-> agent | code editor/IDE to a coding agent process | [Agent Client Protocol](../products/agent-client-protocol.md) |
| client <-> model wire format | any app or SDK to any model endpoint | [OpenAI-compatible API](../products/openai-compatible-api.md) |
| telemetry | instrumented agents/LLM calls to tracing backends (L5) | [OTel GenAI semantic conventions](../products/otel-genai.md) |
| commerce / payment | agent to merchant / payment network | [Agentic Commerce Protocol](../products/agentic-commerce-protocol.md); AP2 (Google-led, no page yet) |

## Comparison table
Filled in from the product pages; each cell is sourced on the linked page.

| protocol | connects what to what | steward / governance | current spec version + date | transport | auth model | reference SDKs | notable adopters |
|---|---|---|---|---|---|---|---|
| [MCP](../products/mcp.md) | AI app/agent (client) <-> tool, data and prompt servers | Agentic AI Foundation (Linux Foundation), donated 2025-12-09; created by Anthropic | revision 2026-07-28 | stdio, Streamable HTTP (HTTP+SSE deprecated) | OAuth 2.1-based for HTTP | TypeScript, Python, Java, Kotlin, C#, Go, PHP, Ruby, Rust, Swift | Claude, VS Code GitHub Copilot, Microsoft 365 Copilot, Goose (MCP Apps clients list) |
| [A2A](../products/a2a.md) | agent <-> remote agent | Linux Foundation; AAIF Growth Stage project (2026-08-27); TSC of nine companies | 1.0.0 (2026-03-12); 1.0.1 bug-fix | JSON-RPC 2.0 over HTTP(S) + SSE, gRPC, HTTP+JSON | API key, HTTP, OAuth 2.0, OIDC, mTLS (declared in Agent Card) | Python, Go, Java, JavaScript, .NET, Rust | Google Cloud, Bedrock AgentCore Runtime, Azure AI Foundry; LangGraph, CrewAI, Pydantic AI |
| [AG-UI](../products/ag-ui.md) | agent backend <-> user-facing frontend | CopilotKit | "AG-UI 1.0" (date unknown) | HTTP + SSE; HTTP + Protobuf | not defined (unknown) | TypeScript, Python, .NET | Microsoft Agent Framework, Google ADK, Mastra, Pydantic AI (README list) |
| [Agent Client Protocol](../products/agent-client-protocol.md) | code editor <-> coding agent | Zed and JetBrains (interim joint governance) | protocol v1 (stable); schema 2.0 beta | JSON-RPC over stdio; remote HTTP/WebSocket in progress | unknown | Kotlin, Java, Python, Rust, TypeScript | Zed, JetBrains IDEs (clients); Gemini CLI, Copilot CLI (agents) |
| [OpenAPI](../products/openapi.md) | HTTP API description -> agent tools | OpenAPI Initiative (Linux Foundation) | OAS 3.2.1 (2026-09-10) | HTTP (of the described API) | describes the API's own security schemes | no single SDK; tooling ecosystem | Google ADK OpenAPIToolset; FastMCP `from_openapi` |
| [Function calling](../products/function-calling.md) | app <-> model API (tool definitions and calls) | none: per-provider convention | per provider | inside each model API's HTTP calls | the model API's | provider SDKs | OpenAI, Anthropic, Gemini APIs (different shapes) |
| [OpenAI-compatible API](../products/openai-compatible-api.md) | any client <-> any model server/gateway | OpenAI (de facto, no formal steward); Open Responses spec separately | de facto; Open Responses 2026-04-24 | HTTP + JSON, SSE streaming | bearer API key | OpenAI client libraries | vLLM, llama.cpp server, LiteLLM, OpenRouter, Gemini API compat (beta), Anthropic API compat |
| [OTel GenAI semconv](../products/otel-genai.md) | instrumented apps -> tracing backends | OpenTelemetry (CNCF) | Development status; standalone repo v0.1.0 on core v1.45.0 | OTLP (traces, metrics, events) | the backend's | OpenTelemetry SDKs | Langfuse, Arize Phoenix (converts to OpenInference) |
| [Agentic Commerce Protocol](../products/agentic-commerce-protocol.md) | buyer's agent <-> merchant <-> payment provider | OpenAI and Stripe (founding maintainers) | 2026-04-17 (beta) | HTTP (OpenAPI-described) | added in 2026-04-17 (details not read) | reference implementations by OpenAI and Stripe | OpenAI (ChatGPT), Stripe |

## Depends on below / serves above
- Depends on: generic internet standards (HTTP, JSON-RPC 2.0, JSON Schema, Server-Sent Events, OAuth 2.x,
  gRPC). Nothing in L5-L16 is required by a spec itself.
- Serves above: L3 frameworks and L1 apps implement the client side; L5 tools, L6 platforms and L7 APIs
  implement the server side. Telemetry conventions are emitted by L3/L6 and consumed by L5 tracing backends.

## Open questions
- Where agent<->UI ends and agent<->tool begins (MCP Apps renders UI from an MCP server; AG-UI streams agent
  events to a frontend).
- Whether function calling should stay one page: it is a family of per-vendor conventions, not one spec.
- Commerce protocols are young: Agentic Commerce Protocol is beta and company-governed; AP2 (Apache-2.0, samples
  on A2A and ADK) has no page yet.
- MCP's 2026-07-28 revision removed sessions and the `initialize` handshake; how fast clients move to it is open.

## Compare pages
- [MCP vs A2A vs AG-UI vs Agent Client Protocol](../compare/agent-protocols.md)
