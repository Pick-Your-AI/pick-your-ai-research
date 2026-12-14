---
title: Langflow
layer: L3
also_layers: []
role: sdk-framework
operated_by: hybrid
license: open-source (MIT)
maturity: GA
vendor: IBM (via DataStax)
---
# Langflow
Langflow is a visual builder and runtime for AI agents and workflows. Developers assemble flows from components on a canvas (components are customisable in Python), then deploy a flow as an API or as an MCP server so other applications and MCP clients can call it. It is installed as a Python package (or Langflow Desktop) and self-hosted; DataStax/IBM also host it as a cloud service (mentioned only; not covered here).

## Where it sits
- Layer: [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md)
- Runs on: Python 3.10–3.14 (README); model providers at [L7](../layers/l7-model-api-gateway.md); vector stores at L5 such as [Chroma](chroma.md) (support list not verified)
- Deploys to: self-hosted API server / Langflow Desktop; DataStax- or IBM-hosted Langflow (plain text)
- Speaks: [MCP](mcp.md) as server (flows become tools)
- Alternatives (same layer): [n8n](n8n.md), [Dify](dify.md), [LangChain](langchain.md)

operated_by is `hybrid`: self-install is the main path, with vendor-hosted options.

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| How you build | Visual authoring; any component's source can be customised in Python. | VERIFIED | https://github.com/langflow-ai/langflow (README, 2026-12-08) |
| Flows as API | Deploy as an API or export as JSON for Python apps. | VERIFIED | https://github.com/langflow-ai/langflow (2026-12-08) |
| MCP | README: built-in MCP server turns flows into tools for MCP clients. MCP client use inside flows: unknown from README (docs page fetched but not parsed). | VERIFIED (server) | https://github.com/langflow-ai/langflow ; https://docs.langflow.org/mcp-server (2026-12-08) |
| Model-agnostic | README claims "all major LLMs, vector databases"; no list read. | MARKETING | https://github.com/langflow-ai/langflow (2026-12-08) |
| A2A | Unknown. | UNVERIFIED | — |
| State / multi-agent | Not documented in sources read — unknown. | UNVERIFIED | — |
| Owner history | DataStax is Langflow's parent; IBM announced the acquisition of DataStax on 2025-02-25 and trade press reports it closed 2025-05-28. No IBM press release for the close was found, so the close date is SECONDARY. | SECONDARY | https://www.ibm.com/new/announcements/ibm-to-acquire-datastax-helping-clients-bring-the-power-of-unstructured-data-to-enterprise-ai-applications ; https://www.dbta.com/Editorial/News-Flashes/IBM-Officially-Closes-Acquisition-of-DataStax-169711.aspx (via web search, 2026-12-08) |
| Latest version | PyPI `langflow` 1.13.5 is the latest published package; GitHub releases feed shows a v1.14.0 entry dated 2026-12-08 (not yet on PyPI at fetch; stable status unknown). | VERIFIED | https://pypi.org/pypi/langflow/json ; https://github.com/langflow-ai/langflow/releases.atom (2026-12-08) |

## Limits and gotchas
- Licence: the repo's LICENSE file is the MIT License, "Copyright (c) 2024 Langflow" (https://raw.githubusercontent.com/langflow-ai/langflow/main/LICENSE, read 2026-12-08 by the area lead; VERIFIED).
- Ownership moved from DataStax to IBM in 2025; the GitHub org remains langflow-ai. Branding and support packaging (IBM "Elite Support") may change.
- The 1.14.0 release entry is titled as a docs version bump; check it before upgrading.
- Visual flows are harder to diff and review than code; export JSON for version control.

## Run it locally?
Yes. Install the package with `uv` (README) or use Langflow Desktop; no vendor account is required beyond model API keys.

## Pricing
Checked 2026-12-08 · pricing page: none found (https://www.langflow.org/pricing returns HTTP 404; https://www.datastax.com/products/langflow redirects to https://www.langflow.org/)
Software: free and open source (MIT). Hosted option: Langflow cloud run by DataStax/IBM. Model tokens are billed at L7.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Langflow Cloud account | hosted Langflow builder/runtime | homepage text: "Deploy yourself or sign up for a free cloud account" and "Use a free, enterprise-grade cloud to deploy your app"; no rate, plan table or meter published | n/a | VERIFIED (that no price is shown); meters UNVERIFIED | https://www.langflow.org/ (2026-12-08) |
| IBM Elite Support for Langflow | paid support | a link title exists in the docs navigation; no price found | n/a | UNVERIFIED | https://docs.langflow.org/deployment-overview (2026-12-08) |
| Deploy flows on watsonx Orchestrate | IBM-hosted agent runtime | priced by IBM, not read | n/a | UNVERIFIED | https://docs.langflow.org/deployment-overview (2026-12-08) |

**Modifiers:** none found.
**Free tier and credits:** homepage advertises a "free cloud account"; limits and expiry not published on the pages read.
**Tier gates:** not found (no pricing page).
**Limits that act like prices:** not found.
**Idle / hidden costs:** self-hosting: your own infra. Cloud idle/storage billing: UNVERIFIED.
**Price history (last 12 months):** not checked (no pricing page exists to snapshot).

**Scenarios:** S1-S4 = n/a (free software; model tokens billed at L7). Hosted Langflow cloud has no published rates, so no scenario can be priced (UNVERIFIED).

## Sources
- https://www.langflow.org/ (accessed 2026-12-08; /pricing 404)
- https://docs.langflow.org/deployment-overview (accessed 2026-12-08)
- https://github.com/langflow-ai/langflow (README; 2026-12-08)
- https://pypi.org/pypi/langflow/json (2026-12-08)
- https://github.com/langflow-ai/langflow/releases.atom (2026-12-08)
- https://docs.langflow.org/mcp-server (2026-12-08)
- https://www.dbta.com/Editorial/News-Flashes/IBM-Officially-Closes-Acquisition-of-DataStax-169711.aspx (SECONDARY)
