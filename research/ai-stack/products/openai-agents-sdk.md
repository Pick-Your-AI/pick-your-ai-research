---
title: OpenAI Agents SDK
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (MIT)
maturity: GA
vendor: OpenAI
---
# OpenAI Agents SDK
A lightweight open-source library (Python and JavaScript/TypeScript) for building multi-agent workflows: you define agents (model + instructions + tools + guardrails + handoffs) and a runner executes the loop. It is used by developers who want a small, code-first agent loop, usually on OpenAI models but not limited to them. It is not the hosted visual builder (see [OpenAI AgentKit](openai-agentkit.md)), not the model API itself ([Responses API](openai-responses-api.md)), and not the deprecated server-side [Assistants API](openai-assistants-api.md).

Maturity note: the packages are versioned 0.x (Python 0.26.2, JS 0.23.1) although the project is actively used in production; there is no "1.0" tag, so GA here means "released and supported, pre-1.0 semver" (inference from version numbers; no vendor statement read).

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Runs on: your own process (Python 3.10+; Node.js 22+, Deno, Bun for JS)
- Calls: [OpenAI Responses API](openai-responses-api.md) (recommended) and Chat Completions via [OpenAI API](openai-api.md); other providers via adapters ([LiteLLM](litellm.md) etc.)
- Speaks: [MCP](mcp.md) (tools)
- Alternatives (same layer): [Claude Agent SDK](claude-agent-sdk.md), [Google ADK](google-adk.md), [Strands Agents](strands-agents.md), [LangGraph](langgraph.md), [Pydantic AI](pydantic-ai.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | Python (3.10+) and JavaScript/TypeScript (separate repo, Node 22+/Deno/Bun) | VERIFIED | https://github.com/openai/openai-agents-python , https://github.com/openai/openai-agents-js (2026-12-08) |
| Model-agnostic | "Provider-agnostic": OpenAI Responses and Chat Completions, "100+ other LLMs"; JS README says "OpenAI APIs and more". Responses model is the recommended default | VERIFIED | https://github.com/openai/openai-agents-python/blob/main/README.md , https://github.com/openai/openai-agents-python/blob/main/docs/models/index.md (2026-12-08) |
| MCP support | MCP listed as a tool type next to function tools and hosted tools | VERIFIED | https://github.com/openai/openai-agents-python/blob/main/README.md (2026-12-08) |
| A2A support | Not mentioned in the READMEs read; unknown | UNVERIFIED | https://github.com/openai/openai-agents-python (2026-12-08) |
| State / persistence | Sessions (automatic conversation history across runs; optional Redis extra); human-in-the-loop run state can be saved and resumed (release notes mention checkpoint schema 1.26) | VERIFIED | https://github.com/openai/openai-agents-python/releases/tag/v0.26.2 (2026-12-08) |
| Multi-agent pattern | Handoffs and agents-as-tools; input guardrails can optionally run on the receiving agent after a handoff (`run_handoff_input_guardrails`) | VERIFIED | same release page (2026-12-08) |
| Guardrails / sandbox | Input/output guardrails; "sandbox agents" paired with a container workspace; realtime and voice agents | VERIFIED | https://github.com/openai/openai-agents-python (2026-12-08) |
| Tracing | Built-in tracing of agent runs "to view, debug and optimize"; viewer shown is the OpenAI Tracing UI. OpenTelemetry export: unknown | VERIFIED (built-in); unknown (OTel) | https://github.com/openai/openai-agents-python (2026-12-08) |
| Latest versions | Python 0.26.2, GitHub release 2026-12-01; JS `@openai/agents` 0.23.1 (npm latest; the monorepo release was cut 2026-12-01) | VERIFIED | https://github.com/openai/openai-agents-python/releases/tag/v0.26.2 , https://registry.npmjs.org/@openai/agents/latest , https://github.com/openai/openai-agents-js/releases (2026-12-08) |

## Limits and gotchas
- Pre-1.0 versions: release notes describe checkpoint schema bumps and rollback caveats (an older 0.26.1 reader rejects 1.26 checkpoints), so pin versions and upgrade readers before writers.
- Default tracing targets OpenAI's backend; check data-handling before using it with other providers (UNVERIFIED from the pages read here).
- Non-OpenAI models run through adapter classes; feature parity (hosted tools, Responses-only features) is not guaranteed; Chat Completions providers differ in behavior.
- The Python and JS SDKs are separate codebases with different version numbers and feature timing.

## Run it locally?
Yes. `pip install openai-agents` (or `uv add openai-agents`) and set `OPENAI_API_KEY`; for JS `npm install @openai/agents`. Fully local operation needs a self-hosted model behind a Chat Completions-compatible endpoint (see [OpenAI-compatible API](openai-compatible-api.md)).

## Pricing
Checked 2026-12-08 · pricing page: https://platform.openai.com/docs/pricing
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Framework library (install and run in your own process) | none - nothing metered | $0 - MIT | n/a | VERIFIED | https://api.github.com/repos/openai/openai-agents-python/license (2026-12-08) |
| Model tokens (called through this framework) | LLM calls | billed by the model vendor, see [OpenAI API](openai-api.md) | per token | n/a | linked page |
| Web search tool | search function | "$10.00 / 1k calls" + "Search content tokens billed at model rates" (web search preview for other models: "$25.00 / 1k calls", content tokens free) | per call | VERIFIED | https://platform.openai.com/docs/pricing (2026-12-08) |
| Hosted Shell and Code Interpreter container | sandbox session | "1 GB $0.03, 4 GB $0.12, 16 GB $0.48, 64 GB $1.92" | "per 20-minute session per container" | VERIFIED | https://platform.openai.com/docs/pricing (2026-12-08) |
| File search: tool call | retrieval function | "$2.50 / 1k calls" | per call | VERIFIED | https://platform.openai.com/docs/pricing (2026-12-08) |
| File search: storage | stored vector data | "$0.10 / GB per day" | per GB-day; "1 GB free" | VERIFIED | https://platform.openai.com/docs/pricing (2026-12-08) |
**Modifiers:** token modifiers (batch, cache, priority) are on [OpenAI API](openai-api.md); no modifier is shown for the tool fees.
**Free tier and credits:** 1 GB of file-search storage free; nothing else free in the tool table.
**Tier gates:** none in the library.
**Limits that act like prices:** API rate limits by usage tier apply (see [OpenAI API](openai-api.md)).
**Idle / hidden costs:** tool fees are charged on top of tokens; web search content is also billed as tokens at model rates; file-search storage accrues daily whether or not it is queried. Tool definitions are input tokens as with any function-calling API.
**Price history (last 12 months):** no price to track (free software); MIT licence, nothing to archive-check (the model calls it makes are priced on [OpenAI API](openai-api.md); VERIFIED-ARCHIVE there: GPT-5.1 $1.25/$10.00 per 1M on 2025-12-11, GPT-5.4 $2.50/$15.00 on 2026-03-08, http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/ , http://web.archive.org/web/20260308192816/https://openai.com/api/pricing/ )

**Scenarios (tool fees only; tokens at L7):** S1 if the 20 tool calls were web searches = 20 x $10.00/1,000 = $0.20; if file searches = 20 x $2.50/1,000 = $0.05; a 10-minute code-interpreter session at 1 GB = one 20-minute session = $0.03 (assumes one container per session). S2: 2,000 file searches x $2.50/1,000 = $5.00, plus storage $0.10/GB-day beyond 1 GB free (a 1 GB index is free). S3: 120,000 web searches x $10.00/1,000 = $1,200; or 120,000 file searches x $2.50/1,000 = $300; 6,000 container sessions x $0.03 = $180. S4 tool fees = S3. All CALCULATED.

## Sources
- https://github.com/openai/openai-agents-python (README, LICENSE: MIT, "Copyright (c) 2025 OpenAI"), accessed 2026-12-08
- https://github.com/openai/openai-agents-python/releases/tag/v0.26.2 , accessed 2026-12-08
- http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/ (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260308192816/https://openai.com/api/pricing/ (Wayback, accessed 2026-12-08)
- https://github.com/openai/openai-agents-js (README) and https://registry.npmjs.org/@openai/agents/latest (license MIT), accessed 2026-12-08
- https://openai.github.io/openai-agents-python/ (docs; linked from the README, not fetched separately)
1. https://platform.openai.com/docs/pricing (2026-12-08) - Tools table: web search, containers, file search
2. https://api.github.com/repos/openai/openai-agents-python/license (2026-12-08)
