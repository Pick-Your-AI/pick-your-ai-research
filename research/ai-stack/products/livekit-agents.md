---
title: LiveKit Agents
layer: L3
also_layers: []
role: sdk-framework
operated_by: hybrid
license: open-source (Apache-2.0; turn-detection models under LiveKit Model License)
maturity: GA
vendor: LiveKit
---
# LiveKit Agents
LiveKit Agents is an open-source framework (Python, plus a separate Node.js/TypeScript SDK) for building realtime voice and multimodal agents that join a LiveKit room as a programmable participant. Developers use it for voice assistants, phone agents and avatar agents. It is the agent loop and plugin layer only; the WebRTC media server (LiveKit server) and the hosted LiveKit Cloud are separate products.

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Runs on: LiveKit server (self-hosted or LiveKit Cloud) for WebRTC transport; model providers via [L7](../layers/l7-model-api-gateway.md) (e.g. [OpenAI API](openai-api.md), [Gemini API](gemini-api.md))
- Deploys to: self-hosted workers, or LiveKit Cloud agent hosting (plain text; the hosted product is not covered here)
- Speaks: [MCP](mcp.md), function tools
- Alternatives (same layer): [Pipecat](pipecat.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages / how you build | Code only. Python (`livekit/agents`) and Node.js (`livekit/agents-js`). | VERIFIED | https://github.com/livekit/agents (2026-12-08) |
| Pipeline modes | Mix any STT, LLM, TTS, or a realtime speech-to-speech API (e.g. OpenAI Realtime, Gemini Live) per agent; a session can switch models. | VERIFIED | https://github.com/livekit/agents (2026-12-08) |
| Turn detection | Semantic end-of-turn detection using a transformer model; release 1.9.1 retains 0.5 s of audio before speech for endpointing. | VERIFIED | https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.1 (2026-12-08) |
| Transport / telephony | WebRTC via LiveKit server (OSS, self-hostable, or LiveKit Cloud); phone calls via LiveKit's SIP/telephony stack. | VERIFIED | https://github.com/livekit/agents (2026-12-08) |
| MCP / A2A | README states native MCP support (tools from MCP servers). A2A: not found in sources read — unknown. | VERIFIED (MCP); unknown (A2A) | https://github.com/livekit/agents (2026-12-08) |
| Multi-agent pattern | Handoff between agents in one session (README "Multi-agent handoff" example); no graph engine. | VERIFIED | https://github.com/livekit/agents (2026-12-08) |
| Model-agnostic | Provider plugins for many STT/LLM/TTS/realtime vendors; 1.9.1 notes OpenAI, Google, Groq, xAI, Hume, Fish Audio and others, plus LiveKit Inference. LLM `FallbackAdapter` with optional `first_token_timeout`. | VERIFIED | https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.1 (2026-12-08) |
| State / persistence | Per-session conversation state in the worker; durable storage is the developer's job — not documented in sources read (unknown). | UNVERIFIED | — |
| Latest version | Python `livekit-agents` 1.9.1, published 2026-12-02. Node: latest GitHub release seen was a plugin tag (`@livekit/agents-plugin-livekit@1.11.1`, 2026-12-02); core Node version unknown. | VERIFIED | https://github.com/livekit/agents/releases ; https://github.com/livekit/agents-js/releases (2026-12-08) |

## Limits and gotchas
- Two licences: the framework is Apache-2.0, but the LiveKit turn-detection models use the LiveKit Model License (README, 2026-12-08); read it before commercial redistribution.
- Realistic production use needs a LiveKit server (or Cloud) for WebRTC; the agent process alone is not a transport.
- Provider defaults change between minor releases (1.9.1 changed OpenAI Realtime, Groq and xAI defaults); pin versions.
- Node and Python SDKs live in separate repos and may differ in feature parity (not compared here).
- Release tag naming is per-package, so "latest release" in the Node repo can be a plugin.

## Run it locally?
Yes. `pip install livekit-agents` plus provider plugins, and run against a local `livekit-server` (open source) or LiveKit Cloud. Provider API keys are needed for STT/LLM/TTS.

## Pricing
Checked 2026-12-08 · pricing page: https://livekit.io/pricing (plain-text version https://livekit.io/pricing.md, canonical https://livekit.com/pricing)
Software: LiveKit Agents framework is free and open source (Apache-2.0; turn-detection models under LiveKit Model License). Priced offering: LiveKit Cloud (hosted agents, media transport, telephony, inference). US list prices.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Agent session minutes | time an agent hosted on LiveKit Cloud is connected in a session | Build "1,000 minutes included"; Ship "5,000 minutes included (then $0.01 per min)"; Scale "50,000 minutes included (then $0.01 per min)" | per minute; rounding not stated | VERIFIED | https://livekit.io/pricing.md (2026-12-08) |
| WebRTC minutes | end-user (and self-hosted agent) participant connection time | Build "5,000 minutes included"; Ship "150,000 minutes included (then $0.0005 per min)"; Scale "1.5M minutes included (then $0.0004 per min)" | per participant-minute; "Self-hosted agents count against WebRTC participant minutes." | VERIFIED | same |
| Downstream data transfer | bandwidth out | Build "50GB included"; Ship "250GB included (then $0.12 per GB)"; Scale "3TB included (then $0.10 per GB)" | per GB | VERIFIED | same |
| LiveKit Inference credits / model rates | LLM, STT, TTS calls through LiveKit | credits: Build "$2.50 in credits (~50 minutes...)", Ship "$5 in credits (~100 minutes...)", Scale "$50 in credits (~1,000 minutes ... discounted model prices)"; per-minute model rates on the page, e.g. STT Deepgram Nova-3 (Monolingual) $0.0048/min (Ship), TTS AssemblyAI TTS 1 $0.0090/min, LLM Google Gemini 3.1 Flash Lite $0.0010/min | per minute of voice per model (model tokens are L7; shown only as pointer) | VERIFIED | https://livekit.io/pricing (2026-12-08) |
| Agent session recordings | recorded session minutes | Build "1,000 minutes included"; Ship "5,000 minutes included (then $0.005 per min)"; Scale "50,000 minutes included (then $0.005 per min)" | per minute | VERIFIED | https://livekit.io/pricing.md |
| Agent observability events | traced events/entries | Build "100,000 entries included"; Ship "500,000 entries included (then $0.00003 per entry)"; Scale "5,000,000 entries included (then $0.00003 per entry)" | per entry (calculator on the page also shows "Observability $0.0100/min") | VERIFIED | same |
| Telephony | US local inbound minutes; numbers | Ship "100 minutes included (then $0.01 per min)"; numbers "1 free number (then $1.00/month per number)"; toll-free "$2.00/month per number", "$0.02 per minute" | per minute / per number | VERIFIED | same |
| Turn detection / interruption | multimodal end-of-turn and adaptive interruption model calls | Ship/Scale "$0.50 per 1,000 requests" and "$1.20 per 1,000 requests"; "Free for agents hosted on LiveKit Cloud" | per request (self-hosted agents only after "a development allowance") | VERIFIED | same |
| Plan fee | subscription | Build "$0/mo"; Ship "STARTING AT $50/mo"; Scale "STARTING AT $500/mo"; Enterprise "Custom" | monthly | VERIFIED | same |

**Modifiers:** Scale has "Inference discounts" (discounted model prices) and cheaper overages (WebRTC $0.0004 vs $0.0005, egress $0.10 vs $0.12/GB). Voice isolation: Ship "1,000 minutes included (then $0.0012/min)". Simulations: "Text simulations ... $0.02 per turn", "Audio simulations ... $0.05 per turn". Private links: Scale "$50 per private link (plus $0.10 per GB of bandwidth, limit 3 per project per region)". Twilio/WhatsApp connectors: Ship "20 concurrent calls ($0.004 per min)".
**Free tier and credits:** Build $0/mo: 1,000 agent session minutes, 5,000 WebRTC minutes, $2.50 inference credits, 1 free US number. Expiry not stated.
**Tier gates:** Cold start prevention, instant rollback, team collaboration, custom voices are Ship+; Scale adds "Role-based access", "Metrics export APIs", "Region pinning", "Private links", "Security reports / HIPAA", "Inference discounts"; Enterprise adds "SSO", "Support SLA", "Volume pricing", custom SIP domains.
**Limits that act like prices:** concurrent agent sessions: Build 5 / Ship 20 / Scale "Up to 600 (Starts at 50, request more via dashboard)"; agent deployments 1 / 2 / 4; concurrent connections 100 / 1,000 / 5,000; Inference concurrency 5 / 20 / 600.
**Idle / hidden costs:** billing is per connected session minute, not per idle deployment; WebRTC participant minutes and data transfer are additional meters on top of agent minutes; recording and observability meters bill separately when used.
**Price history (last 12 months):** (VERIFIED-ARCHIVE, raw snapshots of https://livekit.io/pricing read as text on 2026-12-08; no snapshot exists between 2026-03-09 and 2026-09-23, the later one was served from livekit.com/pricing).
- 2025-12-10 baseline | Build "$0/mo", Ship "$50/mo", Scale "$500/mo"; agent session "1,000 minutes included / 5,000 ... then $0.01 per min / 50,000 ... then $0.01 per min"; session recordings "then $0.005 per min"; observability "500,000 entries included then $0.00005 per entry" (Ship and Scale); WebRTC "150,000 minutes included then $0.0005 per min" (Ship), "1.5M ... then $0.0004 per min" (Scale); downstream "250GB included then $0.12 per GB" / "3TB included then $0.10 per GB"; local inbound "$0.01 per min"; toll-free "$0.02 per minute"; extra numbers "$1.00/month"; inference credits "$2.50 in credits (~50 minutes)" (Build), "$5 in credits" and "$50 in credits (~1,000 minutes)" | http://web.archive.org/web/20251210085340/https://livekit.io/pricing
- between 2025-12-10 and 2026-03-09 | observability "$0.00005 per entry" -> "$0.00003 per entry" (Ship and Scale; a 40% cut); inference-credit lines now say "based on model prices" and the Ship credit reads "$5 in credits (~100 minutes)"; plan fees, agent-session $0.01/min, recordings $0.005/min, WebRTC $0.0005 / $0.0004 per min, bandwidth $0.12 / $0.10 per GB and telephony rates unchanged | http://web.archive.org/web/20260309054857/https://livekit.io/pricing
- between 2026-03-09 and 2026-09-23 | no change in the rates above; new line item for a noise-cancellation / voice-focus model "1,000 minutes included then $0.0012/min" (Ship), "10,000 minutes included then $0.0012/min" (Scale); calculator now lists per-minute inference estimates (LLM $0.0014/min, STT $0.0075/min, TTS $0.0090/min) | http://web.archive.org/web/20260923063729/https://livekit.com/pricing

**Scenarios (CALCULATED; model tokens/inference excluded; assumption: self-supplied model keys, S1 = one 10-minute session with one user connected, observability events not estimated):**
- S1: agent minutes 10 × $0.01 = $0.100 (beyond allowance); WebRTC 10 min × $0.0005 = $0.005 (Ship overage; one participant). ≈ $0.105 per session + observability entries (rate $0.00003/entry; about 41 events → 41 × $0.00003 = $0.0012 if one entry per span, assumption). ≈ $0.106 ($0.100 + $0.005 + $0.00123 = $0.10623; corrected from $0.107 in lead review).
- S2: n/a (LiveKit meters voice sessions, not retrieval queries).
- S3: 6,000 sessions × 10 min = 60,000 agent minutes. Ship: $50 + (60,000 − 5,000) × $0.01 = $600; Scale: $500 + (60,000 − 50,000) × $0.01 = $600; WebRTC 60,000 min < 150,000 included → $0. Both ≈ $600/month plus model/inference. If the agent were held in a session 24/7 instead: 720 h × 60 = 43,200 min → Ship $50 + (43,200 − 5,000) × $0.01 = $432.
- S4: seats are not metered; hosted agent = S3 ≈ $600/month; the 10 people's chat/coding-agent use is not a LiveKit workload (n/a).

## Sources
- https://livekit.io/pricing and https://livekit.io/pricing.md (accessed 2026-12-08)
- https://github.com/livekit/agents (README, license section; accessed 2026-12-08)
- https://github.com/livekit/agents/releases/tag/livekit-agents%401.9.1 (accessed 2026-12-08)
- https://github.com/livekit/agents-js/releases (accessed 2026-12-08)
- https://docs.livekit.io/agents/ (linked from README; not fetched, UNVERIFIED)
- Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251210085340/https://livekit.io/pricing ; http://web.archive.org/web/20260309054857/https://livekit.io/pricing ; http://web.archive.org/web/20260923063729/https://livekit.com/pricing
