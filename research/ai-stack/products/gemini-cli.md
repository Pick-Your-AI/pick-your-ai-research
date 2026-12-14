---
title: Gemini CLI
layer: L1
also_layers: []
role: app
operated_by: local
license: open-source (Apache-2.0)
maturity: GA but repositioned (README as of 2026-12-08 limits it to enterprise Gemini Code Assist; free and Google AI Pro/Ultra access moved to Antigravity CLI on 2026-06-18; https://github.com/google-gemini/gemini-cli)
vendor: Google
---
# Gemini CLI
Gemini CLI (`gemini`) is Google's open-source terminal coding agent. It runs on the developer's machine and calls Gemini models over the network. It is NOT the Gemini models ([Gemini models](gemini-models.md), L9), NOT the [Gemini API](gemini-api.md) (L7), and NOT the separate "Gemini API CLI" (a stateless API tool). Important status change: the current README says the project is now maintained for enterprise Gemini Code Assist (Standard/Enterprise) and Code Assist for GitHub on Google Cloud; individual free access and Google AI Pro/Ultra moved to a different product, Antigravity CLI (`agy`), on 2026-06-18, and Gemini CLI is "not optimized for Gemini 4+".

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md); surface kind: CLI (plus a VS Code companion and ACP mode for editors).
- Runs on: local machine; calls [Gemini API](gemini-api.md) (API key), [Vertex AI](vertex-ai.md) or Google-account/Code Assist login.
- Speaks: [MCP](mcp.md), [Agent Client Protocol](agent-client-protocol.md) (`--acp`).
- Alternatives (same layer): [Claude Code](claude-code.md), [OpenAI Codex](openai-codex.md), [opencode](opencode.md), [Aider](aider.md), [Cline](cline.md).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Surface and loop | Terminal agent, loop runs locally; interactive and non-interactive (`-p`, `--output-format json/stream-json`); VS Code companion; sandboxing and trusted folders | VERIFIED | https://raw.githubusercontent.com/google-gemini/gemini-cli/main/README.md (2026-12-08) |
| Models | Gemini models; `-m` selects (README example `gemini-2.5-flash`); auth via Google login, Gemini API key, or Vertex AI. No documented non-Google provider in the README | VERIFIED (README) | same (2026-12-08) |
| Current positioning | Enterprise Code Assist only; free tier and Google AI plans moved to Antigravity CLI on 2026-06-18; not tuned for Gemini 4+ and not for benchmarks | VERIFIED | same (2026-12-08) |
| MCP | MCP servers configured in `~/.gemini/settings.json` | VERIFIED | same (2026-12-08) |
| Context file | `GEMINI.md` provides persistent context | VERIFIED | same, docs link https://www.geminicli.com/docs/cli/gemini-md (2026-12-08) |
| Extensions and commands | Custom extensions (write and share), custom slash commands, checkpointing, token caching | VERIFIED (README lists; pages not read) | same (2026-12-08) |
| ACP | `gemini --acp` starts JSON-RPC over stdio so editors/IDEs can drive the agent; docs have an "Existing integrations using ACP" section (Zed not confirmed by me) | VERIFIED for the flag; UNVERIFIED for Zed | https://geminicli.com/docs/cli/acp-mode (2026-12-08) |
| Release cadence | Weekly preview and stable, daily nightly via npm | VERIFIED | README (2026-12-08) |

## Limits and gotchas
- Free tier: the old Gemini-CLI free tier no longer applies to this repo per the README; check Antigravity CLI instead.
- Tuned for Gemini 2.x/3.x era models, explicitly not Gemini 4+.
- License: README states Apache License 2.0 and a LICENSE file (VERIFIED, 2026-12-08).
- Repo name and slug stay `gemini-cli`; Antigravity CLI is a separate product and not covered here.

## Run it locally?
The agent runs locally but needs a Gemini endpoint (Google login, API key or Vertex). No local-model support is documented in the README: unknown, not "unsupported".

## Pricing
Checked 2026-12-08 · pricing page: https://geminicli.com/plans/ (not fetched; the quota doc https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/resources/quota-and-pricing.md was read)
Software: free, open source, Apache-2.0 (README). There is no hosted/managed Gemini CLI offering; the bill is the Gemini endpoint you log in with.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Model requests per user per day (Code Assist Standard licence) | model calls made by the agent loop | "Gemini Code Assist Standard edition: 1500 maximum model requests / user / day"; licence price not read | per assigned licence seat | VERIFIED (limit) / UNVERIFIED (seat price) | https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/resources/quota-and-pricing.md, 2026-12-08 |
| Model requests per user per day (Code Assist Enterprise licence) | same | "Gemini Code Assist Enterprise edition: 2000 maximum model requests / user / day"; price not read | per seat | VERIFIED (limit) / UNVERIFIED (seat price) | same |
| Gemini API key | tokens/calls billed by Gemini API | "when using an API key, you pay per token/call"; free tier "250 maximum model requests / user / day", "Flash model only" per quota doc. Token rates: see [Gemini API](gemini-api.md) | per token | VERIFIED (quota doc) | same |
| Vertex AI key | tokens | "Cost: Based on model and token usage"; Express Mode "90 days before you need to enable billing" | per token | VERIFIED | same; Vertex rates on [Vertex AI](vertex-ai.md) |

**Modifiers:** "Requests are limited per user per minute and are subject to the availability of the service in times of high demand." Dynamic shared quota or "pre-purchased provisioned throughput" on Vertex. Batch/cache: see API pages.
**Free tier and credits:** CONFLICT inside the project's own files. The quota doc (main branch) still lists "1000 maximum model requests / user / day" for Log in with Google and Google AI Pro 1,500 / Ultra 2,000. The README on the same branch says: "No free tier or Google AI plans: Free individual access and Google AI Pro / Ultra (Google One) moved to Antigravity CLI on June 18, 2026" and positions this repo for "Gemini Code Assist Standard / Enterprise licenses and Code Assist for GitHub on Google Cloud". Treat the README as current, the quota doc's free/Pro/Ultra rows as stale (VERIFIED both texts, https://raw.githubusercontent.com/google-gemini/gemini-cli/main/README.md, 2026-12-08). Antigravity CLI pricing: not covered (separate product).
**Tier gates:** Remaining supported paths: Code Assist Standard / Enterprise licence, paid Gemini API or Vertex keys. "Workspace AI Standard/Plus and AI Expanded" are "not supported"; Google AI Plus not supported.
**Limits that act like prices:** daily request caps per licence (1,500 Standard, 2,000 Enterprise); API-key free tier 250/day; at the cap switch to pay-as-you-go via API key or Vertex ("the only way to ensure your workflow isn't interrupted").
**Idle / hidden costs:** each agent step is a request or tokens; per the doc "You are paying per call" on PAYG; many small calls cost more. No idle fee for the CLI. `/stats model` shows usage.
**Price history (last 12 months):** Behavioural change, not a number: free individual access and Google AI Pro/Ultra login moved to Antigravity CLI on 2026-06-18 (VERIFIED, README, text above). Wayback snapshot of https://geminicli.com/plans/ exists at http://web.archive.org/web/20260210195331/https://geminicli.com/plans/ (not read).

Scenarios (CALCULATED): S1 = 20 tool calls plus model turns; each model turn is one "request" against the 1,500/day (Standard) cap, so S1 uses roughly 21 or more requests if each tool call is one turn (assumption, UNVERIFIED) => fits. S2 = n/a (not a RAG tool). S3 = 6,000 sessions in 30 days = 200/day x ~21 requests = ~4,200 requests/day, above the 2,000/day Enterprise cap => needs API-key/Vertex pay-as-you-go (tokens, see [Gemini API](gemini-api.md)). S4 = seat price not read: UNVERIFIED.

## Sources
- https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/resources/quota-and-pricing.md (accessed 2026-12-08)
- https://raw.githubusercontent.com/google-gemini/gemini-cli/main/README.md (accessed 2026-12-08)
- http://web.archive.org/web/20260210195331/https://geminicli.com/plans/ (Wayback, listed only)
- https://github.com/google-gemini/gemini-cli (README via raw.githubusercontent.com, 2026-12-08)
- https://geminicli.com/docs/cli/acp-mode (2026-12-08)
- https://www.geminicli.com/docs/ (linked from README; not fetched)
