---
title: Model gateways and cloud model platforms compared (L7)
layer: L7
---
# Model gateways and cloud model platforms compared (L7)

Two same-layer comparisons on [L7 Model API / gateway](../layers/l7-model-api-gateway.md). Facts come from the
linked product pages (sources and access date 2026-12-08 there). None of these products runs models in the
gateway table: they forward requests to model APIs or to your own [L8](../layers/l8-inference-server.md) server.

## Table 1: routers and gateways
| | [OpenRouter](../products/openrouter.md) | [LiteLLM](../products/litellm.md) | [Portkey](../products/portkey.md) | [Cloudflare AI Gateway](../products/cloudflare-ai-gateway.md) | [HF Inference Providers](../products/hf-inference-providers.md) |
|---|---|---|---|---|---|
| What it is | hosted router and marketplace | Python SDK + self-hosted proxy | OSS gateway + hosted app + enterprise edition | hosted proxy on Cloudflare's network | hosted router over partner inference providers |
| Self-hostable | no | yes | yes (OSS gateway) | no | no |
| License | proprietary | MIT, except `litellm/enterprise/` | MIT gateway; hosted parts proprietary | proprietary | proprietary |
| API shapes in | Responses, Chat Completions, Anthropic Messages | OpenAI format, `/responses`, `/messages`, `/batches` | OpenAI-compatible | provider-native + OpenAI-style chat completions | OpenAI-compatible chat completions |
| Upstreams | hundreds of third-party models | 100+ providers or your own servers | many (README counts inconsistent) | Workers AI, Bedrock, Anthropic, Azure OpenAI, Vertex, OpenAI, Groq, Mistral, OpenRouter... | Cerebras, Fireworks, Together, Replicate, fal, Novita... |
| Routing / fallback | provider ordering, filters (`zdr`, `data_collection`, `max_price`), automatic fallback | load balancing (fallback details UNVERIFIED) | fallbacks, retries, weighted load balancing, conditional routing | retries and model fallback (root docs only) | `:fastest` / `:cheapest` / `:<provider>`, failover; docs say routing is powered by OpenRouter |
| Caching | passes provider prompt caching through; sticky routing | UNVERIFIED | simple cache; semantic cache enterprise/hosted | exact-match response cache, TTL 60 s to 1 month | unknown |
| Keys, budgets, governance | BYOK (fee above an allowance) | virtual keys, spend tracking, guardrails, admin UI | guardrails; PII redaction enterprise | rate limiting, analytics, logs | HF token, billing at provider rates |
| Pricing model | fee on credit purchase, no per-token markup (vendor); rates not reproduced | free OSS; enterprise paid | free OSS; hosted paid | unknown (not read) | "no markup" (vendor claim) |

**Choosing:** you want one key and no infrastructure: OpenRouter (or HF Inference Providers for open models billed
through Hugging Face). You must keep keys, logs and traffic inside your network or in front of your own vLLM: LiteLLM
or Portkey OSS. You already run on Cloudflare and want caching/rate limits in front of existing provider keys:
Cloudflare AI Gateway.

## Table 2: cloud model platforms
These sell many vendors' models under one cloud's IAM, billing and regions. They are peers of each other, not of the
gateways above (they run the models, or have the vendor run them, inside the cloud's contract).

| | [Amazon Bedrock](../products/amazon-bedrock.md) | [Vertex AI](../products/vertex-ai.md) (now "Gemini platform") | [Microsoft Foundry Models](../products/azure-ai-foundry-models.md) |
|---|---|---|---|
| Current name | Amazon Bedrock | renamed Vertex AI -> Gemini Enterprise Agent Platform -> Gemini platform (Google name-changes page) | Microsoft Foundry (formerly Azure AI Foundry); "Azure OpenAI in Microsoft Foundry models" |
| Own models | Amazon | Gemini, Veo, Lyria | via Azure OpenAI: GPT, gpt-oss, o-series, Sora |
| Partner models | Anthropic, OpenAI, DeepSeek, Moonshot, MiniMax, xAI ("100+") | Claude, Grok, Mistral; open models Llama, DeepSeek, Mistral, Qwen | Cohere, DeepSeek, Meta, Mistral, xAI sold by Azure; Claude (Anthropic-operated) |
| API shapes | Converse, InvokeModel, Anthropic Messages, OpenAI Responses + Chat Completions | unknown (not read) | unknown (not read) |
| Batch | yes (S3 in/out) | unknown | Global / Data Zone batch, 50% off |
| Caching | implicit + explicit, per model | unknown | unknown |
| Residency | Global and Geo cross-Region inference profiles | data-residency page exists (unread) | Global, Data Zone (US/EU/APAC) or single geography |
| Agent product on top (L6, not compared) | [AgentCore](../products/bedrock-agentcore.md), [Bedrock Agents](../products/bedrock-agents.md) | [Gemini Enterprise Agent Runtime](../products/gemini-enterprise-agent-runtime.md) | [Foundry Agent Service](../products/azure-ai-foundry-agent-service.md) |

**Gotchas:** model ids and feature sets differ from the vendor's own API (Bedrock `global.` ids; Vertex vs Gemini
API features); partner models may carry different SLAs (Foundry: "sold by Azure" vs partner). The direct
[Claude API](../products/anthropic-api.md), [OpenAI API](../products/openai-api.md) and
[Gemini API](../products/gemini-api.md) usually get new features first.

## Open gaps
Vertex and Foundry API shapes and caching were not read; LiteLLM and Portkey docs sites were rate-limited during
research. See [inference servers](inference-servers.md) for the L8 engines behind these services.
