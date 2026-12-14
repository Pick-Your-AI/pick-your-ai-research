---
title: Claude Agent SDK
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: proprietary (Anthropic Commercial Terms; Python repo carries an MIT LICENSE file)
maturity: GA
vendor: Anthropic
---
# Claude Agent SDK
A Python and TypeScript library that embeds the Claude Code agent loop (the same tools, context management and permission system) in your own application. It was renamed from the "Claude Code SDK". Under the hood it drives a bundled Claude Code CLI binary. Developers use it to build coding agents, research agents and automation that run in a process they operate. It is not the Anthropic client SDKs ([Anthropic API](anthropic-api.md), where you write the tool loop yourself) and not the hosted [Claude Managed Agents](claude-managed-agents.md). The interactive terminal product is [Claude Code](claude-code.md).

Maturity: GA is my reading of "build production AI agents" wording in the docs plus 0.x semver (Python 0.2.190, TS 0.3.337); Anthropic does not label it GA/beta in the pages read.

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Runs on: your process plus the bundled Claude Code binary (Python 3.10+; Node >=18.14 for TS)
- Calls: Claude models through [Anthropic API](anthropic-api.md)
- Speaks: [MCP](mcp.md)
- Alternatives (same layer): [OpenAI Agents SDK](openai-agents-sdk.md), [Google ADK](google-adk.md), [Strands Agents](strands-agents.md), [LangGraph](langgraph.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages | Python (`claude-agent-sdk`) and TypeScript (`@anthropic-ai/claude-agent-sdk`); other languages via the CLI as a subprocess (`-p`, JSON output) | VERIFIED | https://platform.claude.com/docs/en/agent-sdk/overview (2026-12-08) |
| Rename | "Claude Code SDK has been renamed to Claude Agent SDK"; packages `claude-code-sdk` -> `claude-agent-sdk`, `@anthropic-ai/claude-code` -> `@anthropic-ai/claude-agent-sdk`; breaking changes at v0.1.0. Exact rename date: unknown (not in pages read) | VERIFIED (rename); unknown (date) | https://platform.claude.com/docs/en/agent-sdk/migration-guide (2026-12-08) |
| Built-in tools, permissions | Read/write/edit files, run commands, web search; `allowed_tools`, `disallowed_tools`, `permission_mode`, `can_use_tool` callback | VERIFIED | https://platform.claude.com/docs/en/agent-sdk/overview , https://github.com/anthropics/claude-agent-sdk-python (2026-12-08) |
| Hooks, subagents, skills, plugins | Lifecycle hooks, subagents for focused subtasks, skills/commands/memory loaded from `.claude/`, plugins | VERIFIED | https://platform.claude.com/docs/en/agent-sdk/overview (2026-12-08) |
| MCP / A2A | MCP supported (docs page "MCP"; in-process MCP servers via `createSdkMcpServer`). A2A: not mentioned, unknown | VERIFIED (MCP) | https://platform.claude.com/docs/en/agent-sdk/migration-guide (2026-12-08) |
| State / persistence | Sessions: maintain context, resume or fork; file checkpointing docs page exists | VERIFIED | https://code.claude.com/docs/en/agent-sdk/overview.md , https://github.com/anthropics/claude-agent-sdk-python (2026-12-08) |
| Context compaction | Automatic: near the auto-compact window the SDK summarizes older history and emits a `compact_boundary` system message; `PreCompact` hook; compaction instructions can live in CLAUDE.md | VERIFIED | https://code.claude.com/docs/en/agent-sdk/agent-loop.md (2026-12-08) |
| Model providers | Claude models only (no non-Claude providers documented), reached via the Anthropic API or, by env var, Amazon Bedrock (`CLAUDE_CODE_USE_BEDROCK=1`), Google Cloud (`CLAUDE_CODE_USE_VERTEX=1`) or Microsoft Foundry (`CLAUDE_CODE_USE_FOUNDRY=1`) | VERIFIED | https://code.claude.com/docs/en/agent-sdk/quickstart.md (2026-12-08) |
| Tracing / observability | OpenTelemetry traces, metrics and log events exported over OTLP to any backend; the bundled CLI records spans around each model request and tool execution | VERIFIED | https://code.claude.com/docs/en/agent-sdk/observability.md (2026-12-08) |
| Latest versions | Python v0.2.190 (GitHub release 2026-12-04); TS npm 0.3.337 (bundles Claude Code 2.1.337), exact date unknown | VERIFIED | https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.190 , https://registry.npmjs.org/@anthropic-ai/claude-agent-sdk/latest (2026-12-08) |

## Limits and gotchas
- License is not a plain OSS license: the README and docs say use is governed by Anthropic's Commercial Terms of Service, except components with their own LICENSE. The Python repo's LICENSE file is MIT (Copyright 2025 Anthropic, PBC), while the TS npm package declares "SEE LICENSE IN README.md". Treat it as source-available/proprietary terms; check with legal before redistributing.
- Anthropic does not allow third parties to offer claude.ai login or claude.ai rate limits in products built on it; use API-key auth.
- Branding rule: partner products may not be named "Claude Code" or "Claude Code Agent".
- Default `settingSources` loads user/project/local filesystem settings and CLAUDE.md; set it to `[]` for CI or multi-tenant isolation (Python 0.1.59 and earlier ignored the empty list).
- The runtime is a bundled CLI binary, so packages are large (TS unpacked ~5 MB).

## Run it locally?
Yes: `pip install claude-agent-sdk` or `npm install @anthropic-ai/claude-agent-sdk`, set an Anthropic API key (or Bedrock / Google Cloud / Foundry credentials). It needs network access to a Claude endpoint; there is no offline model option documented.

## Pricing
Checked 2026-12-08 · pricing page: https://platform.claude.com/docs/en/about-claude/pricing
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Framework library (install and run in your own process) | none - nothing metered | $0 - MIT (Python repo LICENSE); page front matter says use is under Anthropic Commercial Terms | n/a | VERIFIED | https://api.github.com/repos/anthropics/claude-agent-sdk-python/license (2026-12-08) |
| Model tokens (called through this framework) | LLM calls | billed by the model vendor, see [Anthropic API](anthropic-api.md) | per token | n/a | linked page |
| Web search tool (server-side) | search function | "$10 USD per 1,000 searches" plus search-generated content as input tokens | per search; "A web search that fails with an error is not billed" | VERIFIED | https://platform.claude.com/docs/en/about-claude/pricing (2026-12-08) |
| Code execution tool (when used without web search / web fetch) | sandbox container time | "$0.05 USD per hour, per container" beyond "1,550 free hours" per organization per month | "Execution time has a minimum of 5 minutes" | VERIFIED | https://platform.claude.com/docs/en/about-claude/pricing (2026-12-08) |
**Modifiers:** "Code execution is free when used with web search or web fetch" (web_search_20260209 or later). Web fetch: "no additional charges" beyond tokens. Token modifiers (batch, cache, fast mode, 1.1x US-only inference) are on [Anthropic API](anthropic-api.md).
**Free tier and credits:** 1,550 free code-execution container-hours per organization per month (quote above); no free web searches found.
**Tier gates:** none found for the SDK; tool availability follows the API account.
**Limits that act like prices:** tool fees have no cap on the page; API rate limits per tier are on [Anthropic API](anthropic-api.md).
**Idle / hidden costs:** tool definitions are input tokens: tool use is priced on "The total number of input tokens sent to the model (including in the `tools` parameter)". The tool-use system prompt adds 286 tokens (Claude Sonnet 5.5 / Opus 5.5 / Haiku 5.5, tool choice auto/none) or 406 (any/tool); bash tool +325 tokens; text editor tool +974 tokens (Claude 4.7 and later). "If files are included in the request, execution time is billed even if the tool is not called, because files are preloaded onto the container." Search results are re-billed as input in later turns ("Search results count as input tokens, both while Claude keeps searching within a turn and in later conversation turns").
**Price history (last 12 months):** no price to track (free software); nothing to archive-check for the SDK itself; its model calls are priced on [Claude API](anthropic-api.md) (VERIFIED-ARCHIVE there: Sonnet 4.5 $3 / $15 per 1M on 2025-12-09, Sonnet 5 $2 / $10 on 2026-09-09, http://web.archive.org/web/20251209001552/https://platform.claude.com/docs/en/about-claude/pricing , http://web.archive.org/web/20260909000250/https://platform.claude.com/docs/en/about-claude/pricing )

**Scenarios (tool fees only; model tokens at L7):** S1 if the 20 tool calls were web searches = 20 x $10/1,000 = $0.20 (CALCULATED). S3 = 120,000 searches x $10/1,000 = $1,200 per 30 days (CALCULATED). S4 tool fees = same $1,200 (the 10 seats are human token use, not tool fees). If instead the tool were code execution: S3 = 1,000 session-hours, below the 1,550 free hours, so $0 when the org has no other usage (CALCULATED; free hours are shared org-wide). S2: n/a.

## Sources
- https://platform.claude.com/docs/en/agent-sdk/overview (fetched as markdown), accessed 2026-12-08
- http://web.archive.org/web/20251209001552/https://platform.claude.com/docs/en/about-claude/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260909000250/https://platform.claude.com/docs/en/about-claude/pricing (Wayback, accessed 2026-12-08)
- https://platform.claude.com/docs/en/agent-sdk/migration-guide , accessed 2026-12-08
- https://github.com/anthropics/claude-agent-sdk-python (README, LICENSE), accessed 2026-12-08
- https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.190 , accessed 2026-12-08
- https://registry.npmjs.org/@anthropic-ai/claude-agent-sdk/latest , accessed 2026-12-08
- https://code.claude.com/docs/en/agent-sdk/agent-loop.md , https://code.claude.com/docs/en/agent-sdk/observability.md , https://code.claude.com/docs/en/agent-sdk/quickstart.md (docs now served from code.claude.com; platform.claude.com URLs redirect there), accessed 2026-12-08 (added by area lead)
1. https://platform.claude.com/docs/en/about-claude/pricing (2026-12-08) - tool use pricing, web search, code execution, token overheads
2. https://api.github.com/repos/anthropics/claude-agent-sdk-python/license (2026-12-08)
