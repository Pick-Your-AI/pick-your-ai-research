---
title: OpenClaw
layer: L1
also_layers: []
role: app
operated_by: self-hosted
license: open-source (MIT, Copyright 2026 OpenClaw Foundation)
maturity: GA (calendar-versioned; stable 2026.12.5 released 2026-12-08 per GitHub Releases)
vendor: openclaw-foundation
---
# OpenClaw
OpenClaw is an open-source personal AI assistant that runs on your own computer and answers you in chat apps you already use. A single "Gateway" process connects messaging channels, a model, tools, skills and plugins. The README says it is developed by the OpenClaw Foundation, "an independent 501(c)(3)", and adds "OpenAI is a donor, not an owner." It is an application, not a model, hosting platform or multi-tenant service. Name history (VERIFIED, project's own lore page, https://docs.openclaw.ai/start/lore, read by the area lead 2026-12-08): it started as **Warelay** (a WhatsApp gateway), became **Clawdbot**, was renamed **Moltbot** after Anthropic asked for a name change over the trademark in January 2026 (the page dates this "first molt" January 27, 2026), and became **OpenClaw** on January 30, 2026. The README credits Peter Steinberger and the community. Status read 2026-12-08.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: your own machine or server (macOS, Linux, WSL2, Windows; Node-based install).
- Speaks: chat channels; model providers and agent harnesses as swappable plugins ("Claude, Codex, local models").
- Alternatives (same layer): [Hermes Agent](hermes-agent.md).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What it is | "an open-source AI assistant that runs on your own computer and meets you in the channels you already use"; personal or shared ("multiplayer claw") | VERIFIED | https://github.com/openclaw/openclaw (2026-12-08) |
| Steward | OpenClaw Foundation, 501(c)(3); employs core team and signs releases | VERIFIED (self-description) | same |
| License | MIT, "Copyright (c) 2026 OpenClaw Foundation" | VERIFIED | https://github.com/openclaw/openclaw/blob/main/LICENSE (2026-12-08) |
| Channels | Discord, iMessage, Slack, Teams, Telegram, WhatsApp, "20+ more"; native apps for macOS, iOS, Android, Windows, Linux | VERIFIED | README |
| Models | "Models and agent harnesses (Claude, Codex, local models) are plugins you can swap"; full provider list not read | VERIFIED (partial) | README |
| Skills / plugins | tools, skills and plugins; shared through ClawHub (clawhub.ai; repo github.com/openclaw/clawhub) | VERIFIED (existence) | README; SECURITY.md |
| Install | `curl -fsSL https://openclaw.ai/install.sh \| bash` or `npm install -g openclaw@latest`, then `openclaw onboard --install-daemon` | VERIFIED | README, https://openclaw.ai (2026-12-08) |
| Release cadence | latest 2026.12.5 (08 Dec 2026); beta 2026.12.6-beta.3 same day | VERIFIED | https://github.com/openclaw/openclaw/releases (2026-12-08) |

## Limits and gotchas
- Security: SECURITY.md says it is "local-first agent infrastructure for trusted operators; it is not designed as a shared multi-tenant boundary between adversarial users on one gateway." Exec is host-first: `agents.defaults.sandbox.mode` defaults to `off`, and plugins are part of the trusted computing base. README: treat inbound messages as untrusted; unknown DM senders are paired by default; read the security and sandboxing guides before exposing the Gateway (those docs pages failed to fetch: UNVERIFIED).
- The repo Security tab lists 723 items; none were read, so no specific advisory is claimed.
- Shared skills/plugins from a public registry (ClawHub) are third-party code; vetting process unknown.
- Daily update check/telemetry is on by default; disable with `update.checkOnStart: false` (README).
- Very fast release rate (several versions per week) and a recommended-minimum Node version "for security".

## Run it locally?
Yes: it is designed to run on your own computer; use a local model plugin to avoid hosted APIs. Sandbox it, since host execution is the default.

## Pricing
Checked 2026-12-08 · pricing page: none found (https://openclaw.ai and https://openclaw.ai/enterprise show no prices)

Software: open source, MIT (GitHub licence API reports `MIT` for openclaw/openclaw, 2026-12-08). The Enterprise page describes "OpenClaw Enterprise" as "Open source · Pre-1.0", "Self-hosted & free", "Pre-1.0 software, intended for internal pilot workloads" — a control plane (multi-tenancy, governance, auditability) you run on your own infrastructure; no price published. No hosted OpenClaw offering found. Real cost = model API ([Anthropic API](anthropic-api.md), [OpenAI API](openai-api.md)) or a subscription route such as [OpenCode Go](opencode.md) (the OpenCode Go docs list OpenClaw as a supported client, 2026-12-08), plus your host and sandbox.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Software licence | the OpenClaw agent / gateway | $0 (MIT) | n/a | VERIFIED | https://api.github.com/repos/openclaw/openclaw/license 2026-12-08 |
| OpenClaw Enterprise | multi-tenant control plane | "Self-hosted & free" (page says so; support/commercial terms not published) | n/a | VERIFIED | https://openclaw.ai/enterprise 2026-12-08 |
| Model tokens (provider's meter) | every LLM turn; persistent agents run continuously | provider's rates | provider's | n/a | see L7 |

**Modifiers:** none from OpenClaw.
**Free tier and credits:** all free.
**Tier gates:** none published.
**Limits that act like prices:** none from OpenClaw; if routed via OpenCode Go, that plan's 5-hour/weekly/monthly windows apply (see [opencode](opencode.md)).
**Idle / hidden costs:** persistent agents run 24/7 on your infrastructure; background/scheduled agent activity spends tokens even when you are not chatting.
**Price history (last 12 months):** not checked (no pricing page).

**Scenarios (CALCULATED):** S1-S3: software free; cost = model API tokens (see L7) + host. S4: $0 software + API tokens; no seat price.

## Sources
- https://openclaw.ai (2026-12-08)
- https://openclaw.ai/enterprise (2026-12-08)
- https://api.github.com/repos/openclaw/openclaw/license (2026-12-08)
- https://github.com/openclaw/openclaw (README, 2026-12-08) — primary
- https://github.com/openclaw/openclaw/blob/main/LICENSE (2026-12-08) — primary
- https://github.com/openclaw/openclaw/blob/main/SECURITY.md (2026-12-08) — primary
- https://github.com/openclaw/openclaw/releases (2026-12-08) — primary
- https://openclaw.ai (2026-12-08) — primary
- https://docs.openclaw.ai/start/lore (2026-12-08, name history) — primary
- https://docs.openclaw.ai/gateway/security — failed (UNVERIFIED)
