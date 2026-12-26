---
title: Gemma (Google open-weight)
layer: L9
also_layers: []
role: model
operated_by: hybrid
license: open-weight (Gemma 4: Apache-2.0 per Google's license page; earlier generations: Gemma Terms of Use)
maturity: GA (Gemma 4 docs, 2026-12-08)
vendor: Google
---
# Gemma (Google open-weight)
Gemma is Google DeepMind's family of open-weight models, built separately from the proprietary [Gemini models](gemini-models.md). It is a set of downloadable weights, not a service: you run it yourself or through an API that hosts it (the [Gemini API](gemini-api.md) and Google Cloud are listed as serving options).

## Where it sits
- Layer: [L9 Model artifact](../layers/l9-model-artifact.md)
- Distributed via: Kaggle and [Hugging Face Hub](hugging-face-hub.md)
- Loaded by (L8): [Ollama](ollama.md), [llama.cpp](llama-cpp.md), [MLX-LM](mlx-lm.md), [vLLM](vllm.md), [SGLang](sglang.md) (all listed in the Gemma docs navigation)
- Alternatives (same layer): [Llama](llama-models.md), [Qwen](qwen.md), [Mistral](mistral-models.md), [DeepSeek](deepseek-models.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Current generation | Gemma 4; previous Gemma 3, Gemma 2, Gemma 3n | VERIFIED | https://ai.google.dev/gemma/docs/core (2026-12-08) |
| Sizes | 2B and 4B effective (edge); 31B dense; 26B MoE; 12B unified encoder-free multimodal | VERIFIED | same, 2026-12-08 |
| Variants | DiffusionGemma, FunctionGemma, EmbeddingGemma, PaliGemma, ShieldGemma, CellGemma, others | VERIFIED | https://ai.google.dev/gemma/docs (2026-12-08) |
| Licence | Page "Gemma 4 license" shows the Apache License 2.0 text | VERIFIED | https://ai.google.dev/gemma/docs/gemma_4_license (2026-12-08) |
| Older licence | Separate "Terms of use" and archived terms pages (2024 versions); not read | UNVERIFIED | https://ai.google.dev/gemma/docs (2026-12-08) |
| Where to get | Kaggle, Hugging Face | VERIFIED | https://ai.google.dev/gemma/docs/core (2026-12-08) |
| Run / serve | Ollama, llama.cpp, LM Studio, MLX, Transformers, Keras, LiteRT-LM; vLLM, SGLang, Gemini API, Google Cloud | VERIFIED (docs nav) | https://ai.google.dev/gemma/docs (2026-12-08) |
| Context window | unknown (model card not read) | UNVERIFIED | https://ai.google.dev/gemma/docs (2026-12-08) |

## Limits and gotchas
- The licence changed: Gemma 4 appears under Apache-2.0, while Gemma 1 to 3 used Google's custom Gemma Terms of Use with a prohibited-use policy. Check the licence of the exact generation you download.
- Docs mention "responsible commercial use" and a Prohibited Use page; I did not read whether it still applies to Gemma 4.
- Gemma is not Gemini; Gemini weights are not published.

## Run it locally?
Yes. The 2B/4B models target phones and browsers; 12B to 31B fit a workstation or single GPU (memory table not read). Ollama and llama.cpp are the quickest routes.

## Pricing
Checked 2026-12-08 · pricing page: https://ai.google.dev/gemma/terms (licence terms) and https://ai.google.dev/gemini-api/docs/pricing (hosted price)

Free to download; the licence is the price. Two licences coexist - check the generation you use.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Gemma 4 weights licence | right to use, modify, redistribute | $0 - Apache License 2.0 (page "Apache License 2.0": "Apache License Version 2.0, January 2004"); the Gemma Terms of Use page says "For Gemma 4 terms, see the Gemma 4 license." | none | VERIFIED | https://ai.google.dev/gemma/docs/gemma_4_license (2026-12-08) |
| Gemma 1 to 3 weights licence | same, older generations | $0 - Gemma Terms of Use (custom, NOT Apache; last modified April 1, 2026) | none | VERIFIED | https://ai.google.dev/gemma/terms (2026-12-08) |
| Gemma 4 on the Gemini API (hosted) | input / output tokens | Free tier "Free of charge"; Paid Tier "Not available" for input, output, caching, tuning and grounding | per token (free only) | VERIFIED | https://ai.google.dev/gemini-api/docs/pricing (2026-12-08) |
| Gemma on Vertex / Model Garden | managed hosting | no Gemma row on the Vertex first-party or partner pricing pages read; self-deploy cost = the GPU underneath (see [L14](../layers/l14-compute-infrastructure.md)) | per GPU-hour | UNVERIFIED | https://cloud.google.com/vertex-ai/generative-ai/pricing (2026-12-08) |

**Modifiers:** none for the weights (no usage meter; hosted modifiers are on the [Gemini API](gemini-api.md) page). Licence terms (Gemma Terms of Use, Gemma 1-3): commercial use is allowed - no fee, revenue or MAU threshold found in the text read. Redistribution of Gemma or Model Derivatives requires: include the use restrictions "as an enforceable provision" in your own terms, give recipients a copy of the Agreement, mark modified files, and ship a Notice file: "Gemma is provided under and subject to the Gemma Terms of Use found at gemma.ai/resources/terms" (not needed for Hosted Service distribution). "Model Derivatives" includes distillation and models trained on Gemma's synthetic Outputs. "Google claims no rights in Outputs." Google "reserves the right to restrict (remotely or otherwise) usage ... that Google reasonably believes are in violation". "Google may update Gemma from time to time." VERIFIED.
**Free tier and credits:** weights free; Gemini API free tier for Gemma 4 (limits not extracted, UNVERIFIED).
**Tier gates:** Prohibited Use Policy (gemma.ai/resources/prohibited_use_policy) is "incorporated by reference" into the Gemma Terms of Use; its text was not read (UNVERIFIED). Gemma 4 under Apache-2.0 carries no such policy in the licence text itself (the Apache text was not read in full beyond its header).
**Limits that act like prices:** none found; running cost is your hardware (small models fit a phone or single GPU per the docs; memory table not read).
**Idle / hidden costs:** self-hosting means GPU-hours, storage and egress you pay elsewhere; Gemma 1-3 downstream users inherit the use restrictions you must pass on.
**Price history (last 12 months):** Gemma Terms of Use "Last modified: April 1, 2026" (VERIFIED, page); licence for Gemma 4 moved to Apache-2.0 (no date found; Wayback not checked).

## Sources
- https://ai.google.dev/gemma/docs (accessed 2026-12-08)
- https://ai.google.dev/gemma/terms (accessed 2026-12-08)
- https://ai.google.dev/gemini-api/docs/pricing (accessed 2026-12-08)
- https://ai.google.dev/gemma/docs/core (accessed 2026-12-08)
- https://ai.google.dev/gemma/docs/gemma_4_license (accessed 2026-12-08)
