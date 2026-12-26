---
title: Genkit
layer: L3
also_layers: []
role: sdk-framework
operated_by: self-hosted
license: open-source (Apache-2.0)
maturity: GA
vendor: Google (Firebase)
---
# Genkit
Genkit is an open-source framework for building full-stack AI-powered applications, built and used in production by Google's Firebase. It provides SDKs in several languages with different stability levels and a unified interface to many model providers. Developers import it into their own server or app; it is not a hosted agent service.

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Runs on: Node.js, Go, Python or Dart runtimes; model providers at [L7](../layers/l7-model-api-gateway.md) such as [Gemini API](gemini-api.md)
- Deploys to: Firebase, Google Cloud Run, or any environment for the chosen language, "with or without Google services" (README)
- Speaks: MCP — not verified in the README text read
- Alternatives (same layer): [Google ADK](google-adk.md), [Vercel AI SDK](vercel-ai-sdk.md), [LangChain](langchain.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Languages / how you build | Code. JS/TS: production-ready; Go: production-ready; Python: Beta; Dart: Preview (README statuses). | VERIFIED | https://github.com/firebase/genkit (2026-12-08) |
| Model-agnostic | Unified interface to "hundreds of models" via plugins (Google, OpenAI, Anthropic and others named). | VERIFIED | https://github.com/firebase/genkit (2026-12-08) |
| MCP | Not seen in README text read — unknown. | UNVERIFIED | https://genkit.dev (not fetched) |
| A2A | Unknown. | UNVERIFIED | — |
| State / multi-agent | Not read — unknown. | UNVERIFIED | — |
| Observability | Production monitoring in the Firebase console (README). | VERIFIED | https://github.com/firebase/genkit (2026-12-08) |
| Licence | Apache-2.0 (LICENSE file). | VERIFIED | https://github.com/firebase/genkit/blob/main/LICENSE (2026-12-08) |
| Latest version | npm `genkit` 1.45.0 (publish date not captured). Go/Python versions unknown. | VERIFIED | https://registry.npmjs.org/genkit/latest (2026-12-08) |

## Limits and gotchas
- Stability differs by language: do not assume Python or Dart parity with JS/Go.
- Thin page: agent features (multi-agent, MCP, A2A) were not verified; read genkit.dev before relying on them.
- Best-integrated monitoring path is Firebase's console.

## Run it locally?
Yes: install the SDK for your language and a provider plugin, set an API key, and run in your own process (README quickstarts per language).

## Pricing
Checked 2026-12-08 · pricing page: none (free open-source library; no vendor price list)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Framework library (install and run in your own process) | none - nothing metered | $0 - Apache-2.0 | n/a | VERIFIED | https://api.github.com/repos/genkit-ai/genkit/license (2026-12-08) |
| Model tokens (called through this framework) | LLM calls | billed by the model vendor, see [Gemini API](gemini-api.md) | per token | n/a | linked page |
| Firebase / Google Cloud hosting if you deploy there | compute, functions | billed by Google Cloud / Firebase, not by Genkit (rates not read here) | n/a | UNVERIFIED | - |
**Modifiers:** none from the framework; batch / cache / long-context / priority modifiers belong to the model provider (billed at L7).
**Free tier and credits:** the whole library is free (Apache-2.0); no credits, no expiry.
**Tier gates:** none in the library.
**Limits that act like prices:** none from the library; rate limits are the model provider's.
**Idle / hidden costs:** Genkit has no price list of its own; deploying to Firebase or Google Cloud brings that platform's billing, which was not loaded for this page.
**Price history (last 12 months):** no price to track (free software); Wayback not checked (API unreachable from this host, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free software; model tokens billed at L7).

## Sources
- https://github.com/firebase/genkit (README; 2026-12-08)
- https://github.com/firebase/genkit/blob/main/LICENSE (2026-12-08)
- https://registry.npmjs.org/genkit/latest (2026-12-08)
1. https://api.github.com/repos/genkit-ai/genkit/license (2026-12-08)
