---
title: Voice agent frameworks compared (L3)
layer: L3
---
# Voice agent frameworks compared (L3)

Open-source frameworks for realtime voice (and video) agents: they move audio between a user and a chain of speech-to-text,
LLM and text-to-speech services (or one speech-to-speech model), and handle turn-taking and interruptions. Both sit on
[L3](../layers/l3-orchestration-framework.md); each vendor also runs a hosted service (LiveKit Cloud, Pipecat Cloud),
named here as plain text only. The model services they call are on [L7](../layers/l7-model-api-gateway.md).

All cells come from the product pages (sources with access date 2026-12-08 there).

| | [LiveKit Agents](../products/livekit-agents.md) | [Pipecat](../products/pipecat.md) |
|---|---|---|
| vendor | LiveKit | Daily |
| languages | Python; Node.js/TS (separate repo) | Python |
| license | Apache-2.0; turn-detection models under LiveKit Model License | BSD-2-Clause |
| core abstraction | agent joins a LiveKit room as a participant; session with STT/LLM/TTS or realtime model | pipeline of processors passing typed frames |
| transport | WebRTC via LiveKit server (self-host or LiveKit Cloud); SIP telephony | Daily WebRTC, SmallWebRTC, LiveKit, WebSocket, WhatsApp, local; telephony serializers (Twilio, Telnyx, Plivo, Exotel, Genesys, Vonage) |
| speech-to-speech models | OpenAI Realtime, Gemini Live and others via plugins | AWS Nova Sonic, Azure Voice Live, Gemini Live, Grok Voice Agent, OpenAI Realtime, Ultravox and others |
| turn detection | semantic end-of-turn model (transformer) | VAD / smart-turn not verified on the page |
| multi-agent | handoff between agents in one session | handoff, parallel fan-out, shared bus; Pipecat Flows for structured conversations |
| MCP | yes (README: native MCP support) | client (`pipecat-ai[mcp]`) |
| A2A | unknown | unknown |
| state | per-session in the worker; durable storage unknown | Pipecat Flows state |
| hosted option | LiveKit Cloud (agent hosting) | Pipecat Cloud |
| latest stable (date) | Python 1.9.1 (2026-12-02) | v1.18.0 (2026-12-05) |

## How to read this
- **Transport coupling.** LiveKit Agents needs a LiveKit server (open source or Cloud) as its media layer. Pipecat is
  transport-neutral and can even use LiveKit rooms as a transport; its best-documented path is Daily's WebRTC.
- **Licences.** Both frameworks are permissive, but LiveKit's turn-detection model has its own model licence.
- **Both release fast** (minor versions monthly or faster) and change provider defaults between versions; pin them.

## Related
General-purpose agent loops on the same layer: [agent SDKs compared](agent-sdks.md). The OpenAI Agents
SDK also has realtime/voice agents ([OpenAI Agents SDK](../products/openai-agents-sdk.md)).
