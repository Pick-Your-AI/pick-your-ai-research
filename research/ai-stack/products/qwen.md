---
title: Qwen (Alibaba)
layer: L9
also_layers: []
role: model
operated_by: hybrid
license: open-weight (Qwen4-35B-A3B: Apache-2.0 tag on Hugging Face); flagship Max models API-only
maturity: GA (Qwen4 open weights released 2026-12-04 per repo news)
vendor: Alibaba
---
# Qwen (Alibaba)
Qwen is the model family of Alibaba's Qwen team: language, multimodal, omni, embedding and coding models. Many are open-weight, while the flagship "Max" models are served through Alibaba's cloud. The family is not a service: the API is QwenCloud.

## Where it sits
- Layer: [L9 Model artifact](../layers/l9-model-artifact.md)
- Distributed via: [Hugging Face Hub](hugging-face-hub.md) and ModelScope
- Loaded by (L8): [vLLM](vllm.md), [SGLang](sglang.md) (README launch examples); TokenSpeed (not in the wiki)
- Alternatives (same layer): [DeepSeek](deepseek-models.md), [Llama](llama-models.md), [Gemma](gemma.md), [Mistral](mistral-models.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Current generation | Qwen4 (repo pinned first), Qwen3.8 series, Qwen3-VL, Qwen3-Omni | VERIFIED | https://github.com/QwenLM (2026-12-08) |
| Qwen4 open release | Qwen4-35B-A3B on HF and ModelScope, news dated 2026-12-04 | VERIFIED | https://github.com/QwenLM/Qwen4 (2026-12-08) |
| Architecture | Hybrid linear + sparse attention; native 1,000,000-token context window | MARKETING (README claim) | same, 2026-12-08 |
| Qwen3.8-Flash-Next | Open multimodal MoE, 125B main (+51B n-gram embeddings), 6B active per token; preview of the Qwen4 architecture | VERIFIED (README) | same, 2026-12-08 |
| Qwen4-Max | "Ultra-sparse flagship" the open series shares its architecture with; the README gives no weights link, so API-only is likely but not confirmed | UNVERIFIED | same, 2026-12-08 |
| Licence | Qwen/Qwen4-35B-A3B tagged `apache-2.0`, not gated; README says to see the licence file shipped with the weights | VERIFIED | https://huggingface.co/api/models/Qwen/Qwen4-35B-A3B (2026-12-08) |
| API | QwenCloud, OpenAI- and Anthropic-compatible | VERIFIED | https://github.com/QwenLM/Qwen4 (2026-12-08) |
| Lineage | Qwen3.5, 3.6, 3.7, 3.8 series reuse the Gated DeltaNet design | VERIFIED (README) | same, 2026-12-08 |

## Limits and gotchas
- Licence differs per model. Other Qwen repos (older sizes, 3.x) may use a Qwen licence rather than Apache-2.0; I checked only Qwen4-35B-A3B.
- Version numbering is dense (3, 3.5, 3.6, 3.7, 3.8, 4); pin the exact repo id.
- Which Qwen4 sizes besides 35B-A3B are open: unknown.

## Run it locally?
Qwen4-35B-A3B (3B active) yes on a single large GPU or a quantised build with vLLM/SGLang; Qwen3.8-Flash-Next (125B) needs a multi-GPU server.

## Pricing
Checked 2026-12-08 · pricing page: https://huggingface.co/Qwen (licence per model; no vendor price list - Qwen weights are free, hosted prices are third-party)

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| licence - Qwen4-35B-A3B (+FP8), Qwen3.8-27B (+FP8), Qwen3.6-27B, Qwen3.6-35B-A3B, Qwen3.5-27B, Qwen3.5-35B-A3B, Qwen3-ASR, Qwen3Guard-Stream, Qwen-AgentWorld-35B-A3B | right to download, run, modify, sell | Apache-2.0 (Hugging Face tag `license:apache-2.0` on each repo; free, no threshold; patent grant and notice rules are Apache-2.0's) | none | VERIFIED (tags) | https://huggingface.co/api/models?author=Qwen&sort=lastModified (accessed 2026-12-08) |
| licence - Qwen3.8-2.4T-A95B (+FP8), Qwen3.8-Flash-Next (+FP8) | same | tag `license:other`; the 2.4T repo's LICENSE is titled "Qwen3.8-Max License" (read in full below). The Flash-Next LICENSE file was not read (UNVERIFIED that it is identical) | see Tier gates | VERIFIED for 2.4T; UNVERIFIED for Flash-Next | https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B/raw/main/LICENSE (accessed 2026-12-08) |
| licence - Qwen-Image-2.1 (+Turbo, PE models), SAE-Res-* | image models, interpretability | tag `license:other` (text not read) | unknown | UNVERIFIED (tag only) | HF API, same URL as row 1 |
| hosted tokens - Qwen 3.8 27B on Groq (preview) | prompt / generated | `$0.80 input` / `$4.00 output` per 1M tokens | per token | VERIFIED | https://console.groq.com/docs/models (accessed 2026-12-08) |
| hosted tokens - Qwen 3.8 27B on Cerebras | prompt / generated | `$0.99/M tokens` input / `$1.49/M tokens` output | per token | VERIFIED | https://www.cerebras.ai/pricing (accessed 2026-12-08) |
| hosted tokens - Qwen 3.8 Max on Fireworks | prompt / cached / generated | `$2.00 / $0.25 / $6.00` per 1M tokens | per token | VERIFIED | https://fireworks.ai/pricing (accessed 2026-12-08) |
| hosted tokens - Qwen4 Max on Together AI | prompt / cached / generated | `$1.50 / $0.075 / $4.50` per 1M tokens | per token | VERIFIED | https://www.together.ai/pricing (accessed 2026-12-08) |
| fine-tuning tokens - Qwen3.8 27B (LoRA SFT / DPO) on Together AI | training tokens | `$1.05` / `$2.62` per 1M tokens, minimum charge `$4.00` | per 1M tokens | VERIFIED | https://www.together.ai/pricing |

**Modifiers:** Hosted-price modifiers (cache, batch, priority) are on the host's own page: [Fireworks](fireworks-ai.md), [Together](together-ai.md), [Groq](groqcloud.md), [Cerebras](cerebras-inference.md). FP8 repos are quantised copies (about half the weight memory of BF16, CALCULATED from 8 bits vs 16 bits) under the same licence tag as the base.

**Free tier and credits:** weights free to download; no vendor credits for hosted use read (Alibaba's own cloud API price was not read - UNVERIFIED).

**Tier gates:** the licence is the price; Qwen3.8-Max License verbatim conditions:
1. "If the Software (or any derivative works thereof) is Used for any of the licensee's commercial products or services that have more than 100,000,000 monthly active users or US$ 20,000,000 (or equivalent in other currencies) monthly revenue, respective model name must be prominently displayed on the user interface of such product or service."
2. "If the licensee or any of its affiliates conducts a Model as a Service or AI Work Assistant business, and the aggregate revenue of the licensee and its affiliates exceeds US$50,000,000 (or the equivalent amount in any other currencies) during any consecutive twelve (12) months, the licensee shall obtain a separate license from Qwen before Using the Software or its derivative works for any commercial purpose." Internal use that does not make the Software, its outputs or capabilities "available to any third party" is exempt. "Model as a Service" means "giving a third party access to language model inference or fine-tuning (e.g., via API or a hosted endpoint) in a manner that allows such third parties to exercise meaningful control over the inputs, parameters, or training data." Relaying requests to other hosts is excluded. "AI Work Assistant" means "an independent AI-powered product primarily designed for AI-assisted coding or office productivity (e.g., Qoder and QwenWork)". Contact for a commercial licence: contact sales via the address in the file (model-business@notice.qwencloud.com). The licence also says use "MUST comply with applicable laws and regulations".

**Limits that act like prices:** none for weights. The 2.4T parameter model (`Qwen3.8-2.4T-A95B`, 95B active per repo name) needs a very large GPU cluster to host ([L14](../layers/l14-compute-infrastructure.md)).

**Idle / hidden costs:** self-hosting GPU idle time is yours; the thresholds above count affiliates' revenue.

**Price history (last 12 months):** not checked. Licence pattern visible from tags: older and mid-size families Apache-2.0; the largest Qwen3.8 repos moved to `license:other` (created 2026-08-08 and 2026-08-24).

## Sources
- https://github.com/QwenLM (accessed 2026-12-08)
- https://github.com/QwenLM/Qwen4 (README, accessed 2026-12-08)
- https://huggingface.co/api/models/Qwen/Qwen4-35B-A3B (accessed 2026-12-08)
- https://huggingface.co/api/models?author=Qwen&sort=lastModified (accessed 2026-12-08)
- https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B/raw/main/LICENSE (accessed 2026-12-08)
