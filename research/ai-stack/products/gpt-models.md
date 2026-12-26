---
title: GPT models (OpenAI), incl. gpt-oss
layer: L9
also_layers: []
role: model
operated_by: hybrid
license: proprietary (GPT API models); open-weight (gpt-oss, Apache-2.0)
maturity: GA (catalog read 2026-12-08)
vendor: OpenAI
---
# GPT models (OpenAI), incl. gpt-oss
GPT is OpenAI's model family. The flagship models are API-only (no weights). OpenAI also publishes two open-weight models, gpt-oss-120b and gpt-oss-20b. The family is NOT the API or the chat product: those are the [OpenAI API](openai-api.md) (L7) and [ChatGPT](chatgpt.md) (L1).

## Where it sits
- Layer: [L9 Model artifact](../layers/l9-model-artifact.md)
- Served by: [OpenAI API](openai-api.md), [Azure AI Foundry Models](azure-ai-foundry-models.md), [Amazon Bedrock](amazon-bedrock.md) (docs list Bedrock and Google Cloud as cloud providers)
- gpt-oss loaded by (L8): [vLLM](vllm.md), [Ollama](ollama.md), [llama.cpp](llama-cpp.md) (engine support not checked here)
- Alternatives (same layer): [Claude](claude-models.md), [Gemini](gemini-models.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Current API lineup | GPT-6.2 Astra (flagship), GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna featured | VERIFIED | https://platform.openai.com/docs/models.md (2026-12-08) |
| Other catalog entries | GPT-5.2/5.4/5.5/5.6 variants, GPT-6 Astra/Sol/Cyber, Realtime, Audio, Image, Transcribe, embeddings, moderation | VERIFIED | same, 2026-12-08 |
| Model ids | exact API ids not read; slugs in docs look like `gpt-6.2-astra` | UNVERIFIED | same, 2026-12-08 |
| Modalities | Latest models: text and image input, text output | VERIFIED | same, 2026-12-08 |
| Context window / pricing | unknown (model pages not read) | UNVERIFIED | https://platform.openai.com/docs/models (2026-12-08) |
| API surface | Responses API and client SDKs | VERIFIED | same, 2026-12-08 |
| gpt-oss | gpt-oss-120b (117B params, 5.1B active, fits one 80GB GPU) and gpt-oss-20b (21B, 3.6B active, ~16GB) | VERIFIED | https://github.com/openai/gpt-oss (2026-12-08) |
| gpt-oss licence | Apache 2.0; MXFP4 MoE weights; requires harmony response format | VERIFIED | https://github.com/openai/gpt-oss (2026-12-08) |
| Weights location | huggingface.co/openai/gpt-oss-120b and -20b | VERIFIED | https://github.com/openai/gpt-oss (2026-12-08) |

## Limits and gotchas
- Only gpt-oss is open-weight; GPT-5/6 models are proprietary API models.
- gpt-oss must be prompted with the harmony format or it will not work correctly; Transformers chat template applies it.
- gpt-oss chain-of-thought is full and not meant to be shown to end users.
- Older models are listed under deprecations (page not read). Specialised models (e.g. Cyber, Rosalind) are gated to approved uses.

## Run it locally?
GPT-6/5: no. gpt-oss: yes; 20b fits about 16GB of memory, 120b a single 80GB GPU.

## Pricing
Checked 2026-12-08 · pricing page: https://platform.openai.com/docs/pricing (markdown: https://platform.openai.com/docs/pricing.md). Proprietary GPT models are priced per token on the [OpenAI API](openai-api.md) (full modifier list, Batch / Flex / Fast / Ultrafast, cache-write and long-context rates there; not repeated here). The licence is the price for gpt-oss: Apache-2.0 per the README, free to use commercially, you pay only for the GPU ([L14](../layers/l14-compute-infrastructure.md)).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| gpt-6.2-astra input / output / cached input tokens | flagship generation | $8.00 / 1M input tokens, $40.00 / 1M output tokens, $0.40 / 1M cached input (≤272K input; long: $16.00 / $60.00 / $0.80) | per token | VERIFIED | https://platform.openai.com/docs/pricing.md (2026-12-08) |
| gpt-6.2-sol input / output / cached | mid tier | $2.00 / $10.00 / $0.10 per 1M tokens | per token | VERIFIED | same |
| gpt-6.1-terra input / output / cached | smaller tier | $1.00 / $5.00 / $0.05 per 1M tokens | per token | VERIFIED | same |
| gpt-6-luna input / output / cached | cheapest gpt-6 | $0.10 / $0.50 / $0.01 per 1M tokens | per token | VERIFIED | same |
| gpt-5.6-sol / terra / luna | prior generation | $5.00 / $30.00; $2.00 / $12.00; $0.20 / $1.20 per 1M input / output tokens | per token | VERIFIED | same |
| gpt-5-nano | old cheapest | $0.05 / $0.40 per 1M input / output tokens | per token | VERIFIED | same |
| gpt-5.5-pro | heavy-reasoning | $30.00 / $180.00 per 1M input / output tokens | per token | VERIFIED | same |
| gpt-6-cyber / gpt-6-rosalind (gated) | trusted-access specialist models | cyber $20.00 / $100.00 per 1M; rosalind $10.00 / $50.00 per 1M input / output tokens | per token | VERIFIED | same |
| gpt-oss-120b / gpt-oss-20b weights | open-weight self-hosting | free; Apache-2.0 (no OpenAI fee); hosted-API price for gpt-oss not read | n/a | VERIFIED (licence per README) / UNVERIFIED (hosted price) | https://github.com/openai/gpt-oss (2026-12-08) |

**Modifiers:** see [OpenAI API](openai-api.md) (Batch 50%, Fast 2x, Ultrafast 3x then 6x on 6.2 models from 2027-03-01, +10% regional endpoints for models released on or after 2026-03-05, long context >272K input tokens).
**Free tier and credits:** none per model; account-level Free tier limit is on the OpenAI API page. gpt-oss weights are free.
**Tier gates:** gpt-6-cyber ("Cyber - Trusted Access") and gpt-6-rosalind ("Life Sciences - Trusted Access") are access-gated; legal and healthcare configurations list promotional pricing "at least through December 31, 2026" (VERIFIED, pricing.md). Licence terms for proprietary models (usage policies) not read - UNVERIFIED.
**Limits that act like prices:** context window not read; the 272K threshold changes the rate (see above). gpt-oss: 120b needs about one 80GB GPU, 20b about 16GB (VERIFIED, README), which sets the hardware bill.
**Idle / hidden costs:** self-hosting gpt-oss costs GPU-hours even when idle; no per-token fee. Hosted GPT models: none beyond the OpenAI API list.
**Price history (last 12 months):** VERIFIED-ARCHIVE (https://openai.com/api/pricing/): 2025-12-11 | flagship GPT-5.1 $1.250 in / $0.125 cached / $10.000 out per 1M; GPT-5 mini $0.250 / $0.025 / $2.000; GPT-5 nano $0.050 / $0.005 | http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/ . 2026-03-08 | flagship GPT-5.4 $2.50 / $0.25 / $15.00 per 1M; GPT-5 mini unchanged | http://web.archive.org/web/20260308192816/https://openai.com/api/pricing/ . gpt-6.x models were not on either page; later snapshots (2026-06-10, 2026-09-09) contain no rendered prices, so when gpt-6.x rates appeared is not determinable from Wayback. See [OpenAI API](openai-api.md).

## Sources
- https://platform.openai.com/docs/pricing.md (accessed 2026-12-08)
- http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/ (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260308192816/https://openai.com/api/pricing/ (Wayback, accessed 2026-12-08)
- https://platform.openai.com/docs/models.md (accessed 2026-12-08)
- https://github.com/openai/gpt-oss (README, accessed 2026-12-08)
