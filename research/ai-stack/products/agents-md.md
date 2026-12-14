---
title: AGENTS.md
layer: L2
also_layers: []
role: format
operated_by: local
license: open-source (MIT, Copyright 2025 OpenAI)
maturity: widely adopted; "used by over 60k open-source projects" (site claim, 2026-12-08)
vendor: agentic-ai-foundation
---
# AGENTS.md
AGENTS.md is a file convention, not a protocol on the wire: a plain Markdown file in a repository that tells coding agents how to work there ("a README for agents"). The agents.md site says it is "now stewarded by the Agentic AI Foundation under the Linux Foundation"; the GitHub repo's LICENSE is MIT with copyright "OpenAI". It has no required fields and no schema, so it carries instructions only: no tool permissions, no scripts, no triggers. For those, see [Agent Skills](agent-skills.md) and [CLAUDE.md and rules files](claude-md-and-rules-files.md).

## Where it sits
- Layer: [L2 Agent definition](../layers/l2-agent-definition.md)
- Runs on: nothing; read by coding agents such as [Codex](openai-codex.md), [Cursor](cursor.md), [GitHub Copilot](github-copilot.md), [Gemini CLI](gemini-cli.md), [opencode](opencode.md), [Aider](aider.md).
- Alternatives (same layer): [CLAUDE.md and rules files](claude-md-and-rules-files.md), [Agent Skills](agent-skills.md) (different scope), [Custom GPTs and Gems](custom-gpts-and-gems.md) (hosted).

## What it can express / who reads it
| row | detail | evidence | source |
|---|---|---|---|
| Instructions | standard Markdown, any headings; suggested: overview, build/test commands, code style, security, PR rules | VERIFIED | https://agents.md (2026-12-08) |
| Required fields | none ("just standard Markdown") | VERIFIED | https://agents.md |
| Tool permissions, scripts, scoping globs | not expressible in the format | VERIFIED (absence from spec) | https://agents.md |
| Location / nesting | root file; additional AGENTS.md in each package; nearest file to the edited file wins; explicit user chat prompts override | VERIFIED | https://agents.md |
| Steward / licence | Agentic AI Foundation (Linux Foundation); MIT | VERIFIED | https://agents.md; https://github.com/agentsmd/agents.md/blob/main/LICENSE |
| Codex, Jules, Factory, Aider, goose, opencode, Zed, Warp, VS Code, Devin, Junie, Amp, Cursor, RooCode, Gemini CLI, Kilo Code, Windsurf, Augment, Copilot coding agent, others | listed as supporting on the site's carousel (not independently checked per product) | MARKETING (site self-listing) | https://agents.md |
| Aider | `.aider.conf.yml` with `read: AGENTS.md` | VERIFIED | https://agents.md |
| Gemini CLI | not read by default; set `.gemini/settings.json` `context.fileName` (list may include AGENTS.md) | VERIFIED | https://agents.md; https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/gemini-md.md |
| Claude Code | reads AGENTS.md only if no CLAUDE.md exists in or above the working dir (v2.1.277+); `/config` "Project instructions" setting; bridge with `@AGENTS.md` in CLAUDE.md | VERIFIED | https://code.claude.com/docs/en/memory |
| GitHub Copilot | agents use nearest AGENTS.md; a root CLAUDE.md or GEMINI.md is also accepted | VERIFIED | https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot |
| Cline | detects AGENTS.md as a rule type | VERIFIED | https://docs.cline.bot/features/cline-rules |
| Windsurf/Devin | AGENTS.md read as always-on; subdirectory files apply | VERIFIED | https://docs.devin.ai/desktop/cascade/memories |

## Limits and gotchas
- Behaviour differs per tool: Claude Code prefers CLAUDE.md; Gemini CLI needs config; Aider needs `read:`.
- Precedence between multiple instruction files is tool-specific, not defined by the spec.
- Unstructured text means no enforcement; it is guidance to the model.
- Symlinks (AGENTS.md ↔ CLAUDE.md) break on Windows clones and some tools refuse to write through them (Claude Code docs).
- Copyright holder (OpenAI) differs from steward (AAIF/LF); the foundation's own pages were not read.

## Run it locally?
Yes; it is just a file in your repo. Nothing to run.

## Pricing
Checked 2026-12-08 · pricing page: none (free format).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none | - | Free: "a simple, open format for guiding coding agents"; repository licence "MIT License, Copyright (c) 2025 OpenAI" | - | VERIFIED | https://agents.md ; https://raw.githubusercontent.com/agentsmd/agents.md/main/LICENSE , 2026-12-08 |
| Context tokens (hidden cost) | the file is read into the coding agent's prompt, billed at that agent's token/allowance rate | depends on file size and agent; no size limit quoted - not estimated | per session read | UNVERIFIED | - |

**Modifiers:** none of its own; the host agent's caching rules apply (a stable file is cache-friendly - general behaviour, not quoted).
**Free tier and credits:** n/a - free.
**Tier gates:** none; any agent may read it.
**Limits that act like prices:** none from the format; hosting agents may truncate long files (not checked).
**Idle / hidden costs:** every session that loads it pays its tokens; long files increase every request.
**Price history (last 12 months):** no change found (free format; not checked via Wayback).

**Scenarios:** S1-S4 n/a.

## Sources
- https://raw.githubusercontent.com/agentsmd/agents.md/main/LICENSE (2026-12-08)
- https://agents.md (2026-12-08) — primary
- https://github.com/agentsmd/agents.md and /blob/main/LICENSE (2026-12-08) — primary
- https://code.claude.com/docs/en/memory (2026-12-08) — primary (tail read via summary)
- https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot (2026-12-08)
- https://docs.cline.bot/features/cline-rules (2026-12-08)
