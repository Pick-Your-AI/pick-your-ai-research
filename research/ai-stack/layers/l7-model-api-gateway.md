---
title: L7 Model API / gateway
layer: L7
---
# L7 Model API / gateway

**Definition.** L7 is where you send tokens in and get tokens out over the network (or through a proxy), and
**somebody else chose and runs the inference server**. You pick a model by name; you do not pick the GPU, the
engine or the batch size. A hosted service that wraps an L8 server (for example a provider running vLLM) is L7.

## What belongs / what does not
- Belongs: first-party model APIs, cloud model platforms, open-model inference providers, routers and gateways
  (hosted or self-hosted proxies that forward to other L7 APIs).
- Does not belong: the model family itself (L9, e.g. [Claude models](../products/claude-models.md) vs
  [Claude API](../products/anthropic-api.md)); the process that runs the forward pass (L8, e.g.
  [vLLM](../products/vllm.md)); agent runtimes with sessions, agent identity and lifecycle (L6, e.g.
  [Bedrock AgentCore](../products/bedrock-agentcore.md)); the wire format as a spec implemented by many
  ([OpenAI-compatible API](../products/openai-compatible-api.md), L4).

## Boundary tests
1. Can you choose and restart the server process? Yes -> L8. No, you only call an endpoint -> L7.
2. Does it run models itself or only forward requests? Forward only -> gateway sub-kind of L7 (still L7, even if
   you self-host the proxy, because the proxy does not load weights).
3. Does it host *agents* as resources (deploy/invoke/sessions)? -> L6 (see the L6 test in the taxonomy). Hosted
   tools on a model API (web search, code execution as a request option) keep a product on L7; the Responses API is
   the documented boundary case ([OpenAI Responses API](../products/openai-responses-api.md)).

## Sub-kinds
| sub-kind | what it is | examples |
|---|---|---|
| First-party model API | the model maker sells its own models | [Claude API](../products/anthropic-api.md), [OpenAI API](../products/openai-api.md), [Gemini API](../products/gemini-api.md), [Mistral API](../products/mistral-api.md) |
| Cloud model platform | a hyperscaler sells many vendors' models under its own IAM, billing, regions | [Amazon Bedrock](../products/amazon-bedrock.md), [Vertex AI](../products/vertex-ai.md), [Azure AI Foundry Models](../products/azure-ai-foundry-models.md) |
| Open-model inference provider | runs open-weight models on its own fleet | [Together AI](../products/together-ai.md), [Fireworks AI](../products/fireworks-ai.md), [GroqCloud](../products/groqcloud.md), [Cerebras Inference](../products/cerebras-inference.md), [HF Inference Providers](../products/hf-inference-providers.md) (a router over partners) |
| Router / gateway | one endpoint in front of many providers: routing, keys, budgets, caching, logs | [OpenRouter](../products/openrouter.md) (hosted), [LiteLLM](../products/litellm.md), [Portkey](../products/portkey.md) (self-hostable), [Cloudflare AI Gateway](../products/cloudflare-ai-gateway.md) (hosted) |

## Comparison table
(filled from the product pages; "unknown" where the page has no source)

All cells come from the linked product pages (sources there, accessed 2026-12-08).

| product | vendor | sub-kind | operated_by | API shapes | whose models | hosted tools | batch / caching | license | maturity |
|---|---|---|---|---|---|---|---|---|---|
| [Claude API](../products/anthropic-api.md) | Anthropic | first-party | provider-managed | own Messages API; OpenAI SDK compatibility (not for production, per vendor) | Claude only | web search, web fetch, code execution, tool search | batch 50% off; prompt caching 5 min / 1 h | proprietary | GA |
| [OpenAI API](../products/openai-api.md) | OpenAI | first-party | provider-managed | Responses, Chat Completions (the de-facto standard) | OpenAI only | web/file search, code interpreter, computer use, image gen, remote MCP (Responses) | batch 50% off; prompt caching | proprietary | GA |
| [Gemini API](../products/gemini-api.md) | Google | first-party | provider-managed | Interactions, generateContent, Live; OpenAI-compatible endpoint | Google (Gemini, Veo-class media models) | Google Search grounding | batch 50% off (generateContent only); implicit + explicit caching | proprietary | GA |
| [Mistral API](../products/mistral-api.md) | Mistral AI | first-party | provider-managed | own chat completions; OpenAI-compatible (preview) | Mistral + some third-party open weights (GLM, DeepSeek) | in separate Agents API (L6) | batch 50% off; prompt caching | proprietary | GA |
| [Amazon Bedrock](../products/amazon-bedrock.md) | AWS | cloud platform | provider-managed | Converse, InvokeModel, Anthropic Messages, OpenAI Responses + Chat Completions | 100+ from Amazon, Anthropic, OpenAI, DeepSeek, Moonshot, MiniMax, xAI | web search for OpenAI models (3 US regions) | batch via S3; implicit + explicit caching | proprietary | GA |
| [Vertex AI](../products/vertex-ai.md) (now "Gemini platform") | Google Cloud | cloud platform | provider-managed | unknown (not read) | Gemini + partner (Claude, Grok, Mistral) + open (Llama, DeepSeek, Qwen) | unknown | unknown | proprietary | GA, renamed twice |
| [Microsoft Foundry Models](../products/azure-ai-foundry-models.md) | Microsoft | cloud platform | provider-managed | unknown (not read) | Azure OpenAI (GPT, gpt-oss) + Cohere, DeepSeek, Meta, Mistral, xAI; Claude (Anthropic-operated) | unknown | Global / Data Zone batch 50% off; caching unknown | proprietary | GA with preview parts |
| [Together AI](../products/together-ai.md) | Together AI | open-model provider (also L14 clusters) | provider-managed | OpenAI-compatible, Anthropic Messages | third-party open weights | none (server tools return 400) | batch exists (UNVERIFIED detail); automatic prefix caching | proprietary | GA |
| [Fireworks AI](../products/fireworks-ai.md) | Fireworks AI | open-model provider | provider-managed | OpenAI-compatible; Anthropic page UNVERIFIED | 100+ open models | unknown | batch paused for new jobs; caching guide exists | proprietary | GA |
| [GroqCloud](../products/groqcloud.md) | Groq | open-model provider | provider-managed | OpenAI-compatible incl. Responses | Llama, gpt-oss, Whisper, Qwen previews | unknown | batch 50% off; caching (gpt-oss only) | proprietary | GA |
| [Cerebras Inference](../products/cerebras-inference.md) | Cerebras | open-model provider | provider-managed | OpenAI-compatible | gpt-oss, Qwen (shared); more on dedicated | unknown | batch private preview; caching unknown | proprietary | GA (batch preview) |
| [HF Inference Providers](../products/hf-inference-providers.md) | Hugging Face | router over partner providers | provider-managed | OpenAI-compatible router + HF clients | open models served by partners | none documented | unknown | proprietary | GA |
| [OpenRouter](../products/openrouter.md) | OpenRouter | router (hosted) | provider-managed | Responses, Chat Completions, Anthropic Messages | hundreds, third-party | unknown | batch API; provider prompt caching passed through | proprietary | GA |
| [LiteLLM](../products/litellm.md) | BerriAI | gateway (self-hostable) | hybrid | OpenAI format; `/messages`; `/responses` | 100+ providers or your own L8 server | n/a | `/batches`; caching UNVERIFIED | MIT (+ enterprise dir) | GA |
| [Portkey](../products/portkey.md) | Portkey | gateway (self-hostable + hosted) | hybrid | OpenAI-compatible | many providers (README counts inconsistent) | guardrails (not tools) | simple cache; batch UNVERIFIED | MIT gateway; hosted proprietary | GA |
| [Cloudflare AI Gateway](../products/cloudflare-ai-gateway.md) | Cloudflare | gateway (hosted) | provider-managed | provider-native + OpenAI-style chat completions | providers incl. Workers AI, Bedrock, Anthropic, OpenAI, Vertex | n/a | exact-match cache; batch UNVERIFIED | proprietary | GA |

## Depends on (below) / serves (above)
- Below: an L8 inference server (vLLM, SGLang, TensorRT-LLM, proprietary engines) running L9 weights on L14 compute.
  For first-party APIs the L8 engine is usually not public.
- Above: L6 managed agent platforms, L3 frameworks and SDKs, L1 apps. Most speak the L4
  [OpenAI-compatible](../products/openai-compatible-api.md) wire format in addition to their own.

## Open questions
- Naming churn in 2026 (Vertex AI vs Gemini Enterprise Agent Platform; Azure AI Foundry vs Microsoft Foundry): see
  the product pages for the sourced current names.
- Hosted tools blur L7/L6; we keep a product on L7 unless it passes the three-part L6 test.

Comparisons: [Model gateways and cloud model platforms](../compare/model-gateways.md).
