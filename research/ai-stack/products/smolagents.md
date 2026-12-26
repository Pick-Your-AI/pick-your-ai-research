---
title: smolagents
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (Apache-2.0)
maturity: GA
vendor: Hugging Face
---
# smolagents
smolagents is Hugging Face's small open-source Python library for building agents. Its distinguishing idea is the `CodeAgent`, which writes its actions as Python code that is then executed, instead of emitting JSON tool calls; a `ToolCallingAgent` for the conventional style is also provided. The README says the core agent logic fits in about 1,000 lines. It is a library you import (and a `smolagent` CLI), not a hosted service.

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Runs on: Python; code actions execute in a local interpreter or a sandbox ([E2B](e2b.md), Blaxel, Modal, Docker); models via Hugging Face Inference Providers, local `transformers`, [Ollama](ollama.md), or [LiteLLM](litellm.md)
- Deploys to: self-hosted; agents and tools can be shared through the Hugging Face Hub
- Speaks: [MCP](mcp.md) (client, as a tool source)
- Alternatives (same layer): [Pydantic AI](pydantic-ai.md), [OpenAI Agents SDK](openai-agents-sdk.md), [Agno](agno.md), [LangGraph](langgraph.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | Python | VERIFIED | https://github.com/huggingface/smolagents (2026-12-08) |
| Agent types | `CodeAgent` writes actions as code; `ToolCallingAgent` for JSON-style tool calls; CLI lets you pick between them | VERIFIED | https://github.com/huggingface/smolagents (README, 2026-12-08) |
| Sandboxed execution | README: "to make it secure, we support executing in sandboxed environments via Blaxel, E2B, Modal, or Docker" | VERIFIED | https://github.com/huggingface/smolagents (README, 2026-12-08) |
| Model-agnostic | Local `transformers` or `ollama` models, Hub inference providers, and OpenAI, Anthropic and others through the LiteLLM integration (`LiteLLMModel`) | VERIFIED | https://github.com/huggingface/smolagents (README, 2026-12-08) |
| MCP support | Client: tools from any MCP server via `ToolCollection.from_mcp`; also tools from LangChain and Hub Spaces. Serving as MCP server: not checked | VERIFIED (client) | https://github.com/huggingface/smolagents (README, 2026-12-08) |
| A2A support | Not mentioned in the README; unknown | UNVERIFIED | https://github.com/huggingface/smolagents (2026-12-08) |
| State / persistence | Not documented in what I read; no built-in durable store confirmed | UNVERIFIED | https://github.com/huggingface/smolagents (2026-12-08) |
| Multi-agent pattern | Not confirmed from the README read; check docs "multi-agent" page before relying | UNVERIFIED | https://huggingface.co/docs/smolagents (2026-12-08) |
| Tracing / observability | A docs tutorial "Inspect your agent runs using OpenTelemetry" exists (page mentions OpenTelemetry/Phoenix/Langfuse-style backends) | VERIFIED | https://huggingface.co/docs/smolagents/en/tutorials/inspect_runs (2026-12-08) |
| Latest stable version | v1.26.0, published 2026-05-29 (PyPI `smolagents` also shows 1.26.0); no newer release in the six months to 2026-12-08 | VERIFIED | https://github.com/huggingface/smolagents/releases/tag/v1.26.0 ; https://pypi.org/project/smolagents/ (2026-12-08) |

## Limits and gotchas
- Code-as-action means the model's output is executed. The default local interpreter is not a security boundary; use one of the sandbox options for untrusted input.
- Release cadence slowed: the newest release is more than six months old as of 2026-12-08. Check the commit history before committing to it for long-lived work.
- Small by design: durable state, scheduling and multi-agent graphs are not its focus; pair with a workflow engine if needed.
- Frontmatter and tables rest on the README and release metadata; docs pages were only spot-checked.

## Run it locally?
Yes. `pip install smolagents`, pick a model class (`InferenceClientModel`, `TransformersModel`, `LiteLLMModel` pointing at Ollama, etc.), and run `CodeAgent(tools=[...], model=model).run("...")`. A Docker image of the CLI is published at cr.hf.co/smolagents/smolagents.

## Pricing
Checked 2026-12-08 · pricing page: none (free open-source library; no vendor price list)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Framework library (install and run in your own process) | none - nothing metered | $0 - Apache-2.0 | n/a | VERIFIED | https://api.github.com/repos/huggingface/smolagents/license (2026-12-08) |
| Model tokens (called through this framework) | LLM calls | billed by the model vendor, see [Hugging Face Inference Providers](hf-inference-providers.md) | per token | n/a | linked page |
**Modifiers:** none from the framework; batch / cache / long-context / priority modifiers belong to the model provider (billed at L7).
**Free tier and credits:** the whole library is free (Apache-2.0); no credits, no expiry.
**Tier gates:** none in the library.
**Limits that act like prices:** none from the library; rate limits are the model provider's.
**Idle / hidden costs:** code agents execute model-written Python; a remote sandbox (e.g. [E2B](e2b.md), [Modal](modal.md)) is your own cost if you use one.
**Price history (last 12 months):** no price to track (free software); Wayback not checked (API unreachable from this host, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free software; model tokens billed at L7).

## Sources
- https://github.com/huggingface/smolagents (README), accessed 2026-12-08, primary
- https://raw.githubusercontent.com/huggingface/smolagents/main/LICENSE (Apache License 2.0), accessed 2026-12-08
- https://github.com/huggingface/smolagents/releases/tag/v1.26.0 , accessed 2026-12-08
- https://pypi.org/pypi/smolagents/json , accessed 2026-12-08
- https://huggingface.co/docs/smolagents/en/tutorials/inspect_runs , accessed 2026-12-08
1. https://api.github.com/repos/huggingface/smolagents/license (2026-12-08)
