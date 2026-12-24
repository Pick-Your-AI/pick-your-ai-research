---
title: OpenTelemetry GenAI semantic conventions
layer: L4
also_layers: []
role: protocol
operated_by: hybrid
license: open-source (OpenTelemetry projects are Apache-2.0; licence of this repo not read)
maturity: Development (not Stable); standalone repo v0.1.0 released 21 Nov (year not shown); sources below, 2026-12-08
vendor: OpenTelemetry (CNCF)
---
# OpenTelemetry GenAI semantic conventions
A set of agreed names (`gen_ai.*` attributes), span kinds and metrics for recording LLM calls, tool executions and agent runs as OpenTelemetry telemetry, so any compatible backend can read traces from any instrumented app. The OpenTelemetry project (a CNCF project) maintains it. It is hybrid: telemetry goes to hosted observability services or to self-hosted backends. It is NOT a tracing backend, an SDK or a product; it is a naming convention. Per the release notes, as of semantic-conventions v1.42.0 (12 June, 2026) the GenAI conventions were moved to a separate repository, open-telemetry/semantic-conventions-genai. Status checked 2026-12-08; the opentelemetry.io pages could not be read (rate-limited, then HTTP 500).

## Where it sits
- Layer: [L4 Protocols](../layers/l4-protocols.md)
- Connects: instrumented apps and SDKs (L1/L3) to observability backends (typically L5 tools and services).
- Speaks / built on: OpenTelemetry traces, metrics and events; OTLP.
- Implemented by: [Langfuse](langfuse.md), [Arize Phoenix](arize-phoenix.md) (through OpenInference; mapping unverified), [LangSmith](langsmith.md) (unverified), [Braintrust](braintrust.md) (unverified).
- Alternatives (same layer): OpenInference (Arize's own attribute spec on OTel traces), OpenLLMetry (Traceloop instrumentation).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Connects what to what | Instrumented GenAI apps to any OTel-compatible backend | VERIFIED | https://github.com/open-telemetry/semantic-conventions-genai (2026-12-08, via search result) |
| Status | Development; per secondary articles no `gen_ai` attribute, span or metric is Stable. An older opentelemetry.io page says "Experimental" | SECONDARY | https://www.dash0.com/knowledge/opentelemetry-genai-semantic-conventions-explained ; https://dev.to/azena-ai/opentelemetrys-genai-semantic-conventions-are-not-stable-yet-heres-what-actually-shipped-in-2026-3mke (2026-12-08) |
| Versions | Core semantic-conventions latest v1.45.0 (02 Nov, year not shown); GenAI repo v0.1.0 "first standalone release" (21 Nov) depends on v1.45.0; v1.42.0 deprecated and moved `gen_ai.*` | VERIFIED | https://github.com/open-telemetry/semantic-conventions/releases ; https://github.com/open-telemetry/semantic-conventions-genai/releases (2026-12-08) |
| Spans | Operations named in v0.1.0 notes: `create_agent`, `invoke_agent`, `invoke_workflow`, `execute_tool`, inference, embeddings, retrieval, plan, memory, A2A client/server | VERIFIED | https://github.com/open-telemetry/semantic-conventions-genai/releases (2026-12-08) |
| Attributes | `gen_ai.agent.name`, `gen_ai.agent.id`, `gen_ai.provider.name`, `gen_ai.input.messages`, `gen_ai.output.messages`, `gen_ai.system_instructions`, `gen_ai.tool.definitions`, `gen_ai.usage.*` | VERIFIED | same (2026-12-08) |
| Langfuse | "Aims to be compliant" with the GenAI conventions; maps `gen_ai.request.model`, `gen_ai.usage.*`; says conventions "are still evolving"; OTLP over HTTP only | VERIFIED | https://langfuse.com/integrations/native/opentelemetry (2026-12-08) |
| OpenInference | Own spec and instrumentations on OTel, "natively supported by Arize Phoenix"; mapping to `gen_ai.*` not stated in README | VERIFIED | https://github.com/Arize-ai/openinference (2026-12-08) |
| OpenLLMetry | Traceloop instrumentation (Apache-2.0); README: "Our semantic conventions are now part of OpenTelemetry!" | VERIFIED | https://github.com/traceloop/openllmetry (2026-12-08) |
| Datadog, LangSmith | Support not checked | UNVERIFIED | none |

## Limits and gotchas
- Not Stable: attribute names changed across releases (v0.1.0 renamed several span operations), so pin versions.
- Opt-in env var `OTEL_SEMCONV_STABILITY_OPT_IN=gen_ai_latest_experimental` was not found on any page read; unknown.
- Older docs under the main semconv repo are deprecated pointers; read the standalone GenAI repo.
- Recording prompts and outputs in attributes can capture sensitive data.
- Anthropic's OpenAI-compat page says that layer does not emit OpenTelemetry spans (that page is on [OpenAI-compatible API](openai-compatible-api.md)).

## Run it locally?
Yes. Instrument with an OpenTelemetry SDK and send OTLP to a self-hosted collector or backend such as self-hosted [Langfuse](langfuse.md) (self-hosting details are on its page).

## Pricing
Checked 2026-12-08 · pricing page: none (open specification)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Specification and reference code | none - nothing metered | $0 - open specification, free (Apache-2.0) | n/a | VERIFIED | https://api.github.com/repos/open-telemetry/semantic-conventions/license (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** n/a - free specification.
**Tier gates:** none.
**Limits that act like prices:** none from the spec.
**Idle / hidden costs:** free conventions, but emitting GenAI spans (especially with prompt/response content captured) raises telemetry volume at whatever backend you use. Example backend: Pydantic Logfire "10M telemetry records /month" free, then "$2 per million additional records" (https://pydantic.dev/pricing, 2026-12-08). Large content attributes may add storage or ingest fees (inference, not measured).
**Price history (last 12 months):** no price (free specification); Wayback not checked (API unreachable, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free spec; model tokens billed at L7).

## Sources
1. https://github.com/open-telemetry/semantic-conventions-genai (2026-12-08)
2. https://github.com/open-telemetry/semantic-conventions-genai/releases (2026-12-08)
3. https://github.com/open-telemetry/semantic-conventions/releases (2026-12-08)
4. https://opentelemetry.io/docs/specs/semconv/gen-ai/ (not read; failed 2026-12-08)
5. https://langfuse.com/integrations/native/opentelemetry (2026-12-08)
6. https://github.com/Arize-ai/openinference (2026-12-08)
7. https://pydantic.dev/pricing (2026-12-08)
8. https://api.github.com/repos/open-telemetry/semantic-conventions/license (2026-12-08)
