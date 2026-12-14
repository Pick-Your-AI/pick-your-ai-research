---
title: Semantic Kernel
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (MIT)
maturity: GA
vendor: Microsoft
---
# Semantic Kernel
Microsoft's model-agnostic SDK (C#/.NET, Python, Java) for building AI agents, plugins and multi-agent systems; it pre-dates the agent wave and was the "enterprise" orchestration library in the Microsoft stack. As of December 2026 its own README opens with a notice: "Semantic Kernel is now Microsoft Agent Framework", calling [Microsoft Agent Framework](microsoft-agent-framework.md) (1.0, "production-ready", "commitment to long-term support") the "enterprise-ready successor". New agent work is steered to the successor; Semantic Kernel itself is still being released (Python 1.48.0 on 2026-12-08), so it is not archived. It is a library, not a hosted service.

Maturity: frontmatter says GA because the packages are stable 1.x and still shipping; the README labels it superseded. There is no formal "maintenance mode" or end-of-support date in the pages read (unknown).

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Calls: OpenAI, Azure OpenAI, Hugging Face, NVIDIA and local runtimes (Ollama, LMStudio, ONNX)
- Speaks: [MCP](mcp.md) (as a plugin source)
- Successor / alternatives (same layer): [Microsoft Agent Framework](microsoft-agent-framework.md), [AutoGen](autogen.md), [LangChain](langchain.md), [LlamaIndex](llamaindex.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | Python (3.11-3.14), .NET (10.0+), Java (JDK 17+) | VERIFIED | https://github.com/microsoft/semantic-kernel (README) (2026-12-08) |
| Model-agnostic | Built-in connectors for OpenAI, Azure OpenAI, Hugging Face, NVIDIA and more; local via Ollama, LMStudio, ONNX | VERIFIED | same (2026-12-08) |
| MCP support | Plugins can come from native code, prompt templates, OpenAPI specs "or Model Context Protocol (MCP)" | VERIFIED | same (2026-12-08) |
| A2A support | README only mentions A2A and MCP for the successor, not for Semantic Kernel itself; unknown | UNVERIFIED | same (2026-12-08) |
| State / persistence | Agent memory, vector-store connectors (Azure AI Search, Elasticsearch, Chroma...), Process Framework for structured business workflows | VERIFIED | same (2026-12-08) |
| Multi-agent pattern | "Orchestrate complex workflows with collaborating specialist agents" | VERIFIED | same (2026-12-08) |
| Tracing / observability | "Built for observability"; mechanism (OpenTelemetry) not stated in README | VERIFIED (claim only) | same (2026-12-08) |
| Status vs successor | README banner and Learn migration guide "Semantic Kernel to Microsoft Agent Framework" (page updated 2026-11-17) | VERIFIED | https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-semantic-kernel/ (2026-12-08) |
| Latest version | Python `semantic-kernel` 1.48.0, 2026-12-08 (previous 1.47.0 on 2026-11-05); NuGet/Java versions unknown | VERIFIED | https://pypi.org/rss/project/semantic-kernel/releases.xml (2026-12-08) |

## Limits and gotchas
- Starting a new agent project here is discouraged by the project's own README; use the successor unless you maintain existing code.
- Migration is a code change: the successor drops the `Kernel`-centric agent construction for `Microsoft.Agents.AI` types built on `Microsoft.Extensions.AI`.
- Search results disagree on whether Semantic Kernel is in "maintenance mode"; Microsoft's README does not say so, only that Agent Framework is the successor. Re-check the devblog post "Semantic Kernel and Microsoft Agent Framework" for the official support statement (not read).

## Run it locally?
Yes: `pip install semantic-kernel` or add `Microsoft.SemanticKernel` via NuGet; works with local models via Ollama/LMStudio/ONNX connectors.

## Pricing
Checked 2026-12-08 · pricing page: none (free open-source library; no vendor price list)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Framework library (install and run in your own process) | none - nothing metered | $0 - MIT | n/a | VERIFIED | https://api.github.com/repos/microsoft/semantic-kernel/license (2026-12-08) |
| Model tokens (called through this framework) | LLM calls | billed by the model vendor, see [Azure AI Foundry Models](azure-ai-foundry-models.md) | per token | n/a | linked page |
**Modifiers:** none from the framework; batch / cache / long-context / priority modifiers belong to the model provider (billed at L7).
**Free tier and credits:** the whole library is free (MIT); no credits, no expiry.
**Tier gates:** none in the library.
**Limits that act like prices:** none from the library; rate limits are the model provider's.
**Idle / hidden costs:** free library; model and Azure hosting costs are billed elsewhere.
**Price history (last 12 months):** no price to track (free software); Wayback not checked (API unreachable from this host, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free software; model tokens billed at L7).

## Sources
- https://github.com/microsoft/semantic-kernel (README, MIT LICENSE), accessed 2026-12-08
- https://pypi.org/rss/project/semantic-kernel/releases.xml , accessed 2026-12-08
- https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-semantic-kernel/ , accessed 2026-12-08
- https://devblogs.microsoft.com/agent-framework/semantic-kernel-and-microsoft-agent-framework/ (linked from README; not read)
1. https://api.github.com/repos/microsoft/semantic-kernel/license (2026-12-08)
