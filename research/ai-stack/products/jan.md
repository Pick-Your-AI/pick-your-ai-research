---
title: Jan
layer: L1
also_layers: [L8]
role: app
operated_by: local
license: open-source (Apache-2.0)
maturity: GA (v0.8.8 latest release, 2026-10-28; source https://github.com/janhq/jan/releases, accessed 2026-12-08)
vendor: menlo-research
---
# Jan

Jan is an open-source desktop chat app for running LLMs offline, built with Tauri and developed under the `janhq` GitHub org; the LICENSE credits Menlo Research. It embeds a **bundled llama.cpp engine** (and MLX is mentioned for the local server), so it also occupies L8, and it can instead use remote providers. It is not a web service and has no multi-user server mode.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md) (also [L8 Inference server](../layers/l8-inference-server.md) via the embedded engine and local API)
- Runs on: [llama.cpp](llama-cpp.md); local models ([GGUF](gguf.md)); remote providers
- Deploys to: Windows, macOS (13.6+), Linux (.deb, AppImage, Flathub)
- Speaks: [OpenAI-compatible API](openai-compatible-api.md) (server and client), Anthropic-compatible custom endpoints, [MCP](mcp.md)
- Alternatives (same layer): [LM Studio](lm-studio.md), [Open WebUI](open-webui.md), [AnythingLLM](anythingllm.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What it is | "an open source alternative to ChatGPT that runs 100% offline on your computer" | VERIFIED | https://github.com/janhq/jan (2026-12-08) |
| Embedded engine | Bundled llama.cpp, updated with the app; custom endpoint needed for a different llama.cpp version; tunables (context, GPU layers, flash attention, KV cache types) | VERIFIED | https://docs.jan.ai/desktop/local-engine/llama-cpp (2026-12-08) |
| Local API server | OpenAI-compatible at `http://127.0.0.1:1337/v1`; API key optional (Bearer); host 127.0.0.1 or 0.0.0.0; CORS on by default | VERIFIED | https://docs.jan.ai/desktop/api-server (2026-12-08) |
| Remote providers | Anthropic, Gemini, Groq, Mistral, OpenAI, Azure OpenAI, OpenRouter, Hugging Face, custom (OpenAI- or Anthropic-compatible format) | VERIFIED | https://docs.jan.ai/desktop/remote-models/custom-endpoint (2026-12-08) |
| MCP | Add servers by command/args/env; per-tool permission prompts unless "Allow All" is switched on; model must support tools; transports not described | VERIFIED | https://docs.jan.ai/desktop/mcp (2026-12-08) |
| Assistants | "Custom Assistants" listed; MCP provides the agentic capability | VERIFIED | https://github.com/janhq/jan (2026-12-08) |
| License | Apache-2.0, "Copyright 2025 Menlo Research"; attribution requested | VERIFIED | https://raw.githubusercontent.com/janhq/jan/main/LICENSE (2026-12-08) |
| Release | v0.8.8, tagged Latest, 28 Oct (year inferred from asset timestamps 2026-10-28) | VERIFIED | https://github.com/janhq/jan/releases (2026-12-08) |

## Limits and gotchas
- jan.ai/docs now redirects to docs.jan.ai, and the docs banner still says 0.8.6, so docs lag releases.
- Desktop-only; no shared multi-user deployment.
- "Execute Tools on Server" and "Allow All MCP Tool Permissions" are off by default; enabling them pre-approves tool calls.
- Jan's own models (such as Jan-v1) were not read here: unknown.
- MCP transport types are not documented on the page read.

## Run it locally?
Yes: install the app, download a model, and optionally start the local server for other tools. No account is required for local use (vendor claim, README).

## Pricing
Checked 2026-12-08 · pricing page: none found (https://jan.ai/pricing returned HTTP 404; https://jan.ai says "Free & Open source")

Software: free and open source. LICENSE file of janhq/jan: "Jan / Copyright 2025 Menlo Research ... Licensed under the Apache License, Version 2.0" (https://raw.githubusercontent.com/janhq/jan/dev/LICENSE, 2026-12-08; GitHub's licence API says NOASSERTION, so the file text is the source). No paid or hosted edition found on the home page. Real cost = model API for remote providers ([OpenAI API](openai-api.md), [Anthropic API](anthropic-api.md)) or local hardware ([llama.cpp](llama-cpp.md)-class engines on your own machine).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Software licence | Jan desktop app | $0 ("Free & Open source") | n/a | VERIFIED | https://jan.ai 2026-12-08 |
| Model tokens (provider's meter) | remote-model calls | provider's rates | provider's | n/a | see L7 |

**Modifiers:** none from Jan.
**Free tier and credits:** all free; no credits.
**Tier gates:** none found (no tiers).
**Limits that act like prices:** none from Jan; local model speed limited by your hardware.
**Idle / hidden costs:** none (local electricity/hardware only). A "Jan Agent" product is linked in the site menu; its pricing was not read (UNVERIFIED).
**Price history (last 12 months):** not checked (no pricing page exists).

**Scenarios (CALCULATED):** S1-S3: software free; cost = model API tokens (see L7) or $0 with a local model. S4: $0 software + API tokens; no team edition found.

## Sources
- https://jan.ai (2026-12-08)
- https://raw.githubusercontent.com/janhq/jan/dev/LICENSE (2026-12-08)
- https://github.com/janhq/jan (accessed 2026-12-08)
- https://raw.githubusercontent.com/janhq/jan/main/LICENSE
- https://github.com/janhq/jan/releases
- https://docs.jan.ai/desktop/api-server
- https://docs.jan.ai/desktop/local-engine/llama-cpp
- https://docs.jan.ai/desktop/mcp
