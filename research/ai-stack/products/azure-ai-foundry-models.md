---
title: Microsoft Foundry Models (formerly Azure AI Foundry Models, incl. Azure OpenAI)
layer: L7
also_layers: []
role: model-api
operated_by: provider-managed
license: proprietary
maturity: GA with preview parts (docs read 2026-12-08, https://learn.microsoft.com/en-us/azure/foundry/)
vendor: Microsoft
---
# Microsoft Foundry Models (formerly Azure AI Foundry Models, incl. Azure OpenAI)
Foundry Models is the model-serving part of Microsoft Foundry, Azure's platform for hosting and calling models under Azure subscriptions, RBAC and billing. Azure OpenAI is now presented as "Azure OpenAI in Microsoft Foundry models", a subset of the catalog. Enterprises on Azure use it to deploy OpenAI and partner models. It is NOT the models themselves (L9, e.g. [GPT models](gpt-models.md)) and NOT the agent product: [Foundry Agent Service](azure-ai-foundry-agent-service.md) is L6.

**Naming:** the docs URL `learn.microsoft.com/en-us/azure/ai-foundry/` now redirects to `/azure/foundry/` and the product is titled "Microsoft Foundry" (earlier names: Azure AI Foundry, Azure AI Studio). The slug stays `azure-ai-foundry-models`; a "Foundry (classic) portal" doc set still exists.

## Where it sits
- Layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md)
- Runs on: Azure infrastructure ([L14](../layers/l14-compute-infrastructure.md))
- Serves: [Foundry Agent Service](azure-ai-foundry-agent-service.md) (L6) and applications
- Alternatives (same layer): [Amazon Bedrock](amazon-bedrock.md), [Vertex AI](vertex-ai.md); first-party: [OpenAI API](openai-api.md), [Claude API](anthropic-api.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Two catalog categories | "Foundry Models sold by Azure" (hosted and operated by Azure, billed on your Azure subscription, Azure SLAs, includes all Azure OpenAI models plus selected providers like Cohere, DeepSeek, Meta, Mistral AI, xAI) vs "from partners and community" | VERIFIED | https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure (2026-12-08) |
| OpenAI models | Lists GPT-6.2, GPT-6.1, GPT-6, GPT-5.x, gpt-oss, o-series, Sora, embeddings | VERIFIED | same page (2026-12-08) |
| Claude on Foundry | Anthropic lists Microsoft Foundry model IDs for Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5 (Anthropic-operated platform) | VERIFIED | https://docs.claude.com/en/api/overview (2026-12-08) |
| Deployment types | Standard (pay-per-token), Provisioned (reserved PTU), Batch; each Global, Data Zone (US/EU/APAC) or geography | VERIFIED | https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types (2026-12-08) |
| Batch | Global Batch and Data Zone Batch: 50% discount, 24-hour | VERIFIED | same deployment-types page (2026-12-08) |
| Data residency | Data at rest stays in the chosen geography; inference location depends on deployment type (global = any region) | VERIFIED | same page (2026-12-08) |
| Instant access | Preview: call supported models by name without a deployment | VERIFIED | same page (2026-12-08) |
| API shape, caching, hosted tools | Not read in this pass (Azure OpenAI v1 / Responses compatibility expected but unconfirmed) | unknown | - |

## Limits and gotchas
- Two ownership tiers: models sold by Azure get Microsoft SLAs and billing; partner models do not necessarily.
- Geography-based deployment types arrive last with no guaranteed date.
- Model and region availability differs for Azure Government and by cloud.
- Do not confuse Foundry Models (L7) with Foundry Agent Service, Foundry IQ and Foundry Tools.

## Run it locally?
No for the hosted service. A separate "Foundry Local" product runs LLMs on a device (named in the docs nav, not read).

## Pricing
Checked 2026-12-08 · pricing page: https://azure.microsoft.com/en-us/pricing/details/azure-openai/ (the brief's URL .../pricing/details/ai-foundry-models/ returned HTTP 404). The page text is read, but its price cells show "$-" without JavaScript, so the numbers below come from Microsoft's public Azure Retail Prices API (https://prices.azure.com/api/retail/prices, filter serviceName 'Foundry Models', region eastus, effectiveStartDate 2026-11-01), which feeds the pricing page: evidence VERIFIED (vendor price API). USD, East US meters. SKU codes: Gl = Global, DZ = Data Zone, Std = Standard, ShCo = short context, LoCo = long context, Inp / Opt / Cd Inp / Cd Wr = input / output / cached input / cache write.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| GPT-6.2 Astra input / output / cached input, Global Standard, short context | tokens | $8.0 / 1M input tokens, $40.0 / 1M output tokens, $0.4 / 1M cached input | per token | VERIFIED | https://prices.azure.com/api/retail/prices (2026-12-08) |
| GPT-6.2 Astra cache writes, Global Standard | prompt-cache write | $10.0 / 1M (30-min write), $20.0 / 1M (12hr write) | per token | VERIFIED | same |
| GPT-6.2 Astra long context, Global | tokens | $16.0 / 1M input, $60.0 / 1M output, $0.8 / 1M cached input | per token | VERIFIED | same |
| GPT-6.2 Astra, Data Zone Standard | tokens, EU/US data-zone processing | $8.8 / 1M input, $44.0 / 1M output, $0.44 / 1M cached input (+10% over Global) | per token | VERIFIED | same |
| GPT-6.2 Sol, Global Standard | tokens | $2.0 / 1M input, $10.0 / 1M output, $0.1 / 1M cached input; Data Zone $2.2 / $11.0 / $0.11 | per token | VERIFIED | same |
| GPT-6 Luna (cheapest current), Global Standard | tokens | $0.1 / 1M input, $0.5 / 1M output; long context $0.2 / $0.75 | per token | VERIFIED | same |
| Flex (GPT-6.2 Astra, Global) | discounted interruptible processing | $4.0 / 1M input, $20.0 / 1M output, $0.2 / 1M cached input (50% of Standard) | per token | VERIFIED | same |
| Provisioned Managed Global / Data Zone / Regional Unit (Azure OpenAI) | PTU capacity reserved | $1.0 / hour per unit (Global), $1.1 / hour (Data Zone), $2.0 / hour (Regional), pay-as-you-go | per hour per PTU | VERIFIED | same |
| Provisioned Throughput reservation, Global | PTU capacity prepaid | 1 Month: 260.0, 1 Year: 2652.0 (API unit string "1/Hour", reservation price; read as total per PTU per term) | per PTU per term | VERIFIED (price) / interpretation of the unit CALCULATED, check in portal | same |
| Provisioned Throughput - Overage Unit | PTU use above reserved | $2.0 / hour | per hour | VERIFIED | same |
| Third-party / partner models (Llama, Mistral, DeepSeek, Grok, Kimi, MAI, Fireworks, Baseten, Flux) | provisioned units | same hourly PTU rates ($1.0 Global / $1.1 Data Zone / $2.0 Regional per unit-hour); per-token rates for these not read | per hour per unit | VERIFIED (provisioned) / UNVERIFIED (tokens) | same |
| Claude models on Foundry | tokens | no 'Claude' meter found in the Foundry Models retail price list (query returned none); Anthropic lists Foundry IDs, billing path not confirmed | n/a | UNVERIFIED | same |

**Modifiers:** Batch: "Batch API: Language models are also now available in the Batch API for global deployments and three regions, that returns completions within 24 hours for a 50% discount on Global Standard Pricing" (VERIFIED, https://azure.microsoft.com/en-us/pricing/details/azure-openai/, 2026-12-08). Deployment types: Global, Data Zone (EU or US), Regional ("up to 27 regions") per the same page; Data Zone = +10% over Global in the rows read (CALCULATED: 8.8 / 8.0 = 1.10 on Astra; 2.2 / 2.0 on Sol). Flex: 50% of Standard on Global (above). Priority Processing columns exist on the GPT-6.1 / GPT-6 tables (rates not read). Long context: about 2x input rate (16.0 vs 8.0). Parity with first-party: Global Standard rates equal the OpenAI API list ($8.00 / $40.00 / $0.40 for gpt-6.2-astra; $0.10 / $0.50 for gpt-6-luna; [OpenAI API](openai-api.md), read 2026-12-08), Flex equals half; Azure adds Data Zone +10% (OpenAI's own regional endpoints also +10%).
**Free tier and credits:** none seen on the page text; "Try Azure for free" account link only (terms not read) - UNVERIFIED.
**Tier gates:** Provisioned Throughput needs PTU quota; geography deployment types and Priority processing are per model. Quota tiers not read.
**Limits that act like prices:** PTU capacity is a hard throughput cap tied to hourly spend; per-model TPM/RPM quotas are set in Azure, not on the pricing page (not read).
**Idle / hidden costs:** provisioned PTUs bill every hour whether used or not (Global $1.0 / hour = CALCULATED $720 per PTU per 30-day month, 1.0 x 24 x 30); overage units $2.0 / hour; page says prices are estimates, "Actual pricing may vary depending on the type of agreement", and USD is converted at monthly London spot rates for other currencies.
**Price history (last 12 months):** not determinable from Wayback for prices: the archived Azure pages render every rate as "Input: $- Cached Input: $- Output: $-" (prices load by script), so no old rate can be read. Lineup read from the archived pages (VERIFIED-ARCHIVE, https://azure.microsoft.com/en-us/pricing/details/azure-openai/): 2026-01-14 GPT-5.1 series (also "Data Zone" and "Global" rows) http://web.archive.org/web/20260114035446/https://azure.microsoft.com/en-us/pricing/details/azure-openai/ ; 2026-03-09 GPT-5.2 and GPT-5.2 Codex http://web.archive.org/web/20260309151934/https://azure.microsoft.com/en-us/pricing/details/azure-openai/ ; 2026-06-07 GPT-5.5 series with a "Priority Processing (1M Tokens)" column http://web.archive.org/web/20260607170810/https://azure.microsoft.com/en-us/pricing/details/azure-openai/ ; 2026-09-09 GPT-5.6 series (GPT-5.6-sol, with a "Cache writes" column) http://web.archive.org/web/20260909031508/https://azure.microsoft.com/en-us/pricing/details/azure-openai/ . GPT-6 / GPT-6.2 (today's rows) were not listed on any of these captures. The Retail Prices API returns current rows only. The price rows read have effectiveStartDate 2026-11-01.

## Sources
- https://azure.microsoft.com/en-us/pricing/details/azure-openai/ (accessed 2026-12-08)
- http://web.archive.org/web/20260114035446/https://azure.microsoft.com/en-us/pricing/details/azure-openai/ (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260309151934/https://azure.microsoft.com/en-us/pricing/details/azure-openai/ (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260607170810/https://azure.microsoft.com/en-us/pricing/details/azure-openai/ (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260909031508/https://azure.microsoft.com/en-us/pricing/details/azure-openai/ (Wayback, accessed 2026-12-08)
- https://prices.azure.com/api/retail/prices (Azure Retail Prices API, filter serviceName eq 'Foundry Models', accessed 2026-12-08)
- https://azure.microsoft.com/en-us/pricing/details/ai-foundry-models/ (404 on 2026-12-08)
- https://learn.microsoft.com/en-us/azure/foundry/ (redirect from /azure/ai-foundry/, accessed 2026-12-08)
- https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure (accessed 2026-12-08)
- https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types (accessed 2026-12-08)
- https://docs.claude.com/en/api/overview (accessed 2026-12-08)
