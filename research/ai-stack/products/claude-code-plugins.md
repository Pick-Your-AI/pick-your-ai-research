---
title: Claude Code plugins and marketplaces
layer: L2
also_layers: []
role: format
operated_by: local
license: proprietary (format documented by Anthropic; licence unknown)
maturity: documented feature of Claude Code (dates unknown; checked 2026-12-08)
vendor: Anthropic
---
# Claude Code plugins and marketplaces
A Claude Code plugin is, per the docs, "a directory of skills, agents, hooks, MCP servers, or other components that Claude Code installs and loads as one unit." A marketplace is a git repo, directory or URL with a catalogue that lists plugins. This is a packaging and distribution format for [Claude Code](claude-code.md); it is not an open cross-tool standard like [Agent Skills](agent-skills.md), which a plugin can contain.

## Where it sits
- Layer: [L2 Agent definition](../layers/l2-agent-definition.md)
- Read by: Claude Code.
- Bundles: skills, agents, hooks, [MCP](mcp.md) servers, commands.
- Alternatives (same layer): [Agent Skills](agent-skills.md) (single capability), [CLAUDE.md and rules files](claude-md-and-rules-files.md).

## What it can express / who reads it
| row | detail | evidence | source |
|---|---|---|---|
| Manifest | `.claude-plugin/plugin.json`; only `name` required (kebab-case) | VERIFIED | https://code.claude.com/docs/en/plugins/manifest-reference.md (2026-12-08) |
| Metadata fields | displayName, version, description, author, homepage, repository, license (SPDX), keywords, engines | VERIFIED | same |
| Components | `skills/<name>/SKILL.md`, `agents/`, `commands/`, `hooks/hooks.json`, `.mcp.json`, `.lsp.json`, `bin/` (on Bash PATH); also output styles, themes, monitors, workflows | VERIFIED | same |
| Behaviour fields | defaultEnabled, dependencies, network, userConfig, channels | VERIFIED | same |
| Marketplace | `.claude-plugin/marketplace.json` needs `name`, `owner`, `plugins[]`; entry needs `name`, `source` | VERIFIED | https://code.claude.com/docs/en/plugins/create-marketplace.md |
| Source types | relative path, `github`, `git-subdir`, `url`, `archive`, `npm`, `command` | VERIFIED | same |
| Install | `/plugin install name@marketplace`, `/plugin marketplace add owner/repo`; CLI `claude plugin install|enable|disable|uninstall|update|validate` | VERIFIED | https://code.claude.com/docs/en/plugins/install.md |
| Scopes | user, project (committed `.claude/settings.json`), local; local overrides project overrides user | VERIFIED | same |
| Updates | official marketplace (`claude-plugins-official`) auto-updates by default; third-party do not | VERIFIED | same |

## Limits and gotchas
- Claude Code specific; other tools do not read `plugin.json` (not checked: unknown).
- Plugins can ship hooks and MCP servers, i.e. arbitrary code; trust the source.
- Component paths must start with `./`.
- Pages `/en/plugins-reference` and `/en/plugin-marketplaces` were not read.
- Licence of the format unknown.

## Run it locally?
Yes: `--plugin-dir` tests a local plugin without installing; a local directory can also serve as a marketplace.

## Pricing
Checked 2026-12-08 · pricing page: none (a free format); host plans: https://claude.com/pricing
Free format; Anthropic documents it, licence of the format itself not stated (UNVERIFIED). Individual plugins carry their own licences; no paid marketplace fee was found on the page read (https://code.claude.com/docs/en/plugins, 2026-12-08).
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Plugin context tokens (per turn) | names and descriptions of each plugin's skills/agents/commands that "Claude can invoke on its own" | "the name and description are in Claude's context on every turn so that Claude knows it exists. Those tokens count toward your usage and leave less room in the context window even in sessions where nothing from the plugin runs. The full text of a skill or agent loads only when it's used." | every turn while enabled | VERIFIED | https://code.claude.com/docs/en/plugins, 2026-12-08 |
| Plugin MCP servers | tool definitions per turn | "What the plugin's MCP servers add per turn follows MCP tool search" (size not stated) | per turn | VERIFIED (mechanism) / UNVERIFIED (size) | same |
| Context cost estimate | a figure shown before install | "Plugins in Anthropic's official marketplace show a Context cost estimate" in /plugin | informational | VERIFIED | same |

**Modifiers:** tokens are billed against the plan allowance or at API rates ([Claude Code](claude-code.md) page; [Anthropic API](anthropic-api.md)). Disabling a plugin ("disable the plugin" without uninstalling) stops the per-turn cost.
**Free tier and credits:** n/a.
**Tier gates:** plugins run inside Claude Code, which needs a paid Claude plan or API key (Free: "No", https://claude.com/pricing). Org plugin policy: "Manage plugins for your organization" page exists; which plan it needs: not read (UNVERIFIED).
**Limits that act like prices:** none found; plugin tokens draw down the same 5-hour and weekly allowance as everything else in Claude Code.
**Idle / hidden costs:** Hidden cost = tokens loaded every turn, even "in sessions where nothing from the plugin runs". No per-plugin size limit quoted, so no CALCULATED figure; measure with the docs' "Measure what a plugin costs" feature.
**Price history (last 12 months):** not applicable (no price).

## Sources
- https://code.claude.com/docs/en/plugins (accessed 2026-12-08)
- https://claude.com/pricing (accessed 2026-12-08)
- https://code.claude.com/docs/en/plugins (2026-12-08)
- https://code.claude.com/docs/en/plugins/manifest-reference.md (2026-12-08)
- https://code.claude.com/docs/en/plugins/create-marketplace.md (2026-12-08)
- https://code.claude.com/docs/en/plugins/install.md (2026-12-08)
