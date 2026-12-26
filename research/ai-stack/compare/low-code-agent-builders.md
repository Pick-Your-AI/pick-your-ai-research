---
title: Low-code agent builders compared (L3)
layer: L3
---
# Low-code agent builders compared (L3)

Visual builders you can self-host: you draw an agent or workflow on a canvas, the product runs it, and you expose it as
an API, chat app or MCP server. They sit on [L3](../layers/l3-orchestration-framework.md) because you can run the
whole engine yourself; each vendor's hosted cloud (n8n Cloud, Dify Cloud, Flowise Cloud, DataStax/IBM-hosted Langflow) is
the same software operated for you and is named only as plain text. n8n and Dify also carry `also_layers: [L1]` because
they ship a finished console/app for end users.

All cells come from the linked product pages (sources with access date 2026-12-08 there). "unknown" = not settled by
the sources read.

| product | vendor / owner | how you build | license | model-agnostic? | MCP | A2A | RAG / state | multi-agent | vendor cloud | latest stable (date) |
|---|---|---|---|---|---|---|---|---|---|---|
| [n8n](../products/n8n.md) | n8n | canvas + JS/Python code nodes; 1500+ integrations; AI nodes built on LangChain JS | **source-available**: Sustainable Use License (fair-code, not OSI); `.ee` files under Enterprise License | yes: OpenAI, Anthropic, Google, open models | client (`McpClient`, `McpClientTool`) and server (`McpTrigger`) nodes | unknown | workflow state; human approvals | `AgentTool` node (agent as tool); workflow composition | n8n Cloud | n8n@3.5.4 (2026-12-07) |
| [Dify](../products/dify.md) | LangGenius | canvas for workflows; agent apps; plugins (not read) | **source-available**: modified Apache-2.0 (no multi-tenant SaaS, no logo removal without licence) | yes (model management; list not read) | client (agents connect MCP servers); server unknown | unknown | built-in RAG pipeline | agents as chat apps or workflow steps | Dify Cloud | v1.20.0 (2026-11-18) |
| [Langflow](../products/langflow.md) | IBM (via DataStax, acquisition closed 2025, SECONDARY) | canvas; every component editable in Python; export JSON | MIT | "all major LLMs" (MARKETING) | server (flows become MCP tools); client unknown | unknown | unknown | unknown | DataStax/IBM-hosted Langflow | PyPI 1.13.5; GitHub v1.14.0 entry 2026-12-08 |
| [Flowise](../products/flowise.md) | Workday (acquired, announced 2025-08-14) | canvas (Chatflow, Agentflow); Node.js server | Apache-2.0 | unknown | client (`CustomMCP` and prebuilt MCP tool nodes) | unknown | unknown | Agentflow canvas (details not read) | Flowise Cloud | flowise-ui@3.1.4 (2026-07-29, newest feed entry) |

## How to choose (from what the pages show)
- **Licence decides a lot.** Only Langflow (MIT) and Flowise (Apache-2.0) are OSI open source. n8n forbids offering it
  as a paid service to others; Dify forbids multi-tenant operation and logo removal without a commercial licence.
- **Automation vs AI app.** n8n is a general workflow-automation tool with AI Agent nodes on top (LangChain JS inside);
  Dify is an LLM-app platform with RAG and publishing built in; Langflow and Flowise are canvases for LLM/agent flows
  that you call as an API.
- **MCP direction.** n8n does both (client nodes and an MCP server trigger); Langflow is documented as MCP server;
  Dify and Flowise as MCP clients.
- **Activity and ownership.** Langflow (IBM) and Flowise (Workday) changed owners in 2025; Flowise's newest release
  entry is about four months old as of 2026-12-08.

## Code-first alternatives on the same layer
If the canvas gets in the way: [LangGraph](../products/langgraph.md), [CrewAI](../products/crewai.md),
[Mastra](../products/mastra.md) (see [agent SDKs compared](agent-sdks.md)).
