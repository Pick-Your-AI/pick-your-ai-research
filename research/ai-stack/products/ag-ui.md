---
title: AG-UI (Agent-User Interaction Protocol)
layer: L4
also_layers: []
role: protocol
operated_by: hybrid
license: open-source (MIT)
maturity: GA (README states "AG-UI 1.0 is here", spec frozen; release date unknown; github.com/ag-ui-protocol/ag-ui, 2026-12-08)
vendor: CopilotKit (creator; no foundation affiliation found in the README)
---
# AG-UI (Agent-User Interaction Protocol)
AG-UI is an open, event-based protocol that streams what an AI agent is doing (text, tool calls, state, reasoning) to a user-facing application, so a frontend can render agent runs live. CopilotKit created it and develops it in the open with a community. It is hybrid: agent backends can be hosted or self-hosted, and any frontend can consume the events. AG-UI is NOT a tool protocol and not an agent-to-agent protocol; it is not a UI component library or a generative-UI format (it carries those payloads). Name, steward and status checked 2026-12-08.

## Where it sits
- Layer: [L4 Protocols](../layers/l4-protocols.md)
- Connects: an agent backend (L3 framework or L6 platform) to a user-facing app (L1).
- Speaks / built on: HTTP + SSE, and a binary HTTP + Protobuf binding; JSON event schema.
- Implemented by: [Microsoft Agent Framework](microsoft-agent-framework.md), [Google ADK](google-adk.md), [Mastra](mastra.md), [Pydantic AI](pydantic-ai.md), [LangGraph](langgraph.md), [CrewAI](crewai.md), [Claude Agent SDK](claude-agent-sdk.md), [OpenAI Agents SDK](openai-agents-sdk.md) (all named in the README integrations list).
- Alternatives (same layer): none direct. Neighbours: [MCP](mcp.md) (tools; MCP Apps is a UI extension), [A2A](a2a.md), [Agent Client Protocol](agent-client-protocol.md) (editor to coding agent).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Connects what to what | Agent backend to user-facing application, as a stream of typed events | VERIFIED | https://github.com/ag-ui-protocol/ag-ui (2026-12-08) |
| Spec version | "AG-UI 1.0"; spec described as frozen and backed by a JSON Schema; date unknown | VERIFIED | https://github.com/ag-ui-protocol/ag-ui (2026-12-08) |
| Event types | 31 event types in eight families: run/step lifecycle, text messages, tool calls, state (snapshot, JSON Patch delta), reasoning, activity, subagents, raw/custom. Only run lifecycle required | VERIFIED | https://github.com/ag-ui-protocol/ag-ui (2026-12-08) |
| Transports | HTTP + SSE; binary HTTP + Protobuf. WebSockets only appears in a diagram caption, not as a defined binding | VERIFIED | https://github.com/ag-ui-protocol/ag-ui (2026-12-08) |
| Auth model | Not defined by the protocol as far as the README shows; unknown | UNVERIFIED | https://github.com/ag-ui-protocol/ag-ui (2026-12-08); docs.ag-ui.com fetch was rate-limited |
| Reference SDKs | Official: TypeScript, Python, .NET. Community: Kotlin, Go, Java, Dart, Rust, Ruby, C++, Swift | VERIFIED | https://github.com/ag-ui-protocol/ag-ui (2026-12-08) |
| Adopters | README lists Microsoft Agent Framework, Google ADK, AWS Strands Agents, Mastra, Pydantic AI, LlamaIndex, AG2, Claude Agent SDK, OpenAI Agents, Spring AI and more; "adopted by Google, Microsoft, Amazon, and Oracle" is a README claim | VERIFIED (list) / MARKETING (claim) | https://github.com/ag-ui-protocol/ag-ui (2026-12-08) |
| Relation to MCP / A2A / generative UI | README: MCP gives agents tools, A2A links agents, AG-UI brings agents to users; A2UI, MCP Apps and Open-JSON-UI are generative-UI specs that AG-UI carries | VERIFIED | https://github.com/ag-ui-protocol/ag-ui (2026-12-08) |

## Limits and gotchas
- The docs site (docs.ag-ui.com) could not be fetched; event details come from the README only.
- Steward is a single company (CopilotKit); no foundation found. Check before assuming neutral governance.
- Adopter claims are the project's own README; each framework's page should confirm its integration.
- Authentication is left to the HTTP layer as far as known; unknown.

## Run it locally?
Yes. The SDKs run on localhost; any agent backend that emits the events over SSE works with a local frontend. No hosted service is needed.

## Pricing
Checked 2026-12-08 · pricing page: none (open specification)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Specification and reference code | none - nothing metered | $0 - open specification, free (MIT) | n/a | VERIFIED | https://api.github.com/repos/ag-ui-protocol/ag-ui/license (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** n/a - free specification.
**Tier gates:** none.
**Limits that act like prices:** none from the spec.
**Idle / hidden costs:** event streaming adds no protocol fee; costs are the agent's model tokens and your hosting. Any hosted service built on it has its own pricing (not checked).
**Price history (last 12 months):** no price (free specification); Wayback not checked (API unreachable, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free spec; model tokens billed at L7).

## Sources
1. https://github.com/ag-ui-protocol/ag-ui (2026-12-08)
2. https://docs.ag-ui.com (not read; fetch rate-limited, 2026-12-08)
3. https://api.github.com/repos/ag-ui-protocol/ag-ui/license (2026-12-08)
