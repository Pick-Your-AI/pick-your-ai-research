---
title: Function calling / tool-calling schemas
layer: L4
also_layers: []
role: protocol
operated_by: hybrid
license: unknown (per-provider API terms; no common spec licence)
maturity: GA per provider (no common standard; checked 2026-12-08)
vendor: none (per-provider convention)
---
# Function calling / tool-calling schemas
"Function calling" (also "tool use") is the convention by which a model API lets you describe functions with a name, description and JSON-Schema-style parameters, and returns a structured request to call one. It is NOT one standard: OpenAI, Anthropic and Google each define their own request and response shapes, and the shapes differ in field names, result-return format and schema dialect. It is hybrid in that the schema travels to a hosted model API (L7) or to a local inference server (L8) that copies a provider's shape (see [OpenAI-compatible API](openai-compatible-api.md)). It is not [MCP](mcp.md) (which standardises how tools are discovered and hosted, then gets mapped to these shapes by the client) and not [OpenAPI](openapi.md). Checked 2026-12-08; parts of the Anthropic page and the older Gemini shape come from search-result summaries (marked SECONDARY).

## Where it sits
- Layer: [L4 Protocols](../layers/l4-protocols.md)
- Connects: an app or SDK (L1/L3) to a model API (L7) or inference server (L8).
- Implemented by: [OpenAI API](openai-api.md), [Anthropic API](anthropic-api.md), [Gemini API](gemini-api.md); frameworks that normalise them: [Vercel AI SDK](vercel-ai-sdk.md), [LiteLLM](litellm.md).
- Alternatives (same layer): [MCP](mcp.md), [OpenAPI](openapi.md).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| OpenAI definition (Responses API) | Flat tool object: `type: "function"`, `name`, `description`, `parameters` (JSON Schema), `strict` | VERIFIED | https://developers.openai.com/api/docs/guides/function-calling (2026-12-08) |
| OpenAI call and result | Output item `type: "function_call"` with `call_id`, `name`, `arguments` (JSON string); result sent as input item `function_call_output` with `call_id` and string `output` | VERIFIED | same (2026-12-08) |
| OpenAI strict mode | `strict: true` per function; needs `additionalProperties: false` and all properties in `required`; Responses API normalises if omitted, Chat Completions non-strict by default (those two points from a summarised part of the page) | VERIFIED / SECONDARY | same (2026-12-08) |
| OpenAI tool_choice, parallel | `auto`, `required`, force one function, `allowed_tools`, `none`; multiple `function_call` items per turn, `parallel_tool_calls: false` limits | VERIFIED (summarised part) | same (2026-12-08) |
| Anthropic definition | Tool with `name`, `description`, `input_schema` (JSON Schema, `additionalProperties: false` in strict examples), optional top-level `strict: true`; strict mode "guarantees" schema-conformant parameters via the same grammar pipeline as structured outputs | VERIFIED (lead re-read the .md docs page 2026-12-08) | https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use (2026-12-08) |
| Anthropic call and result | Model returns `tool_use` content block with `input`; you reply with a `tool_result` block whose `tool_use_id` matches | SECONDARY | https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview (2026-12-08) |
| Anthropic strict and forcing | Strict mode accepts a JSON Schema subset, `additionalProperties: false` required on objects; on listed newer models `tool_choice` `any`/`tool` returns 400 and `auto` + strict is recommended | SECONDARY | strict-tool-use page above (2026-12-08) |
| Gemini definition (current docs) | The function-calling guide now shows the Interactions API (`POST /v1beta/interactions`): flat tool object `{"type": "function", "name", "description", "parameters"}` (JSON-Schema-style object); the model returns a step of `type: "function_call"`; you send back an input item `type: "function_result"` with `name` and `call_id`. The older generateContent shape (`tools[].functionDeclarations[]`, `functionCall` / `functionResponse` parts, OpenAPI-style schema subset) is not shown on that page; its current status was not checked | VERIFIED (lead fetched the page 2026-12-08) | https://ai.google.dev/gemini-api/docs/function-calling (2026-12-08) |

### Comparison
| | OpenAI (Responses) | Anthropic (Messages) | Gemini (Interactions API, current docs) | Gemini (generateContent, older shape) |
|---|---|---|---|---|
| Schema field | `parameters` | `input_schema` | `parameters` | `parameters` in `functionDeclarations` |
| Dialect | JSON Schema | JSON Schema | JSON-Schema-style object | OpenAPI-style subset (SECONDARY) |
| Call is | `function_call` output item | `tool_use` content block | `function_call` step | `functionCall` part |
| Result is | `function_call_output` input item | `tool_result` block | `function_result` input item (`call_id`) | `functionResponse` part |
| Strict flag | `strict` | `strict` | unknown | unknown |
| Arguments type | JSON string | JSON object | unknown | object |

Note how close the current Gemini Interactions shape is to OpenAI's Responses shape; the three remain separate per-vendor conventions, not one spec.

## Limits and gotchas
- The Anthropic call/result row and the older Gemini generateContent column are SECONDARY: re-verify before relying on field names.
- Chat Completions uses a different, nested shape (`tool_calls`, `role: "tool"`) that was not read here.
- Strict modes support only a JSON Schema subset; schemas valid elsewhere may be rejected.
- Gemini's function schema differs from its structured-output `response_schema` (forum report, SECONDARY); type-name casing varies between samples.
- Provider docs say some newer models restrict forced tool use or require a given API; check per model.

## Run it locally?
Yes, indirectly: local servers such as [vLLM](vllm.md), [Ollama](ollama.md) and [llama.cpp](llama-cpp.md) expose OpenAI-style tool calling; support depends on the model and server (not verified here).

## Pricing
Checked 2026-12-08 · pricing page: none (open specification)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Specification and reference code | none - nothing metered | $0 - open specification, free (no common spec licence; each provider's API terms apply, per front matter) | n/a | VERIFIED | page front matter (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** n/a - free specification.
**Tier gates:** none.
**Limits that act like prices:** none from the spec.
**Idle / hidden costs:** tool/function definitions are sent as input tokens: Anthropic prices tool use on "The total number of input tokens sent to the model (including in the `tools` parameter)" and adds a tool-use system prompt of 286 tokens on Claude Sonnet 5.5 (https://platform.claude.com/docs/en/about-claude/pricing, 2026-12-08); the tokens recur on every request that carries the tools. Provider-side tool fees (OpenAI: web search "$10.00 / 1k calls", file search "$2.50 / 1k calls", containers; see [OpenAI Agents SDK](openai-agents-sdk.md), https://platform.openai.com/docs/pricing) are separate; plain user-defined function calls are billed only as tokens.
**Price history (last 12 months):** no price (free specification); Wayback not checked (API unreachable, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free spec; model tokens billed at L7).

## Sources
1. https://developers.openai.com/api/docs/guides/function-calling (2026-12-08)
2. https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview (2026-12-08, search result only)
3. https://docs.claude.com/en/docs/agents-and-tools/tool-use/strict-tool-use.md (2026-12-08, read by lead)
4. https://ai.google.dev/gemini-api/docs/function-calling (2026-12-08, read by lead)
5. https://platform.claude.com/docs/en/about-claude/pricing (2026-12-08) - tool use pricing
6. https://platform.openai.com/docs/pricing (2026-12-08)
