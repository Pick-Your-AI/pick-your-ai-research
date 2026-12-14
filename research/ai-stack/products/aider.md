---
title: Aider
layer: L1
also_layers: []
role: app
operated_by: local
license: open-source (Apache-2.0)
maturity: unknown (README accessed 2026-12-08 still names Claude 3.7 Sonnet / o3-mini as best models, so it looks dated; latest release date not checked; https://github.com/Aider-AI/aider)
vendor: aider-ai
---
# Aider
Aider is an open-source terminal "AI pair programming" tool. You run it inside a git repository, add files to the chat, and it asks an LLM to edit them, committing each change. It runs entirely on your machine and calls whatever model you configure. It is NOT an IDE, not a cloud agent, and not a model; it is a CLI application with a repo map and git workflow rather than an MCP-centred agent harness.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md); surface kind: CLI (plus IDE comment-watch mode and a browser copy/paste mode).
- Runs on: local machine; talks to models via provider APIs, [OpenRouter](openrouter.md) or local servers such as [Ollama](ollama.md).
- Speaks: no first-party [MCP](mcp.md) found (see gotchas).
- Alternatives (same layer): [Claude Code](claude-code.md), [OpenAI Codex](openai-codex.md), [Gemini CLI](gemini-cli.md), [opencode](opencode.md), [Cline](cline.md).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Model choice | "Works best with" Claude, DeepSeek, OpenAI models but "can connect to almost any LLM, including local models" | VERIFIED | https://raw.githubusercontent.com/Aider-AI/aider/main/README.md (2026-12-08) |
| Provider layer | Which library Aider uses to reach providers is not stated on its LLM page (a LiteLLM dependency is often reported but was not confirmed here): unknown | UNVERIFIED | https://aider.chat/docs/llms.html (2026-12-08, no mention of LiteLLM) |
| AGENTS.md | Read when configured with `read: AGENTS.md` in `.aider.conf.yml` | VERIFIED | https://agents.md (2026-12-08) |
| Repo map | Builds a map of the whole codebase to help on larger projects | VERIFIED | README (2026-12-08) |
| Git integration | Auto-commits with sensible messages; use git to diff and undo | VERIFIED | README (2026-12-08) |
| Conventions | Tell it to follow coding conventions via a conventions file such as `CONVENTIONS.md` (loaded read-only) | VERIFIED (page text mentions CONVENTIONS.md) | https://aider.chat/docs/usage/conventions.html (2026-12-08) |
| IDE / voice / images | Watch mode: ask for changes via comments in your editor; voice input; add images and web pages | VERIFIED | README (2026-12-08) |
| Lint and test | Runs linters/tests after edits and fixes failures | VERIFIED | README (2026-12-08) |
| Copy/paste mode | Use any LLM's web chat, aider moves code context and edits | VERIFIED | README (2026-12-08) |

## Limits and gotchas
- License: LICENSE.txt in the repo is Apache License 2.0 (VERIFIED, https://raw.githubusercontent.com/Aider-AI/aider/main/LICENSE.txt, 2026-12-08).
- MCP: the README and the pages I read show no MCP client. A web search found only third-party MCP servers that wrap Aider, not built-in MCP support (SECONDARY, 2026-12-08). Treat "no MCP" as unconfirmed, not proven.
- Skills and subagents: not mentioned in the README; unknown. AGENTS.md works only through the `read:` config.
- Not an autonomous multi-step agent in the style of Claude Code; the README stresses pair-programming with files you add.
- The README model advice is dated (Claude 3.7 era); check the leaderboards for current picks.

## Run it locally?
Yes, as an app; the README says it can connect to local models. Fully offline operation needs a local server (for example Ollama) and capable weights; model quality is the limit. Exact setup docs (aider.chat/docs/llms.html) were not read.

## Pricing
Checked 2026-12-08 · pricing page: none (no paid edition found; https://aider.chat)

Software: free and open source, Apache License 2.0 (header of https://raw.githubusercontent.com/Aider-AI/aider/main/LICENSE.txt: "Apache License / Version 2.0, January 2004", 2026-12-08). No hosted or paid edition found. Real cost = the model API you point it at ([Anthropic API](anthropic-api.md), [OpenAI API](openai-api.md), [DeepSeek](deepseek-models.md)) or local hardware via [Ollama](ollama.md).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Software licence | the aider CLI | $0 (Apache-2.0) | n/a | VERIFIED | https://raw.githubusercontent.com/Aider-AI/aider/main/LICENSE.txt 2026-12-08 |
| Model tokens (your provider's meter) | LLM calls aider makes for edits, repo map, commits | set by provider, not by aider | provider's | n/a | see L7 pages |

**Modifiers:** none from aider; caching/batch/long-context modifiers are the provider's.
**Free tier and credits:** software entirely free; none else.
**Tier gates:** none (no tiers).
**Limits that act like prices:** none from aider; provider rate limits apply.
**Idle / hidden costs:** none for software; repo-map and chat history are resent as input tokens on each request (token cost on the provider's bill).
**Price history (last 12 months):** no change found (no pricing page exists; licence file not diffed).

**Scenarios (CALCULATED):** S1-S3: software free; cost = model API tokens (see L7). S4: $0 software + API tokens; no team edition.

## Sources
- https://raw.githubusercontent.com/Aider-AI/aider/main/LICENSE.txt (2026-12-08)
- https://github.com/Aider-AI/aider (README via raw.githubusercontent.com, 2026-12-08)
- https://raw.githubusercontent.com/Aider-AI/aider/main/LICENSE.txt (2026-12-08)
- https://aider.chat/docs/usage/conventions.html (2026-12-08)
- Web search "aider MCP support" (SECONDARY, 2026-12-08)
