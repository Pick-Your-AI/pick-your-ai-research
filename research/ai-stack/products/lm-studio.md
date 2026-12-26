---
title: LM Studio
layer: L1
also_layers: [L8]
role: app
operated_by: local
license: "proprietary app (Desktop App Terms of Service, free for personal and internal business use); lms CLI and SDKs MIT"
maturity: GA (Terms version 2026-08-23; source https://lmstudio.ai/terms, accessed 2026-12-08)
vendor: lm-studio
---
# LM Studio

LM Studio is a desktop app (macOS, Windows, Linux) for discovering, downloading and running local LLMs, with a chat UI and a local API server. It is operated by Element Labs, Inc. and runs on your machine. Unlike pure chat front-ends, it **embeds inference engines** (llama.cpp everywhere, Apple MLX on Apple Silicon), so it also occupies L8. It is not open source as an app.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md) (also [L8 Inference server](../layers/l8-inference-server.md) through its embedded engines and server)
- Runs on: [llama.cpp](llama-cpp.md), [MLX](mlx-lm.md) runtimes; models in [GGUF](gguf.md) or MLX format from Hugging Face
- Deploys to: desktop; headless `llmster` daemon
- Speaks: [OpenAI-compatible API](openai-compatible-api.md), Anthropic-style Messages API, native REST, [MCP](mcp.md) (as host)
- Alternatives (same layer): [Jan](jan.md), [Open WebUI](open-webui.md), [AnythingLLM](anythingllm.md); engine peer: [Ollama](ollama.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Platforms | macOS (Apple Silicon), Windows x64/ARM64, Linux x64; Linux ARM with DGX Spark (Oct 2025) | VERIFIED | https://lmstudio.ai/docs ; https://lmstudio.ai/blog (2026-12-08) |
| Engines | llama.cpp (all platforms), MLX (Apple Silicon), switchable runtimes | VERIFIED | https://lmstudio.ai/docs (2026-12-08) |
| Local server | Port 1234; OpenAI-style chat/responses/embeddings; Anthropic-compatible Messages; native REST with load/unload/download and Bearer auth | VERIFIED | https://lmstudio.ai/docs/developer (2026-12-08) |
| MCP host | Since 0.3.17: local and remote servers via `mcp.json` (Cursor-style notation) | VERIFIED | https://lmstudio.ai/docs/app/mcp (2026-12-08) |
| Headless | `llmster` is the headless version; `lms daemon up`, `lms server start`, `lms chat`; server deployment since 0.4.0 (2026-01-28) | VERIFIED | https://lmstudio.ai/docs/developer ; blog (2026-12-08) |
| App licence | Non-exclusive licence for personal and/or internal business use; no sublicensing, distribution, SaaS or reverse engineering | VERIFIED | https://lmstudio.ai/terms (2026-12-08) |
| Free at work | Blog post of 2025-07-08 says a commercial licence is no longer needed to use it at work | SECONDARY (post not opened; title only) | https://lmstudio.ai/blog (2026-12-08) |
| Open-source parts | `lms` CLI, lmstudio-js, lmstudio-python, mlx-engine: MIT | VERIFIED | https://github.com/lmstudio-ai (2026-12-08) |

## Limits and gotchas
- The desktop app source is closed; terms forbid redistributing it or offering it as a service.
- Whether the llama.cpp runtime is open-source-built by LM Studio was not verified.
- No built-in cloud-model providers were verified; it is chiefly a local runner.
- Exact Anthropic-compatible endpoint paths were not read.

## Run it locally?
Yes, that is its purpose. Install the app, download a GGUF or MLX model, start the server on port 1234, and point other tools (including [Claude Code](claude-code.md), per the vendor's Jan 2026 blog title) at it.

## Pricing
Checked 2026-12-08 · pricing page: https://lmstudio.ai/pricing ("Bionic Pricing")

Software: proprietary desktop app, free (Terms: the Software may be used "for personal and / or internal business purposes ... in accordance with the Documentation", https://lmstudio.ai/terms, 2026-12-08); CLI/SDKs MIT (per this page's front matter). Paid: **Bionic** cloud plans (US-hosted open-source models with "Zero Data Retention (ZDR)") and Teams/Enterprise. Local running costs only your hardware ([llama.cpp](llama-cpp.md), [MLX](mlx-lm.md)).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Free plan | Bionic Agent + local LLMs (llama.cpp, MLX), offline voice transcription, "LM Link for up to 5 devices", "Limited web search" | "$ 0" | none | VERIFIED | https://lmstudio.ai/pricing 2026-12-08 |
| Bionic+ subscription | cloud inference allowance on "US-hosted open source models: Kimi K3, GLM 5.3, DeepSeek V4 Flash, and more"; web search + page extraction; "LM Link for up to 20 devices" | "$ 20 USD / month" | monthly; annual price not shown | VERIFIED | https://lmstudio.ai/pricing 2026-12-08 |
| Pro subscription | "5× usage limits", "Included usage for GPT Sol 6.1 and Claude Opus 5.5 (ZDR)", "LM Link for up to 100 devices", early access | "$ 100 USD / month" | monthly | VERIFIED | https://lmstudio.ai/pricing 2026-12-08 |
| Cloud credits | usage beyond plan allowance | "Cloud credits cover usage beyond the allowance included with your plan." (credit rate not shown) | UNVERIFIED rate | VERIFIED (policy) | https://lmstudio.ai/pricing 2026-12-08 |
| Organization: pooled credits or team seats | team billing | "Create an organization and choose between pay-as-you-go pooled credits or team seat-based plans." (seat price not public) | contact sales / sign-in | VERIFIED (policy) / UNVERIFIED (price) | https://lmstudio.ai/pricing , https://lmstudio.ai/work 2026-12-08 |

**Modifiers:** "Discounted bulk tokens" on Bionic+ and Pro (rate not published). Allowance size (tokens) of each plan is not published: UNVERIFIED.
**Free tier and credits:** Free plan permanent; no cloud allowance on Free.
**Tier gates:** cloud models start at Bionic+; frontier models (GPT Sol 6.1, Claude Opus 5.5) only in Pro; LM Link device cap 5 / 20 / 100; "Early access to new features" Pro. Enterprise page: "US-based Zero Data Retention (ZDR) cloud, on your own infrastructure, or on edge devices", SSO, "SOC 2 Type 2" — enterprise price: contact sales (form with seat bands 1-20 to 1001+).
**Limits that act like prices:** Pro = "5× usage limits" of Bionic+; at cap, cloud credits (pay-as-you-go) — exact hard-stop vs overage behaviour UNVERIFIED.
**Idle / hidden costs:** none for local use; subscriptions monthly flat.
**Price history (last 12 months):** VERIFIED-ARCHIVE (https://lmstudio.ai/pricing): the earliest capture is 2026-07-16 (nothing earlier is returned for 2025-12, 2026-03 or 2026-06), so the first half of the window is not determinable. 2026-07-16 | Free "$0" (Bionic Agent, local LLMs on llama.cpp and MLX, offline voice transcription, ZDR web search tool, "LM Link for up to 5 devices"); "Bionic Pay as you go: Cloud credits" for GLM 5.2, Kimi K2.6, Kimi Code K2.7 with no rates listed; "Bionic Pass: Pricing and plan details coming soon" | http://web.archive.org/web/20260716205840/https://lmstudio.ai/pricing . 2026-09-06 | Free $0 (same); cloud credits now priced per 1M tokens (input / cached / output): GLM-5.3-Flash $0.15 / $0.03 / $0.50, Kimi K3 $3.00 / $0.30 / $15.00, DeepSeek V4 Flash $0.13 / $0.028 / $0.26, DeepSeek V4 Pro $1.74 / $0.15 / $3.48; no monthly Bionic+ ($20) or Pro ($100) subscription text was read on that page | http://web.archive.org/web/20260906172054/https://lmstudio.ai/pricing . So the $20 Bionic+ and $100 Pro subscriptions listed today appeared after 2026-09-06 (exact date not determinable).

**Scenarios (CALCULATED):** S1-S2: local = $0 (hardware); cloud = included in plan allowance (size unpublished). S3: 360M in + 48M out far exceeds an unpublished allowance → cloud credits, rate UNVERIFIED; local 720 hours = your electricity. S4: 10 × Bionic+ = 10 × $20 = **$200/month**; 10 × Pro = 10 × $100 = **$1,000/month** (annual n/a); org seat-plan price = contact sales; fit of 2M in + 200k out per person in allowance UNVERIFIED.

## Sources
- https://lmstudio.ai/pricing (2026-12-08)
- http://web.archive.org/web/20260716205840/https://lmstudio.ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260906172054/https://lmstudio.ai/pricing (Wayback, accessed 2026-12-08)
- https://lmstudio.ai/work (2026-12-08)
- https://lmstudio.ai/terms (2026-12-08)
- https://lmstudio.ai/docs (accessed 2026-12-08)
- https://lmstudio.ai/docs/developer
- https://lmstudio.ai/docs/app/mcp
- https://lmstudio.ai/terms
- https://lmstudio.ai/blog
- https://github.com/lmstudio-ai
