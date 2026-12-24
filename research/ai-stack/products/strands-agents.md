---
title: Strands Agents
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (Apache-2.0)
maturity: GA
vendor: AWS
---
# Strands Agents
An open-source, model-driven agent SDK from AWS (the PyPI author is an Amazon open-source address), available in Python and TypeScript, with a Rust SDK in developer preview. It runs in your process with "no hosted control plane" and covers the agent loop, tools, structured output, MCP, multi-agent patterns, sessions/memory, guardrails and tracing. As of December 2026 the project has also layered a "Strands harness" (a pre-assembled agent via `create_harness()`) on top of the SDK. It is not the hosted runtime ([Amazon Bedrock AgentCore](bedrock-agentcore.md)) and not a model API ([Amazon Bedrock](amazon-bedrock.md)).

Naming/structure change (VERIFIED): the separate `sdk-python` and `sdk-typescript` repositories now point to a single monorepo, `strands-agents/harness-sdk`; the TypeScript repo is marked archived. Maturity: Python 1.x and TS 1.x versions; Rust is "developer preview".

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Calls: [Amazon Bedrock](amazon-bedrock.md), [Anthropic API](anthropic-api.md), [OpenAI API](openai-api.md), [Gemini API](gemini-api.md) and others
- Deploys to: your own compute; AWS deployment target [Bedrock AgentCore](bedrock-agentcore.md) (the AgentCore overview lists Strands among supported frameworks; see that page's sources)
- Speaks: [MCP](mcp.md), [A2A](a2a.md)
- Alternatives (same layer): [OpenAI Agents SDK](openai-agents-sdk.md), [Google ADK](google-adk.md), [Claude Agent SDK](claude-agent-sdk.md), [LangGraph](langgraph.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | Python (`strands-agents`), TypeScript (`@strands-agents/sdk`, Node >=22), Rust (developer preview) | VERIFIED | https://github.com/strands-agents/sdk-python (README) (2026-12-08) |
| Model-agnostic | "First-class support for Amazon Bedrock, Anthropic, OpenAI, and Gemini, plus many more providers and custom ones"; TS exports bedrock, anthropic, openai, google, vercel, routing model modules | VERIFIED | https://github.com/strands-agents/sdk-python , https://registry.npmjs.org/@strands-agents/sdk/latest (2026-12-08) |
| MCP support | "MCP, streaming, multi-agent patterns, and structured output are all built in" | VERIFIED | https://github.com/strands-agents/sdk-python (2026-12-08) |
| A2A support | TS package exports `a2a`, `a2a/express` and an a2a-client tool; Python A2A not confirmed in pages read | VERIFIED (TS); unknown (Python) | https://registry.npmjs.org/@strands-agents/sdk/latest (2026-12-08) |
| State / persistence | Sessions and memory in the README; TS has S3 session storage, file and Bedrock knowledge-base memory stores, context manager/offloader | VERIFIED | same (2026-12-08) |
| Multi-agent pattern | Multi-agent patterns; TS exports `multiagent`, swarm, graph and subagent vended tools | VERIFIED | same (2026-12-08) |
| Tracing / observability | "The agent loop traces every decision by default"; OpenTelemetry (OTLP exporters) in TS peer dependencies; hooks, guardrails, steering handlers | VERIFIED | same (2026-12-08) |
| Latest versions | Python `strands-agents` 1.69.0 (PyPI, 2026-12-03); TS `@strands-agents/sdk` 1.28.0 (npm, publish date unknown) | VERIFIED | https://pypi.org/rss/project/strands-agents/releases.xml , https://registry.npmjs.org/@strands-agents/sdk/latest (2026-12-08) |

## Limits and gotchas
- Repo layout changed: links to `sdk-python`/`sdk-typescript` are legacy; issues and releases are in `harness-sdk` (Python releases tagged `python/...`, TS `typescript/...`, CLI `harness-cli/...`), so tag-based "latest release" queries return unrelated packages.
- Two layers now exist (SDK = loop, tools, providers; harness = assembled agent); pick one deliberately.
- Rust SDK is developer preview; Python releases land roughly weekly (1.67 -> 1.69 over about a week), so pin versions.
- Deployment to Bedrock AgentCore is documented from the AgentCore side (see [Bedrock AgentCore](bedrock-agentcore.md)); Lambda deployment was not checked.

## Run it locally?
Yes: `pip install strands-agents` (or `npm install @strands-agents/sdk`). Defaults assume Amazon Bedrock credentials, but other providers (including local ones via custom or OpenAI-compatible providers) can be configured; the exact local-model providers were not read.

## Pricing
Checked 2026-12-08 · pricing page: none (free open-source library; no vendor price list)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Framework library (install and run in your own process) | none - nothing metered | $0 - Apache-2.0 | n/a | VERIFIED | https://api.github.com/repos/strands-agents/sdk-python/license (2026-12-08) |
| Model tokens (called through this framework) | LLM calls | billed by the model vendor, see [Amazon Bedrock](amazon-bedrock.md) | per token | n/a | linked page |
| Optional managed runtime | hosted agent execution | see [Amazon Bedrock AgentCore](bedrock-agentcore.md) | see that page | n/a | linked page |
**Modifiers:** none from the framework; batch / cache / long-context / priority modifiers belong to the model provider (billed at L7).
**Free tier and credits:** the whole library is free (Apache-2.0); no credits, no expiry.
**Tier gates:** none in the library.
**Limits that act like prices:** none from the library; rate limits are the model provider's.
**Idle / hidden costs:** free SDK; Bedrock model and AgentCore charges are on the linked pages.
**Price history (last 12 months):** no price to track (free software); Wayback not checked (API unreachable from this host, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free software; model tokens billed at L7).

## Sources
- https://github.com/strands-agents/sdk-python (README, redirects readers to the harness-sdk monorepo), accessed 2026-12-08
- https://github.com/strands-agents/sdk-typescript (archived notice), accessed 2026-12-08
- https://registry.npmjs.org/@strands-agents/sdk/latest (license Apache-2.0, exports), accessed 2026-12-08
- https://pypi.org/rss/project/strands-agents/releases.xml , accessed 2026-12-08
- https://strandsagents.com/ (docs, linked; not read)
1. https://api.github.com/repos/strands-agents/sdk-python/license (2026-12-08)
