---
title: Agent Skills (SKILL.md format)
layer: L2
also_layers: []
role: format
operated_by: local
license: open specification (spec licence unknown; Anthropic's example skills are Apache-2.0 per README)
maturity: open standard, adopted by multiple products (spec pages carry no dates; origin and open-standard dates unverified)
vendor: Anthropic
---
# Agent Skills (SKILL.md format)
Agent Skills is a file-and-folder format for packaging reusable instructions, scripts and resources that an agent loads only when relevant. A skill is a directory with a `SKILL.md` file (YAML frontmatter plus Markdown body). agentskills.io says the format was "originally developed by Anthropic, released as an open standard, and has been adopted by a growing number of agent products." It is NOT a wire protocol and not a runtime; it does not define how a tool executes scripts. The task brief gave Oct 2025 (origin) and Dec 2025 (open standard); the fetched pages show no dates, so those stay unverified here. No steward or governance body was named on the pages read.

## Where it sits
- Layer: [L2 Agent definition](../layers/l2-agent-definition.md)
- Read by: [Claude Code](claude-code.md), [Claude apps](claude-apps.md), Claude API / [Claude Agent SDK](claude-agent-sdk.md); other readers below.
- Alternatives (same layer): [AGENTS.md](agents-md.md) (always-on text, no loading model), [CLAUDE.md and rules files](claude-md-and-rules-files.md), [Claude Code plugins](claude-code-plugins.md) (bundle skills with other parts).

## What it can express / who reads it
| row | detail | evidence | source |
|---|---|---|---|
| Layout | `skill-name/SKILL.md` (required) plus optional `scripts/`, `references/`, `assets/` | VERIFIED | https://agentskills.io/specification (2026-12-08) |
| `name` | required; ≤64 chars; lowercase letters, digits, hyphens; must match directory; no `--` | VERIFIED | same |
| `description` | required; ≤1024 chars; what the skill does and when to use it | VERIFIED | same |
| `license`, `compatibility` (≤500 chars), `metadata` (string map) | optional | VERIFIED | same |
| `allowed-tools` | optional, space-separated pre-approved tools, marked Experimental | VERIFIED | same |
| Progressive disclosure | level 1 metadata (~100 tokens) at startup; level 2 SKILL.md body (<5000 tokens advised) on activation; level 3 resources on demand; keep SKILL.md under 500 lines | VERIFIED | same |
| Scripts | `scripts/` holds executable code the agent can run; execution depends on the host agent | VERIFIED | same |
| Claude Code | "follow the Agent Skills open standard"; adds extra fields (`disable-model-invocation`, `user-invocable`, `model`, `context`, `agent`, `hooks`, `paths`, `shell`) | VERIFIED (extras via summarised page tail) | https://code.claude.com/docs/en/skills |
| Claude.ai, Claude API | accept uploads with only the six spec keys; other keys cause a hard error | SECONDARY (summarised page tail) | https://code.claude.com/docs/en/skills |
| Hermes Agent | README: compatible with agentskills.io standard | VERIFIED | https://github.com/NousResearch/hermes-agent |
| Gemini app skills | skills download as a .zip containing SKILL.md (Gems transition page) | VERIFIED | https://support.google.com/gemini/answer/18560919 |
| OpenAI ChatGPT | GPT migration copies instructions into a "skill" | VERIFIED | https://help.openai.com/articles/20001519 |
| Client showcase (site self-listing) | agentskills.io lists 46 clients, among them ChatGPT & Codex, Claude, Claude Code, Cursor, Gemini CLI, GitHub Copilot, VS Code, OpenCode, Goose, OpenClaw, Hermes Agent, Mistral AI Vibe, Roo Code, Junie, Kiro, Amp, Factory, OpenHands, Letta, Spring AI, Databricks Genie Code, Snowflake Cortex Code. Listed with a link to each client's own instructions; not independently checked per product | MARKETING (site self-listing) | https://agentskills.io/home (2026-12-08; read by area lead from the page's embedded client list) |
| Windsurf/Devin | `.devin/skills/<name>/SKILL.md` mentioned | VERIFIED (mention only) | https://docs.devin.ai/desktop/cascade/memories |

## Limits and gotchas
- Spec licence, steward and dates not found on pages read; anthropics/skills LICENSE URL returned 404 (UNVERIFIED), though the README says many skills are Apache-2.0 and "for demonstration and educational purposes".
- Vendor extensions (Claude Code fields) are not portable; strict hosts reject unknown keys.
- `allowed-tools` is experimental and support varies.
- Skills with scripts are code: review third-party skills before installing.
- Adopter list unconfirmed; do not assume a given product reads it.

## Run it locally?
Yes; skills are plain folders. Place them where your agent looks (for Claude Code, see its skills docs); no server is needed.

## Pricing
Checked 2026-12-08 · pricing page: none (a free format); host plan pricing: https://claude.com/pricing
Free format/specification. Licence: the spec repository's LICENSE file is the Apache License 2.0 text (VERIFIED, https://raw.githubusercontent.com/agentskills/agentskills/main/LICENSE, 2026-12-08; whether the docs prose has a different licence: UNVERIFIED). Anthropic's example skills: "Many skills in this repo are open source (Apache 2.0)" (VERIFIED, https://raw.githubusercontent.com/anthropics/skills/main/README.md, 2026-12-08). No hosted offering; cost is the host product's tokens.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Skill metadata tokens | name + description of every installed skill, loaded at startup | "Metadata (~100 tokens): The name and description fields are loaded at startup for all skills" (per skill) | every request/session while installed | VERIFIED | https://agentskills.io/specification, 2026-12-08 |
| Skill body tokens | full SKILL.md when the skill activates | "Instructions (< 5000 tokens recommended): The full SKILL.md body is loaded when the skill is activated"; "Keep your main SKILL.md under 500 lines" | per activation | VERIFIED | same |
| Skill resources | scripts/, references/, assets/ files | "loaded only when required" | per file read | VERIFIED | same |

**Modifiers:** the tokens are billed at whatever the host charges (API rates or plan allowance); cache read/write discounts of the host model apply to the repeated metadata prefix (inference, UNVERIFIED for any given host).
**Free tier and credits:** n/a (free format).
**Tier gates:** which host plan can use skills: Claude.ai: Anthropic's repo says its example skills "are all already available to paid plans in Claude.ai" (VERIFIED, anthropics/skills README); Claude Code: any paid plan (Claude Code "included in all paid plans", https://claude.com/pricing, 2026-12-08); Free plan: Claude Code "No" and a Skills row not read on the pricing page (UNVERIFIED for Free-plan skills). Other hosts: see their pages.
**Limits that act like prices:** spec limits: name max 64 characters; description max 1024 characters (VERIFIED, https://agentskills.io/specification).
**Idle / hidden costs:** Hidden cost = tokens loaded on every request. CALCULATED: 50 installed skills x ~100 tokens = ~5,000 input tokens per session start (formula: skills x 100; the ~100 figure is a vendor estimate, not a cap; the 1024-character description cap is at most about 256 tokens at 4 characters/token, an assumption). An activated body adds up to 5,000 tokens (recommended).
**Price history (last 12 months):** not applicable (no price); spec text not diffed.

## Sources
- https://agentskills.io/specification (accessed 2026-12-08)
- https://raw.githubusercontent.com/agentskills/agentskills/main/LICENSE (accessed 2026-12-08)
- https://raw.githubusercontent.com/anthropics/skills/main/README.md (accessed 2026-12-08)
- https://claude.com/pricing (accessed 2026-12-08)
- https://agentskills.io and /specification (2026-12-08) — primary
- https://github.com/anthropics/skills (2026-12-08) — primary
- https://code.claude.com/docs/en/skills (2026-12-08) — primary (partly summarised)
- https://support.google.com/gemini/answer/18560919 ; https://help.openai.com/articles/20001519 (2026-12-08)
- https://agentskills.io/clients.md — returned no entries
