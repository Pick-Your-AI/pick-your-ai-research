---
title: Pricing compared - model APIs, gateways, inference servers and model artifacts (L7-L9)
layer: L7
---
# Pricing compared - model APIs, gateways, inference servers and model artifacts (L7-L9)

Part of the pricing pass, checked 2026-12-08. Hub: [Pricing hub](../pricing.md). Meter names are explained in
the [Meters glossary](../meters-glossary.md). Every rate here comes from the "## Pricing" section of the linked
product page. The exact quote, URL and access date are kept there. USD, US / global list price unless stated.

What each layer actually charges for:
- **L7 model APIs** charge per token, with separate rates for input, output, cache read and cache write. They also
  charge per tool call and per hour of reserved capacity.
- **L7 gateways** charge a percentage when you buy credits, or a fee per request or per seat. The provider's token
  price passes through unchanged.
- **L8 inference servers** are almost all free open source. You pay for the GPU underneath, or for a licence per GPU.
- **L9 model artifacts** cost nothing to download. The licence is the price.

## Meters
Column 2 uses the meter name the vendor uses.

### L7 model APIs and gateways
| product | meter (vendor's name) | function it measures | headline rate |
|---|---|---|---|
| [OpenAI API](../products/openai-api.md) | Input / Cached input / Output per 1M tokens; Cache writes (30 min / 12 hr) | prompt read, cache read, generation, cache storage | gpt-6.2-astra $8.00 / $0.40 / $40.00 per 1M tokens; gpt-6-luna $0.10 / $0.01 / $0.50 |
| [OpenAI Responses API](../products/openai-responses-api.md) | Web search per 1k calls; File search Tool call per 1k; File search Storage per GB per day; Container per 20-minute session | hosted tools and storage (tokens at OpenAI API rates) | $10.00 / 1k searches; $2.50 / 1k file-search calls; $0.10 / GB per day (1 GB free) |
| [OpenAI Assistants API](../products/openai-assistants-api.md) | none (shut down) | - | "officially sunset on August 26, 2026, and is no longer available" |
| [Anthropic API](../products/anthropic-api.md) | Base input / 5m cache writes / 1h cache writes / Cache hits and refreshes / Output (per MTok) | prompt read, cache write, cache read, generation | Claude Fable 5.2 $8 / $10 / $16 / $0.20 / $40 per MTok; Haiku 5.5 $0.10 / $0.125 / $0.20 / $0.01 / $0.50 |
| [Gemini API](../products/gemini-api.md) | Input price / Output price (including thinking tokens) / Context caching price per 1M | prompt, generation including reasoning, cache read | Gemini 4 Carbon $4.00 / $20.00 / $0.20; 2.5 Flash-Lite $0.10 / $0.40 / $0.01 |
| [Vertex AI](../products/vertex-ai.md) | per 1M tokens (Global endpoint); GSU per hour (Provisioned Throughput) | tokens; reserved throughput | Gemini 4 Carbon $4.00 / $20.00; Provisioned Throughput billed per GSU-hour over the commit term |
| [Amazon Bedrock](../products/amazon-bedrock.md) | Price per 1M input / output tokens; per hour per model unit (Provisioned Throughput) | tokens; reserved capacity | Claude Fable 5.2 $8 / $40; Nova Micro $0.035 / $0.14; Nova provisioned throughput $60.5 per hour per unit |
| [Azure AI Foundry Models](../products/azure-ai-foundry-models.md) | Input / Output / Cached input per 1M (Global, Data Zone); PTU-hour | tokens; reserved throughput | gpt-6.2-astra = OpenAI list (Global); Data Zone +10%; $1.0 per PTU-hour (Global) |
| [GroqCloud](../products/groqcloud.md) | input / output per 1M tokens | prompt, generation | gpt-oss-120b $0.33 input / $0.71 output |
| [Cerebras Inference](../products/cerebras-inference.md) | input / output per 1M tokens | prompt, generation (cache reads billed at the full input rate) | gpt-oss-120b $0.35 / $0.75 |
| [Fireworks AI](../products/fireworks-ai.md) | input / cached input / output per 1M; per GPU-hour | serverless tokens; dedicated GPU time | Kimi K3 $3.00 / $0.30 / $15.00 |
| [Together AI](../products/together-ai.md) | Input / (cached) / output per 1M; per GPU per hour | serverless tokens; dedicated endpoints | Kimi K3 $3.00 / $0.30 / $15.00 |
| [Mistral API](../products/mistral-api.md) | Input / cached / Output per 1M tokens | prompt, cache read, generation | Mistral Large 4 $0.7 / $0.07 / $2.1 |
| [OpenRouter](../products/openrouter.md) | credit purchase fee; BYOK fee | buying prepaid credit (not usage); routing on your own key | card 5.5% ($0.80 minimum), crypto 5%; BYOK free up to $25,000 per month of list-price inference |
| [LiteLLM](../products/litellm.md) | Enterprise licence | self-hosted governance features | OSS MIT $0; Enterprise "Pricing is based on usage. Contact us" |
| [Portkey (Prisma AIRS AI Gateway)](../products/portkey.md) | Requests per Month | gateway requests logged | Dev free 10K; Pro $49 per month for 100K, then $9 per extra 100K |
| [Cloudflare AI Gateway](../products/cloudflare-ai-gateway.md) | Unified Billing credit fee; log ingestion GB / storage GB-month | buying provider credit; observability data | 5% on credits; $0.25 / GB ingested beyond 50 GB |
| [HF Inference Providers](../products/hf-inference-providers.md) | included monthly credits; provider pass-through | prepaid compute credit | PRO $2.00 per month in credits; Team / Enterprise $2.00 per seat; no markup |

### L8 inference servers
| product | meter (vendor's name) | function it measures | headline rate |
|---|---|---|---|
| [vLLM](../products/vllm.md), [SGLang](../products/sglang.md), [KServe](../products/kserve.md), [NVIDIA Dynamo](../products/nvidia-dynamo.md) | licence | right to use | Apache-2.0, free; cost = GPU-hours ([L14](../layers/l14-compute-infrastructure.md)) |
| [llama.cpp](../products/llama-cpp.md), [LocalAI](../products/localai.md), [MLX LM](../products/mlx-lm.md) | licence | right to use | MIT, free; runs on your own CPU, GPU or Mac |
| [TensorRT-LLM](../products/tensorrt-llm.md) | licence | right to use | Apache-2.0, except some kernel directories under the NVIDIA Software License Agreement |
| [Triton Inference Server](../products/triton-inference-server.md) | licence | right to use | BSD-3-clause style licence, free |
| [TGI](../products/tgi.md) | licence; Inference Endpoints hourly hardware price | paid hosted route | Apache-2.0; Inference Endpoints from $0.50 per hour (T4) |
| [NVIDIA NIM](../products/nvidia-nim.md) | "$ / GPU" subscription; "$1 / hour / GPU + CSP Instance Cost(s)" | AI Enterprise licence per GPU | $4,500 per GPU per year; $1 per GPU-hour on cloud marketplaces |
| [Ollama](../products/ollama.md) | plan per month; "usage credits"; Input / Cached input / Output per 1M | cloud models | MIT software; Pro $20 per month, Max $100, Team $500; gpt-oss:120b $0.15 / $0.014 / $0.60 |
| [Ray Serve](../products/ray-serve.md) | "AC /hr" per instance type (Anyscale) | managed cluster time, billed per minute | Apache-2.0; Anyscale rates are in Anyscale Credits (USD conversion UNVERIFIED) |

### L9 model artifacts
| product | meter (vendor's name) | function it measures | headline rate |
|---|---|---|---|
| [Claude models](../products/claude-models.md) | per MTok via API | use of a closed model | Fable 5.2 $8 / $40 (see Anthropic API) |
| [GPT models](../products/gpt-models.md) | per 1M tokens via API | use of a closed model | gpt-6.2-astra $8.00 / $40.00 (see OpenAI API) |
| [Gemini models](../products/gemini-models.md) | per 1M tokens via API | use of a closed model | Gemini 4 Carbon $4.00 / $20.00 (see Gemini API) |
| [Gemma](../products/gemma.md) | licence | right to use and redistribute | Gemma 4 Apache-2.0; Gemma 1-3 under the Gemma Terms of Use (use restrictions must be passed on) |
| [Llama models](../products/llama-models.md) | licence | right to use | Llama 4 Community License: separate licence needed above 700M monthly active users; "Built with Llama" notice required; derived model names must start with "Llama" |
| [Qwen](../products/qwen.md) | licence | right to use | mostly Apache-2.0. Qwen3.8-Max License: show the model name above 100M MAU or US$20M monthly revenue |
| [Mistral models](../products/mistral-models.md) | licence | right to use | Small / Ministral Apache-2.0. Large 4: Mistral Ecosystem Open-Weight License, which requires a commercial licence for Model-as-a-Service businesses |
| [DeepSeek models](../products/deepseek-models.md) | licence; API CACHE HIT / CACHE MISS / OUTPUT, PEAK and OFF-PEAK | right to use; hosted tokens | MIT weights; deepseek-flash $0.3 / $1.2 per 1M (peak) |
| [Hugging Face Hub](../products/hugging-face-hub.md) | seat per month; storage per TB-month; hardware per hour | access and features; stored bytes; Spaces and Endpoints compute | PRO $9 per month, Team $20 per user per month; private storage $18 per TB-month |
| [GGUF](../products/gguf.md), [safetensors](../products/safetensors.md), [ONNX](../products/onnx.md), [LoRA adapters](../products/lora-adapters.md), [quantization formats](../products/quantization-formats.md) | none (file formats) | - | free (GGUF via ggml: MIT; safetensors, ONNX and PEFT: Apache-2.0). The only cost effect: bytes per parameter set how much VRAM you need (about 2 at bf16, 1 at 8-bit, 0.5-0.6 at 4-bit) |

## Scenarios
Each L7 API is priced twice: on its flagship model and on its cheapest current text model. The S1 to S4
definitions are in the shared rules: S1 = 60k input + 8k output tokens. S2 = 500k uncached input + 500k cache-read
input + 100k output. S3 = 360M input + 48M output per month. S4 = 20M input + 2M output, plus S3. Every cell is
CALCULATED with list rates, standard tier, short context and no batch discount. None of these APIs charges a
per-call fee for client-side tool calls, so S1's 20 tool calls add $0.

| product | model | S1 | S2 | S3 (no cache) | S3 (80% cache reads) | S4 |
|---|---|---|---|---|---|---|
| [OpenAI API](../products/openai-api.md) / [Responses](../products/openai-responses-api.md) | gpt-6.2-astra | $0.800 | $8.200 | $4,800.00 | $2,611.20 | $5,040.00 |
| | gpt-6-luna | $0.0100 | $0.105 | $60.00 | $34.08 | $63.00 |
| [OpenAI Assistants API](../products/openai-assistants-api.md) | - | n/a (shut down 2026-08-26) | n/a | n/a | n/a | n/a |
| [Anthropic API](../products/anthropic-api.md) | Claude Fable 5.2 | $0.800 | $8.100 | $4,800.00 | $2,553.60 | $5,040.00 |
| | Claude Haiku 5.5 | $0.0100 | $0.105 | $60.00 | $34.08 | $63.00 |
| [Gemini API](../products/gemini-api.md) | Gemini 4 Carbon | $0.400 | $4.100 | $2,400.00 | $1,305.60 | $2,520.00 |
| | Gemini 2.5 Flash-Lite | $0.0092 | $0.0950 | $55.20 | $29.28 | $58.00 |
| [Vertex AI](../products/vertex-ai.md) (Global) | Gemini 4 Carbon | $0.400 | $4.100 | $2,400.00 | $1,305.60 | $2,520.00 |
| | Gemini 3.5 Flash-Lite | $0.0380 | $0.415 | $228.00 | $150.24 | $239.00 |
| [Amazon Bedrock](../products/amazon-bedrock.md) (Global profile) | Claude Fable 5.2 | $0.800 | $8.100 | $4,800.00 | $2,553.60 | $5,040.00 |
| | Amazon Nova Micro | $0.0032 | $0.0359 | $19.32 | $11.76 | $20.30 |
| [Azure Foundry Models](../products/azure-ai-foundry-models.md) (Global Standard) | gpt-6.2-astra | $0.800 | $8.200 | $4,800.00 | $2,611.20 | $5,040.00 |
| | gpt-6-luna | $0.0100 | $0.105 | $60.00 | $34.08 | $63.00 |
| [GroqCloud](../products/groqcloud.md) | gpt-oss-120b | $0.0255 | $0.319 | $152.88 | $105.36 | $160.90 |
| | gpt-oss-20b | $0.0131 | $0.164 | $78.48 | $54.00 | $82.60 |
| [Cerebras](../products/cerebras-inference.md) | Qwen 3.8 27B | $0.0713 | $1.139 | $427.92 | $427.92 | $450.70 |
| | gpt-oss-120b | $0.0270 | $0.425 | $162.00 | $162.00 | $170.50 |
| [Fireworks AI](../products/fireworks-ai.md) | Kimi K3 | $0.300 | $3.150 | $1,800.00 | $1,022.40 | $1,890.00 |
| | Nemotron 3.5 Lightning 30B A3B | $0.0046 | $0.0500 | $27.60 | $16.08 | $29.00 |
| [Together AI](../products/together-ai.md) | Kimi K3 | $0.300 | $3.150 | $1,800.00 | $1,022.40 | $1,890.00 |
| | gpt-oss-120B | $0.0138 | $0.210 | $82.80 | n/a (no cached rate listed) | $87.00 |
| [Mistral API](../products/mistral-api.md) | Mistral Large 4 | $0.0588 | $0.595 | $352.80 | $171.36 | $371.00 |
| | Ministral 3 (3B) | $0.0068 | $0.110 | $40.80 | n/a (no cached rate listed) | $43.00 |
| DeepSeek API ([DeepSeek models](../products/deepseek-models.md)), peak | deepseek-v4-pro | $0.111 | $1.078 | $665.28 | $297.79 | $699.60 |
| | deepseek-flash | $0.0276 | $0.273 | $165.60 | $80.93 | $174.00 |
| [Ollama cloud](../products/ollama.md) (pay as you go) | gpt-oss:120b | $0.0138 | $0.142 | $82.80 | $43.63 | $87.00 |
| | gpt-oss:20b | $0.0066 | $0.0825 | $39.60 | $29.52 | $41.60 |
| [OpenRouter](../products/openrouter.md) (card credits, +5.5%) | Claude Sonnet 5.5 | $0.211 | $2.163 | $1,266.00 | $688.70 | $1,329.30 |
| | Claude Haiku 5.5 | $0.0106 | $0.111 | $63.30 | $35.95 | $66.47 |
| [Cloudflare AI Gateway](../products/cloudflare-ai-gateway.md) (Unified Billing, +5%) | Claude Sonnet 5.5 | $0.210 | $2.153 | $1,260.00 | $685.44 | $1,323.00 |
| [HF Inference Providers](../products/hf-inference-providers.md) | any routed model | = provider price | = provider price | = provider price | = provider price | = provider price; PRO / Team credits of $2.00 per month or per seat are deducted first |
| [LiteLLM](../products/litellm.md) (OSS) | any | = provider price + your proxy hosting | same | same | same | same; Enterprise: contact sales |
| [Portkey](../products/portkey.md) | any (per request, not per token) | = provider price, $0 Dev plan | = provider price, $0 | provider price + $0 to $58 | same | n/a (team request count not defined) |
| L8 servers (vLLM, SGLang, TGI, Triton, ...) and L9 artifacts | - | n/a: you pay GPU-hours, not tokens | n/a | n/a | n/a | n/a |

## Workings
All formulas use cost = tokens in millions x rate per 1M tokens. "in" = uncached input, "cr" = cache read, "out" =
output. Every rate is VERIFIED on the product page, and the results are CALCULATED. The lead recomputed every
number with a script on 2026-12-08, and the results match the researchers' reports.

**Formulas**
- S1 = 0.06 x in + 0.008 x out
- S2 = 0.5 x in + 0.5 x cr + 0.1 x out. Cache writes are ignored.
- S3 = 360 x in + 48 x out. The 80% cache figure is 72 x in + 288 x cr + 48 x out.
- S4 = (20 x in + 2 x out) + S3, using the no-cache S3 figure.

**Rates used** (in / cr / out, per 1M tokens)
- **OpenAI and Azure Global Standard.** gpt-6.2-astra 8.00 / 0.40 / 40.00. gpt-6-luna 0.10 / 0.01 / 0.50.
  - Example: S3 with cache = 72 x 8 + 288 x 0.40 + 48 x 40 = 576 + 115.20 + 1,920 = $2,611.20.
  - Cache writes are not in S2: astra $10.00 / 1M (30 min) and $20.00 / 1M (12 hr).
- **Anthropic and Bedrock Global.** Fable 5.2 8 / 0.20 / 40. Haiku 5.5 0.10 / 0.01 / 0.50.
  - The Haiku rate assumes each prompt is 100k tokens or less. Above that the whole request bills at
    $0.50 / $2.50.
  - Example: S2 for Fable = 4.00 + 0.10 + 4.00 = $8.10.
  - Cache writes are not in S2: 5-minute $10 / MTok, 1-hour $16 / MTok.
- **Gemini API and Vertex Global.**
  - Gemini 4 Carbon 4.00 / 0.20 / 20.00. S4 = (80 + 40) + 2,400 = $2,520.
  - Gemini 2.5 Flash-Lite 0.10 / 0.01 / 0.40.
  - Gemini 3.5 Flash-Lite (cheapest row read on Vertex) 0.30 / 0.03 / 2.50. S3 = 108 + 120 = $228.
- **Bedrock Nova Micro.** 0.035 / 0.00875 / 0.14. S3 = 12.60 + 6.72 = $19.32.
- **Groq.**
  - gpt-oss-120b 0.33 / 0.165 / 0.71. The cache-read rate is the "50% discount for cached input tokens".
    S3 = 118.80 + 34.08 = $152.88.
  - gpt-oss-20b 0.17 / 0.085 / 0.36.
- **Cerebras.** The cache read is billed at the full input rate, so caching saves nothing.
  - gpt-oss-120b 0.35 / 0.35 / 0.75. S3 = 126 + 36 = $162.
  - Qwen 3.8 27B 0.99 / 0.99 / 1.49.
- **Fireworks and Together.**
  - Kimi K3 3.00 / 0.30 / 15.00. S3 = 1,080 + 720 = $1,800.
  - Fireworks Nemotron 3.5 Lightning 30B A3B 0.05 / 0.01 / 0.20.
  - Together gpt-oss-120B 0.15 / - / 0.60. In S2 the cached half is priced at the input rate:
    1.0 x 0.15 + 0.1 x 0.60 = $0.21.
- **Mistral.**
  - Large 4 0.7 / 0.07 / 2.1. S3 = 252 + 100.80 = $352.80.
  - Ministral 3 (3B) 0.1 / - / 0.1.
- **DeepSeek, peak rates.** Off-peak rates are half.
  - deepseek-v4-pro 1.32 / 0.044 / 3.96.
  - deepseek-flash 0.3 / 0.006 / 1.2. An all-off-peak S3 for flash = 54 + 28.80 = $82.80.
- **Ollama cloud.**
  - gpt-oss:120b 0.15 / 0.014 / 0.60. gpt-oss:20b 0.07 / 0.035 / 0.30.
  - S4 on a plan rather than pay-as-you-go: Team "$500 / mo." includes "$1,000 of usage credits", so the
    $87.00 of tokens costs $500 per month.
- **OpenRouter.** Claude Sonnet 5.5 at OpenRouter's pass-through list price 2.00 / 0.10 / 10.00, plus the 5.5%
  card fee on credit purchases.
  - S3 = (720 + 480) x 1.055 = $1,266.
  - Crypto purchases carry a 5% fee instead: S3 = $1,260.
  - Business plan: 8% fee, so S3 = $1,296.
  - BYOK below $25,000 per month of inference: no fee, so S3 = $1,200.
  - Haiku 5.5 0.10 / 0.01 / 0.50, x 1.055.
  - The $0.80 card-fee minimum makes small top-ups dearer. A $5 top-up costs $5.80, a 16% fee.
- **Cloudflare Unified Billing.** Provider price x 1.05. With BYOK there is no fee.
- **Portkey.** S3 = 6,000 sessions per month. At 1 request per session that is 6,000 requests, inside the free
  Dev plan's 10K. At 21 requests per session it is 126,000 requests: Pro $49, plus 1 overage block of 100K at $9,
  = $58. Rounding up to whole blocks is assumed, not verified.
- **Batch.** Where the workload allows batch, OpenAI, Anthropic, Gemini, Bedrock, Groq and Mistral charge 50% of
  these figures.
- **Data residency.** OpenAI regional processing, Anthropic `inference_geo: "us"`, Azure Data Zone, Bedrock Geo
  profiles and Vertex regional endpoints add 10% (x 1.10).

## What the pricing pages don't tell you
Quotes are verbatim from the vendor pages, read 2026-12-08. The product pages carry the full URLs.

### Free tiers and credits that run out
- **Anthropic API: no free tier.** "The Claude API has no free tier or self-serve trial, and new accounts don't
  include free credits." The minimum credit purchase is $5. At the monthly spend cap for your tier (Start $500,
  Build $1,000), "API usage pauses until 00:00 UTC on the first day of the next month". Moving up a tier happens
  "based on usage history and account standing"; no deposit amount is published.
  [Anthropic API](../products/anthropic-api.md)
- **Cerebras: the free credit expires after 30 days.** "Add a valid payment method to receive a one-time $5
  promotional credit. The credit expires 30 days after activation." Requests are rejected with a 429 error up
  front if input plus `max_completion_tokens` would exceed your quota. An oversized `max_completion_tokens` alone
  can throttle you. [Cerebras](../products/cerebras-inference.md)
- **OpenRouter: credits can expire after a year.** "we reserve the right to expire unused credits after one year
  of purchase". The card fee is paid when you buy credits, so credits that expire unspent have already paid it.
  [OpenRouter](../products/openrouter.md)

### Rules that reprice a whole request
- **Anthropic Haiku 5.5 above 100,000 tokens.** The price is set by prompt length: Haiku 5.5 "for prompts over
  100,000 tokens" bills the entire request at $0.50 / $2.50 per MTok instead of $0.10 / $0.50. OpenRouter shows
  the same threshold in its model list. [Anthropic API](../products/anthropic-api.md)
- **OpenAI long context.** "Short context: ≤272K input tokens. Long context: >272K input tokens." The two bands
  have separate rates. [OpenAI API](../products/openai-api.md)

### Uplifts for region, privacy and speed
- **OpenAI.** "Regional processing (data residency) endpoints are charged a 10% uplift for models released on or
  after March 5, 2026. FedRAMP endpoints are also charged a 10% uplift." Also: "Requests processed with Private
  Inference incur a 40% uplift". "Priority processing was renamed Fast mode on July 30, 2026."
  [OpenAI API](../products/openai-api.md)
- **Anthropic.** "using `inference_geo: \"us\"` applies a 1.1x pricing multiplier". Bedrock Geo profiles, Azure
  Data Zone and Vertex regional endpoints carry the same 10% premium.

### Tokens you pay for but never see
- **Gemini bills hidden tokens.** "Every token the model processes is counted and billed, including thinking
  tokens and internal tool system instructions and function declarations when using grounding."
- **Gemini Search grounding.** After 5,000 free requests a month, grounding costs $14 per 1,000 requests, "subject
  to a daily cap of 1,500 requests per day". [Gemini API](../products/gemini-api.md)
- **Gemini spend gates.** Tier 1 needs "at least $5" in your Prepay balance. Higher tiers need $100 and $1,000
  total. There are spend-based rate limits per rolling 10 minutes.
- **Anthropic tool overhead.** Tool definitions add tokens to every request. The tool-use system prompt alone is
  286 or more input tokens on the 5.5 models. [Anthropic API](../products/anthropic-api.md)

### Storage and minimums that bill while idle
- **OpenAI.** File search storage costs "$0.10 / GB per day 1 GB free" and accrues while idle. Containers bill
  per 20-minute session with a 5-minute minimum. GPT-Live standby costs $0.02 per minute while a session is open.
  [Responses API](../products/openai-responses-api.md)
- **Reserved capacity bills whether you use it or not.**
  - Bedrock Provisioned Throughput and Reserved Tier bill every hour of the commitment. No-commit Nova
    provisioned throughput is $60.5 per hour, about $43,560 per 30-day month (CALCULATED: 60.5 x 24 x 30).
  - Azure PTUs: $1.0 per hour each, $720 per PTU per month (CALCULATED).
  - Vertex Provisioned Throughput bills per GSU-hour for the whole commit term (1 week to 1 year).
  - [Bedrock](../products/amazon-bedrock.md), [Azure](../products/azure-ai-foundry-models.md),
    [Vertex](../products/vertex-ai.md)
- **Fireworks dedicated deployments.** "Idle deployments scale to zero after one hour by default", so an idle
  GPU bills for up to an hour. Usage above a reservation "can bill at standard Serverless rates ... Overage isn't
  covered by the SLA". [Fireworks](../products/fireworks-ai.md)
- **Together fine-tuning.** Fine-tuning jobs carry per-job minimum charges of $4.00 to $60.00. Dedicated
  endpoints bill per GPU-hour while deployed. [Together AI](../products/together-ai.md)

### Gateway fees
- **OpenRouter.** "OpenRouter charges a 5.5% ($0.80 minimum) fee on card credit purchases and a 5% fee on crypto
  credit purchases". BYOK: "Pay-as-you-go includes $25,000 per month with no BYOK fee". The fee applies above
  that.
- **Cloudflare AI Gateway.** "A 5% fee is applied to all credits purchased through Unified Billing". Its new
  Observability pricing (per GB ingested and per GB-month stored) took effect on 2026-12-01 for gateways created
  on or after 2026-09-24. [Cloudflare AI Gateway](../products/cloudflare-ai-gateway.md)
- **Portkey.**
  - The free Dev plan is capped at 10K requests a month with "No Overage Allowed", and keeps logs for only 3 days.
  - portkey.ai/pricing now redirects to Palo Alto Networks' "Prisma AIRS AI Gateway" page, which has no prices.
  - [Portkey](../products/portkey.md)
- **HF Inference Providers.** Team and Enterprise credits only apply if requests send `X-HF-Bill-To: <org>`.
  Without that header, usage bills to the personal account. Free users no longer get monthly credits; they had
  $0.10 in December 2025. [HF Inference Providers](../products/hf-inference-providers.md)

### Price changes found in the last 12 months
- **Hugging Face Hub Enterprise seat: ten times dearer.** The 2025-12-08 Wayback snapshot says "Starting at $50 per
  user per month". The live page says "$500 /month per user". [Hugging Face Hub](../products/hugging-face-hub.md)
- **DeepSeek.** In December 2025 the API offered deepseek-chat (V3.2). Today it offers deepseek-flash at
  $0.3 / $1.2 per 1M (peak). [DeepSeek models](../products/deepseek-models.md)
- **Ollama.** Moved from flat Free / Pro / Max plans to pay-as-you-go plus Pro $20, Max $100 and Team $500 with
  dollar credits (change seen after the 2026-01-21 snapshot). [Ollama](../products/ollama.md)
- **Other price histories are not established.** For most other pricing pages, Wayback has snapshots, but they
  are JavaScript shells or archive.org refused the connection. See the report.

### Deprecations and closed doors
- **OpenAI Assistants API** was "officially sunset on August 26, 2026". It forced migration to the Responses and
  Conversations APIs. [Assistants API](../products/openai-assistants-api.md)
- **OpenAI fine-tuning.** "Fine-tuning is closed to new users". No new self-serve jobs from 2026-12-15.
- **DeepSeek legacy model names.** The old names are still accepted but "billed at" the new model's rates. Prices
  are time-of-day based: PEAK and OFF-PEAK, where off-peak is half price.
  [DeepSeek models](../products/deepseek-models.md)

### Inference servers: licence fees and concurrency caps
- **NVIDIA NIM.** The NVIDIA pricing table lists Development as "No term", "Free to use or BYOL + CSP
  Instance Cost(s)". Production costs "$1 / hour / GPU + CSP Instance Cost(s)" or "1 year $4,500 / GPU". That is a licence fee on top of the GPU itself.
  [NVIDIA NIM](../products/nvidia-nim.md)
- **Ollama cloud.** Pay-as-you-go and Pro allow 3 concurrent requests. "Ollama is one account per person", so a
  team cannot share one Pro seat. [Ollama](../products/ollama.md)

### Inconsistent pages
- **Groq.** The models page shows 250K TPM for the Developer plan. The rate-limits page shows 8K TPM "base limits"
  for gpt-oss-120b. The real numbers are behind login. [GroqCloud](../products/groqcloud.md)

## Related
[Pricing hub](../pricing.md) · [Meters glossary](../meters-glossary.md) ·
[Model gateways compared](model-gateways.md) · [Inference servers compared](inference-servers.md) ·
[Open-weight model families](open-weight-model-families.md) · [Model formats](model-formats.md)
