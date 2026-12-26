---
title: Mistral Agents API (now Mistral Managed Agents + Agents SDK)
layer: L6
also_layers: [L3]
role: managed-platform
operated_by: hybrid  # Mistral AI (Studio, Mistral-managed) or you (mistral agents serve)
license: proprietary (hosted service); SDK package `mistralai-agents`
maturity: Managed Agents and Agents SDK in public preview; legacy Agents API v1 "about to be deprecated" (Mistral docs, read 2026-12-08)
vendor: Mistral AI
l6_test: met
---
# Mistral Agents API (now Managed Agents)
Mistral has two generations under this slug. The legacy Agents API v1 (beta endpoints `/v1/agents` and `/v1/conversations`, launched May 2025 per background knowledge, date not re-verified) stored an agent with instructions and built-in connectors. Mistral's docs now say "The Agents API v1 is about to be deprecated. Build new agents with the Agents SDK." The current product is Managed Agents in Mistral Studio: you write an agent with the Agents SDK (`mistralai-agents`), then deploy it either Mistral-managed (`mistral agents deploy`) or on your own servers (`mistral agents serve`). It is not a model API ([Mistral API](mistral-api.md), L7).

## Where it sits
- Layer: [L6 Managed agent platform](../layers/l6-managed-agent-platform.md); the SDK half is L3 ([L3](../layers/l3-orchestration-framework.md))
- Runs on: [Mistral API](mistral-api.md), [Mistral models](mistral-models.md)
- Deploys to: Mistral-managed hosting, or your servers (sessions still stored by Mistral)
- Speaks: [MCP](mcp.md) (servers and managed Connectors), [function calling](function-calling.md)
- Alternatives (same layer): [Claude Managed Agents](claude-managed-agents.md), [OpenAI Agents API](openai-agents-api.md), [LangGraph Platform](langgraph-platform.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | "Managed Agents runs autonomous agents"; durable execution that survives a crash; per-session sandbox containers | https://docs.mistral.ai/llms/studio/agents/llms.txt (2026-12-08) |
| T2 agent lifecycle as service resource | met | `mistral agents deploy` builds a Dockerfile from a pushed commit; call by name (`Agent.load_from(agent_name=...)`); redeploy of same name replaces it; `mistral agents list/logs`; legacy API had `version` and `update_version` | https://docs.mistral.ai/llms/studio/agents/getting-started/deploy-it/llms.txt , .../agents-api/llms.txt (2026-12-08) |
| T3 agent-ops facility beyond inference | met | stored sessions, tracing ("each turn is a trace in Mistral Studio"), approvals, secrets, sandboxes | https://docs.mistral.ai/llms/studio/agents/llms.txt (2026-12-08) |

Verdict: L6

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | A code container (Dockerfile built from a GitHub commit) running an Agents SDK agent; legacy v1 was a declarative stored agent | VERIFIED | deploy-it page (2026-12-08) |
| Frameworks accepted | Mistral's Agents SDK (`mistralai-agents`); others unknown | VERIFIED (others unknown) | https://docs.mistral.ai/llms/studio/agents/llms.txt (2026-12-08) |
| Session isolation / length | Own container per session with a Mistral-hosted sandbox; default session ends after 24 hours or 4 hours idle, both raisable | VERIFIED | same (2026-12-08) |
| Memory / state | Mistral stores sessions (no database to host); long-term memory store: unknown | VERIFIED (partly unknown) | same (2026-12-08) |
| Identity / auth | Workspace role with Workflows access needed to deploy; secrets kept out of code; shared connector key pattern in cookbook; per-agent identity unknown | VERIFIED | deploy-it page (2026-12-08) |
| Tools / MCP | Built-in web search, code interpreter, image generation, document library, function calling, MCP servers and Connectors; handoffs between agents | VERIFIED | https://docs.mistral.ai/llms/studio/agents/deprecated/llms.txt (2026-12-08) |
| Observability | Per-turn trace with a span per model and tool call, no setup; logs via CLI | VERIFIED | same pages (2026-12-08) |
| A2A | unknown | UNVERIFIED | - |
| Pricing unit | unknown (pricing page not read) | UNVERIFIED | - |
| Regions | unknown | UNVERIFIED | - |

## Limits and gotchas
- Public preview: "API, behavior, and limits can change... an update can require changes to your code."
- Legacy v1 supported only `mistral-medium-latest` and `mistral-large-latest` per its FAQ, and is slated for deprecation (no date found).
- Deploy needs a GitHub repository and the GitHub connector; unpushed commits are refused.
- The old URL https://docs.mistral.ai/agents/agents_introduction/ returns 404 (docs restructured).

## Run it locally?
Yes in part. The agent runs in your own process while developing, and `mistral agents serve` hosts it on your servers; Mistral still stores sessions and traces.

## Pricing
Checked 2026-12-08 · pricing page: https://docs.mistral.ai/inference/pricing (https://mistral.ai/pricing/api redirects there; https://mistral.ai/pricing/ is the Vibe/Le Chat plan page). Region: global endpoint, USD; "Regional inference (+10%)" for EU endpoints. Finding: Mistral publishes token prices for models, but NO separate price for agent runtime, deployed-agent hosting, sessions, web search, code interpreter, image generation, document library or connectors was found on the pricing page, the subscription docs or the Studio agents docs read today.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Input / cached input / output tokens, Mistral Large 4 | model inference by the agent (the docs say agents run on Mistral models) | $0.7 in / $0.07 cached / $2.1 out per M tokens ("Prices /M Tokens") | per token | VERIFIED | https://docs.mistral.ai/inference/pricing (2026-12-08). Other models: see [Mistral API](mistral-api.md) (e.g. Mistral Small 4 $0.15 / $0.6; Magistral Medium $2 / $5) |
| Document OCR (if used by the document library) | pages processed | OCR 4.1 "$4 /1000 Pages"; OCR 3 "$2 /1000 Pages" | per page | VERIFIED (link to library not confirmed) | same |
| Agent runtime / session / deployment hosting | sandbox container per session | not published | unknown | UNVERIFIED | - |
| Built-in tools (web search, code interpreter, image generation, document library) and connectors | tool calls | not published on the pages read | unknown | UNVERIFIED | - |

**Modifiers:** Pricing page has toggles "Standard / Batch / Priority" and "Regional inference (+10%)"; batch and priority multipliers were not read from the rendered table (UNVERIFIED). Prompt caching shown as a "Cached input" column (Large 4 $0.07).
**Free tier and credits:** "Free mode is the default state for new accounts. Paid plans add seats, features, and included monthly usage." Plans are global across Vibe, Studio and API. Details of free API limits: not read (UNVERIFIED).
**Tier gates:** Plans on https://mistral.ai/pricing/ (2026-12-08): Free; Pro $14.99/mo; Team $24.99/user/mo; Enterprise "private deployments", contact sales. These are Vibe/Le Chat seats, not API charges. Whether deploying agents needs a paid plan: unknown.
**Limits that act like prices:** "When your included monthly usage is exhausted... If pay-as-you-go is enabled, additional usage draws from your prepaid credits. If it isn't enabled, usage can stop". Pay-as-you-go is prepaid. A "Monthly overage spending cap" makes billed requests fail with HTTP 402, code 2300. Source: https://docs.mistral.ai/llms/admin/billing-usage/subscriptions/llms.txt. API rate limits: not read.
**Idle / hidden costs:** Idle billing is unknown: default session ends after 24 hours or 4 hours idle (capabilities above) but no price text found. Mistral stores sessions and traces; storage price not found.
**Price history (last 12 months):** docs.mistral.ai/inference/pricing has captures only from 2026-08-13 (http://web.archive.org/web/20260813151414/https://docs.mistral.ai/inference/pricing) and 2026-09-09 (http://web.archive.org/web/20260909064244/https://docs.mistral.ai/inference/pricing); both show Large 3 $0.5 / $1.5, Medium 3.5 $1.5 / $7.5, Small 4 $0.15 / $0.6 per 1M tokens (VERIFIED-ARCHIVE; identical to each other, so no change between them). Older model rates from https://mistral.ai/pricing: 2025-12-09 Large 3 $0.5 / $1.5, Medium 3 $0.4 / $2 (http://web.archive.org/web/20251209011005/https://mistral.ai/pricing); 2026-06-10 Medium 3.5 $1.5 / $7.5, Small 4 $0.1 / $0.3 (http://web.archive.org/web/20260610205726/https://mistral.ai/pricing). Agents-specific fees (connectors/tool calls) were not on the archived pages read (not determinable). See [mistral-api](mistral-api.md).

**Scenarios** (Mistral Large 4 $0.7 / $0.07 / $2.1 per M; platform meters unpublished, so totals are tokens only and are a LOWER BOUND; CALCULATED):
- S1: 60,000×$0.7/1M + 8,000×$2.1/1M = $0.042 + $0.0168 = $0.0588. Runtime / tools: unpriced (UNVERIFIED). Searches: price unknown, so no figure.
- S2: 500k×$0.7/1M + 500k×$0.07/1M + 100k×$2.1/1M = $0.35 + $0.035 + $0.21 = $0.595.
- S3: 360M×$0.7/1M + 48M×$2.1/1M = $252 + $100.80 = $352.80 plus unpublished runtime.
- S4: 20M×$0.7/1M + 2M×$2.1/1M = $14 + $4.20 = $18.20, plus S3 $352.80 = $371.00 (lower bound). Seats for the 10 people use Le Chat/Vibe Team at $24.99/user/mo = $249.90 only if they use Mistral's apps (assumption; not part of the API bill).

## Sources
- https://docs.mistral.ai/inference/pricing (VERIFIED, 2026-12-08; Pricing section)
- http://web.archive.org/web/20260813151414/https://docs.mistral.ai/inference/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260909064244/https://docs.mistral.ai/inference/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20251209011005/https://mistral.ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260610205726/https://mistral.ai/pricing (Wayback, accessed 2026-12-08)
- https://mistral.ai/pricing/ (VERIFIED, 2026-12-08; plans)
- https://docs.mistral.ai/llms/admin/billing-usage/subscriptions/llms.txt (VERIFIED, 2026-12-08)
- http://web.archive.org/web/20260813151414/https://docs.mistral.ai/inference/pricing (Wayback)
- https://docs.mistral.ai/llms/studio/agents/llms.txt (VERIFIED, 2026-12-08)
- https://docs.mistral.ai/llms/studio/agents/getting-started/deploy-it/llms.txt (VERIFIED, 2026-12-08)
- https://docs.mistral.ai/llms/studio/agents/agents-api/llms.txt (VERIFIED, 2026-12-08)
- https://docs.mistral.ai/llms/studio/agents/deprecated/llms.txt (VERIFIED, 2026-12-08)
