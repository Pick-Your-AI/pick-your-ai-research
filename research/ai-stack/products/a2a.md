---
title: Agent2Agent Protocol (A2A)
layer: L4
also_layers: []
role: protocol
operated_by: hybrid
license: open-source (Apache-2.0)
maturity: GA (spec 1.0.0 released 2026-03-12; v1.0.1 bug-fix release May 2026; source github.com/a2aproject/A2A/releases, 2026-12-08)
vendor: Linux Foundation (Agentic AI Foundation, Growth Stage project; contributed by Google)
---
# Agent2Agent Protocol (A2A)
A2A is an open protocol for one AI agent to discover and call another agent, possibly built with a different framework or run by a different organisation. Google contributed it; as of December 2026 it is an open source project under the Linux Foundation and was accepted as a Growth Stage project of the Agentic AI Foundation (AAIF) in August 2026. It is hybrid: hosted agent platforms and self-hosted agents both expose A2A endpoints. A2A is NOT a tool protocol (that is [MCP](mcp.md)), not an agent framework, and not a hosted product. IBM's Agent Communication Protocol, a separate protocol, was merged into A2A in 2025. Name, steward and status checked 2026-12-08.

## Where it sits
- Layer: [L4 Protocols](../layers/l4-protocols.md)
- Connects: an agent (client) to another agent (remote server) across vendor and framework boundaries.
- Speaks / built on: JSON-RPC 2.0 over HTTP(S), gRPC, HTTP+JSON/REST; SSE for streaming.
- Implemented by: [LangGraph](langgraph.md), [CrewAI](crewai.md), [Pydantic AI](pydantic-ai.md), [Google ADK](google-adk.md), [Microsoft Agent Framework](microsoft-agent-framework.md) (the first three are named in the AAIF blog; the other two are not confirmed here, see their own pages).
- Alternatives (same layer): none direct. Neighbours: [MCP](mcp.md) (agent to tools), [AG-UI](ag-ui.md) (agent to user).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Connects what to what | Agent to agent; client agent discovers and delegates tasks to a remote agent | VERIFIED | https://github.com/a2aproject/A2A (2026-12-08) |
| Spec version | Spec page "Latest Released Version 1.0.0"; GitHub v1.0.0 dated 2026-03-12; newest release v1.0.1 (bug fixes, late May 2026) | VERIFIED | https://a2a-protocol.org/latest/specification/ ; https://github.com/a2aproject/A2A/releases (2026-12-08) |
| Agent Card | Self-describing manifest (identity, capabilities, skills, security requirements) served as `agent-card.json`; spec covers card signing and an extended card | VERIFIED (partly from a summarised spec page) | https://a2a-protocol.org/latest/specification/ (2026-12-08) |
| Transports | JSON-RPC 2.0 over HTTP(S) with SSE streaming and push notifications; gRPC; HTTP+JSON | VERIFIED | https://github.com/a2aproject/A2A ; https://a2a-protocol.org/latest/specification/ (2026-12-08) |
| Auth model | Security schemes: API key, HTTP auth, OAuth 2.0, OpenID Connect, mutual TLS; v1.0.0 removed implicit/password OAuth flows, added device code and PKCE | VERIFIED | https://a2a-protocol.org/latest/specification/ ; https://github.com/a2aproject/A2A/releases (2026-12-08) |
| Reference SDKs | Python, Go, Java, JavaScript, C#/.NET, Rust (six official) | VERIFIED | https://a2a-protocol.org/latest/ (2026-12-08) |
| Governance | Technical Steering Committee with nine seats (Google, Microsoft, Cisco, AWS, Salesforce, ServiceNow, SAP, IBM, Bloomberg); AAIF Growth Stage project since 2026-08-27 | VERIFIED | https://github.com/a2aproject/A2A/blob/main/GOVERNANCE.md ; https://a2a-protocol.org/latest/blog/2026/08/27/a-new-chapter-for-a2a-joining-the-agentic-ai-foundation/ (2026-12-08) |
| Adopters | Native support named for Google Cloud, AWS Bedrock AgentCore Runtime, Microsoft Azure AI Foundry; frameworks LangGraph, CrewAI, Pydantic AI, AG2, IBM BeeAI; "over 150 organizations" is the project's own claim | VERIFIED (named) / MARKETING (count) | https://a2a-protocol.org/latest/blog/2026/08/27/a-new-chapter-for-a2a-joining-the-agentic-ai-foundation/ (2026-12-08) |
| IBM Agent Communication Protocol | Announced 2025-08-29 as merging into A2A; ACP team stops active development | SECONDARY (search result summary of the LF AI & Data post) | https://lfaidata.foundation/communityblog/2025/08/29/acp-joins-forces-with-a2a-under-the-linux-foundations-lf-ai-data/ (2026-12-08; page itself not read) |

## Limits and gotchas
- The spec page still says 1.0.0 while v1.0.1 exists; treat 1.0.x as current.
- Agent Card field names changed across 0.x versions (`agent.json` became `agent-card.json` in v0.3.0); older agents may not interoperate.
- Much of the spec page was read through a summary; check section numbers against the source before depending on them.
- Date A2A first moved to the Linux Foundation (before the AAIF step): unknown from the pages read.
- Not an authorization of what a remote agent does; security depends on the declared schemes and the server.

## Run it locally?
Yes. The SDKs (Python, Go, Java, JavaScript, .NET, Rust) let you run an A2A server and client on localhost with no hosted service.

## Pricing
Checked 2026-12-08 · pricing page: none (open specification)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Specification and reference code | none - nothing metered | $0 - open specification, free (Apache-2.0) | n/a | VERIFIED | https://api.github.com/repos/a2aproject/A2A/license (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** n/a - free specification.
**Tier gates:** none.
**Limits that act like prices:** none from the spec.
**Idle / hidden costs:** each agent-to-agent hop is another agent run with its own LLM tokens at L7; the protocol adds no fee. Hosted platforms may meter A2A traffic (not checked).
**Price history (last 12 months):** no price (free specification); Wayback not checked (API unreachable, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free spec; model tokens billed at L7).

## Sources
1. https://github.com/a2aproject/A2A (2026-12-08)
2. https://a2a-protocol.org/latest/specification/ (2026-12-08)
3. https://github.com/a2aproject/A2A/releases (2026-12-08)
4. https://github.com/a2aproject/A2A/blob/main/GOVERNANCE.md (2026-12-08)
5. https://a2a-protocol.org/latest/blog/2026/08/27/a-new-chapter-for-a2a-joining-the-agentic-ai-foundation/ (2026-12-08)
6. https://lfaidata.foundation/communityblog/2025/08/29/acp-joins-forces-with-a2a-under-the-linux-foundations-lf-ai-data/ (2026-12-08)
7. https://api.github.com/repos/a2aproject/A2A/license (2026-12-08)
