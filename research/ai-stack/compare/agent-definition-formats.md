---
title: Agent-definition formats compared (L2)
layer: L2
---
# Agent-definition formats compared

The formats on [L2 Agent definition](../layers/l2-agent-definition.md): files or hosted configurations that
define an agent's behaviour without code. They are read by L1 apps (and some L3 SDKs). None of them is a protocol on
the wire. Status as of 2026-12-08. Every claim comes from the linked format page, which gives the source and evidence
level.

## Overview
| | [AGENTS.md](../products/agents-md.md) | [Agent Skills (SKILL.md)](../products/agent-skills.md) | [CLAUDE.md and rules files](../products/claude-md-and-rules-files.md) | [Custom GPTs, Gems, Claude Projects](../products/custom-gpts-and-gems.md) | [Claude Code plugins](../products/claude-code-plugins.md) |
|---|---|---|---|---|---|
| What it is | one Markdown file of repo instructions | a folder: SKILL.md (YAML frontmatter + body) plus optional `scripts/`, `references/`, `assets/` | one vendor-specific instruction file per tool | a form in a vendor's web app | a directory bundling skills, agents, hooks, MCP servers and commands, with `plugin.json` |
| Where it lives | repo root and subfolders (nearest file wins) | repo, user home, or uploaded to a vendor app | repo, user home, managed system path | vendor's cloud account | git repo / marketplace; installed per user, project or local scope |
| Instructions | yes (free Markdown) | yes (body; loaded only when the skill is relevant) | yes | yes | via the skills and agents it bundles |
| Loading model | always on | progressive disclosure: name + description at start-up, body on activation, files on demand | always on, or scoped by globs (`paths`, `applyTo`, `globs`, `trigger`) | always on within the GPT/Gem/Project | per component |
| Tool permissions | no | `allowed-tools` (experimental) | no (permissions live in separate settings files) | GPTs: pick built-in tools, apps or OpenAPI actions | hooks and MCP servers are code that runs |
| Scripts / resources | no | yes (`scripts/`, run by the host agent) | no (imports of other Markdown files only) | knowledge files; GPT actions call external APIs | yes |
| Portable across vendors | yes, by design | yes, open standard (vendor-specific extra fields are not portable) | no, one product each | no export; migration only into the same vendor's skills/plugins | no (Claude Code only) |
| Spec home / steward | agents.md; Agentic AI Foundation (Linux Foundation); MIT | agentskills.io; developed by Anthropic, released as an open standard; spec licence unknown | each vendor's docs | each vendor | Anthropic docs |
| Status (2026-12-08) | widely adopted | 46 clients listed on agentskills.io | active | custom GPTs retire 2026-12-11; Gems removed 2026-12-17 (personal accounts); Projects have a new beta | active |

## Who reads what (coding agents and chat apps)
| product | own file | AGENTS.md | SKILL.md |
|---|---|---|---|
| [Claude Code](../products/claude-code.md) | CLAUDE.md, `.claude/rules/` | only if no CLAUDE.md exists | yes |
| [OpenAI Codex](../products/openai-codex.md) | (AGENTS.md is its file) | yes | yes |
| [Gemini CLI](../products/gemini-cli.md) | GEMINI.md | via `context.fileName` setting | listed on agentskills.io |
| [Grok Build (formerly Cursor)](../products/cursor.md) | `.cursor/rules/*.mdc` | yes | yes |
| [Devin Desktop (formerly Windsurf)](../products/windsurf.md) | `.devin/rules/`, legacy `.windsurf/rules` | yes | yes (`.devin/skills`) |
| [GitHub Copilot](../products/github-copilot.md) | `.github/copilot-instructions.md`, `*.instructions.md` | yes; also a root CLAUDE.md or GEMINI.md | listed on agentskills.io |
| [Cline](../products/cline.md) | `.clinerules/` | yes | skills mentioned in README |
| [Aider](../products/aider.md) | CONVENTIONS.md (any file via `read:`) | via `read:` | unknown |
| [opencode](../products/opencode.md) | (AGENTS.md; CLAUDE.md fallback) | yes | listed on agentskills.io |
| [Claude apps](../products/claude-apps.md) | Projects | n/a | yes (six spec keys only) |
| [ChatGPT](../products/chatgpt.md) | custom GPTs (retiring) | n/a | GPT migration copies instructions into skills inside plugins |
| [Gemini app](../products/gemini-app.md) | Gems (retiring) | n/a | skills download as .zip with SKILL.md |

"listed on agentskills.io" = the spec site's own client showcase (MARKETING), not checked in the product's docs.

## How to choose
- For **repository-wide guidance** read by any coding agent: AGENTS.md. In Claude Code add a CLAUDE.md that imports
  it (`@AGENTS.md`), because Claude Code ignores AGENTS.md when a CLAUDE.md exists.
- For a **repeatable procedure with scripts** that should load only when needed: an Agent Skill.
- For **path-scoped rules** (e.g. only for `*.sql`): the vendor's rules file. AGENTS.md cannot scope by glob except
  through nesting in subfolders.
- **Hosted configs** (GPTs, Gems) are being retired, and none of them exports to a standard format. Do not use them
  for anything long-lived.
