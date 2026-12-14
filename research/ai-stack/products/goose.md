---
title: goose
layer: L1
also_layers: []
role: app
operated_by: local
license: open-source (Apache-2.0, Copyright 2024 Block, Inc.)
maturity: unknown (release not determined; 57.4k stars at fetch)
vendor: agentic-ai-foundation
---
# goose
goose is an open-source, extensible AI agent with a native desktop app (macOS, Linux, Windows) and a CLI. The README calls it "a general-purpose agent for coding, research, writing, automation, and data analysis," and says "goose is part of the Agentic AI Foundation (AAIF) at the Linux Foundation." It was created at Block (LICENSE copyright "Block, Inc."); github.com/block/goose served the repo now shown as aaif-goose/goose. It is an app you run, not a model or hosted service.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: your machine; model via a provider you configure.
- Speaks: [MCP](mcp.md); Agent Client Protocol via `goose acp`; reads [AGENTS.md](agents-md.md) (listed on agents.md).
- Alternatives (same layer): [Hermes Agent](hermes-agent.md), [OpenClaw](openclaw.md), [opencode](opencode.md), [Aider](aider.md).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Description | "open source, extensible AI agent"; general-purpose | VERIFIED | https://github.com/block/goose (2026-12-08) |
| Steward | AAIF at the Linux Foundation (README); Block copyright in LICENSE | VERIFIED | same; LICENSE |
| License | Apache License 2.0 | VERIFIED | https://github.com/block/goose/blob/main/LICENSE (2026-12-08) |
| Providers | "over 85 providers, including Anthropic, OpenAI, Gemini, OpenRouter, and Amazon Bedrock"; local models in-process | VERIFIED | README |
| Tools | "Connect tools and data through the Model Context Protocol (MCP)" | VERIFIED | README |
| Surfaces | desktop app and CLI; `goose acp` embeds it as a backend | VERIFIED | README |
| Install (CLI) | `curl -fsSL https://github.com/aaif-goose/goose/releases/download/stable/download_cli.sh \| bash` | VERIFIED | README |
| Recipes | README part read does not describe them; repo has a `workflow_recipes/` directory | UNVERIFIED | README |
| Agents.md support | listed among supporting agents | MARKETING (site self-listing) | https://agents.md |

## Limits and gotchas
- Repo moved: block/goose now shows aaif-goose/goose; update links and install URLs accordingly.
- Latest release/version not determined (Releases section was empty in the fetch).
- "Recipes" and the extension model need confirmation from the docs; not read.
- The README also describes oi-kit, an alpha Rust agent-building kit that goose is built on.
- Tool access means shell/file actions on your machine; use permission modes (details not read).

## Run it locally?
Yes: install the desktop app or CLI and point it at a hosted provider or a local model (e.g. [Ollama](ollama.md); local-provider list not verified).

## Pricing
Checked 2026-12-08 · pricing page: none found (no paid edition; https://github.com/block/goose)

Software: open source, Apache-2.0 (GitHub licence API reports `Apache-2.0` for block/goose, 2026-12-08). No hosted or paid edition found. Real cost = the model API you configure ([Anthropic API](anthropic-api.md), [OpenAI API](openai-api.md), [Gemini API](gemini-api.md)) or a local model ([Ollama](ollama.md)).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Software licence | the goose agent | $0 (Apache-2.0) | n/a | VERIFIED | https://api.github.com/repos/block/goose/license 2026-12-08 |
| Model tokens (provider's meter) | every LLM turn of the agent loop | provider's rates | provider's | n/a | see L7 pages |

**Modifiers:** none from goose; provider caching/batch applies.
**Free tier and credits:** software free; no credits.
**Tier gates:** none (no tiers).
**Limits that act like prices:** none from goose; provider rate limits.
**Idle / hidden costs:** none for software. Each MCP extension's tool definitions add input tokens to every request (cost on provider's bill; size not measured here).
**Price history (last 12 months):** no change found (no pricing page; not diffed).

**Scenarios (CALCULATED):** S1-S3: software free; cost = model API tokens (see L7). S4: $0 software + API tokens; no team edition.

## Sources
- https://api.github.com/repos/block/goose/license (2026-12-08)
- https://github.com/block/goose (README, 2026-12-08) — primary
- https://github.com/block/goose/blob/main/LICENSE (2026-12-08) — primary
- https://agents.md (2026-12-08)
