---
title: Coding agents compared (L1)
layer: L1
---
# Coding agents compared

Ten coding products on [L1 Application](../layers/l1-application.md), compared on where they show up, where the
agent loop runs, which models they can use, what definition formats and protocols they read, and their license. All
are L1 apps. They are not the models they call ([L9](../layers/l9-model-artifact.md)) and not the agent SDKs some
of them are built on ([L3](../layers/l3-orchestration-framework.md)). Status as of 2026-12-08. Every cell comes
from the linked product page, which gives the source URL and evidence level. "unknown" means not found in a primary
source, not "unsupported".

## Name changes in 2026 (check before comparing)
- **Cursor is now Grok Build**: SpaceX completed its acquisition of Cursor on 2026-08-14, and the app was renamed on
  2026-11-30 (cursor.com/blog/joining-spacex; grok.com/news/cursor-is-now-grok-build).
- **Windsurf is now Devin Desktop**: Cognition acquired Windsurf in July 2025 (press, SECONDARY) and renamed it on
  2026-06-02 (docs.devin.ai FAQ). It sits in the Devin product line next to Devin cloud and Devin CLI.
- **Gemini CLI is now enterprise-only**: per its README, free and Google AI Pro/Ultra users moved to a separate
  product, Antigravity CLI, on 2026-06-18. Antigravity CLI has no page yet.
- **opencode** moved from `sst/opencode` to `anomalyco/opencode`.

## Overview
| product | surface kinds | where the loop runs | model choice | MCP | AGENTS.md | Agent Skills (SKILL.md) | license |
|---|---|---|---|---|---|---|---|
| [Claude Code](../products/claude-code.md) | CLI, IDE pane (VS Code, JetBrains), desktop, web/mobile, Slack | local; cloud sessions on the web (`--cloud`, `--teleport`) | Claude only, via Anthropic, Bedrock, Google Cloud, Microsoft Foundry or a gateway base URL | yes | only if no CLAUDE.md exists; otherwise import with `@AGENTS.md` | yes (plus Claude-specific fields) | proprietary (public repo, all rights reserved) |
| [OpenAI Codex](../products/openai-codex.md) | CLI, IDE extension, desktop app, web, mobile, Slack | local CLI/app; cloud tasks in OpenAI environments | OpenAI models; custom providers if they support the Responses API; local via `--oss` (Ollama, LM Studio) | yes | yes | yes | CLI Apache-2.0; cloud and app proprietary |
| [Gemini CLI](../products/gemini-cli.md) | CLI (VS Code companion, ACP mode) | local | Gemini only (Google login, API key, Vertex) | yes | only via `context.fileName` setting | listed on agentskills.io (MARKETING) | Apache-2.0 |
| [Grok Build (formerly Cursor)](../products/cursor.md) | IDE, agents window, terminal TUI, web, Slack/GitHub/Linear triggers | local agent; cloud agents on Premium and above | own models (Composer, Grok) plus Claude, Gemini, GPT; BYOK on Teams/Enterprise | yes | yes | yes | proprietary |
| [Devin Desktop (formerly Windsurf)](../products/windsurf.md) | IDE (VS Code-derived), JetBrains plugin (maintenance) | local ("Devin Local", replacing Cascade) | Cognition SWE models plus third-party | yes | yes (always-on) | yes (`.devin/skills`) | proprietary |
| [GitHub Copilot](../products/github-copilot.md) | IDEs (VS Code, Visual Studio, JetBrains, Xcode, Eclipse), github.com, mobile, CLI, desktop app | local agent mode in the IDE; cloud agent in a GitHub-hosted sandbox or Actions job | multi-vendor picker (OpenAI, Anthropic, Google, Microsoft, xAI, others); BYOK | yes | yes (nearest AGENTS.md) | listed on agentskills.io (MARKETING) | proprietary |
| [Cline](../products/cline.md) | IDE pane (VS Code, JetBrains), CLI, desktop, chat connectors | local | any API (Anthropic, OpenAI, Google, OpenRouter, Bedrock, ...) or local (Ollama, LM Studio) | yes | yes (detected as a rule) | README: skills load rules on demand | Apache-2.0 (JetBrains plugin closed) |
| [Aider](../products/aider.md) | CLI (plus editor watch mode) | local | almost any LLM, including local models | none found (unconfirmed) | via `read: AGENTS.md` in config | unknown | Apache-2.0 |
| [opencode](../products/opencode.md) | CLI/TUI, desktop (beta), editors via ACP | local | any provider in its list (models.dev), including Ollama | yes | yes (CLAUDE.md fallback) | listed on agentskills.io (MARKETING) | MIT |
| [Devin](../products/devin.md) | web app, Slack, Teams, Linear/Jira, API, CLI, desktop | cloud VM (Devin cloud); local (Devin CLI) with hand-off to the cloud | CLI: Anthropic, OpenAI, Google, Cognition, open models; cloud: unknown | yes (CLI) | yes (CLI) | yes (CLI) | proprietary |

## How to read it
- **Local loop vs cloud loop.** A local loop (CLI, IDE pane) runs commands on your machine and asks permission. A
  cloud loop (Devin cloud, Codex cloud, Claude Code on the web, Copilot cloud agent, Grok Build cloud agents) runs in
  the vendor's VM and comes back as a pull request. Most products now have both. Devin, Codex and Claude Code also
  let you hand a session from local to cloud.
- **Model lock-in.** Only Claude Code and Gemini CLI are tied to one vendor's model family. Cline, Aider and opencode
  are the open-source "any model, including local" group. Codex can use local models, but only through a
  Responses-API endpoint or its `--oss` mode.
- **Definition formats converge.** AGENTS.md ([page](../products/agents-md.md)) and Agent Skills
  ([page](../products/agent-skills.md)) are read by most of the ten. The vendor files (CLAUDE.md, `.cursor/rules`,
  `copilot-instructions.md`, GEMINI.md) remain the primary file in their own products. See
  [agent-definition formats](agent-definition-formats.md).
- **Editor <-> agent protocol.** Gemini CLI, opencode and Devin Desktop document the
  [Agent Client Protocol](../products/agent-client-protocol.md) (L4), so these agents can run inside a third-party
  editor.

## Not covered here (same layer, no page yet)
Antigravity CLI (Google), Roo Code and Kilo Code (Cline forks), Amp, Junie, Kiro, OpenHands, Mistral Vibe Code (see
[Le Chat (now Mistral Vibe)](../products/le-chat.md)), [goose](../products/goose.md) (general agent with a
coding focus; listed for completeness).
