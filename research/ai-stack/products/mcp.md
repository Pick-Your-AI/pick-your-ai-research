---
title: Model Context Protocol (MCP)
layer: L4
also_layers: []
role: protocol
operated_by: hybrid
license: open-source (specification contributions Apache-2.0, documentation CC-BY-4.0; older contributions MIT)
maturity: GA (spec revision 2026-07-28 is the latest; MCP Registry in preview; checked 2026-12-08, modelcontextprotocol.io)
vendor: Model Context Protocol a Series of LF Projects, LLC (Agentic AI Foundation, Linux Foundation)
---
# Model Context Protocol (MCP)
MCP is an open protocol that lets an AI application (the client, hosting a model) connect to external servers that offer tools, data (resources) and prompt templates over JSON-RPC. Anthropic created it in November 2024; as of December 2026 it is governed as "Model Context Protocol a Series of LF Projects, LLC" under the Linux Foundation, and was donated to the Agentic AI Foundation (AAIF) announced 2025-12-09. It is hybrid: the spec is implemented by hosted remote MCP servers and by local servers run on the user's machine. MCP is NOT a product, a model, an agent framework or a hosted service. An MCP server is an L5 tool; an MCP client lives inside an L1 app or an L3 SDK. Current name, steward and status checked 2026-12-08.

## Where it sits
- Layer: [L4 Protocols](../layers/l4-protocols.md)
- Connects: L1 apps / L3 SDKs (MCP clients) <-> L5 tools and services (MCP servers).
- Speaks / built on: JSON-RPC 2.0, stdio, Streamable HTTP, OAuth-based authorization.
- Implemented by: [Playwright MCP](playwright-mcp.md), [Composio](composio.md), [Claude Code](claude-code.md), [Cursor](cursor.md), [Claude Agent SDK](claude-agent-sdk.md) (adoption of each is documented on its own page, not here).
- Alternatives (same layer): [OpenAPI](openapi.md), [function calling](function-calling.md); neighbours: [A2A](a2a.md) (agent-to-agent), [AG-UI](ag-ui.md), [Agent Client Protocol](agent-client-protocol.md).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Connects what to what | Client (inside a host app) to servers exposing tools, resources, prompts | VERIFIED | https://modelcontextprotocol.io/specification/latest (2026-12-08) |
| Spec version | Latest revision 2026-07-28; previous 2025-11-25. The page states no further date than the version string | VERIFIED | https://modelcontextprotocol.io/specification/2026-07-28/changelog (2026-12-08) |
| Transports | stdio and Streamable HTTP; HTTP+SSE deprecated. 2026-07-28 removes protocol sessions and `Mcp-Session-Id`, and the `initialize` handshake; adds `server/discover` | VERIFIED | https://modelcontextprotocol.io/specification/2026-07-28/changelog (2026-12-08) |
| Authorization | OAuth 2.1-based for HTTP; Protected Resource Metadata (RFC 9728), Client ID Metadata Documents; Dynamic Client Registration deprecated in 2026-07-28 | VERIFIED | https://modelcontextprotocol.io/specification/2025-11-25/changelog and 2026-07-28 changelog (2026-12-08) |
| Primitives | Server: tools, resources, prompts. Client: elicitation; roots and sampling are deprecated in 2026-07-28. Tasks became an extension (`io.modelcontextprotocol/tasks`) | VERIFIED | https://modelcontextprotocol.io/specification/2026-07-28/changelog (2026-12-08) |
| Reference SDKs | TypeScript, Python, Java, Kotlin, C#, Go, PHP, Ruby, Rust, Swift (licence per SDK repo not checked) | VERIFIED | https://github.com/modelcontextprotocol (2026-12-08) |
| Registry | MCP Registry, "currently in preview"; breaking changes or data resets may occur | VERIFIED | https://modelcontextprotocol.io/registry/about.md (2026-12-08) |
| MCP Apps extension | Extension to core spec for interactive UI; repo modelcontextprotocol/ext-apps; clients listed include Claude, VS Code GitHub Copilot, Microsoft 365 Copilot, Goose, Postman; stability label unknown | VERIFIED | https://modelcontextprotocol.io/extensions/apps/overview.md (2026-12-08) |
| Governance | Donated to the Agentic AI Foundation (Linux Foundation directed fund) 2025-12-09, with goose and AGENTS.md; co-founded by Anthropic, Block, OpenAI | SECONDARY | https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/ ; https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation (2026-12-08; seen as search results, not read in full) |

## Limits and gotchas
- Revisions are dated and breaking: 2026-07-28 removes the handshake and sessions, so servers and clients written for 2025-11-25 may need changes. Check which revision each client supports.
- The 2026-07-28 changelog deprecates roots, sampling and logging, and sets a minimum 12-month deprecation window.
- The governance page is undated and the repo licence is in transition from MIT to Apache-2.0; per-SDK licences were not checked.
- Whether the MCP project's own governance page mentions AAIF: it did not in the fetch; the AAIF link is from the announcements.
- Remote servers need OAuth; local stdio servers run with the user's privileges.

## Run it locally?
Yes. stdio servers run as local subprocesses of the client, and any SDK can host a Streamable HTTP server on localhost. No hosted service is required to use the protocol.

## Pricing
Checked 2026-12-08 · pricing page: none (open specification)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Specification and reference code | none - nothing metered | $0 - open specification, free (spec contributions Apache-2.0, docs CC-BY-4.0 per page front matter; the GitHub licence API returns NOASSERTION because the repo is mid-transition) | n/a | VERIFIED | page front matter (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** n/a - free specification.
**Tier gates:** none.
**Limits that act like prices:** none from the spec.
**Idle / hidden costs:** every MCP tool a client exposes to the model becomes a tool definition, i.e. input tokens on each request: tool/function definitions are sent as input tokens: Anthropic prices tool use on "The total number of input tokens sent to the model (including in the `tools` parameter)" and adds a tool-use system prompt of 286 tokens on Claude Sonnet 5.5 (https://platform.claude.com/docs/en/about-claude/pricing, 2026-12-08); the tokens recur on every request that carries the tools. Per-call fees come from hosted tool services (e.g. [Composio](composio.md), rates on its own page) and from model-side server tools (web search "$10 USD per 1,000 searches" on the Claude API); an MCP-connector-specific fee was not found on the pages read.
**Price history (last 12 months):** no price (free specification); Wayback not checked (API unreachable, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free spec; model tokens billed at L7).

## Sources
1. https://modelcontextprotocol.io/specification/latest (accessed 2026-12-08)
2. https://modelcontextprotocol.io/specification/2026-07-28/changelog (2026-12-08)
3. https://modelcontextprotocol.io/community/governance (2026-12-08)
4. https://github.com/modelcontextprotocol (2026-12-08)
5. https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/ (2026-12-08)
6. https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation (2026-12-08)
7. https://platform.claude.com/docs/en/about-claude/pricing (2026-12-08) - tool use pricing
8. https://api.github.com/repos/modelcontextprotocol/modelcontextprotocol/license (2026-12-08)
