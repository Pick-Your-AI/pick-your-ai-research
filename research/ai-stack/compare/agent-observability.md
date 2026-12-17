---
title: "Agent observability and evals: LangSmith vs Langfuse vs Arize Phoenix vs Braintrust"
layer: L5
---
# Agent observability and evals: LangSmith vs Langfuse vs Arize Phoenix vs Braintrust

Tracing/eval backends are an [L5](../layers/l5-tools-services.md) sub-kind: the agent (L3 framework or L6
platform) sends them spans for every model call, tool call and agent step; humans and LLM judges then score runs,
build datasets and run experiments. The wire format they increasingly share is OpenTelemetry, with the L4
[OTel GenAI semantic conventions](../products/otel-genai.md) (still "Development" status) or Arize's
OpenInference attribute set. Facts are sourced on the linked pages (accessed 2026-12-08).

## Side by side
| | [LangSmith](../products/langsmith.md) | [Langfuse](../products/langfuse.md) | [Arize Phoenix](../products/arize-phoenix.md) | [Braintrust](../products/braintrust.md) |
|---|---|---|---|---|
| Vendor (Dec 2026) | LangChain Inc | ClickHouse (acquired Langfuse, announced 2026-01-16) | Arize AI | Braintrust Data |
| operated_by | hybrid: SaaS (US/EU); self-host is an Enterprise add-on | hybrid: Langfuse Cloud + self-hosted OSS | hybrid: self-hosted OSS Phoenix; commercial Arize AX is the hosted product | hybrid: control plane hosted by Braintrust, data plane can run in your own cloud via BYOC (Enterprise) |
| Licence | platform proprietary; SDK MIT | MIT outside `ee/` directories; `ee/` under its own licence (open core) | Elastic License 2.0 (source-available, not OSI): no offering it as a managed service | platform proprietary; SDK licence unknown |
| OpenTelemetry ingest | OTLP at `<api>/otel` | OTLP at `/api/public/otel` (HTTP JSON/protobuf, no gRPC); maps GenAI attributes, "aims to be compliant" | OpenInference natively; converts OTel `gen_ai.*` to OpenInference since 15.10.0 (2026-05) | `BraintrustSpanProcessor` / `@braintrust/otel`; GenAI-convention support unknown |
| MCP | hosted Remote MCP (standalone server deprecated) | official MCP server (Streamable HTTP, project API keys) | remote MCP built into Phoenix at `/mcp` | Braintrust-hosted MCP server; Loop assistant can connect external MCP servers (preview/cloud-only status unconfirmed) |
| Free tier | Developer plan $0 per seat; Plus $39/seat/month incl. 10K traces | Cloud Hobby: 50k units/month, 30 days data, 2 users | OSS self-host has no service quota; AX pricing unknown | $0 plan exists; limits unknown |
| Tied to a framework? | No (any OTel source), but deepest with LangChain/LangGraph | No | No | No |

## How they differ in practice
- **Self-hosting and licence.** Langfuse is the only one of the four whose core is OSI open source (MIT, with an
  `ee/` carve-out). Phoenix is free to self-host but under ELv2, which forbids offering it as a hosted service.
  LangSmith and Braintrust self-host/hybrid options are enterprise sales items.
- **Data residency.** Braintrust's split (hosted UI/control plane, data plane in your cloud) is a different
  model from "all SaaS" or "all self-hosted".
- **Instrumentation lock-in is low** if you emit OpenTelemetry: all four ingest OTLP in some form, though each
  maps attributes differently while the GenAI conventions are unstable. Pin convention versions.
- **Ownership changes** in 2026: Langfuse joined ClickHouse; promptfoo (an OSS eval/red-teaming CLI,
  [page](../products/promptfoo.md)) was acquired by OpenAI (announced 2026-03-09). promptfoo is an eval
  runner, not a tracing backend, so it is not in the table.

## Not compared
Trace volume pricing across vendors is not comparable (units, traces, GB and scores are counted differently);
read each pricing page. No performance testing was done.
