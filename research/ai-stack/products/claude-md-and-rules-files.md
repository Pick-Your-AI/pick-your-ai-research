---
title: CLAUDE.md and rules files
layer: L2
also_layers: []
role: format
operated_by: local
license: proprietary (per-tool conventions; no shared specification)
maturity: widely used per-tool conventions (no single spec; checked 2026-12-08)
vendor: multiple
---
# CLAUDE.md and rules files
Each coding agent has its own instruction file: CLAUDE.md (Claude Code), `.cursor/rules` (Cursor), `.github/copilot-instructions.md` and `*.instructions.md` (GitHub Copilot), `.windsurf/rules` (Windsurf, now documented under Devin), `.clinerules` (Cline), GEMINI.md (Gemini CLI) and CONVENTIONS.md (Aider). They are local Markdown files read by one product each; there is no shared spec. They are NOT protocols on the wire. [AGENTS.md](agents-md.md) is the cross-tool attempt, and most tools now read it.

## Where it sits
- Layer: [L2 Agent definition](../layers/l2-agent-definition.md)
- Read by: [Claude Code](claude-code.md), [Cursor](cursor.md), [GitHub Copilot](github-copilot.md), [Windsurf](windsurf.md), [Cline](cline.md), [Gemini CLI](gemini-cli.md), [Aider](aider.md).
- Alternatives (same layer): [AGENTS.md](agents-md.md), [Agent Skills](agent-skills.md).

## What it can express / who reads it
| file | location and scoping | imports; AGENTS.md relation | evidence | source |
|---|---|---|---|---|
| CLAUDE.md (+ `.claude/rules/*.md`) | managed (`/etc/claude-code/CLAUDE.md` on Linux), user `~/.claude/CLAUDE.md`, project `./CLAUDE.md` or `./.claude/CLAUDE.md`, local `CLAUDE.local.md`; ancestors load at launch, subdirectory files on demand; rules with `paths:` globs load when matching files are touched, otherwise at launch | `@path` imports, max 4 hops; reads AGENTS.md only if no CLAUDE.md exists (v2.1.277+), or bridge with `@AGENTS.md` | VERIFIED | https://code.claude.com/docs/en/memory |
| `.cursor/rules/*.mdc` (Cursor, renamed Grok Build 2026-11-30) | project rules, user rules (`~/.cursor/rules/`), team rules; frontmatter fields (`description`, `globs`, `alwaysApply`) not re-read on the current docs (unknown) | AGENTS.md accepted as a rule source; Skills (SKILL.md) read separately | VERIFIED (file kinds and AGENTS.md); frontmatter UNVERIFIED | https://docs.grok.com/build/agents-window/customize-cursor (2026-12-08; cursor.com/docs/context/rules now redirects to docs.grok.com) |
| `.github/copilot-instructions.md`, `.github/instructions/**/NAME.instructions.md` | repo-wide file; path-specific files use `applyTo` globs and optional `excludeAgent` (`code-review` or `cloud-agent`); personal > repository > organisation precedence | no imports; agents use nearest AGENTS.md, or a root CLAUDE.md / GEMINI.md | VERIFIED | https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot |
| `.windsurf/rules/*.md`, `.windsurfrules`, `global_rules.md` | `trigger:` frontmatter: `always_on`, `glob` (with `globs`), `model_decision`, `manual`; now docs list `.devin/rules/` as primary and import the Windsurf paths | AGENTS.md read as always-on, subdirectory files apply | VERIFIED | https://docs.devin.ai/desktop/cascade/memories |
| `.clinerules/` or `.cline/rules/` | workspace and global (`Documents/Cline/Rules`); always active unless `paths:` frontmatter globs; per-rule toggle; workspace wins over global | no imports described; also detects `.cursorrules`, `.windsurfrules`, AGENTS.md | VERIFIED | https://docs.cline.bot/features/cline-rules |
| GEMINI.md | `~/.gemini/GEMINI.md`, workspace and parents, just-in-time for subdirectories; no globs; all concatenated | `@file.md` imports; AGENTS.md only via `context.fileName` in settings.json | VERIFIED | https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/gemini-md.md |
| CONVENTIONS.md | any filename; loaded with `/read` or `aider --read`, always via `read:` in `.aider.conf.yml`; read-only, cacheable | no imports; AGENTS.md via `read: AGENTS.md` | VERIFIED | https://aider.chat/docs/usage/conventions.html |

## Limits and gotchas
- Duplicates drift: keeping CLAUDE.md, Cursor rules and Copilot files in sync by hand fails; prefer AGENTS.md plus imports/symlinks (symlinks break on Windows clones per Claude Code docs).
- Scoping vocabularies differ (`paths`, `applyTo`, `globs`, `trigger`); none is portable.
- Cursor docs moved to docs.grok.com after the rename to Grok Build; the `.mdc` frontmatter fields were not re-read.
- Windsurf docs moved to docs.devin.ai and the page describes the Devin Desktop agent; whether Windsurf behaves identically is unconfirmed.
- Copilot path-specific files on github.com apply only to cloud agent and code review.

## Run it locally?
Yes; they are files in the repo or home directory.

## Pricing
Checked 2026-12-08 · pricing page: none (plain files); host: https://claude.com/pricing and https://code.claude.com/docs/en/costs
Free convention (proprietary per-tool conventions, no shared spec; no fee to write or use the files). Cost is entirely the tokens the file adds to the host's context.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| CLAUDE.md / rules tokens in context | instructions loaded every session | "Size: target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence." Billed as normal input tokens by the host (plan allowance or [Anthropic API](anthropic-api.md) rates) | every session start; path-scoped rules load only when matching files are used | VERIFIED | https://code.claude.com/docs/en/memory, 2026-12-08 |
| Auto-memory index (MEMORY.md) | notes loaded at session start | "Sessions with auto memory on, up to the first 200 lines or 25KB of MEMORY.md" | per session | VERIFIED | same |

**Modifiers:** prompt caching of the repeated prefix applies on API billing (host feature, see API page; Claude Code docs have a "Prompt caching" page, not read).
**Free tier and credits:** n/a.
**Tier gates:** Claude Code needs a paid Claude plan or API key (Free: "No", https://claude.com/pricing). Managed-policy CLAUDE.md (org-wide, in /etc/claude-code on Linux) is an admin deployment feature; its plan gate: not stated on pages read (UNVERIFIED).
**Limits that act like prices:** 200-line target; 25KB / 200-line cap for MEMORY.md at load.
**Idle / hidden costs:** Hidden cost = tokens loaded on every request. CALCULATED (assumption: ~10 tokens per line, not a vendor figure): 200 lines x 10 = ~2,000 input tokens per session; across S3's 6,000 sessions = 12M input tokens; at cache-read rates this is far cheaper than uncached (rates on the API page, not repeated).
**Price history (last 12 months):** not applicable (no price).

## Sources
- https://code.claude.com/docs/en/memory (accessed 2026-12-08)
- https://claude.com/pricing (accessed 2026-12-08)
- https://code.claude.com/docs/en/memory (2026-12-08)
- https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot (2026-12-08)
- https://docs.cline.bot/features/cline-rules (2026-12-08)
- https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/gemini-md.md (2026-12-08)
- https://aider.chat/docs/usage/conventions.html (2026-12-08)
- https://docs.devin.ai/desktop/cascade/memories (2026-12-08); https://cursor.com/docs/context/rules (redirected, not read)
