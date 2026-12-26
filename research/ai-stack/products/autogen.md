---
title: AutoGen
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (MIT code; repo also has a separate docs LICENSE)
maturity: deprecated
vendor: Microsoft
---
# AutoGen
Microsoft Research's multi-agent framework (Python), originally built for research and experimentation. The v0.4+ rewrite split the code into layers: autogen-core (event-driven actor runtime), AgentChat (high-level agents and teams, package `autogen-agentchat`), Extensions (`autogen-ext`, model clients and tools) and AutoGen Studio (no-code GUI). **As of the current README the repository is archived**: "no longer maintained by Microsoft ... not providing bug fixes, security fixes, new features, or support", and "we continue to advise against production use". New users are sent to [Microsoft Agent Framework](microsoft-agent-framework.md), with an "AutoGen to Microsoft Agent Framework" migration guide. A community fork named AG2 (plain text; a separate project, not examined here) continues the v0.2 line.

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Calls: OpenAI and other model clients via `autogen-ext` extras
- Successor: [Microsoft Agent Framework](microsoft-agent-framework.md); related: [Semantic Kernel](semantic-kernel.md)
- Alternatives (same layer): [CrewAI](crewai.md), [LangGraph](langgraph.md), [OpenAI Agents SDK](openai-agents-sdk.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Status | Archived; no bug fixes, security fixes or features; advised against production use; README date not stated (archive date: unknown) | VERIFIED | https://github.com/microsoft/autogen (README) (2026-12-08) |
| Languages | Python 3.10+ (README). The earlier .NET packages are not mentioned in the README section read; unknown | VERIFIED (Python) | same (2026-12-08) |
| Architecture | Core (runtime), AgentChat (agents/teams), Extensions (`autogen-ext[openai]`), Studio (`autogenstudio`) | VERIFIED | same (2026-12-08) |
| Model-agnostic | OpenAI client shown in quickstart via Extensions; other providers not listed in the part read | VERIFIED (OpenAI); unknown (others) | same (2026-12-08) |
| MCP / A2A | MCP/A2A interoperability is credited to the successor in the README banner; not claimed for AutoGen itself | UNVERIFIED | same (2026-12-08) |
| State / tracing | Not covered in the part read; unknown | UNVERIFIED | same (2026-12-08) |
| Latest version | PyPI `autogen-agentchat` 0.7.5, 2025-09-30 (latest in the RSS feed read) | VERIFIED | https://pypi.org/rss/project/autogen-agentchat/releases.xml (2026-12-08) |

## Limits and gotchas
- Unpatched: vulnerabilities in the project or its dependencies will not be fixed by Microsoft.
- Name confusion: AG2 (a community fork, formerly "AutoGen" v0.2 lineage) and Microsoft's v0.4+ AutoGen are different codebases; the PyPI package `autogen` / `pyautogen` is not necessarily this repo's packages (not checked).
- The migration to Microsoft Agent Framework is a port, not an upgrade; see the guide at https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/.

## Run it locally?
Technically yes: `pip install -U "autogen-agentchat" "autogen-ext[openai]"` with an API key, but because it is archived it is only suitable for reading, research or legacy maintenance.

## Pricing
Checked 2026-12-08 · pricing page: none (free open-source library; no vendor price list)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Framework library (install and run in your own process) | none - nothing metered | $0 - MIT (code); the GitHub licence API reports CC-BY-4.0 for the repo root because docs carry a separate licence | n/a | VERIFIED | https://api.github.com/repos/microsoft/autogen/license (2026-12-08) |
| Model tokens (called through this framework) | LLM calls | billed by the model vendor, see [Azure AI Foundry Models](azure-ai-foundry-models.md) | per token | n/a | linked page |
**Modifiers:** none from the framework; batch / cache / long-context / priority modifiers belong to the model provider (billed at L7).
**Free tier and credits:** the whole library is free (MIT (code); the GitHub licence API reports CC-BY-4.0 for the repo root because docs carry a separate licence); no credits, no expiry.
**Tier gates:** none in the library.
**Limits that act like prices:** none from the library; rate limits are the model provider's.
**Idle / hidden costs:** multi-agent chats call the model once per agent turn, so token spend scales with turns; the library adds no fee.
**Price history (last 12 months):** no price to track (free software); Wayback not checked (API unreachable from this host, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free software; model tokens billed at L7).

## Sources
- https://github.com/microsoft/autogen (README, LICENSE-CODE MIT), accessed 2026-12-08
- https://pypi.org/rss/project/autogen-agentchat/releases.xml , accessed 2026-12-08
- https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/ (linked from README; not read)
1. https://api.github.com/repos/microsoft/autogen/license (2026-12-08)
