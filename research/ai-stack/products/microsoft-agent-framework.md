---
title: Microsoft Agent Framework
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (MIT)
maturity: GA
vendor: Microsoft
---
# Microsoft Agent Framework
Microsoft's open-source framework for building agents and multi-agent workflows in .NET and Python (a Go SDK is in public preview, in a separate repo). It is positioned as the successor that brings together [Semantic Kernel](semantic-kernel.md) and [AutoGen](autogen.md); the repo README links "Migration from Semantic Kernel" and "Migration from AutoGen" guides. Developers use it for production agents with graph workflows, middleware, checkpointing and OpenTelemetry. It is not the hosted service ([Azure AI Foundry Agent Service](azure-ai-foundry-agent-service.md)), though it can deploy to Foundry-hosted infrastructure.

Maturity: GA. A Microsoft DevBlogs post titled "Microsoft Agent Framework Version 1.0" is dated 2026-04-03 (found via search; page itself not read, so SECONDARY). Current packages are 1.x (Python 1.27.0, .NET 1.29.0).

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Calls: Microsoft Foundry ([Azure AI Foundry Models](azure-ai-foundry-models.md)), Azure OpenAI, [OpenAI API](openai-api.md), [Anthropic API](anthropic-api.md), Ollama
- Deploys to: your own compute; Foundry hosted agents ([Foundry Agent Service](azure-ai-foundry-agent-service.md))
- Speaks: [MCP](mcp.md), [A2A](a2a.md)
- Alternatives (same layer): [Semantic Kernel](semantic-kernel.md), [AutoGen](autogen.md), [LangGraph](langgraph.md), [OpenAI Agents SDK](openai-agents-sdk.md), [Google ADK](google-adk.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | .NET (`Microsoft.Agents.AI` on NuGet) and Python (`agent-framework` on PyPI); Go in public preview (Go 1.26+) with fewer features | VERIFIED | https://github.com/microsoft/agent-framework , https://learn.microsoft.com/en-us/agent-framework/overview/ (2026-12-08) |
| Model-agnostic | Microsoft Foundry, Anthropic, Azure OpenAI, OpenAI, Ollama "and more" | VERIFIED | https://learn.microsoft.com/en-us/agent-framework/overview/ (2026-12-08) |
| MCP support | Agents call tools and MCP servers (hosted MCP tools); MCP clients are a building block | VERIFIED | https://learn.microsoft.com/en-us/agent-framework/overview/ (2026-12-08) |
| A2A support | Yes for hosting: the README's Python and .NET "Hosting" sample folders cover "A2A, self-hosted protocol helpers, and Foundry hosted agents" | VERIFIED | https://raw.githubusercontent.com/microsoft/agent-framework/main/README.md (2026-12-08, area lead) |
| State / persistence | Agent session for state, context providers for memory; workflows with checkpointing and time-travel; declarative YAML agents | VERIFIED | https://github.com/microsoft/agent-framework , Learn overview (2026-12-08) |
| Multi-agent pattern | Graph-based workflows: sequential, concurrent, handoff, group collaboration; human-in-the-loop; also a "Harness Agent" for long tasks (planning, compaction, memory) | VERIFIED | same (2026-12-08) |
| Tracing / observability | Built-in OpenTelemetry integration; DevUI for debugging | VERIFIED | https://github.com/microsoft/agent-framework (2026-12-08) |
| Hosting | "Foundry Hosted Agents": deploy to Foundry-hosted infrastructure with two extra lines | MARKETING (vendor README claim; samples linked) | https://github.com/microsoft/agent-framework (2026-12-08) |
| Latest versions | Python `agent-framework` 1.27.0 (PyPI, 2026-12-08); .NET `Microsoft.Agents.AI` 1.29.0 (NuGet, date unknown); GA 1.0 2026-04-03 | VERIFIED (versions); SECONDARY (GA date) | https://pypi.org/rss/project/agent-framework/releases.xml , https://azuresearch-usnc.nuget.org/query?q=packageid:Microsoft.Agents.AI (2026-12-08); https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/ |

## Limits and gotchas
- Some Learn samples still use `--prerelease` packages (e.g. `Microsoft.Agents.AI.Foundry`) and the Go SDK is preview, so "GA" covers the core packages, not every integration.
- Namespaces and APIs differ from Semantic Kernel (`Microsoft.Agents.AI`, built on `Microsoft.Extensions.AI`); migration is a rewrite of agent creation code, not a drop-in.
- Many quickstarts assume Foundry and `az login`; non-Azure providers need extra client packages.
- Release cadence is fast (minor releases monthly or faster); pin versions.

## Run it locally?
Yes: `pip install agent-framework` or `dotnet add package Microsoft.Agents.AI`; use a local model through Ollama, or any supported provider with credentials. DevUI runs locally for testing.

## Pricing
Checked 2026-12-08 · pricing page: none (free open-source library; no vendor price list)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Framework library (install and run in your own process) | none - nothing metered | $0 - MIT | n/a | VERIFIED | https://api.github.com/repos/microsoft/agent-framework/license (2026-12-08) |
| Model tokens (called through this framework) | LLM calls | billed by the model vendor, see [Azure AI Foundry Models](azure-ai-foundry-models.md) | per token | n/a | linked page |
| Optional hosted agents | managed agent runtime | see [Azure AI Foundry Agent Service](azure-ai-foundry-agent-service.md) | see that page | n/a | linked page |
**Modifiers:** none from the framework; batch / cache / long-context / priority modifiers belong to the model provider (billed at L7).
**Free tier and credits:** the whole library is free (MIT); no credits, no expiry.
**Tier gates:** none in the library.
**Limits that act like prices:** none from the library; rate limits are the model provider's.
**Idle / hidden costs:** free library; Azure hosting and model usage are billed by Azure (linked pages).
**Price history (last 12 months):** no price to track (free software); Wayback not checked (API unreachable from this host, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free software; model tokens billed at L7).

## Sources
- https://github.com/microsoft/agent-framework (README, MIT LICENSE "Copyright (c) Microsoft Corporation"), accessed 2026-12-08
- https://learn.microsoft.com/en-us/agent-framework/overview/ (updated 2026-10-28 per page header), accessed 2026-12-08
- https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-semantic-kernel/ , accessed 2026-12-08
- https://pypi.org/rss/project/agent-framework/releases.xml , accessed 2026-12-08
- https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/ (GA post; seen in search results only), accessed 2026-12-08
1. https://api.github.com/repos/microsoft/agent-framework/license (2026-12-08)
