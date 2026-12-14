---
title: Agent Client Protocol
layer: L4
also_layers: []
role: protocol
operated_by: hybrid
license: open-source (Apache-2.0)
maturity: GA (protocol version 1 is "current stable"; schema v2.0.0-beta.5 pre-release; repo checked 2026-12-08, github.com/agentclientprotocol/agent-client-protocol)
vendor: Zed Industries and JetBrains (joint interim governance)
---
# Agent Client Protocol
The Agent Client Protocol standardises how a code editor or IDE (the client) talks to a coding agent (a program that edits code), so one agent can work in many editors and one editor can host many agents. It is an open-source project that, per its governance page, is "jointly governed by Zed and JetBrains" under an interim model, "working toward transitioning to an independent foundation"; the two lead maintainers are from Zed Industries and JetBrains. It is hybrid: agents may be local subprocesses or vendor-hosted. **Disambiguation:** this is NOT the Agentic Commerce Protocol (OpenAI/Stripe) and NOT IBM's Agent Communication Protocol (merged into [A2A](a2a.md) in 2025). It is also not [MCP](mcp.md), which connects apps to tools. Name and status checked 2026-12-08.

## Where it sits
- Layer: [L4 Protocols](../layers/l4-protocols.md)
- Connects: editors/IDEs (L1 apps) <-> coding agents (L1 apps or L3 SDK-based agents).
- Speaks / built on: JSON-RPC over stdio (local); HTTP or WebSocket for remote agents (work in progress).
- Implemented by: [Gemini CLI](gemini-cli.md), [GitHub Copilot](github-copilot.md) (Copilot CLI), [OpenAI Codex](openai-codex.md) (via a codex-acp adapter), [Claude Agent SDK](claude-agent-sdk.md) (via a claude-agent-acp adapter), [Cursor](cursor.md) (all in the agent directory).
- Alternatives (same layer): none direct. Neighbours: [MCP](mcp.md), [AG-UI](ag-ui.md).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Connects what to what | Code editors to coding agents | VERIFIED | https://github.com/agentclientprotocol/agent-client-protocol (2026-12-08) |
| Protocol version | "Current stable ACP protocol version is 1", negotiated via `protocolVersion` in `initialize`; schema v1.36.1 latest release, v2.0.0-beta.5 pre-release, both released 07 Dec (year not shown on page, footer 2026) | VERIFIED | https://github.com/agentclientprotocol/agent-client-protocol ; .../releases (2026-12-08) |
| Transports | JSON-RPC over stdio for local subprocess agents; HTTP or WebSocket for remote, "work in progress" | VERIFIED | https://agentclientprotocol.com/overview/introduction (2026-12-08) |
| Auth model | Registry lists only agents that support authentication; the protocol-level scheme was not read | UNVERIFIED | https://agentclientprotocol.com/get-started/registry.md (2026-12-08) |
| Reference SDKs | Kotlin, Java, Python, Rust, TypeScript | VERIFIED | https://github.com/agentclientprotocol/agent-client-protocol (2026-12-08) |
| Maintainers | Two lead maintainers (Ben Brandt, zed.dev address; Sergey Ignatov, jetbrains.com address); MAINTAINERS.md "Last updated: June 1, 2026" | VERIFIED | https://github.com/agentclientprotocol/agent-client-protocol/blob/main/MAINTAINERS.md (2026-12-08) |
| Governance | Interim model: jointly governed by Zed and JetBrains; lead maintainers (Zed Industries, JetBrains) hold veto; aim to move to an independent foundation; all repos Apache-2.0, no CLA | VERIFIED | https://agentclientprotocol.com/community/governance.md (2026-12-08) |
| Adopters (agents) | Directory of about 80 rows incl. Gemini CLI (`gemini --acp`), GitHub Copilot CLI (public preview), Codex CLI via adapter, Claude Agent SDK via adapter, Junie, OpenCode, Goose, Cline | VERIFIED (directory) | https://agentclientprotocol.com/overview/agents (2026-12-08) |
| Adopters (clients) | Community directory (inclusion not verified): Zed, JetBrains IDEs, Neovim plugins, Emacs, Sublime Text, Visual Studio, Obsidian, several VS Code extensions | VERIFIED (directory) | https://agentclientprotocol.com/overview/clients (2026-12-08) |
| ACP Registry | Curated list of agents with authentication; JSON at cdn.agentclientprotocol.com/registry/v1/latest/registry.json; submit by PR | VERIFIED | https://agentclientprotocol.com/get-started/registry.md (2026-12-08) |

## Limits and gotchas
- Remote-agent support is explicitly incomplete.
- The agent and client directories are community-maintained; listing is not an endorsement or test.
- Crate and schema release numbers are not the wire protocol version.
- Governance is interim and company-led (Zed, JetBrains); no foundation as of 2026-12-08.
- Agent Client Protocol, Agentic Commerce Protocol and Agent Communication Protocol are three different things; search results mix them.

## Run it locally?
Yes. The main mode is a local agent subprocess talking JSON-RPC over stdio to an editor on the same machine; the agent may still call a hosted model.

## Pricing
Checked 2026-12-08 · pricing page: none (open specification)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Specification and reference code | none - nothing metered | $0 - open specification, free (Apache-2.0) | n/a | VERIFIED | https://api.github.com/repos/agentclientprotocol/agent-client-protocol/license (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** n/a - free specification.
**Tier gates:** none.
**Limits that act like prices:** none from the spec.
**Idle / hidden costs:** the protocol connects an editor to a coding agent; the cost is the agent's own subscription or tokens (see the agent's page), not ACP.
**Price history (last 12 months):** no price (free specification); Wayback not checked (API unreachable, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free spec; model tokens billed at L7).

## Sources
1. https://github.com/agentclientprotocol/agent-client-protocol (2026-12-08)
2. https://agentclientprotocol.com/overview/introduction (2026-12-08)
3. https://agentclientprotocol.com/overview/agents (2026-12-08)
4. https://agentclientprotocol.com/overview/clients (2026-12-08)
5. https://agentclientprotocol.com/get-started/registry.md (2026-12-08)
6. https://github.com/agentclientprotocol/agent-client-protocol/blob/main/MAINTAINERS.md (2026-12-08)
7. https://agentclientprotocol.com/community/governance.md (2026-12-08)
8. https://api.github.com/repos/agentclientprotocol/agent-client-protocol/license (2026-12-08)
