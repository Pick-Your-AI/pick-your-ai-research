---
title: Apple Intelligence
layer: L1
also_layers: []
role: app
operated_by: hybrid
license: proprietary
maturity: GA with Siri AI in beta on iOS/macOS 27 (https://www.apple.com/apple-intelligence/, 2026-12-08)
vendor: Apple
---
# Apple Intelligence
Apple Intelligence is Apple's OS-level assistant layer for iPhone, iPad, Mac, Watch and Vision Pro: Siri (now "Siri AI"), Writing Tools, Visual Intelligence, Image Playground, Genmoji, Live Translation and Shortcuts actions. It runs partly on-device and partly on Apple's Private Cloud Compute (PCC) servers, so operation is hybrid. It is not a model API or a chat website; the underlying Apple Foundation Models are L9 artifacts and the Foundation Models framework is a developer SDK (mention only).

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: Apple Foundation Models on device and in PCC; optional ChatGPT extension
- Surface kinds: OS-level assistant, voice, a dedicated Siri app, CarPlay, camera (Visual Intelligence)
- Models: mostly Apple's own; ChatGPT as third-party extension; developers can plug Claude/Gemini/MLX into the Foundation Models framework (developer-facing, not the Siri assistant)
- Extensibility: App Intents (apps expose actions to Siri); MCP not mentioned
- Alternatives (same layer): [Gemini app](gemini-app.md) (Android assistant), [ChatGPT](chatgpt.md), [Microsoft Copilot](microsoft-365-copilot.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Siri AI | Beta in iOS/iPadOS/macOS/watchOS/visionOS 27; English, French, Japanese, Korean, Portuguese, Spanish; not initially in EU on iOS/iPadOS/watchOS; conversations, personal context, app actions, Siri app, CarPlay | VERIFIED | https://www.apple.com/apple-intelligence/ , 2026-12-08 |
| Devices | iPhone 15 Pro or later, iPhone 16+, iPad/Mac with M1 or later, Vision Pro, Watch Series 9+; Writing Tools stays on OS 26 for others | VERIFIED | https://support.apple.com/121115 (published 2026-11-05), 2026-12-08 |
| On-device vs PCC | On-device for personal context; PCC "larger server-based models"; server features have daily usage limits, paid expansion "in the future" | VERIFIED | https://www.apple.com/apple-intelligence/ ; https://support.apple.com/121115 , 2026-12-08 |
| PCC design | Stateless, no privileged runtime access, software images published for research (post dated 2024-06-10, may be outdated) | VERIFIED | https://security.apple.com/blog/private-cloud-compute/ , 2026-12-08 |
| ChatGPT | "ChatGPT extension" on iPhone, iPad, Mac, Vision Pro, where ChatGPT is available | VERIFIED (footnote only) | https://support.apple.com/121115 , 2026-12-08 |
| Foundation Models framework | Swift API to on-device and PCC models; guided generation, tool calling; extends to Claude, Gemini, MLX providers; `fm` CLI in macOS 27 | VERIFIED | https://developer.apple.com/foundation-models-framework/ , 2026-12-08 |
| App Intents | Apps expose content and actions to Siri AI; on-screen awareness API | VERIFIED | https://developer.apple.com/apple-intelligence/ , 2026-12-08 |

## Limits and gotchas
- Gemini-powered Siri: not found in any page read (UNVERIFIED, not "absent").
- The Foundation Models API reference page rendered empty; the how-to-enable-Siri-AI support article (127893) was not read.
- Regional and language restrictions; storage up to 14 GB.

## Run it locally?
Partly: on-device models run locally on supported Apple hardware; heavier requests go to PCC. Not self-hostable.

## Pricing
Checked 2026-12-08 · pricing page: none (a bundled OS feature with no price list); terms: https://www.apple.com/apple-intelligence/ and https://support.apple.com/121115
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Apple Intelligence features (on-device and Private Cloud Compute) | system AI features and Siri AI | no subscription price found on the pages read; bundled with the OS on supported hardware | hardware-gated, see Tier gates | VERIFIED (absence of a price on these pages) | https://www.apple.com/apple-intelligence/ , 2026-12-08 |
| Developer use of on-device models | Foundation Models framework calls | "Any app can tap into the on-device models that power Apple Intelligence, and the features you build work offline. And it's all at no cost per request." | per request: $0 | VERIFIED | https://www.apple.com/apple-intelligence/ , 2026-12-08 |
| Server-side feature usage (daily limit) | uses of Siri AI, Intelligent Photo Editing Tools, Image Playground, "AFM 3 Cloud models in Shortcuts" | "Certain Apple Intelligence features that rely on server-side models are subject to daily usage limits ... Daily limits may vary by feature, request complexity, system demand, system policies, and other factors. Expanded access to such features will be available for a fee in the future." Fee: not announced | daily; no number published | VERIFIED (limit exists) / UNVERIFIED (numbers, future fee) | https://www.apple.com/apple-intelligence/ (footnote), 2026-12-08 |
| ChatGPT extension | requests handed to OpenAI's ChatGPT | "Integration with ChatGPT is available only in regions where the ChatGPT app and service is available." Charge for ChatGPT use via Apple: not stated on pages read; ChatGPT account tiers: see [ChatGPT](chatgpt.md) | n/a | VERIFIED (availability) / UNVERIFIED (fee) | https://support.apple.com/121115 , 2026-12-08 |

**Modifiers:** none (no tokens metered for users). Private Cloud Compute: no separate charge stated; the only stated limit is the "daily usage limits" above.
**Free tier and credits:** all included with the device; no credits.
**Tier gates:** hardware. Siri AI (English) page footnote lists "iPhone 18 Pro, iPhone 18 Pro Max, iPhone Duo, iPhone 17 Pro, iPhone 17 Pro Max, iPhone Air, iPad models with M4 and later and at least 12GB of unified memory, Mac models with M3 and later and at least 12GB of unified memory, and Apple Vision Pro (M5)"; the broader device list is on https://support.apple.com/121115 (iPhone 15 Pro or later, M1+ iPad/Mac, per this wiki's Capabilities row). Also language/region gates (not initially in the EU on iOS/iPadOS/watchOS), age 13+ for Siri AI. No plan tiers, SSO or admin controls on the pages read.
**Limits that act like prices:** unpublished daily limits on server-side features; "Usage limits may apply" on Siri AI, Visual Intelligence, writing and Shortcuts features.
**Idle / hidden costs:** device purchase (hardware requirement); on-device model storage (up to 14 GB per the Limits section above).
**Price history (last 12 months):** not checked (no pricing page; the "fee in the future" wording is new information, earlier wording not compared).

Scenarios (CALCULATED): S1-S3 = n/a (not an agent platform; no metered billing; S3 impossible within unpublished daily limits). S4 = n/a as seats; 10 people each need supported hardware (cost not stated); software $0.

## Sources
- https://www.apple.com/apple-intelligence/ (accessed 2026-12-08, footnotes)
- https://support.apple.com/121115 (accessed 2026-12-08)
- https://www.apple.com/apple-intelligence/ (2026-12-08)
- https://support.apple.com/121115 (2026-12-08)
- https://security.apple.com/blog/private-cloud-compute/ (2026-12-08)
- https://developer.apple.com/foundation-models-framework/ (2026-12-08)
- https://developer.apple.com/apple-intelligence/ (2026-12-08)
