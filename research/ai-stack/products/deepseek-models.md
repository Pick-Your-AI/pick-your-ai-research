---
title: DeepSeek models
layer: L9
also_layers: []
role: model
operated_by: hybrid
license: open-weight (MIT, per Hugging Face tags)
maturity: GA (DeepSeek-V4.1-Flash-1017 served 2026-12-08)
vendor: DeepSeek
---
# DeepSeek models
DeepSeek's family of large language models, published as MIT-licensed open weights on Hugging Face and also served through DeepSeek's own API. The family is not the API: the DeepSeek API is a separate hosted service, which speaks OpenAI- and Anthropic-compatible formats (no wiki page yet).

## Where it sits
- Layer: [L9 Model artifact](../layers/l9-model-artifact.md)
- Distributed via: [Hugging Face Hub](hugging-face-hub.md) (`deepseek-ai` org)
- Served by: DeepSeek API (plain text, no page); also third parties: [Mistral API](mistral-api.md) lists "DeepSeek V4.1 Flash", [Together AI](together-ai.md) serves `deepseek-ai/DeepSeek-V4.1-Flash-1017`, [Amazon Bedrock](amazon-bedrock.md) lists DeepSeek as a provider
- Loaded by (L8): [vLLM](vllm.md), [SGLang](sglang.md) (not verified for V4 here)
- Alternatives (same layer): [Qwen](qwen.md), [Llama](llama-models.md), [Gemma](gemma.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Current generation | DeepSeek V4.x: V4.1-Flash-1017 (API name `deepseek-flash`) and V4-Pro-0813 (`deepseek-v4-pro`) | VERIFIED | https://api-docs.deepseek.com/quick_start/pricing (2026-12-08) |
| Context / output | 1M context; max output 384K | VERIFIED | same, 2026-12-08 |
| Modes and features | Thinking and non-thinking; JSON output, tool calls, Responses API, Anthropic API format; vision on Flash only | VERIFIED | same, 2026-12-08 |
| Pricing (per 1M tokens, off-peak, cache miss) | Flash $0.15 in / $0.60 out; Pro $0.66 in / $1.98 out; peak is double | VERIFIED | same, 2026-12-08 |
| Legacy names | `deepseek-v4-flash` and `deepseek-v4-flash-vision-exp` retired, routed to V4.1-Flash-1017 | VERIFIED | https://api-docs.deepseek.com/ (2026-12-08) |
| Open weights and licence | deepseek-ai/DeepSeek-V4.1-Flash-1017 (created 2026-10-17), V4-Pro-0813 and earlier V4 repos all tagged `license:mit` | VERIFIED | https://huggingface.co/api/models?author=deepseek-ai (2026-12-08) |
| Parameter counts | unknown (not read) | UNVERIFIED | https://huggingface.co/deepseek-ai (2026-12-08) |
| R-series | Separate R models not seen; thinking is now a mode of V4 | VERIFIED (absence in docs) | https://api-docs.deepseek.com/ (2026-12-08) |

## Limits and gotchas
- Model ids on the API are aliases that move (`deepseek-flash` now points to V4.1-Flash-1017); pin the dated name when reproducibility matters.
- MIT is from HF repository tags; read the licence file in each repo, since terms of a repo may differ.
- Data handling on DeepSeek's own API (China-hosted) is a policy question not covered here.

## Run it locally?
Open weights allow it, but V4 sizes are unread and likely need a multi-GPU server; smaller community quants may exist. Unknown for desktop use.

## Pricing
Checked 2026-12-08 · pricing page: https://api-docs.deepseek.com/quick_start/pricing

The weights are free (MIT, below); the hosted DeepSeek API is priced per 1M tokens with a peak / off-peak split. Region: DeepSeek's own API (global base URL `https://api.deepseek.com`).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| licence - DeepSeek-V4.1-Flash(-1017), V4-Pro-0813, V4-Flash-0731, DSpark variants | right to download, run, modify, sell weights | MIT (free; LICENSE text: "Copyright (c) 2023 DeepSeek ... to use, copy, modify, merge, publish, distribute, sublicense, and/or sell"; only condition: keep the copyright and permission notice). No revenue/MAU threshold, no naming rule, no acceptable-use clause in the file | none | VERIFIED | https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/raw/main/LICENSE (accessed 2026-12-08); HF tag `license:mit` on the other repos (https://huggingface.co/api/models?author=deepseek-ai) |
| input tokens, cache hit - `deepseek-flash` (DeepSeek-V4.1-Flash-1017) | prompt tokens served from cache | PEAK `$0.006` / OFF-PEAK `$0.003` per 1M | per token | VERIFIED | https://api-docs.deepseek.com/quick_start/pricing (accessed 2026-12-08) |
| input tokens, cache miss - `deepseek-flash` | uncached prompt tokens | PEAK `$0.3` / OFF-PEAK `$0.15` per 1M | per token | VERIFIED | same |
| output tokens - `deepseek-flash` | generated tokens | PEAK `$1.2` / OFF-PEAK `$0.6` per 1M | per token | VERIFIED | same |
| input cache hit - `deepseek-v4-pro` (DeepSeek-V4-Pro-0813) | cached prompt | PEAK `$0.044` / OFF-PEAK `$0.022` per 1M | per token | VERIFIED | same |
| input cache miss - `deepseek-v4-pro` | uncached prompt | PEAK `$1.32` / OFF-PEAK `$0.66` per 1M | per token | VERIFIED | same |
| output tokens - `deepseek-v4-pro` | generated tokens | PEAK `$3.96` / OFF-PEAK `$1.98` per 1M | per token | VERIFIED | same |
| Search API (text) and Fetch API calls | web search / URL fetch | `$0.75` per 1,000 successful requests each | per 1,000 successful requests | VERIFIED | same |
| File parsing / OCR API | document pages | `$0.225` per 1,000 pages | per 1,000 pages | VERIFIED | same |
| TTS characters | speech generation | list `$0.45` per 10,000 characters; limited-time 50% off `$0.225` | per 10k chars | VERIFIED | same |
| ASR audio hours | speech to text | list `$0.116` per hour of audio; limited-time `$0.058` | per hour | VERIFIED | same |

**Modifiers:** Off-peak discount is still offered: "Off-peak rates are half of the peak rates. Peak hours are 01:00 - 04:00 and 06:00 - 10:00 UTC, Monday through Friday, excluding Chinese public holidays. All other hours are off-peak, including weekends and Chinese public holidays in full." Cache hit vs miss: Flash hit is 2% of miss price (`$0.006` vs `$0.3`, CALCULATED 0.006/0.3), Pro hit 3.3% (`$0.044` vs `$1.32`, CALCULATED). Server-side search/fetch tool calls: "Starting 12:00 on November 18, 2026 (Beijing Time, UTC+8), the server-side search and web fetch tool calls triggered when calling the model are no longer billed; the results they return are appended to the model context and billed as model token usage." (the standalone Search/Fetch API is still `$0.75` per 1,000). Legacy names: `deepseek-v4-flash` and `deepseek-v4-flash-vision-exp` "are billed at the Flash price". Batch, long-context surcharge (context is 1M, no surcharge listed), priority/flex, regional uplift: none found on the page. Thinking mode (default) tokens are output tokens - billing rule stated only as "total number of input and output tokens" (reasoning counted as output: UNVERIFIED wording).

**Free tier and credits:** The page names a "granted balance" that is deducted first ("with a preference for using the granted balance first"); the amount is not stated (UNVERIFIED). Limited-time 50% off on TTS/ASR (no end date shown).

**Tier gates:** none on the page; concurrency limit `2500` (Flash) / `500` (Pro). Vision supported on Flash only ("Not supported" on Pro).

**Limits that act like prices:** "Concurrency Limit: 2500 / 500" per model; see https://api-docs.deepseek.com/quick_start/rate_limit/ (not read). Prepaid balance model: "deducted from your topped-up balance or granted balance".

**Idle / hidden costs:** none (no idle billing). Peak-hour traffic costs 2x. "DeepSeek reserves the right to adjust" prices.

**Price history (last 12 months):** 2025-12-08 | snapshot rates (deepseek-chat / deepseek-reasoner, DeepSeek-V3.2, 128K context, single price, no peak/off-peak): cache hit `$0.028`, cache miss `$0.28`, output `$0.42` per 1M tokens | https://web.archive.org/web/20251208084907/https://api-docs.deepseek.com/quick_start/pricing/ (VERIFIED-ARCHIVE). 2026-12-08 | now `deepseek-flash` PEAK `$0.006 / $0.3 / $1.2`, OFF-PEAK `$0.003 / $0.15 / $0.6`; `deepseek-v4-pro` PEAK `$0.044 / $1.32 / $3.96`; context 1M; peak/off-peak split introduced (CALCULATED: Flash peak miss `$0.3` vs `$0.28` = +7%, output `$1.2` vs `$0.42` = +186%; off-peak miss `$0.15` = -46%, output `$0.6` = +43%). Intermediate dates: the CDX list (https://web.archive.org/cdx/search/cdx?url=api-docs.deepseek.com/quick_start/pricing&from=20251201) shows about 140 distinct page digests between 2025-12-01 and 2026-12-08, so the page changed many times; the exact dates of the V4 rate changes were not pinned down. Also dated: 2026-11-18 server-side search/fetch tool calls no longer billed (page text). Note: sibling pages (Fireworks, Together, Mistral) list DeepSeek V4.1 Flash at `$0.30` input / `$1.20` output, which equals DeepSeek's own PEAK rate.

## Sources
- https://api-docs.deepseek.com/ (accessed 2026-12-08)
- https://api-docs.deepseek.com/quick_start/pricing (accessed 2026-12-08)
- https://huggingface.co/api/models?author=deepseek-ai&sort=lastModified (accessed 2026-12-08)
- https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/raw/main/LICENSE (accessed 2026-12-08)
