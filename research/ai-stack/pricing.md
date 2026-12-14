---
title: Pricing hub (the fine print, layer by layer)
---
# Pricing: what each layer of the AI stack really bills for

Every one of the 220 product pages in this section now has a **"## Pricing"** section, checked against the
vendors' own pricing and documentation pages on **2026-12-08**. This page explains how to read those sections,
defines four worked scenarios that are priced the same way on every layer, links the six per-layer pricing
comparisons and the [Meters glossary](meters-glossary.md), and lists the biggest surprises.

The idea behind the whole pass: **a pricing page sells features but meters functions.** "Agents", "memory" and
"search" are features. The invoice counts tokens read, seconds a sandbox existed, gigabytes held for a day, calls
routed through a gateway. For each product the Pricing section records what is actually counted (the meter),
which function that meter measures, and every rule that changes the bill.

Prices are US list prices in USD (us-east where prices vary by region) on the access date. They change often:
on several pages the price history shows two or three changes within the year. Treat every number as "as read on
2026-12-08" and follow the source link before you budget with it.

## How to read a "## Pricing" section
Each section has the same parts, in the same order.

| part | what it tells you | what to look for |
|---|---|---|
| `Checked ... · pricing page:` | The date and the page the rates were read from. | A docs page, price API or archive copy here means the public pricing page could not be read directly. |
| Meter table | One row per thing that is counted: the meter, the function it measures, the rate, the granularity or minimum, an evidence label, the source. | The granularity column: per second or per hour, minimum billable unit, rounding. |
| **Modifiers** | Rules that change the rate of the same meter: batch, cache read and write, long context, priority, region, spot. | Multipliers that apply to the whole request or the whole bill. |
| **Free tier and credits** | What is free, how much, and when it expires. | One-time versus monthly; credits that cannot be spent on the feature you need. |
| **Tier gates** | Features that exist only on higher plans: SSO, audit logs, zero data retention, private networking, higher limits. | The plan you must buy for a control you need, whatever your usage. |
| **Limits that act like prices** | Rate limits, quotas, caps, minimum seats, smallest purchasable unit. | Hard caps without overage; they force the next plan. |
| **Idle / hidden costs** | What bills when nothing is happening, and fees that are not on the headline: storage, egress, per-search and per-tool-call fees. | The clock: does it stop when the agent waits? |
| **Price history (last 12 months)** | Dated changes found in Wayback Machine snapshots, or "no change found", or "not determinable". | Direction and frequency of change. |

**Evidence labels** on every row:
- **VERIFIED**: read on the vendor's own pricing or documentation page (or its price API) on 2026-12-08, quoted word for word.
- **VERIFIED-ARCHIVE**: read in a dated Wayback Machine copy of the vendor's page (used for history, and where the live page would not load).
- **SECONDARY**: from a third party (news, reseller, analyst, price mirror). Never a vendor commitment.
- **CALCULATED**: our arithmetic from the rates on the page; the formula is shown.
- **UNVERIFIED**: could not be loaded or is not published. It does not mean "free" or "not charged".

"Contact sales" is recorded as "contact sales". No price on these pages is a guess.

## The four scenarios
The same four workloads are priced on every layer that can run them, so that a seat, a token rate, a runtime
vCPU-hour and a GPU-hour can be put side by side. Every scenario figure is CALCULATED and its formula is in the
"Workings" section of the compare page.

| id | scenario | constants used everywhere |
|---|---|---|
| S1 | **Agent session.** One 10-minute agent session. | 20 tool calls; 60,000 input + 8,000 output tokens. |
| S2 | **RAG answers.** Question answering over documents with half the input served from cache. | 1M input tokens (500k uncached + 500k cache-read) + 100k output tokens. |
| S3 | **Always-on agent.** One agent running 24/7 for 30 days, 200 sessions a day of S1 size. | 6,000 sessions = 1,000 session-hours, 120,000 tool calls, 360M input + 48M output tokens; 720 wall-clock hours where uptime is billed. |
| S4 | **Small team.** Ten people, each using a chat app and a coding agent daily for a month, plus one shared hosted agent of S3 size. | 10 seats; 10 x (2M input + 200k output) = 20M input + 2M output tokens; plus one S3. |

How each layer translates them:
- **Apps (L0-L2)** answer mostly S4: ten seats, and whether the token volume fits the seat's allowance.
- **Frameworks and tools (L3-L5)** price only their own meter (20 searches, a 10-minute sandbox, 41 trace spans);
  model tokens are excluded and billed at L7.
- **Managed agent platforms (L6)** show the platform meters and the model tokens separately, then the total.
- **Model APIs (L7)** price the tokens on each vendor's flagship and cheapest current model.
- **Compute (L10-L14)** converts to machine time: S1 = 10 minutes of one H100-class GPU, S3 = 720 GPU-hours.
- **Hardware (L15-L16)** prices S3 as one accelerator for 720 hours, rented versus owned.

## Pricing comparisons, one per layer band
| page | covers | products | start here if you are choosing |
|---|---|---|---|
| [Pricing L0-L2](compare/pricing-l0-l2.md) | chat apps, coding agents, seats and allowances, agent-definition formats | 38 | a subscription for people |
| [Pricing L3-L5](compare/pricing-l3-l5.md) | frameworks and their hosted clouds, protocols, search APIs, sandboxes, browsers, vector databases, memory, tracing, durable execution | 65 | the services an agent calls |
| [Pricing L6](compare/pricing-l6.md) | managed agent platforms: runtime, memory, gateway, tools, tokens | 17 | where to host an agent |
| [Pricing L7-L9](compare/pricing-l7-l9.md) | model APIs and gateways, inference servers, model licences | 45 | a model or a router |
| [Pricing L10-L14](compare/pricing-l10-l14.md) | ML frameworks and GPU software licences, containers and Kubernetes, GPU clouds | 39 | GPUs to rent |
| [Pricing L15-L16](compare/pricing-l15-l16.md) | instruction-set licences, accelerators and machines to buy or rent | 16 | hardware to own |

Each compare page has a meters table (one row per product), the S1-S4 table with workings, and a section
"What the pricing pages don't tell you" with quoted sources.

The [Meters glossary](meters-glossary.md) defines every meter found (token, cache read, session-hour,
vCPU-second, GB-month, search request, seat, execution, credit and the rest), the function each one
measures, and the different names vendors give the same meter.

## What the scenarios show (headline numbers)
All figures CALCULATED from VERIFIED list rates unless marked; details and formulas are on the compare pages.

| question | answer on 2026-12-08 | page |
|---|---|---|
| What does the always-on agent (S3) cost in tokens alone? | $4,800 a month on a flagship model (Claude Fable 5.2 or gpt-6.2-astra, both $8 / $40 per 1M); $1,200 on a mid model (Claude Sonnet 5.5 or gpt-6.2-sol, $2 / $10); about $60 on a small one (Claude Haiku 5.5, gpt-6-luna). With 80% of input read from cache the flagship figure falls to about $2,550-$2,610. | [L7-L9](compare/pricing-l7-l9.md) |
| What does the platform add on top (S3)? | From $0 (Bedrock Agents Classic) through $75-$162 (DigitalOcean, Claude Managed Agents, Gemini Enterprise Agent Runtime, Foundry Agent Service, Bedrock AgentCore) to $270-$384 for always-on deployments (Databricks Apps, LangSmith Deployment Dedicated) and $360 for OpenAI containers. Tokens are 74-100% of the metered bill. | [L6](compare/pricing-l6.md) |
| What does a per-action platform charge for the same S3? | Agentforce: 120,000 actions x 20 Flex Credits = $12,000. Relevance AI: about $10,600. Copilot Studio: about $4,900. | [L6](compare/pricing-l6.md), [L0-L2](compare/pricing-l0-l2.md) |
| What does the 10-person team plus the agent (S4) cost? | $1,260-$1,620 a month on most coding products at the mid-model rate; the ten seats are $80-$300 of that, the shared agent is $1,200. | [L0-L2](compare/pricing-l0-l2.md) |
| What do the tools add (S3, 120,000 tool calls)? | A search API: $480 (Exa lite). A sandbox for 1,000 session-hours: about $83 (E2B, 1 vCPU / 2 GiB). Durable execution: about $14 (Temporal). Small next to the tokens, except search. | [L3-L5](compare/pricing-l3-l5.md) |
| What does one H100 for a month cost to rent (S3)? | $1,937 (RunPod Community) to $4,954 (AWS p5.4xlarge on demand); serverless about $3,095 (Modal). | [L10-L14](compare/pricing-l10-l14.md) |
| And to own? | No public list price exists for data-centre GPUs. From SECONDARY estimates ($25,000-$40,000), an H100 amortised over 36 months plus power is about $745-$1,160 a month. | [L15-L16](compare/pricing-l15-l16.md) |

## Biggest surprises
Each item is sourced, with the vendor's words, on the linked page.

1. **"Idle is free" means three different things.** Bedrock AgentCore stops the CPU meter during I/O wait but keeps
   billing memory through idle periods. Claude Managed Agents bills only the "running" status, yet waiting for the
   model counts as running. Foundry Agent Service bills what is allocated until an idle timeout (default 15
   minutes). LangSmith Deployment Dedicated bills "at all times". See [L6](compare/pricing-l6.md) and the
   "Time on compute" family in the [glossary](meters-glossary.md).
2. **The platform fee is small; the tokens are the bill.** For the always-on agent, model tokens are 74-100% of
   every metered L6 bill. Choosing the model tier (a factor of 80 between flagship and small) matters far more
   than choosing the runtime. [L6](compare/pricing-l6.md), [L7-L9](compare/pricing-l7-l9.md)
3. **Per-action pricing is about ten times per-token pricing for the same work.** $12,000 on Agentforce against
   about $1,280 on a token-plus-runtime platform for S3. [Agentforce](products/agentforce.md)
4. **A seat's real price is its allowance, and no vendor publishes it in tokens.** Claude, ChatGPT, Perplexity,
   Le Chat and Microsoft 365 Copilot all state limits as windows, multiples or "fair use". Nobody can tell from a
   public page whether 2M input tokens per person per month fits a seat. [L0-L2](compare/pricing-l0-l2.md)
5. **GPU rental prices rose in 2026.** Lambda's 8x H100 rate went from $2.99 to $4.59 per GPU-hour, CoreWeave's
   H100 node from $49.24 to $64.56 per hour, the AWS Capacity Block rate for 8 H100s from $31.46 to $47.76 per
   hour, and Fireworks' on-demand H100 from $4.00 to $8.00 per hour (all from dated snapshots).
   [L10-L14](compare/pricing-l10-l14.md), [Fireworks AI](products/fireworks-ai.md)
6. **AgentCore Runtime was repriced upward this autumn.** Between 2026-09-09 and 2026-12-08 the rate went from
   $0.0895 to $0.1276 per vCPU-hour and from $0.00945 to $0.0169 per GB-hour (arm), with a new committed tier.
   [Bedrock AgentCore](products/bedrock-agentcore.md)
7. **A prompt-length threshold can reprice the whole request.** Claude Haiku 5.5 bills the entire request at five
   times the rate above 100,000 prompt tokens; OpenAI has separate rates above 272K input tokens.
   [Claude API](products/anthropic-api.md), [OpenAI API](products/openai-api.md)
8. **Where and how you run inference multiplies everything.** A 10% uplift for pinned regions (OpenAI, Anthropic,
   and the same on Bedrock, Azure and Vertex regional options) and a 40% uplift for OpenAI Private Inference.
   [L7-L9](compare/pricing-l7-l9.md)
9. **Minimums and rounding create a floor.** OpenAI containers have a 5-minute minimum; AgentCore Memory bills
   every event as at least 12 KB; GitHub Actions minutes round up per job; Copilot Studio credits come in packs of
   25,000; Pinecone Standard has a $50 monthly minimum; CoreWeave's smallest H100 shape is an 8-GPU node.
10. **Storage is the classic idle cost, and the unit matters.** File-search storage at "$0.10 / GB per day" is
    about $3 per GB-month; RunPod volume disk doubles in price when the Pod is stopped; Lambda filesystems bill
    "even if it's not mounted to an instance". [L7-L9](compare/pricing-l7-l9.md),
    [L10-L14](compare/pricing-l10-l14.md)
11. **Search is the expensive tool.** Provider-run web search costs $7-$14 per 1,000 calls on the model APIs and
    platforms; if all 120,000 tool calls of S3 were searches, that adds as much as the tokens ($1,200 at $10 per
    1,000). [Claude Managed Agents](products/claude-managed-agents.md),
    [L3-L5](compare/pricing-l3-l5.md)
12. **Bundled credits often cannot be spent where you expect.** Claude Max's monthly API credits "can't be used
    in Claude Code or the Claude apps"; Modal's monthly credits do not apply to its model APIs; ChatGPT Business
    credits expire after 12 months. [L0-L2](compare/pricing-l0-l2.md)
13. **Free software is not always free of conditions.** CUDA is licensed "only for use in systems with NVIDIA
    GPUs"; Docker Desktop needs paid seats above 250 employees or $10 million revenue; Open WebUI's branding
    clause starts above 50 users; open-weight model licences carry user or revenue thresholds.
    [L10-L14](compare/pricing-l10-l14.md), [L7-L9](compare/pricing-l7-l9.md)
14. **Hard caps force upgrades.** CrewAI AMP Basic stops at 50 executions with no paid overage; Mistral requests
    fail with HTTP 402 past the monthly spend cap; the Anthropic API pauses at the tier's monthly spend cap until
    the next month. [L6](compare/pricing-l6.md), [L7-L9](compare/pricing-l7-l9.md)
15. **Agent-definition files have a running cost.** Skills, rules files and tool lists are input tokens on every
    request; 5,000 extra tokens across S3's 6,000 sessions is 30M tokens a month.
    [L0-L2](compare/pricing-l0-l2.md)

16. **Prices and plan contents moved on most paid products within the year, in both directions.** Of the pages
    whose history could be read in dated snapshots, most show a change. Up: watsonx Orchestrate plans about +9%,
    Inngest Pro $75 to $99, LangSmith base traces $0.50 to $2.50 per 1,000 (and $5.00 in today's page calculator), Zilliz dedicated plans
    $99 to $126, GPU-hours
    everywhere. Down: Claude Team Premium $150 to $100 per seat, Gemini AI Plus $7.99 to $4.99, Exa Monitors $15
    to $2 per 1,000, Composio's free tier 20,000 to 100,000 tool calls. Quiet changes to what a plan includes
    (Arize AX Pro spans 100k to 50k, Agno included seats 4 to 3, Firecrawl concurrency cut on three plans) are as common
    as changes to the headline price. See "Price history" on each product page.

## Known weak spots of the pricing pass
- **Price history is uneven.** 108 pages cite dated Wayback Machine snapshots; 44 have nothing to track (free
  software and specifications); 58 still say "not checked" or "not determinable", because the archive has only
  JavaScript shells of the page, excludes the site (Langfuse), or was not queried (mostly licence pages on
  L10-L13 and a few apps). A page never claims "no change" without a snapshot.
- **Some rates come from price APIs or page data feeds**, because the visible page needs JavaScript (AWS, Azure,
  Google agent platform). Google Compute Engine GPU rates are SECONDARY (a SKU mirror), not read on Google's page.
- **Cross-cloud model rates are stand-ins.** L6 scenarios on Bedrock, Foundry and Google use the Anthropic list
  rate for Claude Sonnet 5.5; the clouds' own rates for that model were not read.
- **Data-centre hardware has no public list price.** H100, Blackwell, Rubin, Instinct and Gaudi purchase prices
  are SECONDARY estimates; everything calculated from them is labelled.
- **Seat allowances cannot be converted to tokens**, so S1-S3 on seat products say "included*" rather than a
  number.
- **Microsoft consumer pages, ServiceNow, Gemini Enterprise editions, Mistral agent tools, Alibaba AgentRun and
  OCI model rates** stayed partly or wholly UNVERIFIED (pages blocked, not published, or contact sales).
- Pages were written and checked by AI agents on one day. See [About this section](about.md).

Back to the [AI stack index](README.md).
