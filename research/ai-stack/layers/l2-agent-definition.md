---
title: L2 Agent definition
layer: L2
---
# L2 Agent definition

L2 holds the **formats and conventions that define an agent without code**: a file or a configuration form in which
someone writes down what the agent should know, how it should behave, which tools it may use and which scripts or
resources it can call. The L1 application reads the definition and acts on it. L2 pages are about the *formats*
(AGENTS.md, SKILL.md, CLAUDE.md and rules files, custom GPT/Gem configurations), not about individual prompts.

## What belongs here / what does not
- Belongs: instruction files in a repository (AGENTS.md, CLAUDE.md, `.cursor/rules`, `copilot-instructions.md`,
  GEMINI.md, `.clinerules`), packaged capabilities (Agent Skills: a folder with SKILL.md plus scripts and
  resources), plugin bundles that package these, and hosted no-code agent configs (custom GPTs, Gems, Claude
  Projects).
- Does not belong:
  - code that builds an agent ([L3](l3-orchestration-framework.md)): if you need a programming
    language to define it, it is L3;
  - wire protocols ([L4](l4-protocols.md)): MCP defines how a client talks to a tool server at run
    time; an L2 file is read from disk or a config store and never travels as a protocol message;
  - a single prompt or a single company's rules file: those are instances; the page is about the format.
- Boundary test: "Is it a document that an L1/L3 product reads to configure an agent, and could a non-programmer
  edit it?" Yes -> L2.

## Sub-kinds
| sub-kind | example formats | where it lives |
|---|---|---|
| Repository instruction file | AGENTS.md, CLAUDE.md, GEMINI.md, rules files | in the repo or user home, checked into git |
| Packaged capability | Agent Skills (SKILL.md folder), plugin bundles | repo, user home, plugin marketplace, or uploaded to a vendor |
| Hosted agent configuration | custom GPTs, Gems, Claude Projects | vendor's cloud, edited in a web form |

## Comparison table
Columns: format, who reads it (products, each sourced on the format page), where it lives, what it can express
(instructions / tool permissions / scripts / knowledge files), scoping, spec home and steward.

| format | read by | where it lives | instructions | tool permissions | scripts / resources | scoping | spec home / steward |
|---|---|---|---|---|---|---|---|
| [AGENTS.md](../products/agents-md.md) | Codex, Grok Build (Cursor), Copilot, Devin/Devin Desktop, Cline, opencode; Gemini CLI and Aider via config; Claude Code only without CLAUDE.md | repo root + subfolders | yes | no | no | nesting (nearest file wins) | agents.md; Agentic AI Foundation (LF); MIT |
| [Agent Skills (SKILL.md)](../products/agent-skills.md) | Claude Code, Claude apps, Claude Agent SDK, Grok Build (Cursor), Devin, Hermes Agent; 46 clients self-listed on agentskills.io | repo, user home, or uploaded | yes (loaded on demand) | `allowed-tools` (experimental) | yes | per skill, by description match | agentskills.io; developed by Anthropic, open standard |
| [CLAUDE.md and rules files](../products/claude-md-and-rules-files.md) | one product each (Claude Code, Cursor, Copilot, Devin Desktop, Cline, Gemini CLI, Aider) | repo, user home, managed path | yes | no | no (Markdown imports only) | globs (`paths`, `applyTo`, `globs`, `trigger`) | each vendor's docs |
| [Custom GPTs, Gems, Claude Projects](../products/custom-gpts-and-gems.md) | ChatGPT, Gemini app, Claude apps | vendor cloud | yes | GPTs: built-in tools, apps, OpenAPI actions | knowledge files | per GPT/Gem/Project | proprietary; GPTs retire 2026-12-11, Gems removed 2026-12-17 |
| [Claude Code plugins](../products/claude-code-plugins.md) | Claude Code | git repo / marketplace, installed per scope | via bundled skills/agents | hooks, MCP servers (code) | yes | user / project / local scope | Anthropic docs |

See also the [agent-definition formats comparison](../compare/agent-definition-formats.md).

## Depends on below / serves above
- Serves: [L1 applications](l1-application.md) and some
  [L3 SDKs](l3-orchestration-framework.md) (e.g. an agent SDK that loads skills from disk).
- Depends on: nothing at run time except a reader. Skills can reference L4 tools (MCP servers) and bundle scripts
  that the L1 app runs.

## Trend (as of 2026-12-08)
Hosted configs are giving way to file formats. OpenAI is retiring custom GPTs (standard retirement 2026-12-11) in
favour of plugins that bundle skills. Google turns Gems into skills (read-only 2026-11-17, removed 2026-12-17 for
personal accounts). Most coding agents now read both AGENTS.md and SKILL.md next to their own rules file. Sources are
on the [hosted-config page](../products/custom-gpts-and-gems.md) and the
[Agent Skills page](../products/agent-skills.md).

## Open questions
- Portability: repository files (AGENTS.md, SKILL.md) are portable across products by design; hosted configs
  (custom GPTs, Gems, Projects) are not exportable in a standard format (see the page for the sourced status).
- Permissions: formats differ on whether a file may *grant* tool permissions (Skills `allowed-tools`) or only
  *describe* behaviour (AGENTS.md). Product pages say which products enforce which fields.
