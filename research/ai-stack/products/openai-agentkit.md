---
title: OpenAI AgentKit (Agent Builder retired)
layer: L1
also_layers: []
role: app
operated_by: provider-managed  # OpenAI
license: proprietary (hosted service)
maturity: deprecated (Agent Builder shut down 2026-11-30 (OpenAI docs, read 2026-12-08); ChatKit still available
vendor: OpenAI
l6_test: boundary
---
# OpenAI AgentKit
AgentKit was OpenAI's bundle for building and shipping agents: Agent Builder (a visual workflow editor), ChatKit (embeddable chat UI), a Connector Registry and evals tooling. The component that mattered for L6, Agent Builder, is gone: OpenAI's docs state "Agent Builder shut down on November 30, 2026." Only ChatKit is documented as remaining. The AgentKit launch (October 2025) is from background knowledge and was not re-verified in this run. AgentKit was not the [OpenAI Agents SDK](openai-agents-sdk.md) (library, L3). For OpenAI's current hosted agent runtime see [OpenAI Agents API](openai-agents-api.md).

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md) (what remains is ChatKit, an embeddable chat UI). Agent Builder workflows were hosted agent resources (formerly an [L6](../layers/l6-managed-agent-platform.md) candidate) but were shut down on 2026-11-30, so the frontmatter layer is L1 with `l6_test: boundary`. The slug is kept for history.
- Runs on: [OpenAI API](openai-api.md)
- Deploys to: ChatKit embedded in your site (custom ChatKit integration runs the agent on your server)
- Alternatives (same layer): none listed (ChatKit is a UI kit). Successor for hosted agents: [OpenAI Agents API](openai-agents-api.md) (L6)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | unresolved | Agent Builder workflows ran hosted, but the product is retired and its docs now only give the retirement notice | https://developers.openai.com/api/docs/guides/agent-builder.md (2026-12-08) |
| T2 agent lifecycle as service resource | unresolved | workflow id / versions / publish not re-read (page replaced by retirement notice) | same (2026-12-08) |
| T3 agent-ops facility beyond inference | unresolved | not re-read | same |

Verdict: boundary / retired. Its L6 role moved to the Agents API (L6, separate page); ChatKit is a UI component (L1).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Agent Builder status | "shut down on November 30, 2026"; migrate to Agents SDK code export or ChatGPT Workspace Agents | VERIFIED | https://developers.openai.com/api/docs/guides/agent-builder/migrate-from-agent-builder (2026-12-08) |
| What you deployed | A visual workflow; exporting the Code dialog gives TypeScript or Python for the Agents SDK | VERIFIED | same (2026-12-08) |
| ChatKit | "remains available"; custom ChatKit integration runs the agent behind the chat UI on your own server | VERIFIED | https://developers.openai.com/api/docs/guides/agent-builder.md (2026-12-08) |
| Replacement for long-running hosted work | Agents API ("Codex harness managed by OpenAI") | VERIFIED | https://developers.openai.com/api/docs/guides/agents (2026-12-08) |
| Workflow id / versions / publish | unknown (docs gone) | UNVERIFIED | - |
| Connector Registry, Evals for agents | status unknown; not checked | UNVERIFIED | - |
| Pricing, regions, A2A, memory, identity | unknown | UNVERIFIED | - |

## Limits and gotchas
- Do not plan new work on Agent Builder; it no longer exists after 2026-11-30.
- Deterministic workflows may not migrate faithfully to workspace agents (OpenAI's migration guide).
- ChatKit alone is a front end, not an agent runtime.

## Run it locally?
No for Agent Builder (hosted, retired). Exported code runs locally via the Agents SDK.

## Pricing
Checked 2026-12-08 · pricing page: https://developers.openai.com/api/docs/pricing (markdown: .../pricing.md)
**Status warning:** "Agent Builder shut down on November 30, 2026. See the migration guide to move your workflow to the Agents SDK or ChatGPT Workspace Agents. ChatKit remains available." (https://developers.openai.com/api/docs/guides/agent-builder.md, 2026-12-08, VERIFIED). No separate AgentKit licence fee was found: the bill is the model tokens plus the tool fees below, on an OpenAI API account ([OpenAI API](openai-api.md) for token rates, not repeated here). Agents SDK is a separate product: [OpenAI Agents SDK](openai-agents-sdk.md).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| ChatKit file and image upload storage | files users upload in the chat UI | "$0.10 / GB-day 1 GB free"; "Agent Kit's free storage allowance applies per account per month." | per GB-day | VERIFIED | developers.openai.com/api/docs/pricing.md, 2026-12-08 |
| Web search tool call | the agent's web search tool | "$10.00 / 1k calls + Search content tokens billed at model rates." (preview, other models: "$25.00 / 1k calls + Search content tokens are free.") | per call | VERIFIED | same |
| File search tool call | retrieval over vector stores | "$2.50 / 1k calls" - "File search tool call pricing applies to the Responses API only." | per call | VERIFIED | same |
| File search storage | vector-store storage | "$0.10 / GB per day 1 GB free" | per GB-day | VERIFIED | same |
| Hosted Shell and Code Interpreter containers | sandbox for code/shell tools | "1 GB $0.03, 4 GB $0.12, 16 GB $0.48, 64 GB $1.92 per 20-minute session per container"; "Eligible container sessions will be billed by the minute, with a 5-minute minimum per session." | per session / minute, 5-min minimum | VERIFIED | same |
| Model tokens | the model inside the agent | "Tokens used for built-in tools are billed at the chosen model's per-token rates." | per token | VERIFIED | same |

**Modifiers:** model batch/cache/priority rates live on the API pricing page (see [OpenAI API](openai-api.md)). Search content tokens are a hidden token charge: "For gpt-4o-mini and gpt-4.1-mini with the non-preview web search tool, search content tokens are billed as a fixed block of 8,000 input tokens per call."
**Free tier and credits:** 1 GB free storage per account per month (ChatKit uploads; also 1 GB free for file-search storage). No other free allowance found.
**Tier gates:** none on this page; API usage tiers govern rate limits (not read).
**Limits that act like prices:** API rate limits per usage tier: not read - UNVERIFIED.
**Idle / hidden costs:** vector-store storage accrues daily whether or not used ($0.10/GB-day above 1 GB); ChatKit uploaded files are storage-billed; each tool call is billed in addition to its tokens; containers have a 5-minute minimum.
**Price history (last 12 months):** Agent Builder retired 2026-11-30 (VERIFIED, above). Token rates (VERIFIED-ARCHIVE, https://openai.com/api/pricing/): 2025-12-11 | flagship GPT-5.1 $1.250 in / $0.125 cached / $10.000 out per 1M | http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/ -> 2026-03-08 | flagship GPT-5.4 $2.50 / $0.25 / $15.00 per 1M | http://web.archive.org/web/20260308192816/https://openai.com/api/pricing/ . The archived pages show no AgentKit/ChatKit/Agent Builder-specific fees; later snapshots (2026-06-10, 2026-09-09) contain no rendered prices (not determinable).

**Scenarios (CALCULATED, tools only, token cost excluded):** S1: 20 tool calls; if all were web search = 20 x $10/1,000 = $0.20; if file search = 20 x $2.50/1,000 = $0.05; plus a container session if code runs (1 GB: $0.03 per 20 minutes, 10-minute session billed by the minute with 5-minute minimum - exact proration not stated). S2: n/a (token-only; 1M/100k at the chosen model's API rate). S3: 120,000 tool calls = $1,200 web search (120,000 x $10/1,000) or $300 file search (120,000 x $2.50/1,000). S4: no seats; hosted agent only: the S3 numbers above plus tokens.

## Sources
- https://developers.openai.com/api/docs/pricing.md (2026-12-08)
- http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/ (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260308192816/https://openai.com/api/pricing/ (Wayback, accessed 2026-12-08)
- https://developers.openai.com/api/docs/guides/agent-builder.md (VERIFIED, 2026-12-08)
- https://developers.openai.com/api/docs/guides/agent-builder/migrate-from-agent-builder (VERIFIED, 2026-12-08)
- https://developers.openai.com/api/docs/guides/agents (VERIFIED, 2026-12-08)
