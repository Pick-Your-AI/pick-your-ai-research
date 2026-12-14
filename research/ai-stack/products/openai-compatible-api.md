---
title: OpenAI-compatible API (Chat Completions / Responses wire format)
layer: L4
also_layers: []
role: protocol
operated_by: hybrid
license: unknown (no formal spec licence for the de facto format; Open Responses spec licence not checked)
maturity: de facto standard (Chat Completions); Responses format spreading; Open Responses spec version 2026-04-24 (openresponses.org, 2026-12-08)
vendor: OpenAI (de facto; no formal steward)
---
# OpenAI-compatible API (Chat Completions / Responses wire format)
Many model servers and gateways accept the same HTTP requests as OpenAI's `/v1/chat/completions` (and increasingly `/v1/responses`), so that OpenAI client libraries work by changing the base URL. OpenAI defined the format; no standards body governs it, so "compatible" means "mostly compatible". It is hybrid: hosted gateways and local inference servers both implement it. It is NOT OpenAI's service itself (that is [OpenAI API](openai-api.md), L7) and not a guarantee that every parameter behaves the same. A separate community specification, Open Responses, is based on the Responses API (see table). Checked 2026-12-08.

## Where it sits
- Layer: [L4 Protocols](../layers/l4-protocols.md)
- Connects: clients and SDKs (L1/L3) to gateways (L7) and inference servers (L8).
- Speaks / built on: HTTP + JSON, server-sent events for streaming; function-calling shapes from [function calling](function-calling.md).
- Implemented by: [vLLM](vllm.md), [Ollama](ollama.md), [llama.cpp](llama-cpp.md), [LiteLLM](litellm.md), [OpenRouter](openrouter.md), [Gemini API](gemini-api.md), [Anthropic API](anthropic-api.md) (compat layer), [SGLang](sglang.md) (not verified here).
- Alternatives (same layer): native per-provider shapes in [function calling](function-calling.md); Anthropic's Messages format.

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| vLLM | `/v1/chat/completions` and `/v1/responses`; `user` parameter ignored on chat completions; Responses only for text generation models | VERIFIED | https://docs.vllm.ai/en/latest/serving/online_serving/ (2026-12-08) |
| llama.cpp server | Features list: "OpenAI API compatible chat completions, responses, and embeddings routes"; `/completion`, `/embedding` are "not OAI-compatible"; a `/v1/responses` section not confirmed | VERIFIED (list) | https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md (2026-12-08) |
| Ollama | OpenAI compatibility doc returned 404; support not verified here | UNVERIFIED | https://github.com/ollama/ollama/blob/main/docs/openai.md (2026-12-08, 404) |
| LiteLLM | Proxy exposes `/v1/chat/completions`, `/v1/responses`, `/v1/messages`, `/v1/embeddings`; can bridge chat-only models to `/v1/responses` | VERIFIED | https://docs.litellm.ai/docs/supported_endpoints (2026-12-08) |
| OpenRouter | `POST /api/v1/chat/completions` and `/api/v1/responses`; normalises schema across providers; streaming usage in a final chunk with non-empty `choices` (unlike OpenAI); `native_finish_reason` | VERIFIED | https://openrouter.ai/docs/api-reference/overview (2026-12-08) |
| Gemini compat | Base URL `generativelanguage.googleapis.com/v1beta/openai/`; chat, embeddings, images, batches; "still in beta"; unlisted image parameters silently ignored | VERIFIED | https://aistudio.google.com/docs/openai (2026-12-08) |
| Anthropic compat | `/v1/chat/completions` only listed; `strict` on tools ignored; audio/file inputs 400; no prompt caching; `n` must be 1; docs say not a long-term production solution | VERIFIED | https://platform.claude.com/docs/en/api/openai-sdk (2026-12-08) |
| Open Responses spec | Version 2026-04-24, "based on the OpenAI Responses API"; streams end with `response.completed/failed/incomplete`; extension types prefixed with implementer slug; optional WebSocket transport. Logos of Ollama, OpenRouter, vLLM on homepage do not prove conformance | VERIFIED | https://www.openresponses.org/specification (2026-12-08) |

## Limits and gotchas
- What usually differs: ignored or rejected parameters (`strict`, `seed`, `logprobs`, `n`), tool-call and structured-output support, reasoning fields, usage reporting in streams, finish-reason values, and auth headers. Test the exact feature, not just the endpoint.
- Compat layers may be deliberately partial (Anthropic's page says so).
- Steward for the Open Responses spec was not read (governance page not fetched); unknown.
- Support for each server is current as of the pages read; Ollama and SGLang unverified.

## Run it locally?
Yes. [vLLM](vllm.md) and llama.cpp's `llama-server` (default host 127.0.0.1) serve this format on your own hardware; any OpenAI client can point at them.

## Pricing
Checked 2026-12-08 · pricing page: none (open specification)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Specification and reference code | none - nothing metered | $0 - open specification, free (no formal licence for the de facto format, per front matter) | n/a | VERIFIED | page front matter (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** n/a - free specification.
**Tier gates:** none.
**Limits that act like prices:** none from the spec.
**Idle / hidden costs:** a convention, not a product: no cost of its own. "Compatible" providers bill by their own meters (tokens, requests or subscriptions) and may omit features such as caching or tool fees, so read each provider's page (e.g. [OpenRouter](openrouter.md), [LiteLLM](litellm.md)).
**Price history (last 12 months):** no price (free specification); Wayback not checked (API unreachable, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free spec; model tokens billed at L7).

## Sources
1. https://docs.vllm.ai/en/latest/serving/online_serving/ (2026-12-08)
2. https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md (2026-12-08)
3. https://docs.litellm.ai/docs/supported_endpoints (2026-12-08)
4. https://openrouter.ai/docs/api-reference/overview (2026-12-08)
5. https://platform.claude.com/docs/en/api/openai-sdk (2026-12-08)
6. https://www.openresponses.org/specification (2026-12-08)
7. page front matter: licence unknown (2026-12-08)
