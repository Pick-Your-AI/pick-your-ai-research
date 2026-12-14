---
title: Ollama
layer: L8
also_layers: [L7, L9]
role: inference-server
operated_by: local
license: open-source (MIT, server and client; hosted cloud service and model weights carry their own terms)
maturity: GA (v0.40.21 published 2026-12-04; source: GitHub releases, accessed 2026-12-08)
vendor: ollama
---
# Ollama
Ollama is a local model runner: one install gives a background server (default port 11434), a CLI and a REST API for pulling and running open models on your own machine. It is three things under one name, and they sit on different layers: (1) the **local server**, the L8 product; (2) the **model registry** on ollama.com, which distributes model packages (L9 distribution); (3) **Ollama Cloud**, a hosted service that runs larger models on Ollama's servers behind the same API (L7). It is not a model, and the local server is not a multi-tenant datacentre server.

## Where it sits
- Layer: [L8 Inference server](../layers/l8-inference-server.md); also touches [L7 Model API / gateway](../layers/l7-model-api-gateway.md) (Ollama Cloud) and [L9 Model artifact](../layers/l9-model-artifact.md) (registry)
- Runs on: [ggml](ggml.md) (the llama.cpp backend family, see [llama.cpp](llama-cpp.md)), [CUDA](cuda.md), [ROCm](rocm.md), [Vulkan](vulkan.md), [Metal](metal.md), [MLX](mlx.md) (Metal build option)
- Deploys to: laptops, workstations, Docker (`ollama/ollama`)
- Speaks: own REST API, [OpenAI-compatible API](openai-compatible-api.md), Anthropic Messages API subset
- Alternatives (same layer): [llama.cpp](llama-cpp.md), [LocalAI](localai.md), [MLX-LM](mlx-lm.md); GUI peers [LM Studio](lm-studio.md), [Jan](jan.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Licence | MIT (LICENSE file, "Copyright (c) Ollama") | VERIFIED | https://github.com/ollama/ollama/blob/main/LICENSE (2026-12-08) |
| Backends | README lists llama.cpp under "Supported backends"; dev guide builds GGML backends (CUDA, ROCm/HIP, Vulkan) and an MLX Metal runtime | VERIFIED | https://github.com/ollama/ollama , https://github.com/ollama/ollama/blob/main/docs/development.md (2026-12-08) |
| Own engine | Dev docs show a separate native runtime payload and MLX path; the exact scope of the "new engine" versus llama.cpp is not stated in sources read | UNVERIFIED | https://github.com/ollama/ollama/blob/main/docs/development.md (2026-12-08) |
| Local API | REST API at localhost:11434 (`/api/chat` etc.) | VERIFIED | https://github.com/ollama/ollama (2026-12-08) |
| OpenAI compatibility | A documented "OpenAI compatibility" page exists in the docs | VERIFIED (page exists; endpoint list not read) | https://docs.ollama.com/api/openai-compatibility (2026-12-08) |
| Anthropic compatibility | Subset of the Anthropic Messages API (`/v1/messages`), locally and on ollama.com; usable with Claude Code | VERIFIED | https://github.com/ollama/ollama/blob/main/docs/api/anthropic-compatibility.mdx (2026-12-08) |
| Ollama Cloud | Runs larger models on Ollama's service; needs an Ollama account/API key; cloud models do not support structured outputs; can be disabled | VERIFIED | https://github.com/ollama/ollama/blob/main/docs/cloud.mdx (2026-12-08) |
| Latest release | v0.40.21, 2026-12-04 | VERIFIED | https://api.github.com/repos/ollama/ollama/releases/latest (2026-12-08) |

## Limits and gotchas
- Cloud models send prompts to Ollama's service; local-only use needs cloud features disabled or simply unused.
- Cloud models may be retired; there is a lifecycle page.
- Batching, quantisation formats and context handling were not checked in this pass: unknown.
- Models come from the Ollama registry packaging, not directly from raw GGUF files, though import is possible (UNVERIFIED here).

## Run it locally?
Yes: install script, desktop installer or Docker, then `ollama` and pick a model. GPU support depends on the build (CUDA, ROCm, Vulkan, Metal).

## Pricing
Checked 2026-12-08 · pricing page: https://ollama.com/pricing
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Local server | running models on your own hardware | free; MIT licence ("MIT License / Copyright (c) Ollama"); "Running models on your own hardware is always unlimited." | n/a | VERIFIED | https://raw.githubusercontent.com/ollama/ollama/main/LICENSE ; https://ollama.com/pricing, 2026-12-08 |
| Pay as you go cloud | cloud inference, tokens at each model's rate | "$0" plan, "Pay per token for every cloud model"; "No service fees" | per 1M tokens | VERIFIED | https://ollama.com/pricing, 2026-12-08 |
| Pro plan | monthly subscription | "$20 / mo. or $200/yr billed annually" ("$16.67 / mo. billed annually"); includes "$60 of usage credits per month" | per month | VERIFIED | same |
| Max plan | monthly subscription | "$100 / mo."; "$300 of usage credits per month" | per month | VERIFIED | same |
| Team plan (Early access) | shared subscription | "$500 / mo."; "Unlimited users"; "$1,000 of usage credits per month, shared across the team" | per month | VERIFIED | same |
| Enterprise | volume plan | "Custom" / Contact us | n/a | VERIFIED | same |
| Cloud tokens - gpt-oss:120b | cloud inference | "$0.15" input, "$0.014" cached input, "$0.60" output (page: "Prices are per million tokens") | per 1M tokens | VERIFIED | same |
| Cloud tokens - gpt-oss:20b | cloud inference | "$0.07" input, "$0.035" cached input, "$0.30" output per 1M tokens | per 1M tokens | VERIFIED | same |
| Cloud tokens - kimi-k3 | cloud inference | "$3.00" input, "$0.30" cached input, "$15.00" output per 1M tokens | per 1M tokens | VERIFIED | same |
| Cloud tokens - deepseek-v4-pro | cloud inference | "$1.32" input, "$0.044" cached, "$3.96" output per 1M; Off-Peak "$0.66" / "$0.022" / "$1.98" | per 1M tokens | VERIFIED | same |
(The page lists about 30 cloud models; the four above are examples. Full list at the pricing URL.)

**Modifiers:** Off-peak pricing: "Off-peak pricing apply outside 12:00 and 18:00 UTC on weekdays and all day on weekends" (shown for deepseek-v4.1-flash and deepseek-v4-pro at half the peak rate). Cached-input rate per model. "Fast mode (coming soon)" on Pro. No batch tier found.
**Free tier and credits:** local use unlimited and free. Plan credits reset monthly on the subscription start day; "No. Instead, your included amount refreshes at each monthly reset" (no rollover). Credits can be bought on every plan; plan credits are used first. A Free plan with cloud limits existed in Jan 2026 snapshot; the current page shows Pay as you go instead.
**Tier gates:** Pro: "Access to larger pro models"; Max: "Early access to the newest models", 10 concurrent requests; Team: centralized billing/admin, priority support; Enterprise: model access controls, per-user/API-key cost budgets, private Slack, security questionnaires. Data policy: "Prompt or response data is never logged or trained on" (all plans).
**Limits that act like prices:** concurrency "Pay as you go and Pro include 3 concurrent requests, and Max and Team 10"; excess requests queue and are rejected if the queue is full. Email at 90% of included usage. One account per person.
**Idle / hidden costs:** none found for cloud (no idle billing described); local cost is your hardware/electricity ([L14 Compute](../layers/l14-compute-infrastructure.md)). Models hosted "primarily in the United States", may route to Europe.
**Price history (last 12 months):** 2026-01-21 snapshot (https://web.archive.org/web/20260121043716/https://ollama.com/pricing): Free $0 (1 cloud model at a time), Pro "$20 / mo" (3 at a time), Max "$100 / mo" (5+ at a time), usage limits unquantified, "Team and enterprise plans are coming soon". 2026-12-08: same $20/$100 headline prices, but metering moved to dollar usage credits ($60 / $300), per-token pay-as-you-go added, Team $500/mo added, concurrency 3/3/10. Dozens of intermediate digests in CDX (changes mostly in model rows); not individually diffed. 20260909 snapshot could not be fetched.

## Sources
- https://ollama.com/pricing — accessed 2026-12-08
- https://raw.githubusercontent.com/ollama/ollama/main/LICENSE — accessed 2026-12-08
- https://web.archive.org/web/20260121043716/https://ollama.com/pricing — accessed 2026-12-08
- https://github.com/ollama/ollama (README, accessed 2026-12-08)
- https://github.com/ollama/ollama/blob/main/docs/development.md (accessed 2026-12-08)
- https://github.com/ollama/ollama/blob/main/docs/cloud.mdx (accessed 2026-12-08)
- https://github.com/ollama/ollama/blob/main/docs/api/anthropic-compatibility.mdx (accessed 2026-12-08)
- https://api.github.com/repos/ollama/ollama/releases/latest (accessed 2026-12-08)
