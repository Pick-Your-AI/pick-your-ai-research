---
title: DSPy
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (MIT)
maturity: GA
vendor: stanfordnlp
---
# DSPy
DSPy is a Python framework from the Stanford NLP group for "programming — rather than prompting — language models". Instead of hand-writing prompts you declare what a step does (a signature such as question to answer), compose steps as modules (predict, chain-of-thought, ReAct and so on), and let optimizers tune the prompts, few-shot demonstrations or weights against a metric. It is used for classifiers, RAG pipelines and agent loops where results must be measured and re-optimized when the model changes. It is a library, not a hosted service, and not a runtime with state, queues or multi-agent graphs.

## Where it sits
- Layer: [L3 Orchestration framework](../layers/l3-orchestration-framework.md) (prompt-programming and optimization flavour)
- Runs on: model APIs ([L7](../layers/l7-model-api-gateway.md)), including OpenAI-compatible endpoints and local servers
- Deploys to: any Python process
- Speaks: [MCP](mcp.md) (optional extra, see below), provider tool calling
- Alternatives (same layer): [LangChain](langchain.md), [Pydantic AI](pydantic-ai.md), [LlamaIndex](llamaindex.md), [Haystack](haystack.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | Python (>=3.10, <3.16) | VERIFIED | https://pypi.org/pypi/dspy/json , accessed 2026-12-08 |
| Latest stable version | 3.5.0, released 2026-11-10 (earlier: 3.4.1 on 2026-10-12, 3.4.0 on 2026-09-25) | VERIFIED | https://api.github.com/repos/stanfordnlp/dspy/releases ; https://pypi.org/pypi/dspy/json , accessed 2026-12-08 |
| License | MIT | VERIFIED | https://github.com/stanfordnlp/dspy (repo license metadata; PyPI license text), accessed 2026-12-08 |
| Core idea | Signatures, modules and optimizers: "algorithms for optimizing their prompts and weights" for classifiers, RAG pipelines and agent loops | VERIFIED | https://github.com/stanfordnlp/dspy (README), accessed 2026-12-08 |
| Model-agnostic | The README states the current LM layer uses bundled native "lm15" engines with no LiteLLM runtime dependency or fallback, and points to an LM migration guide for breaking changes. The 3.5.0 PyPI metadata lists `litellm` only as an optional extra. The README is main-branch text, so it may describe unreleased code | VERIFIED (README, PyPI metadata) | https://github.com/stanfordnlp/dspy (README) ; https://pypi.org/pypi/dspy/json , accessed 2026-12-08 |
| MCP support | PyPI 3.5.0 declares an optional `mcp` extra (`mcp` package). Tutorial page not read (fetch returned nothing usable) | VERIFIED (extra) / UNVERIFIED (tutorial) | https://pypi.org/pypi/dspy/json , accessed 2026-12-08 |
| ReAct / agents | The research plan lists a ReAct module; I did not confirm its API on a docs page this session | UNVERIFIED | https://dspy.ai/ , accessed 2026-12-08 |
| A2A support | unknown | UNVERIFIED | https://github.com/stanfordnlp/dspy (README), accessed 2026-12-08 |
| State / persistence | No server-side state or checkpointing described; optimized programs can be saved and loaded (not checked here) | UNVERIFIED | https://github.com/stanfordnlp/dspy (README), accessed 2026-12-08 |
| Multi-agent / tracing | No multi-agent runtime in the README; tracing not checked | UNVERIFIED | https://github.com/stanfordnlp/dspy (README), accessed 2026-12-08 |

## Limits and gotchas
- Different philosophy from the other L3 libraries: it optimizes prompts against a metric; it does not give you a graph engine, checkpointer or human-in-the-loop primitives. Pair it with a runtime if you need those.
- The LM backend moved off LiteLLM in recent code. If you rely on LiteLLM-style provider strings, custom LMs or text completions, read the migration guide before upgrading.
- Optimization needs a dataset and metric and many model calls, so it costs tokens.
- Several capability rows above are UNVERIFIED because the dspy.ai pages did not yield readable text through my fetch.

## Run it locally?
Yes. `pip install dspy`, configure an LM (a hosted API or a local model server such as [Ollama](ollama.md) or [vLLM](vllm.md) via an OpenAI-compatible URL; exact configuration syntax should be taken from the migration guide), then run modules and optimizers in your own process.

## Pricing
Checked 2026-12-08 · pricing page: none (free open-source library; no vendor price list)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Framework library (install and run in your own process) | none - nothing metered | $0 - MIT | n/a | VERIFIED | https://api.github.com/repos/stanfordnlp/dspy/license (2026-12-08) |
| Model tokens (called through this framework) | LLM calls | billed by the model vendor, see [OpenAI API](openai-api.md) | per token | n/a | linked page |
**Modifiers:** none from the framework; batch / cache / long-context / priority modifiers belong to the model provider (billed at L7).
**Free tier and credits:** the whole library is free (MIT); no credits, no expiry.
**Tier gates:** none in the library.
**Limits that act like prices:** none from the library; rate limits are the model provider's.
**Idle / hidden costs:** optimizers (prompt / few-shot compilation) run many LLM calls over a training set before inference, which makes token spend at L7 the main hidden cost (inference from how optimizers work; call counts were not measured).
**Price history (last 12 months):** no price to track (free software); Wayback not checked (API unreachable from this host, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free software; model tokens billed at L7).

## Sources
- https://github.com/stanfordnlp/dspy (README, license), accessed 2026-12-08
- https://pypi.org/project/dspy/ (JSON API, requires_dist), accessed 2026-12-08
- https://api.github.com/repos/stanfordnlp/dspy/releases , accessed 2026-12-08
- https://dspy.ai/ (not read in detail), accessed 2026-12-08
1. https://api.github.com/repos/stanfordnlp/dspy/license (2026-12-08)
