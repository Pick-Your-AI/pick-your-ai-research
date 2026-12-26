---
title: Google Agent Development Kit (ADK)
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (Apache-2.0)
maturity: GA
vendor: Google
---
# Google Agent Development Kit (ADK)
Google's open-source, code-first framework for building, evaluating and deploying agents. It started as a Python library and now has sibling repositories for Java, Kotlin, Go and TypeScript. Optimized for Gemini but described as model-agnostic and deployment-agnostic. It is a library you import, not the hosted runtime ([Gemini Enterprise Agent Runtime](gemini-enterprise-agent-runtime.md), which runs ADK agents) and not the model API ([Gemini API](gemini-api.md)).

Maturity: version numbers are past 1.0/2.0 in every language (see table) and the README is titled "ADK 2.0"; the repo does not carry a GA/beta label I could read, so GA is inferred from the version numbers.

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Runs on: your process, Docker, or Cloud Run
- Deploys to: [Gemini Enterprise Agent Runtime](gemini-enterprise-agent-runtime.md) (README: "Agent Runtime on Gemini Enterprise Agent Platform (formerly Vertex AI Agent Engine)"), Cloud Run
- Speaks: [MCP](mcp.md), [A2A](a2a.md)
- Alternatives (same layer): [OpenAI Agents SDK](openai-agents-sdk.md), [Claude Agent SDK](claude-agent-sdk.md), [Strands Agents](strands-agents.md), [LangGraph](langgraph.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | Python (`google-adk`, Python 3.11+), Java, Kotlin, Go, TypeScript, each in its own repo linked from the Python README | VERIFIED | https://github.com/google/adk-python (2026-12-08) |
| Model-agnostic | "Optimized for Gemini, ADK is model-agnostic"; which non-Google providers are supported was not read (unknown). Gemini and Vertex AI are first-class ([Vertex AI](vertex-ai.md)) | VERIFIED (claim); unknown (list) | https://github.com/google/adk-python (2026-12-08) |
| MCP support | MCP tools listed among the tool ecosystem; TS package exports `tools/mcp` | VERIFIED | https://github.com/google/adk-python , https://registry.npmjs.org/@google/adk/latest (2026-12-08) |
| A2A support | TS package exports an `a2a` module and depends on `@a2a-js/sdk`; Python A2A status not read in the README | VERIFIED (TS); unknown (Python) | https://registry.npmjs.org/@google/adk/latest (2026-12-08) |
| State / persistence | State management in the Workflow runtime; session services incl. database sessions (TS exports `sessions/database`), GCS artifact service; human-in-the-loop and tool confirmation | VERIFIED | https://github.com/google/adk-python , https://registry.npmjs.org/@google/adk/latest (2026-12-08) |
| Multi-agent pattern | Graph-based `Workflow` runtime (routing, fan-out/fan-in, loops, retry, nested workflows), Task API for agent-to-agent delegation, hierarchical multi-agent composition | VERIFIED | https://github.com/google/adk-python (2026-12-08) |
| Tracing / observability | TS package depends on OpenTelemetry (OTLP exporters, GCP exporter); built-in dev UI (`adk web`) and `adk eval` | VERIFIED | https://registry.npmjs.org/@google/adk/latest , https://github.com/google/adk-python (2026-12-08) |
| Latest versions | Python v2.16.0 (2026-12-03); Java v1.16.0; Go v2.9.0 (2026-12-01); TS npm `@google/adk` 2.5.0 (Apache-2.0). Python cadence "roughly bi-weekly" | VERIFIED | https://github.com/google/adk-python/releases/tag/v2.16.0 , https://github.com/google/adk-java/releases , https://github.com/google/adk-go/releases , https://registry.npmjs.org/@google/adk/latest (2026-12-08) |

## Limits and gotchas
- The five language ports are separate repos with different version numbers and feature parity is not guaranteed; the Python README documents the most features.
- Docs moved: the old google.github.io/adk-docs URL now canonicalizes to https://adk.dev/.
- Google product naming churns (Vertex AI Agent Engine became part of "Gemini Enterprise Agent Platform"); check current names before deploying.
- Python 3.11+ required (README); the project recommends constraints files for transitive dependency protection.
- Fast release cadence means frequent breaking-risk upgrades; pin versions.

## Run it locally?
Yes: `pip install google-adk`, then `adk run <agent-dir>` (CLI) or `adk web <agents-dir>` (dev UI). Needs a model: Gemini via API key or Vertex AI credentials; local models depend on provider adapters (unknown).

## Pricing
Checked 2026-12-08 · pricing page: none (free open-source library; no vendor price list)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Framework library (install and run in your own process) | none - nothing metered | $0 - Apache-2.0 | n/a | VERIFIED | https://api.github.com/repos/google/adk-python/license (2026-12-08) |
| Model tokens (called through this framework) | LLM calls | billed by the model vendor, see [Gemini API](gemini-api.md) | per token | n/a | linked page |
| Optional managed runtime | hosted agent hosting | see [Gemini Enterprise Agent Runtime](gemini-enterprise-agent-runtime.md) and [Vertex AI](vertex-ai.md) | see those pages | n/a | linked pages |
**Modifiers:** none from the framework; batch / cache / long-context / priority modifiers belong to the model provider (billed at L7).
**Free tier and credits:** the whole library is free (Apache-2.0); no credits, no expiry.
**Tier gates:** none in the library.
**Limits that act like prices:** none from the library; rate limits are the model provider's.
**Idle / hidden costs:** ADK is free; running on Google's managed agent runtime is billed by Google Cloud (linked pages), not re-documented here.
**Price history (last 12 months):** no price to track (free software); Wayback not checked (API unreachable from this host, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free software; model tokens billed at L7).

## Sources
- https://github.com/google/adk-python (README: Apache-2.0, languages, deploy, features), accessed 2026-12-08
- https://github.com/google/adk-python/releases/tag/v2.16.0 , accessed 2026-12-08
- https://registry.npmjs.org/@google/adk/latest (TS: license, a2a/mcp exports), accessed 2026-12-08
- https://github.com/google/adk-go/releases , https://github.com/google/adk-java/releases , accessed 2026-12-08
- https://adk.dev/ (docs home; page fetched but body not read)
1. https://api.github.com/repos/google/adk-python/license (2026-12-08)
