---
title: Amazon Bedrock
layer: L7
also_layers: []
role: model-api
operated_by: provider-managed
license: proprietary
maturity: GA (docs read 2026-12-08, https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
vendor: AWS
---
# Amazon Bedrock
Amazon Bedrock is AWS's fully managed service for calling foundation models from many providers through AWS IAM, billing and regional endpoints. Teams already on AWS use it to reach Amazon, Anthropic, OpenAI, DeepSeek, Moonshot AI, MiniMax and xAI models without separate vendor contracts. It is NOT a model ([Claude](claude-models.md), [GPT](gpt-models.md) and others are L9 artifacts) and the agent products on top, [Bedrock Agents](bedrock-agents.md) and [AgentCore](bedrock-agentcore.md), are L6.

## Where it sits
- Layer: [L7 Model API / gateway](../layers/l7-model-api-gateway.md)
- Runs on: AWS regions ([L14](../layers/l14-compute-infrastructure.md))
- Serves: [Bedrock Agents](bedrock-agents.md), [AgentCore](bedrock-agentcore.md) and application code
- Speaks: Converse, InvokeModel, native Anthropic Messages, OpenAI Responses and Chat Completions ([OpenAI-compatible API](openai-compatible-api.md))
- Alternatives (same layer): [Vertex AI](vertex-ai.md), [Azure AI Foundry Models](azure-ai-foundry-models.md); first-party: [Claude API](anthropic-api.md), [OpenAI API](openai-api.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| API shapes | On `bedrock-runtime`: Anthropic Messages API (`/anthropic` path), OpenAI Responses and Chat Completions, Converse, InvokeModel; docs recommend `bedrock-runtime` for new apps | VERIFIED | https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html (2026-12-08) |
| Model providers | "100+ foundation models" from Amazon, Anthropic, DeepSeek, Moonshot AI, MiniMax, OpenAI, xAI | VERIFIED | same page (2026-12-08) |
| Newly listed | OpenAI GPT-5.6 Sol/Terra/Luna and GPT-6 Astra, xAI Grok 4.6 shown as new on this page | VERIFIED (what's-new list) | same page (2026-12-08) |
| Hosted tools | Built-in server-side Web Search for OpenAI GPT models via Responses API, AWS-hosted index; US East (N. Virginia, Ohio) and US West (Oregon) | VERIFIED | same page (2026-12-08) |
| Batch | Batch inference via S3 input/output; not for provisioned models; no tool calling with Converse invocation type | VERIFIED | https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html (2026-12-08) |
| Caching | Implicit and explicit prompt caching, support varies by model and API | VERIFIED | https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-caching.html (2026-12-08) |
| Cross-Region inference | Global and Geo cross-Region inference profiles (incl. US Geo CRIS) | VERIFIED | what-is-bedrock page (2026-12-08) |
| Data residency | Not read in detail; geo profiles imply region scoping | unknown | - |

## Limits and gotchas
- Features and model IDs differ from the vendor's own API (e.g. `global.` prefixed IDs for cross-Region profiles).
- Batch tool calling needs InvokeModel invocation type; Converse batch fails with 400.
- Model availability is per-region; Web Search only in three regions.

## Run it locally?
No. Managed AWS service. Open-weight models in the catalog can be self-hosted elsewhere, but Bedrock itself cannot.

## Pricing
Checked 2026-12-08 · pricing page: https://aws.amazon.com/bedrock/pricing/ . USD, region US East (N. Virginia). Note on method: the page HTML holds placeholders (`priceOf!...`); the numbers were resolved from the page's own pricing-data endpoint (https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/bedrockfoundationmodels/USD/current/bedrockfoundationmodels.json and .../bedrock/USD/current/bedrock.json), US East entries, so every rate below is "VERIFIED (page data endpoint)". Table text is quoted from the page; per-1M figures are the page's "Price per 1M tokens" columns. Bedrock model-provider rates are billed by AWS, not by the model vendor.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Claude Sonnet 5.5 input / output (Global cross-region inference) | prompt / generated tokens | $2 / 1M input tokens, $10 / 1M output tokens | per token | VERIFIED | https://aws.amazon.com/bedrock/pricing/ (2026-12-08) |
| Claude Sonnet 5.5 cache write 5m / 1h / read | prompt caching | $2.5 / 1M (5m write), $4 / 1M (1h write), $0.1 / 1M (cache read). Page note: "Starting October 7, 2026, cache read pricing for Claude Sonnet 5.5 is reduced by 50% from the prior rate." | per token | VERIFIED | same |
| Claude Haiku 5.5 (cheapest current Claude) | tokens | $0.1 / 1M input, $0.5 / 1M output, $0.125 5m write, $0.2 1h write, $0.01 cache read; "Long Context" row $0.5 / $2.5 / $0.625 / $1 / $0.05 | per token | VERIFIED | same |
| Claude Fable 5.2 (flagship on page) | tokens | $8 / 1M input, $40 / 1M output, $10 5m write, $16 1h write, $0.2 cache read | per token | VERIFIED | same |
| Claude Opus 5.5 | tokens | $4 / 1M input, $20 / 1M output, $0.2 cache read | per token | VERIFIED | same |
| Claude batch (Opus 5, Sonnet 4.6, Haiku 4.5 etc.) | async jobs via S3 | e.g. Claude Opus 5 batch $2.5 / 1M input, $12.5 / 1M output; Sonnet 5.5, Haiku 5.5, Fable 5.2 batch: "N/A" | per token | VERIFIED | same |
| Geo and In-region Cross-region Inference, Claude Sonnet 5.5 | same tokens, geo-fenced profile | $2.2 / 1M input, $11 / 1M output, $0.11 / 1M cache read (+10% over Global) | per token | VERIFIED | same |
| Reserved Tier, Claude Sonnet 4.6 (Global) | reserved token-per-minute capacity | $0.18 per hour per 1K input TPM, $0.9 per hour per 1K output TPM with 1-month commitment; $0.162 / $0.81 with 3-month commitment (Geo: $0.198 / $0.99; $0.1782 / $0.891). Only Opus 4.6/4.5, Haiku 4.5, Sonnet 4.6/4.5 listed | per hour per 1K TPM | VERIFIED | same |
| Provisioned Throughput, Anthropic models | dedicated model units | "For Provisioned Throughput pricing, please reach out to your account team." (contact sales) | n/a | VERIFIED | same |
| Amazon Nova 2 Lite (Standard, Global) | tokens | $0.3 / 1M input, $2.5 / 1M output; cache read 75% less than input price | per token | VERIFIED | same |
| Amazon Nova Micro (cheapest Nova) | tokens | $0.035 / 1M input, $0.14 / 1M output; cache read $0.00875 / 1M | per token | VERIFIED | same |
| Amazon Nova Pro | tokens | $0.8 / 1M input, $3.2 / 1M output; cache read $0.2 / 1M | per token | VERIFIED | same |
| Nova Provisioned Throughput (Micro/Lite/Pro/2 Lite) | model units | $60.5 per hour per model unit, no commitment; $55 with 1-month; $30.25 with 6-month | per hour per model unit | VERIFIED | same |
| gpt-oss-120b / gpt-oss-20b (OpenAI open-weight) | tokens | Standard $0.15 / $0.6 and $0.07 / $0.3 per 1M input / output tokens; Priority $0.2625 / $1.05 (120b); Flex $0.075 / $0.3 (120b) | per token | VERIFIED | same |
| GPT-5.6 / GPT-6 (OpenAI frontier) on Bedrock | tokens | page text mentions promotions (GPT-5.6 Sol promo ended 2026-11-30; GPT-6.2 Astra Ultrafast 3x until 2027-02-28, then 6x) but no per-token rates were in the page data read; see https://platform.openai.com/docs/pricing for first-party rates | n/a | UNVERIFIED (rates on Bedrock) | same |
| Guardrails, text filters | text units (1,000 characters; "5600 characters, charged for 6 text units") | Content filters $0.15 per 1,000 text units; denied topics $0.15; sensitive info $0.10; contextual grounding $0.10; Automated Reasoning $0.17 per 1,000 text units per policy; image content $0.00075 per image; regex and word filters Free | per text unit | VERIFIED | same |
| Knowledge Bases (Managed) | index storage + retrieve calls | $5.00 per GB of raw data / month index storage; $1.00 per 1,000 API calls Standard Retrieval; Agentic Retrieval $4.00 per 1,000 + $1.00 per 1,000 underlying Retrieve calls; managed parser, embeddings, reranker $0 | per GB-month / per call | VERIFIED | same |
| Web Search tool | each web search | $12 per 1K Tool Calls | per call | VERIFIED | same |
| Intelligent Prompt Routing | routed requests | $1 per 1,000 requests | per request | VERIFIED | same |
| AgentCore | agent runtime | not on this page (see [AgentCore](bedrock-agentcore.md)) | n/a | UNVERIFIED | - |

**Modifiers:** Batch: "select foundation models ... for batch inference at a 50% lower price compared to on-demand inference pricing"; not offered on newest Claude rows (N/A). Service tiers: "Priority tier pricing is at 75% premium to Standard tier pricing"; "Flex tier and Batch pricing are at 50% discount to Standard tier pricing" (footnotes on model-family tables; Nova 2 Lite: Standard $0.3 / $2.5, Priority $0.525 / $4.375, Flex $0.15 / $1.25, Batch $0.15 / $1.25 per 1M tokens, VERIFIED). Cross-region: Global CRIS = base list; Geo/In-region profiles +10% (Sonnet 5.5 $2 to $2.2 input; Haiku 5.5 $0.1 to $0.11). Prompt cache: separate 5m and 1h write rates for Claude, 30-minute write for some Amazon models. Long context: Haiku 5.5 "Long Context" rows are 5x input and output. Parity with first-party: Claude Global-profile rates equal Anthropic's API list rates read today (Sonnet 5.5 $2 / $10, Haiku 5.5 $0.10 / $0.50, Fable 5.2 $8 / $40, https://platform.claude.com/docs/en/about-claude/pricing.md, 2026-12-08), and the +10% geo premium matches Anthropic's regional/multi-region premium text; first-party OpenAI GPT rates not confirmed on Bedrock (see UNVERIFIED).
**Free tier and credits:** page has a "Get started for free" link; no free-token allowance read - UNVERIFIED.
**Tier gates:** Claude Mythos models: "Access ... is gated and requires approval. Contact your Anthropic account team." Provisioned Throughput for Anthropic: contact account team. Priority / Flex tiers only for listed models.
**Limits that act like prices:** quotas per model/region are in AWS Service Quotas, not on the pricing page (not read). Reserved Tier commits you to hourly TPM capacity for 1 or 3 months whether used or not.
**Idle / hidden costs:** Provisioned Throughput and Reserved Tier bill every hour of the commitment, used or not (no-commit Nova PT $60.5 / hour = CALCULATED about $43,560 per 30-day month, 60.5 x 24 x 30); custom-model storage $1.95 per month (Nova); Knowledge Base index $5.00 per GB-month while idle; Web Search $12 per 1K calls on top of tokens; Guardrails charge per text unit on both input and output; model evaluation human task $0.21.
**Price history (last 12 months):** Wayback closest to 20251208: http://web.archive.org/web/20251208185759/https://aws.amazon.com/bedrock/pricing/ . It also uses `priceOf!` placeholders, so old rates could not be read (CDX list failed, curl exit 7). Lineup change CALCULATED from the snapshot text: on 2025-12-08 the Claude rows were Opus 4.5, Haiku 4.5, Sonnet 4.5, Sonnet 4, Opus 4.1, Opus 4 (no Claude 5.x); today's page lists Claude Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5 and others (new models, not a repricing of old ones). Dated changes on page: Claude Sonnet 5.5 cache read -50% from 2026-10-07 (VERIFIED, page note); GPT-5.6 Sol promo ended 2026-11-30.

## Sources
- https://aws.amazon.com/bedrock/pricing/ (accessed 2026-12-08)
- https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/bedrockfoundationmodels/USD/current/bedrockfoundationmodels.json (page data, accessed 2026-12-08)
- https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/bedrock/USD/current/bedrock.json (page data, accessed 2026-12-08)
- https://platform.claude.com/docs/en/about-claude/pricing.md (comparison, accessed 2026-12-08)
- https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html (accessed 2026-12-08)
- https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-caching.html (accessed 2026-12-08)
- https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html (accessed 2026-12-08)
- https://docs.claude.com/en/docs/about-claude/models/overview (Bedrock model IDs, accessed 2026-12-08)
