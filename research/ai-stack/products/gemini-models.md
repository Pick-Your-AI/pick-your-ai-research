---
title: Gemini models (Google)
layer: L9
also_layers: []
role: model
operated_by: provider-managed
license: proprietary
maturity: GA (Gemini 4 lineup per vendor docs, 2026-12-08)
vendor: Google
---
# Gemini models (Google)
Gemini is Google's proprietary, API-only multimodal model family. It is NOT the API or the app: those are the [Gemini API](gemini-api.md) (L7) and the [Gemini app](gemini-app.md) (L1). Google's open-weight family is separate: [Gemma](gemma.md).

## Where it sits
- Layer: [L9 Model artifact](../layers/l9-model-artifact.md)
- Served by: [Gemini API](gemini-api.md), [Vertex AI](vertex-ai.md)
- Used by: [Gemini app](gemini-app.md)
- Alternatives (same layer): [Claude](claude-models.md), [GPT](gpt-models.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Current generation | Gemini 4: Carbon, Neon, Hydrogen, Live, Live Translate | VERIFIED | https://ai.google.dev/gemini-api/docs/models (2026-12-08) |
| Model codes | `gemini-4-carbon`, `gemini-4-neon`, `gemini-4-hydrogen`, `gemini-4-live`, `gemini-4-live-translate` | VERIFIED | same, 2026-12-08 |
| Context / output | Carbon, Neon, Hydrogen: 1M tokens context, max output "64K / 1M tokens"; Live 128K; Live Translate 16K | VERIFIED | same, 2026-12-08 |
| Modalities | Text, image, audio, video, documents (PDF, Office, OpenDocument) in for Carbon/Neon/Hydrogen | VERIFIED | same, 2026-12-08 |
| Positioning | Carbon strongest reasoning; Neon fast frontier-level; Hydrogen everyday, efficient | MARKETING | same, 2026-12-08 |
| Previous generation | Gemini 3.8 Flash, 3.6 Flash, 3.5 / 3.1 Flash-Lite, TTS, Nano Banana image models | VERIFIED | same, 2026-12-08 |
| Open weights? | No | VERIFIED (absence) | same, 2026-12-08 |

## Limits and gotchas
- `gemini-4-argon` is deprecated; from December 15, 2026 requests auto-route to `gemini-4-carbon` at Carbon rates. (VERIFIED, same page.)
- The page says max output "64K / 1M tokens"; the meaning of the two figures (mode-dependent?) is unclear.
- Pricing not read.

## Run it locally?
No. API-only; use the Gemini API or Vertex AI. For local use see [Gemma](gemma.md).

## Pricing
Checked 2026-12-08 · pricing page: https://ai.google.dev/gemini-api/docs/pricing

Proprietary, no weights: the licence is Google's API terms; price = tokens. Rates below are Gemini Developer API paid tier, USD per 1M tokens, Standard. Full modifier and tool list (Batch, Flex, Priority, grounding, caching storage) on [Gemini API](gemini-api.md); Google Cloud rates on [Vertex AI](vertex-ai.md).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| input / output tokens - Gemini 4 Carbon | prompt / generation incl. thinking | $4.00 / 1M input tokens; $20.00 / 1M output tokens; cache $0.20 / 1M | per token; no Free tier | VERIFIED | https://ai.google.dev/gemini-api/docs/pricing (2026-12-08) |
| input / output tokens - Gemini 4 Neon | same | $3.00 / 1M input tokens; $15.00 / 1M output tokens; cache $0.15 / 1M | per token; no Free tier | VERIFIED | same |
| input / output tokens - Gemini 4 Hydrogen | same | $1.50 / 1M input tokens; $7.50 / 1M output tokens; cache $0.075 / 1M | per token; Free tier available | VERIFIED | same |
| Gemini 4 Live (audio) | real-time audio | $0.75 / 1M text input tokens, "$3.00 or $0.005/min (audio)" input; $4.50 / 1M text output, "$12.00 or $0.018/min (audio)" output | tokens or minutes | VERIFIED | same |
| Gemini 4 Live Translate | speech translation | "$3.50 or $0.0053/min" audio input; "$21.00 or $0.0315/min" audio output | per token or per minute | VERIFIED | same |

**Modifiers:** Batch and Flex 50 percent of Standard (Carbon $2.00 / $10.00); Priority 1.8x (Carbon $7.20 / $36.00). See [Gemini API](gemini-api.md).
**Free tier and credits:** Hydrogen and Live have a Free tier (content used to improve Google products); Carbon and Neon "not available on the Free tier". VERIFIED.
**Tier gates:** paid tier required for Carbon/Neon, caching and Batch.
**Limits that act like prices:** usage tiers by prepay ($5 / $100 / $1,000) - see [Gemini API](gemini-api.md).
**Idle / hidden costs:** thinking tokens are billed as output; Gemini 4 Argon requests route to Carbon at Carbon rates from 2026-12-15 ($4.00 / $20.00 vs. Argon's earlier listed price, which is the same $4.00 / $20.00 on the page). VERIFIED.
**Price history (last 12 months):** previous-generation Flash models (3.8 Flash, 3.6 Flash) show doubling on 2027-01-01 (e.g. $0.75 -> $1.50 / 1M input). VERIFIED-ARCHIVE (https://ai.google.dev/gemini-api/docs/pricing, paid tier, per 1M tokens): 2025-12-09 | flagship Gemini 3 Pro Preview $2.00 input (prompts up to 200k) / $4.00 (>200k); Gemini 2.5 Pro $1.25 / $2.50 (>200k); Gemini 2.5 Flash-Lite $0.10 input (text/image/video) | http://web.archive.org/web/20251209031712/https://ai.google.dev/gemini-api/docs/pricing . 2026-03-08 | Gemini 3.1 Pro Preview $2.00 / $4.00 (>200k) input, output $12.00 / $18.00 (>200k); "Gemini 3 Pro Preview is deprecated and will be shut down March 9, 2026"; Gemini 3.1 Flash-Lite Preview listed | http://web.archive.org/web/20260308060347/https://ai.google.dev/gemini-api/docs/pricing . 2026-09-09 | Gemini 3.8 Flash $0.75 input "through ..." (same introductory-then-doubling pattern as today); Gemini 3.5 Flash $1.50 input; Gemini 3.5 Flash-Lite $0.30 input; Gemini 2.5 Flash-Lite $0.10 input (unchanged); Gemini 4 models not listed | http://web.archive.org/web/20260909032251/https://ai.google.dev/gemini-api/docs/pricing . Gemini 4 Carbon / Neon / Hydrogen (today's rows) were not on the 2026-09-09 page; listing date after 2026-09-09 not determinable. 2026-06-08: no snapshot exists. No change found in Flash-Lite input rates ($0.10 and $0.30) between snapshots.

## Sources
- https://ai.google.dev/gemini-api/docs/models (accessed 2026-12-08)
- http://web.archive.org/web/20251209031712/https://ai.google.dev/gemini-api/docs/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260308060347/https://ai.google.dev/gemini-api/docs/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260909032251/https://ai.google.dev/gemini-api/docs/pricing (Wayback, accessed 2026-12-08)
- https://ai.google.dev/gemini-api/docs/pricing (accessed 2026-12-08)
- https://ai.google.dev/gemini-api/docs/models/gemini-4-carbon (accessed 2026-12-08)
