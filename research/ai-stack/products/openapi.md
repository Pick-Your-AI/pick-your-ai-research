---
title: OpenAPI Specification (as tool specs)
layer: L4
also_layers: []
role: protocol
operated_by: hybrid
license: open-source (Apache-2.0)
maturity: GA (OAS 3.2.1, 10 September 2026; spec.openapis.org/oas/latest.html, 2026-12-08)
vendor: OpenAPI Initiative (Linux Foundation)
---
# OpenAPI Specification (as tool specs)
The OpenAPI Specification (OAS) is a vendor-neutral format for describing HTTP APIs: paths, operations, parameters, request and response schemas. The OpenAPI Initiative, a Linux Foundation project, maintains it. It was not designed for AI agents, but because each operation has a name, description and JSON-Schema-based inputs, frameworks reuse it to generate agent tools. It is hybrid: the described APIs can be hosted or self-hosted. OAS is NOT an agent protocol, not a runtime, and not the same as [function calling](function-calling.md) schemas or [MCP](mcp.md), although converters between them exist. Status checked 2026-12-08.

## Where it sits
- Layer: [L4 Protocols](../layers/l4-protocols.md)
- Connects: any HTTP API (L5 tools and services) to an agent framework or SDK (L3) that turns operations into tools.
- Speaks / built on: JSON/YAML documents, JSON Schema, HTTP.
- Implemented by: [Google ADK](google-adk.md) (OpenAPIToolset), [MCP](mcp.md) server generators (third-party converters), ChatGPT custom GPT Actions in [ChatGPT](chatgpt.md) (see caveat below).
- Alternatives (same layer): [MCP](mcp.md), [function calling](function-calling.md).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Connects what to what | Describes an HTTP API so clients and tools can call it | VERIFIED | https://spec.openapis.org/oas/latest.html (2026-12-08) |
| Current version | OAS 3.2.1, 10 September 2026 ("no significant changes"); also published: 3.2.0, 3.1.2, 3.1.1, 3.1.0, 3.0.4 (years not shown on releases page) | VERIFIED | https://spec.openapis.org/oas/latest.html ; https://github.com/OAI/OpenAPI-Specification/releases (2026-12-08) |
| Steward and licence | OpenAPI Initiative, a Linux Foundation project; Apache-2.0 | VERIFIED | https://spec.openapis.org/oas/latest.html ; https://www.openapis.org (2026-12-08) |
| Transport | HTTP (the API being described); the spec is a static document | VERIFIED | https://spec.openapis.org/oas/latest.html (2026-12-08) |
| Auth model | Describes the target API's security schemes; OAS itself has no auth | VERIFIED (partly from a summarised page) | https://spec.openapis.org/oas/latest.html (2026-12-08) |
| Agent tools: Google ADK | OpenAPIToolset generates a `RestApiTool` per operation from an OpenAPI v3.x spec; tool name derived from `operationId` | VERIFIED | https://adk.dev/tools-custom/openapi-tools/ (2026-12-08) |
| Agent tools: OpenAPI to MCP | FastMCP `from_openapi` converts every endpoint to an MCP tool by default; docs advise curating instead for large APIs. Third-party openapi-mcp-generator (MIT) emits MCP servers from OAS 3.x | VERIFIED | https://gofastmcp.com/integrations/openapi ; https://github.com/harsha-iiiv/openapi-mcp-generator (2026-12-08) |
| Agent tools: GPT Actions | OpenAI docs say Actions "leverage Function Calling to execute API calls"; the page read does not name OpenAPI, so use of OpenAPI schemas there is unconfirmed here | UNVERIFIED | https://developers.openai.com/api/docs/actions/introduction (2026-12-08) |

## Limits and gotchas
- Operation descriptions written for humans are often poor tool descriptions; large APIs produce too many tools. FastMCP's docs recommend curated servers.
- No reference SDK: tooling is a large third-party ecosystem, not one official SDK.
- Not all frameworks support 3.1/3.2 features; ADK documents "v3.x".
- Years for most older release dates were not visible; only 3.2.1 is dated in full.
- Which OAS version each converter supports is not checked (openapi-mcp-generator v5.0 rejects Swagger 2.0).

## Run it locally?
Yes. OAS is a file format; converters and validators run locally and the described API can be local.

## Pricing
Checked 2026-12-08 · pricing page: none (open specification)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Specification and reference code | none - nothing metered | $0 - open specification, free (Apache-2.0) | n/a | VERIFIED | https://api.github.com/repos/OAI/OpenAPI-Specification/license (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** n/a - free specification.
**Tier gates:** none.
**Limits that act like prices:** none from the spec.
**Idle / hidden costs:** turning an OpenAPI spec into model tools makes each operation a tool definition, which is input tokens on every request (https://platform.claude.com/docs/en/about-claude/pricing, 2026-12-08); very large specs can be costly this way (effect size not measured).
**Price history (last 12 months):** no price (free specification); Wayback not checked (API unreachable, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free spec; model tokens billed at L7).

## Sources
1. https://spec.openapis.org/oas/latest.html (2026-12-08)
2. https://www.openapis.org (2026-12-08)
3. https://github.com/OAI/OpenAPI-Specification/releases (2026-12-08)
4. https://adk.dev/tools-custom/openapi-tools/ (2026-12-08)
5. https://gofastmcp.com/integrations/openapi (2026-12-08)
6. https://developers.openai.com/api/docs/actions/introduction (2026-12-08)
7. https://api.github.com/repos/OAI/OpenAPI-Specification/license (2026-12-08)
8. https://platform.claude.com/docs/en/about-claude/pricing (2026-12-08)
