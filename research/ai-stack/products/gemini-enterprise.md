---
title: Gemini Enterprise (formerly Google Agentspace)
layer: L1
also_layers: []
role: app
operated_by: provider-managed  # Google Cloud (SaaS)
license: proprietary (subscription SaaS)
maturity: GA (editions Business, Standard, Plus, Pay-as-you-go, Frontline); custom no-code agents and A2A registration marked preview in docs
vendor: Google
l6_test: boundary
---
# Gemini Enterprise (formerly Google Agentspace)
Gemini Enterprise is Google Cloud's subscription workplace app: employees search company data, chat with Gemini, and use prebuilt and custom agents in a web app. Administrators can also register agents built elsewhere. Agentspace was folded into it; Google's blog carries an editor's note dated 2025-10-09 saying Agentspace is now part of Gemini Enterprise (SECONDARY: seen only in search results, https://blog.google/feed/google-agentspace/, 2026-12-08; the Atlan explainer gives the same date). It is NOT where customers host their agents: that is [Gemini Enterprise Agent Runtime](gemini-enterprise-agent-runtime.md) (L6) in the "Gemini Enterprise Agent Platform" (formerly Vertex AI), which has a similar name. The docs say "You must host and maintain your A2A agents for them to function within Gemini Enterprise".

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md); it consumes L6 hosts for custom agents
- Runs on: Google Cloud; Gemini models
- Deploys to: n/a (SaaS web app)
- Speaks: [A2A](a2a.md) (v0.3 streaming), [MCP](mcp.md) (not verified on pages read)
- Alternatives (same layer): [Microsoft 365 Copilot](microsoft-365-copilot.md), [Gemini app](gemini-app.md); L6 neighbours it can front: [Agent Runtime](gemini-enterprise-agent-runtime.md), [Copilot Studio](copilot-studio.md), [Agentforce](agentforce.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | unresolved | Gemini Enterprise runs its own built-in and no-code agents; no doc read on how customer code agents execute inside it. For A2A agents the customer hosts them | https://docs.cloud.google.com/gemini/enterprise/docs/register-and-manage-an-a2a-agent, 2026-12-08 |
| T2 agent lifecycle as service resource | unresolved | Admin registers an A2A or ADK agent with an app (a registration, not a deployment); no create/deploy/version API read | same, 2026-12-08 |
| T3 agent-ops facility beyond inference | unresolved | Model Armor must be configured by the developer for A2A agents; no sessions/memory/tracing doc read for this product | same, 2026-12-08 |

Verdict: boundary (L1). It is an end-user application whose agents are consumed by employees; customer-built agents are hosted on L6 (Agent Runtime, Cloud Run) and registered into it.

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What it is | Web app with enterprise search, chat, prebuilt tasks and agent actions, media generation, web grounding | VERIFIED | https://docs.cloud.google.com/gemini/enterprise/docs/editions (2026-12-08) |
| Editions | Business (1-500 users), Standard, Plus, Pay-as-you-go, Frontline (150+ users of Standard or Plus) | VERIFIED | same |
| No-code agents | "Build and publish custom no-code agents using Gemini Enterprise no-code tools (preview)"; the Agent Designer name later became Agent Studio (SECONDARY, The New Stack via search) | VERIFIED (feature row) / SECONDARY (rename) | same; https://thenewstack.io/?p=22820335 (not read) |
| Bring your own agents | Admins register A2A agents "hosted on any platform"; A2A registration is Preview; A2A v0.3 streaming; v1.0 agents need compat packages; ADK agents hosted on Agent Runtime can also be registered | VERIFIED | https://docs.cloud.google.com/gemini/enterprise/docs/register-and-manage-an-a2a-agent (2026-12-08) |
| Pricing | Per seat per month per edition. SECONDARY figures: Business $21, Standard/Plus from $30 (TechCrunch, via search); a UK G-Cloud document lists different figures ($25 / $35). Google pricing pages read showed no price | SECONDARY, conflicting | https://techcrunch.com/?p=3055780 (not read); G-Cloud PDF (not read) |
| Regions, session limits, memory, identity | unknown (not read) | UNVERIFIED | n/a |

## Limits and gotchas
- Name collisions: "Gemini Enterprise" (this app), "Gemini Enterprise Agent Platform" (developer platform, ex-Vertex AI, renamed 2026-04-22), "Gemini Enterprise Agent Runtime" (L6).
- Model Armor settings in the console do not automatically protect registered A2A agents; developers must call Model Armor via REST in their own agent code (VERIFIED).
- Agentspace subscriptions could not be newly bought after 2025-12-31 (SECONDARY, G-gen via search).

## Run it locally?
No. It is a hosted SaaS.

## Pricing
Checked 2026-12-08 · pricing page: https://cloud.google.com/gemini-enterprise/pricing (renders "404. Page Not Found" on 2026-12-08). Price figures below come from https://gemini.google/subscriptions/ and the editions doc.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Seat, "Gemini Enterprise" (Standard/Plus editions) | a named user of the app | "Starting at: $30 USD per seat per month" with "Contact sales" button; Standard vs Plus price split not published on the pages read | "Unlimited seats"; Standard/Plus "1 or more users" | VERIFIED ("starting at" only) / UNVERIFIED (per-edition price) | https://gemini.google/subscriptions/ ; https://docs.cloud.google.com/gemini/enterprise/docs/editions, 2026-12-08 |
| Seat, Business edition (sold as "Gemini with Google Workspace") | named user, small business | "Starting at: $14 USD per seat per month" | "Up to 300 seats" on the subscriptions page; editions doc says "1-500 users" (conflict, not resolved) | VERIFIED (conflicting seat cap) | same |
| Pooled storage and data indexing | stored/indexed data per user | Business "2 TB pooled storage per user" (Workspace); Enterprise "Up to 75 GiB pooled storage and data indexing per seat"; editions doc, in column order Business / Standard / Plus / Pay-as-you-go / Frontline: "25 GiB, pooled", "30 GiB, pooled", "75 GiB, pooled", "Pay-as-you-go", "2 GiB, pooled" (the first number follows a footnote marker, so mapping is read from column order) | pooled "across all users in a project and location, regardless of edition" | VERIFIED | https://docs.cloud.google.com/gemini/enterprise/docs/editions, 2026-12-08 |
| Pay-as-you-go edition | usage, "1 minimum seat requirement to get started" | rate not found; "If your project is linked to a self-serve (online) Cloud Billing account, you pay for Gemini Enterprise Pay-as-you-go usage with prepaid credits" | prepaid credits for self-serve; monthly invoice for invoiced accounts | VERIFIED (mechanism) / UNVERIFIED (rate) | https://docs.cloud.google.com/gemini/enterprise/docs/editions, 2026-12-08 |
| Frontline edition | light-use staff | rate not found | "150 or more users of Standard or Plus editions" | UNVERIFIED (price) | same |

**Modifiers:** Per-edition feature quotas: "Other feature quotas are pooled within each edition". Standard/Plus described as "higher quota, unlimited seats, and access to third-party agents". Batch/cache/region: none found.
**Free tier and credits:** "Gemini Enterprise Plus edition at no cost for 30 days" (trial banner, https://cloud.google.com/gemini, 2026-12-08). Other credits: none found.
**Tier gates:** Per the editions table: "full data connector ecosystem", "priority access to the latest Gemini models", create/publish Gemini Notebook for business notebooks, Data Insights and "Google Cloud console access" are not in every edition (exact per-edition ticks could not be read from extracted text: UNVERIFIED). Data is "not used for AI model training or ads" and security includes VPC-SC and CMEK ("built-in security, VPC-SC, Customer-Managed Encryption Keys (CMEK), and sovereign data boundaries") on the Enterprise card.
**Limits that act like prices:** pooled storage/indexing quota per edition; Frontline needs 150+ Standard/Plus users; "Rate limits may apply".
**Idle / hidden costs:** "Cancel anytime. No refunds for partial billing periods". Agent Platform / model usage for custom agents is billed separately (see [Gemini Enterprise Agent Runtime](gemini-enterprise-agent-runtime.md)); not itemised here (UNVERIFIED). Existing page records conflicting SECONDARY figures (Business $21, Standard/Plus from $30; G-Cloud $25/$35): the vendor's own page above says "Starting at $14" (Workspace) and "$30", not reconciled.
**Price history (last 12 months):** not checked (pricing URL is a 404; Wayback not attempted).

Scenarios (CALCULATED): S1, S2 = n/a as app seats (usage is within quota). S3 = n/a (custom always-on agents run on the Agent Platform/Runtime). S4 = 10 x $30 = $300/month "starting at" (annual or monthly billing not stated: UNVERIFIED); if Pay-as-you-go, rate unknown. 

## Sources
- https://gemini.google/subscriptions/ (accessed 2026-12-08)
- https://cloud.google.com/gemini (accessed 2026-12-08)
- https://docs.cloud.google.com/gemini/enterprise/docs/editions (accessed 2026-12-08)
- https://docs.cloud.google.com/gemini/enterprise/docs/register-and-manage-an-a2a-agent (2026-12-08)
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes (2026-12-08)
- https://blog.google/feed/google-agentspace/ (search result only, 2026-12-08)
- https://cloud.google.com/gemini-enterprise/pricing (404 on 2026-12-08; https://cloud.google.com/gemini-enterprise redirected to a generic /gemini page with no pricing)
