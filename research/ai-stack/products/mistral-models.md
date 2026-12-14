---
title: Mistral models
layer: L9
also_layers: []
role: model
operated_by: hybrid
license: mixed (many open-weight under Apache-2.0; some under other licences; some API-only)
maturity: GA (lineup per vendor docs, 2026-12-08)
vendor: Mistral AI
---
# Mistral models
Mistral AI's model lineup: general LLMs (Large, Medium, Small, Ministral), code (Codestral, Devstral), reasoning (Magistral), OCR, speech (Voxtral) and embeddings. Some weights are open, some are API-only. The family is NOT the hosted service: that is [Mistral API](mistral-api.md) (L7).

## Where it sits
- Layer: [L9 Model artifact](../layers/l9-model-artifact.md)
- Served by: [Mistral API](mistral-api.md), [Vertex AI](vertex-ai.md) and other clouds (not checked)
- Weights from: [Hugging Face Hub](hugging-face-hub.md) (`mistralai` org); run with [vLLM](vllm.md), [llama.cpp](llama-cpp.md)
- Alternatives (same layer): [Qwen](qwen.md), [Llama](llama-models.md), [Gemma](gemma.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Featured models | Mistral Large 4 (v 26.10), Mistral Small 4 (v 26.03), OCR 4.1, Voxtral Mini Transcribe 3, Voxtral Mini TTS 3 | VERIFIED | https://docs.mistral.ai/getting-started/models/ (2026-12-08) |
| Other families | Mistral Medium 3.5, Ministral 3 (3B/8B/14B), Devstral 2, Magistral, Codestral, Pixtral, Leanstral | VERIFIED | same, 2026-12-08 |
| Large 4 positioning | "Most capable model for agentic coding and cybersecurity" | MARKETING | same, 2026-12-08 |
| Large 4 weights | `mistralai/Mistral-Large-4-1T-A52B` on HF (1T total, 52B active by name); licence tag "other" (exact terms unread) | VERIFIED (listing) | https://huggingface.co/api/models?search=Mistral-Large-4 (2026-12-08) |
| Apache-2.0 models | Mistral-Small-4-119B-2603, Leanstral-1.5-119B-A6B, Mistral-Large-3-675B-2512, Ministral-3-14B tagged apache-2.0 | VERIFIED | https://huggingface.co/api/models?author=mistralai (2026-12-08) |
| Third-party models | Docs also list DeepSeek V4.1 Flash and Z.ai GLM models, labelled third-party open weight | VERIFIED | https://docs.mistral.ai/getting-started/models/ (2026-12-08) |
| Context window, pricing | unknown (per-model cards not read) | UNVERIFIED | same |

## Limits and gotchas
- Licence varies per model: Apache-2.0 for many, "other" for Large 4. Read each model card; do not assume the family is Apache-2.0.
- Older models (Mistral 7B, Mixtral, Large 1 to 2.1) remain in the catalogue; deprecation status not checked (see the "Model lifecycle policy" page).
- The models page mixes Mistral's own models with third-party ones.
- Which models are API-only vs open-weight: only inferable from HF presence; not stated in what I read.

## Run it locally?
Small models (Ministral 3, Small 4) yes, via vLLM or llama.cpp. Large 4 (1T parameters) needs a large multi-GPU server.

## Pricing
Checked 2026-12-08 · pricing page: https://docs.mistral.ai/inference/pricing (hosted rates); for L9 artifacts the licence is the price. Full hosted rate list and modifiers: [Mistral API](mistral-api.md).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| licence - Mistral Small 4, Ministral 3 (3B/8B/14B, instruct + reasoning), Mistral-Multimodal-Embed-1B, Devstral-Small-2-24B, Mixtral-8x7B-Instruct-v0.1, Mistral-7B-Instruct-v0.2, Leanstral | right to download, run, modify, sell | Apache-2.0 (free, no royalty; Hugging Face tag `license:apache-2.0`; docs list "Licence: Apache 2.0" for Mistral Small 4) | none | VERIFIED | https://huggingface.co/api/models?author=mistralai (accessed 2026-12-08); https://docs.mistral.ai/inference/model-selection |
| licence - Mistral Large 4 (1T-A52B) | same | "Mistral Ecosystem Open-Weight License ... a modified version of the MIT license": free to "use, copy, modify, merge, publish, distribute, sublicense, and/or sell"; copyright notice must be kept | see Tier gates | VERIFIED | https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/raw/main/LICENSE (accessed 2026-12-08) |
| licence - Mistral-Medium-3.5-128B, Devstral-2-123B-Instruct-2512 | same | Hugging Face tag `license:other`; licence text not read | unknown | UNVERIFIED (tag only) | https://huggingface.co/api/models?author=mistralai |
| licence - OCR 4.1 | API-only product | docs licence field: "Premier" (weights not offered; hosted per-page rate in the API page) | per 1,000 pages: `$4 /1000 Pages` | VERIFIED | https://docs.mistral.ai/inference/model-selection; https://docs.mistral.ai/inference/pricing |
| hosted tokens - Mistral Large 4 (Mistral API) | prompt / cached / generated | `$0.7` input, `$0.07` cached input, `$2.1` output per 1M tokens | per token | VERIFIED | https://docs.mistral.ai/inference/pricing |
| hosted tokens - Ministral 3 (3B) (small) | prompt / generated | `$0.1` input, `$0.1` output per 1M tokens | per token | VERIFIED | same |
| self-host cost | GPU time | not a Mistral charge; real cost is the GPU (see [L14](../layers/l14-compute-infrastructure.md)); Large 4 is "1T-A52B" (one trillion total parameters, 52B active per the repo name) so needs a multi-GPU node | n/a | CALCULATED from repo name only | HF repo id |

**Modifiers:** Hosted-API modifiers (batch 50%, cache up to 90% off, regional +10%) are on [Mistral API](mistral-api.md). Quantised variants (NVFP4, FP8, BF16, ONNX) exist as separate repos and inherit the base licence tag; they reduce VRAM, not licence cost.

**Free tier and credits:** none for weights (download is free; Apache-2.0 repos are not gated: `"gated": false` on the Multimodal-Embed repo). Free self-use of Large 4 for internal use (below).

**Tier gates:** Mistral Ecosystem Open-Weight License, verbatim conditions: "2. If the Licensee or any of its affiliates operates a Model as a Service business, the Licensee must enter into a separate commercial license with Mistral before using the Model or its derivative works for any commercial purpose." "Model as a Service" means "giving a third party access to the Model or its derivative works for inference or post-training by any means (for instance via API or hosted endpoints), in a manner that allows such third party to exercise meaningful control over the inputs, parameters, or training data." Exempt: "(a) end-user products with model capabilities solely embedded within specific features or harnesses, or (b) mere relaying of requests to models hosted by others"; and section 3: "(a) internal use ... any use that does not make the Model or its derivative works available to third parties; or (b) any use of the Model accessed through Mistral's official products". No revenue or MAU threshold, no naming/attribution beyond keeping the notice, no acceptable-use policy appears in the licence text (none found). Separate commercial licence price: contact Mistral (contact sales). The mistral.ai FAQ also says "open-weight models (e.g., Mistral 7B) are Apache 2.0 licensed for research/individual use; while commercial deployments require a Mistral license" which conflicts with the Apache-2.0 tag on the repos (flagged; repo tags and LICENSE are the primary evidence).

**Limits that act like prices:** none for weights; hosted limits are on the API page.

**Idle / hidden costs:** self-hosting GPU idle time is yours; Large 4 weights need very large GPU memory (1T parameters); hosts that resell it must buy the commercial licence.

**Price history (last 12 months):** VERIFIED-ARCHIVE, input / output per 1M tokens: 2025-12-09 | Large 3 $0.5 / $1.5; Medium 3 $0.4 / $2 | http://web.archive.org/web/20251209011005/https://mistral.ai/pricing ; 2026-06-10 | Medium 3.5 $1.5 / $7.5 replaces Medium 3; Small 4 $0.1 / $0.3; Large 3 unchanged | http://web.archive.org/web/20260610205726/https://mistral.ai/pricing ; 2026-08-13 (docs.mistral.ai/inference/pricing) | Small 4 $0.15 / $0.6, Medium 3.5 $1.5 / $7.5, Large 3 $0.5 / $1.5 | http://web.archive.org/web/20260813151414/https://docs.mistral.ai/inference/pricing . Small 4 $0.1 / $0.3 -> $0.15 / $0.6 is read across two different pages (probable, not certain). Large 4 ($0.7 / $2.1 today) not on any archived page read. See [mistral-api](mistral-api.md). Licence history: Mistral Large 3 repos (Dec 2025) are tagged Apache-2.0 while Large 4 (created 2026-09-30) is `license:other` (Mistral Ecosystem Open-Weight) - a tightening for hosts, from HF repo tags (VERIFIED tags).

## Sources
- https://docs.mistral.ai/getting-started/models/ (accessed 2026-12-08)
- http://web.archive.org/web/20251209011005/https://mistral.ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260610205726/https://mistral.ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260813151414/https://docs.mistral.ai/inference/pricing (Wayback, accessed 2026-12-08)
- https://huggingface.co/api/models?author=mistralai&sort=lastModified (accessed 2026-12-08)
- https://huggingface.co/api/models?search=Mistral-Large-4 (accessed 2026-12-08)
- https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/raw/main/LICENSE (accessed 2026-12-08)
- https://docs.mistral.ai/inference/pricing (accessed 2026-12-08)
- https://docs.mistral.ai/inference/model-selection (accessed 2026-12-08)
