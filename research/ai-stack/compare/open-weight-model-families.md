---
title: Open-weight model families compared (L9)
layer: L9
---
# Open-weight model families compared (L9)

Same-layer comparison of downloadable model families on [L9 Model artifact](../layers/l9-model-artifact.md).
Generations and licences are as read on the vendors' pages on 2026-12-08 (sources on each family page). No
benchmark claims are made here. Versions moved fast in 2026: treat this as a snapshot.

| | [Llama](../products/llama-models.md) | [Gemma](../products/gemma.md) | [Mistral](../products/mistral-models.md) | [Qwen](../products/qwen.md) | [DeepSeek](../products/deepseek-models.md) | gpt-oss (on [GPT models](../products/gpt-models.md)) |
|---|---|---|---|---|---|---|
| Vendor | Meta | Google DeepMind | Mistral AI | Alibaba (Qwen team) | DeepSeek | OpenAI |
| Latest open release seen | Llama 4 Scout / Maverick (Apr 2025); Meta now leads with Muse (Muse Spark Open, 816B-A42B, open) | Gemma 4 (2B/4B edge, 12B, 26B MoE, 31B) | Large 4 (1T-A52B), Small 4 (119B), Ministral 3 (3/8/14B) | Qwen4-35B-A3B (2026-12-04), Qwen3.8 | V4.1-Flash-1017, V4-Pro-0813 | gpt-oss-120b, gpt-oss-20b |
| License | Llama community licence (not OSI); Muse Spark Open "other" | Gemma 4 Apache-2.0; Gemma 1-3 Gemma Terms of Use | many Apache-2.0; Large 4 "other" | Qwen4-35B-A3B Apache-2.0; others vary | MIT (HF tags) | Apache-2.0 |
| Gated download | yes (HF access request) | unknown | no info | not gated (Qwen4-35B-A3B) | unknown | no info |
| API-only siblings | most Muse models (Meta Model API) | Gemini (separate family) | some models (unclear which) | Qwen4-Max (likely) | none: same weights on the DeepSeek API | GPT-5/6 |
| Small enough for a laptop | small Llama 3.x sizes | 2B/4B, 12B | Ministral 3 | Qwen4-35B-A3B quantised (3B active) | unknown | gpt-oss-20b (~16 GB) |
| Hosted by (L7) | Vertex AI, Foundry, GroqCloud, Fireworks | Gemini API, Google Cloud | Mistral API, Vertex AI, Foundry | QwenCloud, Vertex AI | DeepSeek API, Mistral API, Together, Bedrock | Together, GroqCloud, Cerebras, Fireworks, Foundry |

## Notes
- "Open-weight" is not "open source": Llama's and Muse's licences add use restrictions; Mistral Large 4 is "other".
  Read the licence on the exact repository you download.
- Gemma changed licence with Gemma 4 (Apache-2.0); older Gemma generations keep the Gemma Terms of Use.
- DeepSeek API model ids are moving aliases (`deepseek-flash`); pin the dated repo.
- Llama status: no explicit 2026 Meta policy statement on open weights was found; Llama 4 is the latest Llama-branded
  release seen.

Formats these ship in: [Model formats compared](model-formats.md).
