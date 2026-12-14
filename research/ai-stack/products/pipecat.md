---
title: Pipecat
layer: L3
also_layers: []
role: sdk-framework
operated_by: hybrid
license: open-source (BSD-2-Clause)
maturity: GA
vendor: Daily
---
# Pipecat
Pipecat is an open-source Python framework for building realtime voice and multimodal conversational agents. Audio, video and text move through a pipeline of processors as typed frames; STT, LLM, TTS, speech-to-speech and avatar services plug in as processors, and transports connect the pipeline to users. It is maintained by Daily (the WebRTC company) and used for voice assistants, phone agents and support bots. It is a library, not a hosted service; Pipecat Cloud is Daily's separate hosting product.

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Runs on: any Python host; transports such as Daily WebRTC, SmallWebRTC, WebSocket; model providers at [L7](../layers/l7-model-api-gateway.md)
- Deploys to: self-hosted, or Pipecat Cloud (Daily; plain text)
- Speaks: [MCP](mcp.md) (client)
- Alternatives (same layer): [LiveKit Agents](livekit-agents.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages / how you build | Code only, Python. | VERIFIED | https://github.com/pipecat-ai/pipecat (2026-12-08) |
| Pipeline model | Frame-based pipeline of processors; README also describes multi-agent systems with handoff, parallel fan-out and a shared bus, local or distributed. | VERIFIED | https://github.com/pipecat-ai/pipecat (2026-12-08) |
| Transports | Daily (WebRTC), FastAPI WebSocket, LiveKit (WebRTC), SmallWebRTCTransport, Vonage, WebSocket server, WhatsApp, local. Telephony serializers: Twilio, Telnyx, Plivo, Exotel, Genesys, Vonage. | VERIFIED | https://github.com/pipecat-ai/pipecat (2026-12-08) |
| Speech-to-speech and providers | README lists S2S services: AWS Nova Sonic, Azure Voice Live, Gemini Live, Grok Voice Agent, OpenAI Realtime, Rime, Ultravox, Zoom AI; separate STT/LLM/TTS tables exist (not enumerated here). | VERIFIED | https://github.com/pipecat-ai/pipecat (2026-12-08) |
| State / flows | Pipecat Flows (built in) for predefined or dynamic conversation paths with state, e.g. YAML-defined flows run by `FlowManager`. | VERIFIED | https://github.com/pipecat-ai/pipecat (2026-12-08) |
| MCP / A2A | MCP client: `pipecat/services/mcp_service.py` ("MCP client for integrating external tools with LLMs") connects over stdio, SSE or streamable HTTP and registers MCP tools as LLM functions; install extra `pipecat-ai[mcp]`. A2A: unknown. | VERIFIED (MCP, source file read by area lead); UNVERIFIED (A2A) | https://github.com/pipecat-ai/pipecat/blob/main/src/pipecat/services/mcp_service.py (2026-12-08) |
| Model-agnostic | Yes by design: many third-party services per category; no single required model vendor. | VERIFIED | https://github.com/pipecat-ai/pipecat (2026-12-08) |
| Latest version | v1.18.0, published 2026-12-05. | VERIFIED | https://github.com/pipecat-ai/pipecat/releases/latest (2026-12-08) |

## Limits and gotchas
- Python only; no official Node server SDK claim found in sources read (client SDKs exist separately; not checked).
- Latency tuning (VAD, smart turn, interruption handling) was not verified from docs in this pass; check docs.pipecat.ai before relying on specific features.
- Vendor-neutral transport, but the best-documented path is Daily's; Daily offers enterprise support (README).
- Fast release cadence (v1.18 by Dec 2026): pin versions.

## Run it locally?
Yes. Install with `uv` (README), run an example with SmallWebRTC or local transport, and supply provider API keys. No vendor service is required.

## Pricing
Checked 2026-12-08 · pricing page: https://www.daily.co/pricing/pipecat-cloud/
Software: Pipecat framework is free and open source (BSD-2-Clause). Priced offering: Pipecat Cloud by Daily (managed agent hosting, transport, telephony). US list prices. Model providers are "Billed to provider" (L7).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| agent-1x active minute | a running agent session on 0.5 vCPU / 1 GB ("Best for voice agents") | "Active $0.01 /min" | per minute | VERIFIED | https://www.daily.co/pricing/pipecat-cloud/ (2026-12-08) |
| agent-2x active minute | session on 1 vCPU / 2 GB ("Supports voice & video agents") | "Active $0.02 /min" | per minute | VERIFIED | same |
| agent-3x active minute | session on 1.5 vCPU / 3 GB | "Active $0.03 /min" | per minute | VERIFIED | same |
| Reserved agent minute | pre-warmed always-on agent instance | agent-1x "$0.0005 /min"; agent-2x "$0.0010 /min"; agent-3x "$0.0015 /min" | "Reserved agents are always-on. Billing is per reserved minute, and stops only when the reserved agent is turned off." | VERIFIED | same |
| Daily WebRTC Voice | transport for voice agents | "$0.001" shown with "Free for 1:1 voice sessions on Pipecat Cloud" | per minute | VERIFIED | same |
| Daily WebRTC Voice and Video | transport for multimodal agents | "$0.004 per participant minute" | per participant-minute | VERIFIED | same |
| SIP / PSTN telephony | phone dial-in/out | SIP "$0.003 - $0.02 per minute"; PSTN "$0.018 per minute"; "SIP Refer ... $0.20 per event" | per minute / per event | VERIFIED | same |
| Krisp VIVA | noise/voice isolation | "0 - 10k Active session minutes per month: Free"; "10k+ ... $0.0015 per minute" | per active session minute | VERIFIED | same |
| Recording | session recording | "Audio only $0.005 per minute"; "Audio & video $0.01349 per minute"; "Recording storage $0.003 per minute" (unit labels as shown) | per minute | VERIFIED | same |
| Concurrency | simultaneous sessions | "Pipecat Cloud supports unlimited concurrency." | no cap | VERIFIED | same |

**Modifiers:** reserved vs active (above); Websocket transport and Twilio telephony "Billed to provider"; "Transcoding results in additional charges ... including a higher per minute rate." Call transfers: "minutes continue to accrue for the duration of the transfer" unless SIP REFER (one-time $0.20 fee).
**Free tier and credits:** no free plan stated on the page; Krisp VIVA free for first 10k active minutes/month; 1:1 voice transport free on Pipecat Cloud.
**Tier gates:** "Enterprise Integrated Billing" (bundled inference billing) and Krisp "Enterprise Volume" are contact sales (help@daily.co); no plan tiers or SSO table on the page.
**Limits that act like prices:** none stated (unlimited concurrency).
**Idle / hidden costs:** reserved agents bill every minute until turned off even when idle; transport minutes for video are per participant; telephony is separate; the calculator also includes a "Pipecat Hosting ... $100.00" default line (reserved instances input) as an example only.
**Price history (last 12 months):** agent rates unchanged; telephony and recording lines changed (VERIFIED-ARCHIVE, raw snapshots of https://www.daily.co/pricing/pipecat-cloud/ read as text on 2026-12-08; the snapshots nearest 2026-06-08 and 2026-09-08 are dated 2026-07-26 and 2026-08-28).
- 2025-12-08 baseline | agent-1x "Active $0.01 /min", "Reserved $0.0005 /min"; agent-2x "$0.02" / "$0.0010"; agent-3x "$0.03" / "$0.0015"; Daily WebRTC voice "$0.001" with the note "Free included with Pipecat Cloud"; WebRTC voice+video "$0.004 per participant minute"; SIP "$0.005 per minute"; PSTN "$0.018 per minute"; SIP Refer "$0.20 per event"; Krisp VIVA "10k+ Active session minutes per month $0.0015 per minute"; recording "Cloud storage and processing of recordings $0.01349 per minute" | http://web.archive.org/web/20251208073316/https://www.daily.co/pricing/pipecat-cloud/
- between 2025-12-08 and 2026-02-26 | recording split: "Audio only $0.005 per minute", "Audio & video $0.01349 per minute", "Recording storage $0.003 per minute"; WebRTC voice note "Free included with Pipecat Cloud" -> "Free for 1:1 voice sessions on Pipecat Cloud"; agent, SIP ($0.005), PSTN, Krisp rates unchanged | http://web.archive.org/web/20260226202833/https://www.daily.co/pricing/pipecat-cloud/
- between 2026-02-26 and 2026-07-26 | SIP "$0.005 per minute" -> "$0.003 - $0.02 per minute" (a range; same text on today's page) | http://web.archive.org/web/20260726194328/https://www.daily.co/pricing/pipecat-cloud/
- 2026-08-28 | no change from 2026-07-26 and none to today's page in the rates compared | http://web.archive.org/web/20260828184454/https://www.daily.co/pricing/pipecat-cloud/

**Scenarios (CALCULATED; tokens/STT/TTS excluded; assumption: no reservation, 1:1 voice WebRTC transport, no telephony):**
- S1: agent-2x (1 vCPU / 2 GB, matches the S1 default): 10 min × $0.02 = $0.20 (agent-1x: 10 × $0.01 = $0.10); transport $0 (1:1 voice free). ≈ $0.20 (agent-2x) or $0.10 (agent-1x).
- S2: n/a (not a retrieval product).
- S3: 6,000 sessions × 10 min = 60,000 active min. agent-1x: 60,000 × $0.01 = $600; agent-2x: 60,000 × $0.02 = $1,200. Krisp VIVA (optional): (60,000 − 10,000) × $0.0015 = $75. A reserved always-on instance adds agent-1x 43,200 min (720 h) × $0.0005 = $21.60 (reservation semantics beyond the page text not read).
- S4: seats not metered; S4 = S3 = $600 (agent-1x) / $1,200 (agent-2x) per month.

## Sources
- https://www.daily.co/pricing/pipecat-cloud/ (accessed 2026-12-08)
- https://github.com/pipecat-ai/pipecat (README; accessed 2026-12-08)
- https://api.github.com/repos/pipecat-ai/pipecat (licence BSD-2-Clause; accessed 2026-12-08)
- https://github.com/pipecat-ai/pipecat/releases/latest (accessed 2026-12-08)
- https://docs.pipecat.ai/ (not fetched)
- Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251208073316/https://www.daily.co/pricing/pipecat-cloud/ ; http://web.archive.org/web/20260226202833/https://www.daily.co/pricing/pipecat-cloud/ ; http://web.archive.org/web/20260726194328/https://www.daily.co/pricing/pipecat-cloud/ ; http://web.archive.org/web/20260828184454/https://www.daily.co/pricing/pipecat-cloud/
