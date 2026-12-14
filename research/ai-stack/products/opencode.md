---
title: opencode
layer: L1
also_layers: []
role: app
operated_by: local
license: open-source (MIT)
maturity: GA for the terminal agent; desktop app labelled BETA in README (accessed 2026-12-08, https://github.com/anomalyco/opencode)
vendor: anomaly
---
# opencode
opencode ("OpenCode, the open source AI coding agent") is a terminal-first coding agent with a TUI and a beta desktop app. It runs on your machine and sends requests to whatever model provider you configure. It is NOT a model, not a hosted agent platform, and not a fork of Claude Code. Naming note: it was published as `sst/opencode`; the README and CI badges now point to `anomalyco/opencode` and the old sst URL serves the same README, so the owner is now anomaly (the org behind it, formerly SST). The slug stays `opencode`. Its docs also mention "OpenCode Go", a provider entry whose details I did not read.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md); surface kinds: CLI/TUI, desktop app (beta), editor integration via ACP.
- Runs on: local machine; calls providers directly, including [Amazon Bedrock](amazon-bedrock.md), [Vertex AI](vertex-ai.md), GitHub Copilot, ChatGPT, and [Ollama](ollama.md).
- Speaks: [MCP](mcp.md) (local and remote), [Agent Client Protocol](agent-client-protocol.md).
- Alternatives (same layer): [Claude Code](claude-code.md), [OpenAI Codex](openai-codex.md), [Gemini CLI](gemini-cli.md), [Aider](aider.md), [Cline](cline.md).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Surfaces | TUI/CLI; desktop app (BETA) for macOS, Windows, Linux (`.deb`/`.rpm`/AppImage) | VERIFIED | https://raw.githubusercontent.com/sst/opencode/dev/README.md (2026-12-08) |
| Agents | Built-in `build` (full access) and `plan` (read-only, asks before bash) agents, switch with Tab; `general` subagent invoked with `@general` | VERIFIED | same (2026-12-08) |
| Providers | Docs page connects it to providers such as OpenCode Go, ChatGPT, Amazon Bedrock, Google Vertex, GitHub Copilot, Ollama, or a custom one; list is tied to models.dev | VERIFIED (page description and link) | https://opencode.ai/docs/providers/ (2026-12-08) |
| MCP | Local and remote MCP servers via `opencode mcp add` or config, including OAuth sign-in | VERIFIED | https://opencode.ai/docs/mcp-servers/ (2026-12-08) |
| ACP | Docs page for Agent Client Protocol; shows adding opencode to Zed | VERIFIED | https://opencode.ai/docs/acp/ (2026-12-08) |
| AGENTS.md | "Add an AGENTS.md file to give OpenCode persistent project guidance"; the rules page also documents a CLAUDE.md fallback | VERIFIED | https://opencode.ai/docs/rules/ (2026-12-08, checked by area lead) |
| License | MIT, "Copyright (c) 2025 opencode" | VERIFIED | https://raw.githubusercontent.com/anomalyco/opencode/dev/LICENSE (2026-12-08) |
| Install | `curl ... opencode.ai/v2/install`, npm `@opencode/cli`, brew, pacman, nix | VERIFIED | README (2026-12-08) |

## Limits and gotchas
- Packaging has shifted: README mentions a `v2` install path and tells you to remove versions older than 0.1.x before installing; check which formula you get (`opencode` vs `opencode-v2` in brew).
- Several projects use "opencode" in their names without being affiliated; the README asks them to say so.
- "Any model" depends on the provider list; quality and tool-calling reliability vary by model.
- Skills and subagent customisation: not confirmed in pages read.

## Run it locally?
The agent loop is local. Ollama is a listed provider, so a fully local setup with an Ollama-served model should work, but I did not read the Ollama section. Quality depends on the local model.

## Pricing
Checked 2026-12-08 · pricing page: https://opencode.ai/go (subscription) and https://opencode.ai/docs/zen/ (pay-as-you-go)

The agent itself is free software: MIT licence ("MIT License / Copyright (c) 2025 opencode", https://raw.githubusercontent.com/sst/opencode/dev/LICENSE, 2026-12-08). Paid offerings are optional model-access services run by the vendor (Anomaly): **Zen** (pay-as-you-go tokens) and **Go** (fixed monthly subscription). With your own provider keys the bill moves to the model API (e.g. [Anthropic API](anthropic-api.md), [OpenAI API](openai-api.md)); local models: [Ollama](ollama.md).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Go subscription (flat fee, usage drawn from a dollar allowance) | model access for coding-agent requests (open-weight + a few frontier models) | "Go $10/month"; "Go Plus $40/month"; "Go Teams $20/member/month, 2-member minimum" | monthly; Teams minimum $40/month | VERIFIED | https://opencode.ai/docs/go/ 2026-12-08 |
| Go allowance: 5-hour window | usage cap in rolling window | "The 5-hour limit is 20% of your monthly allowance. The window starts when you first use your allowance and lasts five hours." | window starts at first use | VERIFIED | https://opencode.ai/docs/go/ 2026-12-08 |
| Go allowance: weekly | usage cap | "The weekly limit is 50% of your monthly allowance. It resets on Monday at 00:00 UTC." | weekly | VERIFIED | https://opencode.ai/docs/go/ 2026-12-08 |
| Go allowance: monthly, per model | usage cap, expressed as dollars of that model's list-price usage | e.g. DeepSeek V4 Pro "$15" (Go) / "$60" (Go Plus); GLM-5.3 "$200" / "$400"; DeepSeek V4.1 Flash "$100" / "$200" | "$1.50 of usage on a model with a $15 limit uses 10% of your monthly allowance"; all Go models share one allowance | VERIFIED | https://opencode.ai/go and https://opencode.ai/docs/go/ 2026-12-08 |
| Zen: input tokens | prompt processing | per 1M tokens, e.g. Claude Sonnet 5.5 $2.00; Claude Opus 5.5 $4.00; Claude Haiku 5.5 $0.10 (≤100K) / $0.50 (>100K); DeepSeek V4 Pro $1.74; Kimi K3 $3.00 | per token; credits bought in advance | VERIFIED | https://opencode.ai/docs/zen/ 2026-12-08 |
| Zen: output tokens | generation | per 1M, e.g. Sonnet 5.5 $10.00; Opus 5.5 $20.00; Haiku 5.5 $0.50 / $2.50; DeepSeek V4 Pro $3.48; Kimi K3 $15.00 | per token | VERIFIED | https://opencode.ai/docs/zen/ 2026-12-08 |
| Zen: cache read / cache write tokens | prompt-cache reads and writes | Sonnet 5.5 $0.10 read / $2.50 write (docs page); Opus 5.5 $0.20 / $5.00 | per token; many non-Anthropic models list write "-" | VERIFIED | https://opencode.ai/docs/zen/ 2026-12-08 |
| Zen: credit purchase fee | payment processing | "a processing fee of 4.6% + $0.31 is added to each credit purchase to cover payment costs" | per top-up | VERIFIED | https://opencode.ai/docs/zen/ 2026-12-08 |
| Zen: images / embeddings | image generation; embedding input | "GPT Image 2.5 Sunburst $1.00 / image"; text-embedding-3-small $0.02 per 1M input | per image / per token | VERIFIED | https://opencode.ai/docs/zen/ 2026-12-08 |

**Modifiers:** cache read/write rates are separate columns (above); long-context tiers on some models (Haiku 5.5 ≤100K vs >100K; GPT 6 Luna Decision ≤272K vs >272K); "60% off" / "50% off" promotional rows (GLM 5.3 $1.40 → $0.56 input; DeepSeek V4.1 Flash $0.30 → $0.12 input); "DeepSeek V4.1 Flash Ultra Fast $1.20 / $4.80". No batch or region surcharge found. Note: the https://opencode.ai/zen console page lists Sonnet 5.5 cache read at $0.20 while the docs page lists $0.10 (the vendor's pages disagree; docs figure used below).
**Free tier and credits:** Zen lists free models (e.g. "Big Pickle", "DeepSeek V4.1 Flash Free", "MiMo-V2.6-Flash Free"; some "for a limited time"); "Free models have a daily request limit" (https://opencode.ai/go FAQ). When Go limits are reached "you can keep using the free models". No expiry for purchased credit found (not checked: UNVERIFIED).
**Tier gates:** Go (individual) < Go Plus (higher limits) < Go Teams ("Go Teams covers every member of the workspace"; each member own allowance, "$5/month higher than Go on every model"). Teams / Enterprise console tabs offer "budgets, policies, and SSO" (https://opencode.ai/zen); docs list SSO, SCIM, Budgets pages; Enterprise price = contact sales (not published). Privacy: "By default, paid endpoints that train on request data are blocked"; regions default "Europe & United States".
**Limits that act like prices:** the three Go windows above (5-hour 20%, weekly 50%, monthly 100%). At the cap: use free models, or turn on Extra Usage to "fall back to your pay-as-you-go balance ... instead of blocking requests" (Go Teams starts with Extra Usage ON — surprise-bill risk). Limits per model assume that model used exclusively; mixing models shares one allowance. "Usage limits may change".
**Idle / hidden costs:** Go renews monthly; plan "stays active until the end of the period you paid for" after cancel. Zen has no idle fee found. Restricted models (DeepSeek, LongCat, Muse Spark, Beam) need privacy settings changed (some allow training on your requests). Decision and embedding models "come at list price, with no Go discount".
**Price history (last 12 months):** Go page changed: VERIFIED-ARCHIVE 2026-03-05 snapshot (http://web.archive.org/web/20260305034948/https://opencode.ai/go) showed "$10/month" with request-count limits ("1,150 GLM-5 / 1,850 Kimi K2.5 / 20,000 MiniMax M2.5 requests per 5 hour"); today: $10 still, plus new Go Plus $40 and Go Teams $20/member tiers and dollar-based allowances. More snapshots (VERIFIED-ARCHIVE, https://opencode.ai/go): 2026-03-07 | "$10/month", same request limits as 2026-03-05 (1,150 GLM-5 / 1,850 Kimi K2.5 / 20,000 MiniMax M2.5 requests per 5 hour) | http://web.archive.org/web/20260307214327/https://opencode.ai/go ; 2026-06-09 | "$10/month $5 first month" ("$5 first month, then $10/month"), request limits per 5 hours now 880 GLM-5.1, 950 Qwen3.7 Max, 1,150 Kimi K2.6, 3,200 MiniMax M3 (fewer GLM requests than the 1,150 GLM-5 of March, a different model) | http://web.archive.org/web/20260609111529/https://opencode.ai/go ; 2026-09-09 | "$10/month" (first-month $5 offer gone), tiers 1x / 10x / 25x / 50x / 100x / 250x, limits "110 Kimi K3, 169 Grok 4.6, 1,350 Hy4 preview, 2,050 GPT 5.6 Luna, 1,580 GLM-5.3-Flash (2x usage for a limited time)" | http://web.archive.org/web/20260909002257/https://opencode.ai/go . $10/month unchanged on all four captures (2026-03-05 to 2026-09-09); the free tier "Big Pickle and free models: 200" appears on 2026-03-05, 2026-03-07 and 2026-06-09 and was not read on 2026-09-09. Earlier than 2026-03-05: the closest capture to 2025-12-08 is the 2026-03-05 one, so nothing is determinable for 2025-12.

**Scenarios (CALCULATED; Zen pay-as-you-go, Claude Sonnet 5.5 at $2 in / $10 out / $0.10 cache read):**
- S1: 60k×$2/1M + 8k×$10/1M = $0.12 + $0.08 = **$0.20** (tool calls not separately billed). On Go: not a per-session price; draws from allowance.
- S2: 500k×$2/1M + 500k×$0.10/1M + 100k×$10/1M = $1.00 + $0.05 + $1.00 = **$2.05**.
- S3: 6,000 × $0.20 = **$1,200** (360M×$2/1M = $720; 48M×$10/1M = $480). Does not fit any Go plan (monthly model limits are $15-$200).
- S4: tokens 10 × (2M×$2/1M + 200k×$10/1M) = 10 × $6 = $60, plus S3 $1,200 = **$1,260** at Zen rates (+4.6% + $0.31 per top-up). Cheaper seat route for light users on open-weight models: Go Teams 10 × $20 = **$200/month** (monthly billing only found; no annual price seen), each member allowance e.g. $20 on a "$15" model; the shared S3 agent does not fit and would spill to Extra Usage credit.

## Sources
- https://opencode.ai/go (2026-12-08)
- http://web.archive.org/web/20260307214327/https://opencode.ai/go (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260609111529/https://opencode.ai/go (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260909002257/https://opencode.ai/go (Wayback, accessed 2026-12-08)
- https://opencode.ai/docs/go/ (2026-12-08)
- https://opencode.ai/docs/zen/ (2026-12-08)
- https://opencode.ai/zen (2026-12-08)
- http://web.archive.org/web/20260305034948/https://opencode.ai/go (archive, 2026-03-05)
- https://github.com/anomalyco/opencode (README via raw.githubusercontent.com/sst/opencode/dev/README.md, redirected, 2026-12-08)
- https://raw.githubusercontent.com/anomalyco/opencode/dev/LICENSE (2026-12-08)
- https://opencode.ai/docs/providers/ (2026-12-08)
- https://opencode.ai/docs/mcp-servers/ (2026-12-08)
- https://opencode.ai/docs/acp/ (2026-12-08)
