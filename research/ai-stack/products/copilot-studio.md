---
title: Microsoft Copilot Studio
layer: L1
also_layers: []
role: app
operated_by: provider-managed  # Microsoft (SaaS, Power Platform)
license: proprietary (subscription / pay-as-you-go)
maturity: GA core (computer use GA per May 2026 release notes, SECONDARY via search); app creation, "build with natural language", MCP/A2A channels, event triggers are preview
vendor: Microsoft
l6_test: unresolved
---
# Microsoft Copilot Studio
Copilot Studio is Microsoft's "graphical, low-code studio for building and managing AI-powered agents and workflows", which you publish to Teams, Microsoft Copilot, websites, mobile apps and other channels. Microsoft runs the agents; makers are business users and professional developers. It is NOT [Foundry Agent Service](azure-ai-foundry-agent-service.md), the code-first L6 service for containers and prompt agents, and it is not [Microsoft 365 Copilot](microsoft-365-copilot.md), the end-user assistant that Copilot Studio agents can extend. (VERIFIED, https://learn.microsoft.com/en-us/microsoft-copilot-studio/fundamentals-what-is-copilot-studio, 2026-12-08)

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md) (a maker app); L6 claim unresolved, see test
- Runs on: Microsoft-operated harnesses (Microsoft Copilot harness, Customer Conversation harness, standard harness); models Microsoft provides, or bring your own such as Azure Foundry models ([Foundry Models](azure-ai-foundry-models.md))
- Deploys to: Teams, Microsoft Copilot, web, mobile and other channels
- Speaks: MCP and A2A channels (preview, SECONDARY, search result of learn.microsoft.com page, not read)
- Alternatives (same layer): [Agentforce](agentforce.md) (builder) and [Gemini Enterprise](gemini-enterprise.md) (agent workspace); code-first L6 neighbours: [Foundry Agent Service](azure-ai-foundry-agent-service.md), [AgentCore](bedrock-agentcore.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | "Whatever you build runs on a harness: the engine that carries out the work behind the scenes" (three harnesses offered) | https://learn.microsoft.com/en-us/microsoft-copilot-studio/fundamentals-what-is-copilot-studio, 2026-12-08 |
| T2 agent lifecycle as service resource | unresolved | Build, test, publish to channels is documented; create/invoke-by-endpoint/version/delete API for agents as resources not read | same, 2026-12-08 |
| T3 agent-ops facility beyond inference | met | Analytics, evaluations, admin inventory; Entra Agent ID given to new agents (SECONDARY via search) | same; https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-agents-identities-overview (search result only) |

Verdict: boundary / unresolved. Placed at L1 because it is a maker application with a studio UI; it may be reclassified L6 if T2 is met by an API-level source.

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Low-code agents, workflows and agent flows built in a studio (topics, instructions, knowledge, tools); no container | VERIFIED | fundamentals page (2026-12-08) |
| Harnesses | Microsoft Copilot harness (reasoning-heavy multi-step), Customer Conversation harness (voice/chat with sub-agents, human escalation), standard harness (topics, rule-based) | VERIFIED | fundamentals page |
| Publish channels | Teams, Microsoft Copilot, websites, mobile apps "and other channels" | VERIFIED | fundamentals page |
| Autonomous triggers | Event triggers (new SharePoint item, incoming email) run an agent autonomously; preview as of Oct 2026 release notes | SECONDARY (search summary of What's new page; not read) | https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new |
| MCP / A2A / computer use | MCP server tools consumable (e.g. Windows 365 for Agents MCP server); agents exposable as MCP server or A2A agent (preview); computer use GA per May 2026 notes | SECONDARY | same What's new page and publication-channels page (search only) |
| Identity | New agents automatically get an Entra Agent ID (cannot be turned off); harness-dependent timing is described inconsistently across Learn pages | SECONDARY | govern-agents-identities-overview (search only) |
| Observability / quality | Analytics, session outcomes, evaluations with test sets and graders, admin inventory and cost management | VERIFIED | fundamentals page |
| Pricing unit | Copilot Credits, pooled per tenant; e.g. classic answer 1, generative answer 2, agent action 5 credits; agent flow actions 13 per 100; Microsoft 365 Copilot licensed users incur no charge for those features in some cases; bring-your-own-model (e.g. Foundry) billed separately | VERIFIED | https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management (2026-12-08) |
| Session isolation, max session length, regions | unknown (not read) | UNVERIFIED | n/a |

## Limits and gotchas
- The page's table has footnote markers that are merged into numbers in text extraction (e.g. "Agent action 4 5"), so read credit rates from the live page.
- Billing differs by harness; the guide says the harness choice affects "how it's billed".
- Admins can block autonomous event triggers with a data policy on the Copilot Studio connector (SECONDARY).

## Run it locally?
No. It is a hosted SaaS; no self-hosted version documented.

## Pricing
Checked 2026-12-08 · pricing page: https://www.microsoft.com/en-us/microsoft-copilot/microsoft-copilot-studio (billing rates: https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management)

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Copilot Credit pack | prepaid pool of agent usage, tenant-wide | "Copilot Studio is sold as tenant-wide Copilot Credit packs of 25,000 Copilot Credits each, priced at $200.00/pack/month." = $0.008 per credit (CALCULATED: 200 / 25,000) | per pack, monthly | VERIFIED | microsoft.com pricing page, 2026-12-08 |
| Copilot Credit, pay-as-you-go meter | same usage, billed after use | "customers pay for the Copilot Credits they consume at the end of their monthly billing period"; "no upfront license commitment"; per-credit USD rate not found in the fetched text - UNVERIFIED | per credit, monthly in arrears | VERIFIED (mechanism) / UNVERIFIED (rate) | same |
| Classic answer | scripted/authored response | "1 Copilot Credit" | per response | VERIFIED | learn.microsoft.com billing rates, 2026-12-08 |
| Generative answer | AI-generated reply | "2 Copilot Credits for generative answers" | per response | VERIFIED | same |
| Tenant graph grounding for messages | RAG over Microsoft Graph | "10 Copilot Credits" (example: 12 credits = 10 grounding + 2 generative answer for one complex prompt) | per message | VERIFIED | same |
| Text and generative AI tools | prompt tools (basic/standard/premium) | "0.1 Copilot Credit per 1,000 tokens" (basic); "1.5 Copilot Credit per 1,000 tokens" (standard); "10 Copilot Credits per 1,000 tokens" (premium) | per 1,000 tokens | VERIFIED | same |
| Voice | voice agents | Classic Voice "10 Copilot Credit"; GenAI Voice "35 Copilot Credits"; Premium GenAI Voice "75 Copilot Credits" per minute | per minute | VERIFIED | same |
| Agent actions, agent flow actions, content processing, CUA, reasoning-model orchestration | steps/triggers, flow runs, computer use, orchestrator tokens | rates exist (table values 5, 13, 15, 8 credits appear unlabeled in my extraction) - not attributed to rows, UNVERIFIED; reasoning orchestration "is calculated from the exact number of billed tokens" | - | UNVERIFIED | same |
| Per-seat licence | none for the platform itself | usage-based only; included for users licensed with Microsoft 365 Copilot (below) | - | VERIFIED | same |

**Modifiers:** token billing for reasoning models: input tokens "Yes", output tokens including reasoning "Yes", prompt-cache write "Yes, as input tokens", prompt-cache read "No" (not billed) - VERIFIED, billing-rates page. Pre-purchase: "Save up to 20% with up-front purchase of Copilot Credit Commit Units." Bring-your-own-model configurations "exclude[d]... including Azure Foundry models, which are billed separately" (then the bill moves to the model provider).
**Free tier and credits:** none quoted for the standalone product. Employee-facing use by Microsoft 365 Copilot licensed users is "No charge" for listed features (see [Microsoft 365 Copilot](microsoft-365-copilot.md)).
**Tier gates:** the "No charge" inclusion applies "when the user of the agent is licensed with Microsoft 365 Copilot, and the agent operates using the authenticated Microsoft 365 Copilot USL user's identity"; agent flows only for runs triggered through the agent; computer-use usage is not included; agents made in Agent Builder avoid generative-answer charges unless tenant graph grounding is used.
**Limits that act like prices:** included usage is "limited to fair usage limits". "When the environment has no Copilot Credits available, [the platform] blocks new agent flow runs. It doesn't block the agent that calls the flow."
**Idle / hidden costs:** credits are pooled across the tenant; a single interaction can bill several feature types at once (the 12-credit example); each agent-flow trigger execution "is billed at the same rate as one agent flow action, including failed polling-trigger evaluations that don't start a flow run" - so idle polling triggers cost credits.
**Price history (last 12 months):** pay-as-you-go meter described as "new" alongside packs (no date); Wayback: not checked.

**Scenarios (CALCULATED):** S1: 20 tool calls with agent actions + generative answers; credits depend on unlabeled rates - n/a numerically (UNVERIFIED). Token-metered tool example: 60k in + 8k out at "standard" tool rate 1.5/1,000 = (68 x 1.5) = 102 credits = $0.82 at pack price $0.008 (CALCULATED; assumes all tokens billed at standard tool rate, no cache). S2 (1M in uncached half, cache read free, 100k out): billed tokens = 500k + 100k = 600k at 1.5/1,000 = 900 credits = $7.20 (pack price). S3: 6,000 x 102 = 612,000 credits = $4,896 (pack price) - assumes the S1 tool-rate model. S4: no seats; usage only; if users hold M365 Copilot licences, in-app agent use is included.

## Sources
- https://www.microsoft.com/en-us/microsoft-copilot/microsoft-copilot-studio (2026-12-08)
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management (2026-12-08)
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/fundamentals-what-is-copilot-studio (accessed 2026-12-08)
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management (2026-12-08)
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new (search result only, 2026-12-08)
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-agents-identities-overview (search result only, 2026-12-08)
