---
title: "Agent protocols: MCP vs A2A vs AG-UI vs Agent Client Protocol"
layer: L4
---
# Agent protocols: MCP vs A2A vs AG-UI vs Agent Client Protocol

All four are [L4 Protocols](../layers/l4-protocols.md). They are usually presented as rivals, but they
mostly **connect different pairs of things** and are used together: a coding agent can be driven by an editor over
Agent Client Protocol, call tools over MCP, delegate a subtask to another agent over A2A, and (in a web app) stream
its progress to the user over AG-UI. The AG-UI README itself frames it this way: MCP gives agents tools, A2A links
agents, AG-UI brings agents to users (see [AG-UI](../products/ag-ui.md)). All facts below are sourced on the
linked protocol pages (accessed 2026-12-08); this page only lines them up.

## What each one connects
```
            user
             |  AG-UI (agent backend -> frontend events)
   editor ---+--- Agent Client Protocol (editor <-> coding agent process)
             |
           AGENT ---- A2A ----> other agent (different vendor/framework)
             |
             |  MCP (client inside the app/SDK -> MCP servers)
           tools, data, prompts (L5 services)
```

## Side by side
| | [MCP](../products/mcp.md) | [A2A](../products/a2a.md) | [AG-UI](../products/ag-ui.md) | [Agent Client Protocol](../products/agent-client-protocol.md) |
|---|---|---|---|---|
| Connects | AI app/agent (client) <-> tool/data servers | agent <-> remote agent | agent backend <-> user-facing frontend | code editor/IDE <-> coding agent |
| Steward | Agentic AI Foundation (Linux Foundation) since the 2025-12-09 donation; created by Anthropic | Linux Foundation; AAIF Growth Stage project since 2026-08-27; contributed by Google | CopilotKit (no foundation found) | Zed and JetBrains, joint interim governance, aiming for a foundation |
| Current version | spec revision 2026-07-28 | 1.0.0 (2026-03-12), 1.0.1 bug-fix | "AG-UI 1.0" (date unknown) | protocol version 1 (stable); schema 2.0 in beta |
| Transport | stdio; Streamable HTTP (HTTP+SSE deprecated) | JSON-RPC 2.0 over HTTP(S) + SSE, gRPC, HTTP+JSON | HTTP + SSE; HTTP + Protobuf | JSON-RPC over stdio; remote HTTP/WebSocket "work in progress" |
| Auth | OAuth 2.1-based for HTTP (Protected Resource Metadata) | declared security schemes: API key, HTTP, OAuth 2.0, OIDC, mTLS | not defined by the protocol (unknown) | not read (unknown) |
| Discovery | `server/discover` (2026-07-28); MCP Registry (preview) | Agent Card (`agent-card.json`) | n/a | ACP Registry (JSON list of agents) |
| Reference SDKs | TypeScript, Python, Java, Kotlin, C#, Go, PHP, Ruby, Rust, Swift | Python, Go, Java, JavaScript, .NET, Rust | TypeScript, Python, .NET (+ community) | Kotlin, Java, Python, Rust, TypeScript |
| Licence | Apache-2.0 (spec contributions; older MIT) | Apache-2.0 | MIT | Apache-2.0 |
| Typical implementers | [Claude Code](../products/claude-code.md), [Cursor](../products/cursor.md), [Claude Agent SDK](../products/claude-agent-sdk.md), [Playwright MCP](../products/playwright-mcp.md) | [Google ADK](../products/google-adk.md), [LangGraph](../products/langgraph.md), [CrewAI](../products/crewai.md), [Pydantic AI](../products/pydantic-ai.md) | [Mastra](../products/mastra.md), [Microsoft Agent Framework](../products/microsoft-agent-framework.md), [Pydantic AI](../products/pydantic-ai.md) | [Gemini CLI](../products/gemini-cli.md), [GitHub Copilot](../products/github-copilot.md) CLI, Zed and JetBrains IDEs as clients |

## Where they really overlap
- **MCP vs A2A.** An agent can be wrapped as an MCP tool, and an A2A agent can call tools. The difference is
  the contract: MCP exposes typed tools/resources the caller drives step by step; A2A hands a *task* to an
  opaque agent that runs on its own and reports status, artefacts and streaming updates.
- **MCP Apps vs AG-UI.** MCP Apps (an MCP extension) lets a tool server ship interactive UI to the host app;
  AG-UI streams an agent's run events to a frontend and can carry generative-UI payloads (A2UI, MCP Apps,
  Open-JSON-UI per its README). One is tool->host UI, the other is agent->frontend event stream.
- **Agent Client Protocol vs MCP.** Both are JSON-RPC and often stdio (and Agent Client Protocol's governance page
  says its project structure is "similar to MCP"). But the editor is the *client of the agent* in Agent Client
  Protocol, while the agent is the *client of the tools* in MCP. A coding agent typically speaks both.

## Name trap: three "ACP"s
Agent Client Protocol (this page), Agentic Commerce Protocol ([page](../products/agentic-commerce-protocol.md),
OpenAI and Stripe, agent checkout), and IBM's Agent Communication Protocol (agent <-> agent; announced 2025-08-29 as
merging into A2A, SECONDARY). Always use the full name.

## Choosing
- You need an agent to use your API or data: publish an MCP server (or an OpenAPI description that frameworks
  convert, see [OpenAPI](../products/openapi.md)).
- You need agents from different vendors to delegate work to each other: A2A.
- You build a web/mobile UI on top of an agent backend: AG-UI (or a framework's own streaming format).
- You build an editor, or a coding agent that should run inside many editors: Agent Client Protocol.

## Not compared here
Function-calling schemas and the OpenAI-compatible wire format are also L4, but they connect an app to a *model*
API, not agents to things; see [Function calling](../products/function-calling.md) and
[OpenAI-compatible API](../products/openai-compatible-api.md). Telemetry: [OTel GenAI](../products/otel-genai.md).
